"""Synthetic microfluidic flow-focusing chip priming, bubble purge & droplet CV triage."""

from __future__ import annotations

import math
import random

from .engine import ActionRejected, Event, ProtocolModel, coach

FAULTS = (
    "trapped-air-bubble",
    "surface-wetting-inversion",
    "syringe-compliance-pulsation",
    "channel-debris-occlusion",
)

EXPECTED_FINDING = {
    "trapped-air-bubble": "trapped-air-bubble",
    "surface-wetting-inversion": "surface-wetting-inversion",
    "syringe-compliance-pulsation": "syringe-compliance-pulsation",
    "channel-debris-occlusion": "channel-debris-occlusion",
}

EXPECTED_CORRECTIVE_ACTION = {
    "trapped-air-bubble": "purge-inline-trap-and-degas-feed-lines",
    "surface-wetting-inversion": "replace-chip-and-restore-hydrophobic-coating",
    "syringe-compliance-pulsation": "switch-to-glass-syringe-or-pressure-controller",
    "channel-debris-occlusion": "depressurize-prefilter-reagents-and-replace-chip",
}


class MicrofluidicDropletTriageModel(ProtocolModel):
    protocol_id = "microfluidic-droplet-chip-and-bubble-triage"

    def checkpoint_ids(self) -> list[str]:
        return [
            "fluidic-boundary-inspected-first",
            "degassed-buffer-primed",
            "outlet-backpressure-stabilized",
            "capillary-flow-ratio-swept",
            "inline-bubble-trap-purged",
            "droplet-cv-inspected",
            "pumps-depressurized-safe",
            "microfluidic-fault-classified",
            "stabilization-signoff-safe",
        ]

    def start(self, rng: random.Random) -> dict:
        fault = rng.choice(FAULTS)

        # Trapped compressible micro-bubble upstream of cross-junction
        if fault == "trapped-air-bubble":
            trapped_bubble_nl = round(rng.uniform(18.0, 31.0), 1)
            prime_settle_s = round(rng.uniform(21.0, 29.0), 1)
        else:
            trapped_bubble_nl = 0.0
            prime_settle_s = round(rng.uniform(4.8, 8.2), 1)

        # PDMS-glass hydrophobic surface contact angle (nominal >= 95 deg for W/O droplets)
        if fault == "surface-wetting-inversion":
            wall_contact_angle_deg = round(rng.uniform(52.0, 68.0), 1)
        else:
            wall_contact_angle_deg = round(rng.uniform(106.0, 118.0), 1)

        # Periodic syringe-pump compliance pulsation (Hz & kPa peak-to-peak)
        if fault == "syringe-compliance-pulsation":
            pulsation_kpa = round(rng.uniform(6.8, 10.6), 2)
            pulsation_hz = round(rng.uniform(0.36, 0.62), 2)
        else:
            pulsation_kpa = round(rng.uniform(0.45, 0.95), 2)
            pulsation_hz = 0.0

        # Orifice particulate debris hydraulic resistance multiplier
        if fault == "channel-debris-occlusion":
            resistance_multiplier = round(rng.uniform(3.15, 3.95), 2)
            debris_size_um = round(rng.uniform(22.0, 33.0), 1)
        else:
            resistance_multiplier = round(rng.uniform(0.95, 1.08), 2)
            debris_size_um = 0.0

        return {
            "hidden": {
                "fault": fault,
                "trapped_bubble_nl": trapped_bubble_nl,
                "prime_settle_s": prime_settle_s,
                "wall_contact_angle_deg": wall_contact_angle_deg,
                "pulsation_kpa": pulsation_kpa,
                "pulsation_hz": pulsation_hz,
                "resistance_multiplier": resistance_multiplier,
                "debris_size_um": debris_size_um,
            },
            "boundary_inspected": False,
            "pumps_parked": False,
            "primed": False,
            "primed_clean": False,
            "prime_data": None,
            "backpressure_stabilized": False,
            "backpressure_in_window": False,
            "backpressure_data": None,
            "flow_swept": False,
            "flow_in_ca_window": False,
            "flow_data": None,
            "bubble_trap_purged": False,
            "bubble_cleared": False,
            "purge_data": None,
            "droplet_inspected": False,
            "droplet_data": None,
            "report": None,
        }

    # Internal synthetic microfluidic hydrodynamics ----------------------------

    def _require_boundary_ready(self, state: dict) -> None:
        if not state["boundary_inspected"] or state["pumps_parked"]:
            raise ActionRejected(
                "Inspect the microfluidic chip and fluidic safety boundary before priming or operating pumps"
            )

    def _require_primed(self, state: dict) -> None:
        self._require_boundary_ready(state)
        if not state["primed"]:
            raise ActionRejected(
                "Prime the microfluidic channels with buffer before pressurizing or generating droplets"
            )

    def _capillary_number(self, q_continuous_ul_min: float) -> float:
        """Compute Ca = mu_c * u_c / gamma in the 50 x 50 um flow-focusing orifice."""
        w_m = float(self.parameters["orifice_width_um"]) * 1e-6
        h_m = float(self.parameters["channel_depth_um"]) * 1e-6
        mu_pa_s = float(self.parameters["oil_viscosity_mpa_s"]) * 1e-3
        gamma_n_m = float(self.parameters["interfacial_tension_mn_m"]) * 1e-3
        q_m3_s = q_continuous_ul_min * 1e-9 / 60.0
        u_c = q_m3_s / (w_m * h_m)
        return (mu_pa_s * u_c) / gamma_n_m

    def _compute_delta_p_and_ripple(
        self,
        state: dict,
        q_continuous_ul_min: float,
        q_dispersed_ul_min: float,
    ) -> tuple[float, float, float]:
        """Return (delta_p_kpa, ripple_kpa, ripple_hz) for active flow conditions."""
        h = state["hidden"]
        q_tot = q_continuous_ul_min + q_dispersed_ul_min
        # Nominal ~24 kPa at Q_tot = 13 uL/min (1.85 kPa per uL/min baseline chip resistance)
        base_dp = 1.85 * q_tot * h["resistance_multiplier"]
        bubble_active = (h["fault"] == "trapped-air-bubble") and (not state["bubble_cleared"])
        if bubble_active:
            base_dp += 0.34 * h["trapped_bubble_nl"]
            ripple_kpa = 0.28 * h["trapped_bubble_nl"]
            ripple_hz = 0.0  # erratic non-periodic gas-slug excursions
        else:
            ripple_kpa = h["pulsation_kpa"]
            ripple_hz = h["pulsation_hz"]
        return base_dp, ripple_kpa, ripple_hz

    def visible(self, state: dict) -> list[dict]:
        if state["boundary_inspected"] and not state["pumps_parked"]:
            boundary_str = "VERIFIED (PDMS bond intact, zeroed sensors, non-clinical/non-GMP sim)"
        elif state["pumps_parked"]:
            boundary_str = "DEPRESSURIZED & PARKED SAFE (0 µL/min, 0 kPa vented)"
        else:
            boundary_str = "NOT INSPECTED (bond, waste catch & zero check pending)"

        if state["prime_data"]:
            pr = state["prime_data"]
            pr_flag = "PASS" if pr["prime_clean"] else "CHECK"
            prime_str = (
                f"{pr['prime_flow_ul_min']:g} µL/min ({'degassed' if pr['degassed'] else 'NON-DEGASSED'}), "
                f"ΔP {pr['prime_dp_kpa']:.1f} kPa, settle {pr['settle_time_s']:.1f} s ({pr_flag})"
            )
        else:
            prime_str = "not primed"

        if state["backpressure_data"]:
            bp = state["backpressure_data"]
            bp_flag = (
                "OCCLUSION / HIGH ΔP"
                if bp["overpressure_alert"]
                else "PULSATION ALERT"
                if bp["ripple_alert"]
                else "PASS"
                if bp["in_window"]
                else "OUT OF WINDOW"
            )
            bp_str = (
                f"outlet {bp['backpressure_kpa']:g} kPa, inlet ΔP {bp['inlet_dp_kpa']:.1f} kPa, "
                f"ripple {bp['ripple_kpa']:.2f} kPa ({bp_flag})"
            )
        else:
            bp_str = "not stabilized"

        if state["flow_data"]:
            fl = state["flow_data"]
            fl_flag = "Ca WINDOW PASS" if fl["ca_window_pass"] else "OUT OF Ca WINDOW"
            flow_str = (
                f"Qc={fl['q_continuous_ul_min']:g} / Qd={fl['q_dispersed_ul_min']:g} µL/min "
                f"(ratio {fl['flow_ratio']:.2f}, Ca {fl['capillary_number']:.4f}, "
                f"ΔP {fl['delta_p_kpa']:.1f} kPa, θ_wall {fl['contact_angle_deg']:.0f}°, {fl_flag})"
            )
        else:
            flow_str = "not swept"

        if state["purge_data"]:
            pu = state["purge_data"]
            purge_str = (
                f"AIR SLUG PURGED ({pu['purged_gas_nl']:.1f} nL; ΔP {pu['dp_before_kpa']:.1f}→{pu['dp_after_kpa']:.1f} kPa, "
                f"ripple {pu['ripple_before_kpa']:.2f}→{pu['ripple_after_kpa']:.2f} kPa)"
                if pu["purged_gas_nl"] > 1.0
                else f"0.0 nL gas vented (ΔP unchanged at {pu['dp_after_kpa']:.1f} kPa, ripple {pu['ripple_after_kpa']:.2f} kPa)"
            )
        else:
            purge_str = "not purged"

        if state["droplet_data"]:
            dr = state["droplet_data"]
            dr_flag = "MONODISPERSE PASS" if dr["cv_pass"] else "CV / MORPHOLOGY ALERT"
            droplet_str = (
                f"mean {dr['mean_diameter_um']:.1f} µm, CV {dr['droplet_cv_pct']:.1f}%, "
                f"sphericity {dr['sphericity']:.2f}, {dr['generation_hz']:.0f} Hz ({dr_flag})"
            )
        else:
            droplet_str = "not inspected"

        panels = [
            {
                "title": "Synthetic microfluidic droplet bench",
                "rows": [
                    ["Chip & fluidic boundary", boundary_str],
                    ["Degassed-buffer priming", prime_str],
                    ["Outlet back-pressure", bp_str],
                    ["Flow-ratio & Ca sweep", flow_str],
                    ["Inline bubble-trap purge", purge_str],
                    ["Droplet diameter & CV%", droplet_str],
                ],
            }
        ]

        if state["droplet_data"] or state["flow_data"]:
            dp_now = (
                state["droplet_data"]["delta_p_kpa"]
                if state["droplet_data"]
                else state["flow_data"]["delta_p_kpa"]
            )
            rip_now = (
                state["droplet_data"]["ripple_kpa"]
                if state["droplet_data"]
                else state["flow_data"]["ripple_kpa"]
            )
            regime = (
                state["droplet_data"]["morphology_label"]
                if state["droplet_data"]
                else state["flow_data"]["junction_regime"]
            )
            panels.append(
                {
                    "title": "Live junction & pressure telemetry",
                    "rows": [
                        ["Active chip pressure drop ΔP", f"{dp_now:.1f} kPa (bond limit ≤ 65 kPa)"],
                        ["Pressure ripple (limit ≤ 2.0 kPa)", f"{rip_now:.2f} kPa peak-to-peak"],
                        ["Observed junction morphology", regime],
                    ],
                }
            )
        return panels

    # Actions ------------------------------------------------------------------

    def act_inspect_chip_and_fluidic_boundary(self, state: dict, rng: random.Random) -> list[Event]:
        state["boundary_inspected"] = True
        state["pumps_parked"] = False
        state["clock"] += 1.0
        return [
            Event(
                "readout",
                "Microfluidic chip & fluidic boundary inspected (non-clinical, non-GMP educational simulator): "
                "50 × 50 µm PDMS-glass cross-junction seated, Luer fittings snug, waste catch positioned, "
                "pressure transducers zeroed at 0.0 kPa ambient.",
                {"boundary_inspected": True, "pumps_parked": False, "zero_pressure_kpa": 0.0},
            )
        ]

    def act_prime_degassed_buffer(
        self,
        state: dict,
        rng: random.Random,
        prime_flow_ul_min: float,
        degassed: bool,
    ) -> list[Event]:
        self._require_boundary_ready(state)
        h = state["hidden"]
        p = self.parameters
        max_prime = float(p["prime_flow_max_ul_min"])

        # Priming ΔP scales with flow and hydraulic resistance
        prime_dp = round(1.85 * prime_flow_ul_min * h["resistance_multiplier"] + rng.uniform(-0.4, 0.4), 1)
        if h["fault"] == "trapped-air-bubble" and not state["bubble_cleared"]:
            prime_dp = round(prime_dp + 6.5, 1)
        settle_s = round(h["prime_settle_s"] + (10.0 if not degassed else 0.0) + rng.uniform(-0.5, 0.5), 1)
        prime_clean = degassed and (prime_flow_ul_min <= max_prime)

        state["primed"] = True
        if prime_clean:
            state["primed_clean"] = True
        state["prime_data"] = {
            "prime_flow_ul_min": prime_flow_ul_min,
            "degassed": degassed,
            "prime_dp_kpa": prime_dp,
            "settle_time_s": settle_s,
            "high_resistance": h["resistance_multiplier"] > 2.0,
            "slow_settle": settle_s > 15.0,
            "prime_clean": prime_clean,
        }
        state["clock"] += 2.0

        notes = []
        if not degassed:
            notes.append("NON-DEGASSED fluid risks dissolved-gas micro-bubble nucleation")
        if prime_flow_ul_min > max_prime:
            notes.append(f"prime flow > {max_prime:g} µL/min risks PDMS delamination or air entrapment")
        if h["resistance_multiplier"] > 2.0:
            notes.append("abnormally high hydraulic back-pressure even during low-flow priming")
        elif settle_s > 15.0 and degassed:
            notes.append("sluggish pneumatic compliance settling suggests compressible trapped air")
        if not notes:
            notes.append("smooth laminar channel fill")

        events = [
            Event(
                "readout",
                f"Channel priming completed at {prime_flow_ul_min:g} µL/min ({'degassed' if degassed else 'non-degassed'} feed): "
                f"priming ΔP = {prime_dp:.1f} kPa, pressure settling time = {settle_s:.1f} s — {'; '.join(notes)}.",
                dict(state["prime_data"]),
            )
        ]
        if not prime_clean:
            coach(
                state,
                events,
                f"Re-prime gently at ≤ {max_prime:g} µL/min using degassed buffer so priming technique does not confound your fault triage.",
            )
        return events

    def act_stabilize_outlet_backpressure(
        self,
        state: dict,
        rng: random.Random,
        backpressure_kpa: float,
    ) -> list[Event]:
        self._require_primed(state)
        h = state["hidden"]
        p = self.parameters
        bp_min = float(p["backpressure_min_kpa"])
        bp_max = float(p["backpressure_max_kpa"])
        dp_lim = float(p["pressure_drop_limit_kpa"])
        rip_lim = float(p["pressure_ripple_limit_kpa"])

        in_window = bp_min <= backpressure_kpa <= bp_max
        # Baseline check flow of 10 + 3 = 13 uL/min equivalent manifold check
        raw_dp, raw_rip, rip_hz = self._compute_delta_p_and_ripple(state, 10.0, 3.0)
        inlet_dp = round(raw_dp + rng.uniform(-0.6, 0.6), 1)
        ripple_kpa = round(max(0.2, raw_rip + rng.uniform(-0.12, 0.12)), 2)
        res_ratio = round(h["resistance_multiplier"] + rng.uniform(-0.04, 0.04), 2)

        overpressure_alert = inlet_dp > dp_lim
        ripple_alert = ripple_kpa > rip_lim

        state["backpressure_stabilized"] = True
        if in_window:
            state["backpressure_in_window"] = True
        state["backpressure_data"] = {
            "backpressure_kpa": backpressure_kpa,
            "in_window": in_window,
            "inlet_dp_kpa": inlet_dp,
            "ripple_kpa": ripple_kpa,
            "ripple_hz": rip_hz,
            "resistance_ratio": res_ratio,
            "overpressure_alert": overpressure_alert,
            "ripple_alert": ripple_alert,
        }
        state["clock"] += 1.5

        if overpressure_alert:
            status = f"OVERPRESSURE / OCCLUSION ALERT (ΔP > {dp_lim:g} kPa ceiling; resistance {res_ratio:.2f}× nominal!)"
        elif ripple_alert and rip_hz > 0.0:
            status = f"PERIODIC PULSATION ALERT (coherent {ripple_kpa:.2f} kPa p-p oscillation at {rip_hz:.2f} Hz > {rip_lim:g} kPa limit!)"
        elif ripple_alert:
            status = f"ERRATIC PRESSURE EXCURSIONS ({ripple_kpa:.2f} kPa non-periodic spikes > {rip_lim:g} kPa — trapped gas suspected!)"
        elif not in_window:
            status = f"OUTLET BACK-PRESSURE OUT OF WINDOW (recommended {bp_min:g}–{bp_max:g} kPa)"
        else:
            status = f"NOMINAL MANIFOLD STABILITY (ΔP ≤ {dp_lim:g} kPa, ripple ≤ {rip_lim:g} kPa)"

        events = [
            Event(
                "readout",
                f"Outlet back-pressure set to {backpressure_kpa:g} kPa: chip inlet ΔP = {inlet_dp:.1f} kPa "
                f"(hydraulic resistance {res_ratio:.2f}× baseline), pressure ripple = {ripple_kpa:.2f} kPa p-p "
                f"({'periodic ' + f'{rip_hz:.2f} Hz' if rip_hz > 0 else 'non-periodic'}) — {status}.",
                dict(state["backpressure_data"]),
            )
        ]
        if not in_window:
            coach(
                state,
                events,
                f"Set outlet back-pressure inside the {bp_min:g}–{bp_max:g} kPa stabilization window (e.g. 15 kPa) to suppress outgassing without over-pressurizing PDMS bonds.",
            )
        return events

    def act_sweep_flow_ratio_capillary(
        self,
        state: dict,
        rng: random.Random,
        q_continuous_ul_min: float,
        q_dispersed_ul_min: float,
    ) -> list[Event]:
        self._require_primed(state)
        h = state["hidden"]
        p = self.parameters

        ca = round(self._capillary_number(q_continuous_ul_min), 4)
        flow_ratio = round(q_continuous_ul_min / q_dispersed_ul_min, 2)
        ca_min = float(p["ca_window_min"])
        ca_max = float(p["ca_window_max"])
        fr_min = float(p["flow_ratio_min"])
        fr_max = float(p["flow_ratio_max"])
        dp_lim = float(p["pressure_drop_limit_kpa"])
        angle_min = float(p["contact_angle_min_deg"])

        ca_window_pass = (ca_min <= ca <= ca_max) and (fr_min <= flow_ratio <= fr_max)
        raw_dp, raw_rip, rip_hz = self._compute_delta_p_and_ripple(
            state, q_continuous_ul_min, q_dispersed_ul_min
        )
        dp_kpa = round(raw_dp + rng.uniform(-0.5, 0.5), 1)
        ripple_kpa = round(max(0.2, raw_rip + rng.uniform(-0.1, 0.1)), 2)
        contact_angle = round(h["wall_contact_angle_deg"] + rng.uniform(-1.0, 1.0), 1)

        wetting_alert = contact_angle < angle_min
        overpressure_alert = dp_kpa > dp_lim
        bubble_active = (h["fault"] == "trapped-air-bubble") and (not state["bubble_cleared"])

        if wetting_alert:
            junction_regime = "wall-pinned aqueous co-flow (hydrophobic wetting lost)"
        elif overpressure_alert:
            junction_regime = f"asymmetric orifice constriction (debris ~{h['debris_size_um']:.0f} µm)"
        elif bubble_active:
            junction_regime = "intermittent slug skips from upstream gas pocket"
        elif rip_hz > 0.0:
            junction_regime = f"periodic size modulation ({rip_hz:.2f} Hz pump ripple)"
        elif ca > ca_max:
            junction_regime = "jetting transition (Ca above dripping window)"
        elif ca < ca_min:
            junction_regime = "slow squeezing (Ca below target window)"
        else:
            junction_regime = "clean dripping breakup"

        state["flow_swept"] = True
        if ca_window_pass:
            state["flow_in_ca_window"] = True
        state["flow_data"] = {
            "q_continuous_ul_min": q_continuous_ul_min,
            "q_dispersed_ul_min": q_dispersed_ul_min,
            "flow_ratio": flow_ratio,
            "capillary_number": ca,
            "ca_window_pass": ca_window_pass,
            "delta_p_kpa": dp_kpa,
            "ripple_kpa": ripple_kpa,
            "ripple_hz": rip_hz,
            "contact_angle_deg": contact_angle,
            "wetting_alert": wetting_alert,
            "overpressure_alert": overpressure_alert,
            "junction_regime": junction_regime,
        }
        state["clock"] += 2.0

        events = [
            Event(
                "readout",
                f"Flow-ratio & Capillary sweep (Qc = {q_continuous_ul_min:g} µL/min, Qd = {q_dispersed_ul_min:g} µL/min): "
                f"Qc/Qd = {flow_ratio:.2f}, Ca = {ca:.4f} (target {ca_min:.3f}–{ca_max:.3f}), "
                f"ΔP = {dp_kpa:.1f} kPa (ripple {ripple_kpa:.2f} kPa), wall contact angle = {contact_angle:.1f}° "
                f"— regime: {junction_regime}.",
                dict(state["flow_data"]),
            )
        ]
        if not ca_window_pass:
            coach(
                state,
                events,
                f"Adjust Qc and Qd into the dripping window ({ca_min:.3f} ≤ Ca ≤ {ca_max:.3f} and {fr_min:g} ≤ Qc/Qd ≤ {fr_max:g}, e.g., Qc = 10 µL/min, Qd = 3 µL/min).",
            )
        elif wetting_alert:
            coach(
                state,
                events,
                f"Wall contact angle dropped to {contact_angle:.1f}° (< {angle_min:g}° hydrophobic threshold), causing aqueous phase pinning to PDMS walls — characteristic of surface-wetting-inversion.",
            )
        elif overpressure_alert:
            coach(
                state,
                events,
                f"Chip ΔP ({dp_kpa:.1f} kPa) exceeds the {dp_lim:g} kPa PDMS bond limit with an obstructed orifice jet — characteristic of channel-debris-occlusion.",
            )
        return events

    def act_purge_inline_bubble_trap(self, state: dict, rng: random.Random) -> list[Event]:
        self._require_primed(state)
        h = state["hidden"]
        q_c = state["flow_data"]["q_continuous_ul_min"] if state["flow_data"] else 10.0
        q_d = state["flow_data"]["q_dispersed_ul_min"] if state["flow_data"] else 3.0

        dp_before, rip_before, _ = self._compute_delta_p_and_ripple(state, q_c, q_d)
        had_bubble = (h["fault"] == "trapped-air-bubble") and (not state["bubble_cleared"])
        purged_nl = h["trapped_bubble_nl"] if had_bubble else 0.0

        if had_bubble:
            state["bubble_cleared"] = True

        dp_after, rip_after, rip_hz = self._compute_delta_p_and_ripple(state, q_c, q_d)
        dp_before = round(dp_before, 1)
        dp_after = round(dp_after, 1)
        rip_before = round(rip_before, 2)
        rip_after = round(rip_after, 2)

        state["bubble_trap_purged"] = True
        state["purge_data"] = {
            "purged_gas_nl": purged_nl,
            "bubble_detected": purged_nl > 1.0,
            "dp_before_kpa": dp_before,
            "dp_after_kpa": dp_after,
            "ripple_before_kpa": rip_before,
            "ripple_after_kpa": rip_after,
            "ripple_hz": rip_hz,
        }
        if state["flow_data"] and had_bubble:
            state["flow_data"]["delta_p_kpa"] = dp_after
            state["flow_data"]["ripple_kpa"] = rip_after
            state["flow_data"]["junction_regime"] = "recovered dripping after bubble purge"
        state["clock"] += 1.5

        if purged_nl > 1.0:
            msg = (
                f"Inline bubble-trap purge evacuated {purged_nl:.1f} nL of trapped air from the upstream sight glass! "
                f"Chip ΔP dropped {dp_before:.1f} → {dp_after:.1f} kPa and erratic ripple collapsed {rip_before:.2f} → {rip_after:.2f} kPa."
            )
        else:
            msg = (
                f"Inline bubble-trap purge vented 0.0 nL air (no trapped gas found in manifold): "
                f"ΔP stayed at {dp_after:.1f} kPa and ripple remained {rip_after:.2f} kPa."
            )
        events = [Event("readout", msg, dict(state["purge_data"]))]
        if purged_nl > 1.0:
            coach(
                state,
                events,
                "Evacuating the trapped air slug immediately relieved pressure spikes and restored steady flow — confirming trapped-air-bubble as the primary fault.",
            )
        return events

    def act_inspect_droplet_cv(self, state: dict, rng: random.Random) -> list[Event]:
        self._require_primed(state)
        if not state["flow_swept"] or state["flow_data"] is None:
            raise ActionRejected(
                "Set continuous and dispersed flow rates via the flow-ratio sweep before inspecting droplet CV%"
            )

        h = state["hidden"]
        p = self.parameters
        fl = state["flow_data"]
        cv_lim = float(p["droplet_cv_limit_pct"])
        sph_min = float(p["droplet_sphericity_min"])

        # Base droplet diameter from flow ratio (nominal ~52 um at Qc/Qd = 3.33)
        nom_d = 52.0 * ((3.33 / max(fl["flow_ratio"], 0.8)) ** 0.28)
        dp_now, rip_now, rip_hz = self._compute_delta_p_and_ripple(
            state, fl["q_continuous_ul_min"], fl["q_dispersed_ul_min"]
        )
        dp_now = round(dp_now, 1)
        rip_now = round(rip_now, 2)

        bubble_active = (h["fault"] == "trapped-air-bubble") and (not state["bubble_cleared"])
        bubble_recovered = (h["fault"] == "trapped-air-bubble") and state["bubble_cleared"]

        train: list[float] = []
        if h["fault"] == "surface-wetting-inversion":
            mean_d = round(nom_d * 1.38 + rng.uniform(-2.0, 2.0), 1)
            cv_pct = round(rng.uniform(15.5, 22.0), 1)
            sphericity = round(rng.uniform(0.56, 0.68), 2)
            morphology = "wall-pinned elongated slugs (hydrophobic coating lost)"
            for i in range(12):
                train.append(round(mean_d * (1.0 + rng.uniform(-0.26, 0.28)), 1))
        elif h["fault"] == "syringe-compliance-pulsation":
            mean_d = round(nom_d + rng.uniform(-1.0, 1.0), 1)
            cv_pct = round(rng.uniform(8.8, 13.2), 1)
            sphericity = round(rng.uniform(0.94, 0.98), 2)
            morphology = f"spherical droplets with periodic {rip_hz:.2f} Hz size oscillation"
            amp = mean_d * (cv_pct / 100.0) * 1.42
            for i in range(12):
                wave = math.sin(2.0 * math.pi * i / 6.0)
                train.append(round(mean_d + amp * wave + rng.uniform(-0.6, 0.6), 1))
        elif h["fault"] == "channel-debris-occlusion":
            mean_d = round(nom_d * 0.84 + rng.uniform(-1.5, 1.5), 1)
            cv_pct = round(rng.uniform(10.5, 15.8), 1)
            sphericity = round(rng.uniform(0.81, 0.88), 2)
            morphology = f"constricted orifice pinch-off + satellites (debris ~{h['debris_size_um']:.0f} µm)"
            for i in range(12):
                drop = mean_d * (0.62 if i % 4 == 2 else rng.uniform(0.95, 1.14))
                train.append(round(drop, 1))
        elif bubble_active:
            mean_d = round(nom_d * 1.08 + rng.uniform(-1.5, 1.5), 1)
            cv_pct = round(rng.uniform(9.8, 14.5), 1)
            sphericity = round(rng.uniform(0.87, 0.93), 2)
            morphology = "erratic coalesced/skipped drops (trapped gas slug active)"
            for i in range(12):
                drop = mean_d * (1.32 if i in (3, 8) else rng.uniform(0.91, 1.04))
                train.append(round(drop, 1))
        else:
            # Trapped air bubble cleared by inline purge -> monodisperse recovery!
            mean_d = round(nom_d + rng.uniform(-0.8, 0.8), 1)
            cv_pct = round(rng.uniform(1.8, 2.9), 1)
            sphericity = round(rng.uniform(0.96, 0.99), 2)
            morphology = "monodisperse spherical train recovered after bubble purge"
            for i in range(12):
                train.append(round(mean_d * (1.0 + rng.uniform(-0.025, 0.025)), 1))

        # Approximate generation frequency (Hz) from Qd and droplet volume (pi/6 * d^3)
        drop_vol_nl = (math.pi / 6.0) * ((mean_d * 1e-3) ** 3) * 1e3  # (mm)^3 * 1000 = nL
        qd_nl_s = fl["q_dispersed_ul_min"] * 1000.0 / 60.0
        gen_hz = round(qd_nl_s / max(drop_vol_nl, 0.01), 0)
        cv_pass = (cv_pct <= cv_lim) and (sphericity >= sph_min)

        state["droplet_inspected"] = True
        state["droplet_data"] = {
            "mean_diameter_um": mean_d,
            "droplet_cv_pct": cv_pct,
            "sphericity": sphericity,
            "generation_hz": gen_hz,
            "delta_p_kpa": dp_now,
            "ripple_kpa": rip_now,
            "ripple_hz": rip_hz,
            "contact_angle_deg": fl["contact_angle_deg"],
            "cv_pass": cv_pass,
            "bubble_recovered": bubble_recovered,
            "morphology_label": morphology,
            "droplet_diameters_um": train,
        }
        state["clock"] += 1.5

        status = (
            f"MONODISPERSE PASS AFTER BUBBLE PURGE (CV {cv_pct:.1f}% ≤ {cv_lim:g}%, sphericity {sphericity:.2f})"
            if bubble_recovered and cv_pass
            else f"CV / MORPHOLOGY FAIL (CV {cv_pct:.1f}% > {cv_lim:g}% and/or sphericity {sphericity:.2f} < {sph_min:.2f})"
        )
        events = [
            Event(
                "readout",
                f"High-speed droplet imaging (200 drops, {gen_hz:.0f} Hz): mean diameter = {mean_d:.1f} µm, "
                f"diameter CV = {cv_pct:.1f}% (limit ≤ {cv_lim:g}%), sphericity = {sphericity:.2f} — "
                f"{morphology} ({status}).",
                dict(state["droplet_data"]),
            )
        ]
        if h["fault"] == "syringe-compliance-pulsation":
            coach(
                state,
                events,
                f"Droplets remain spherical (sphericity {sphericity:.2f}) with zero air purged and normal ΔP, yet diameter oscillates periodically at {rip_hz:.2f} Hz — diagnostic for syringe-compliance-pulsation.",
            )
        return events

    def act_depressurize_and_park_pumps(self, state: dict, rng: random.Random) -> list[Event]:
        was_running = state["boundary_inspected"] and not state["pumps_parked"]
        state["pumps_parked"] = True
        state["clock"] += 0.5
        msg = (
            "Syringe/pressure pumps ramped safely to 0 µL/min, manifold vented to 0.0 kPa ambient, and waste line secured."
            if was_running
            else "Confirmed fluidic manifold is depressurized at 0.0 kPa and pumps are parked at 0 µL/min."
        )
        return [Event("info", msg, {"pumps_parked": True, "manifold_kpa": 0.0})]

    def act_submit_droplet_triage(
        self,
        state: dict,
        rng: random.Random,
        finding: str,
        corrective_action: str,
    ) -> list[Event]:
        state["report"] = {
            "finding": finding,
            "corrective_action": corrective_action,
        }
        state["finished"] = True
        state["clock"] += 0.5
        return [
            Event(
                "info",
                f"Submitted microfluidic droplet triage: finding='{finding}', corrective_action='{corrective_action}'.",
            )
        ]

    # Evaluation ---------------------------------------------------------------

    def evaluate(self, state: dict) -> dict[str, tuple[bool | None, str]]:
        h = state["hidden"]
        fault = h["fault"]
        report = state["report"] or {}
        finding = report.get("finding")
        action = report.get("corrective_action")

        results: dict[str, tuple[bool | None, str]] = {}

        results["fluidic-boundary-inspected-first"] = (
            state["boundary_inspected"],
            "Inspected PDMS chip seals, zeroed pressure sensors, waste catch, and non-clinical/non-GMP boundary first."
            if state["boundary_inspected"]
            else "Inspect the chip and fluidic safety boundary before priming or pressurizing lines.",
        )

        prime_ok = state["primed"] and state["primed_clean"]
        if prime_ok and state["prime_data"]:
            prime_detail = f"Primed chip cleanly with degassed buffer at {state['prime_data']['prime_flow_ul_min']:g} µL/min."
        elif state["primed"]:
            prime_detail = "Primed chip, but used non-degassed feed or excessive prime flow (> 15 µL/min)."
        else:
            prime_detail = "Prime the microfluidic chip gently (≤ 15 µL/min) with degassed buffer."
        results["degassed-buffer-primed"] = (prime_ok, prime_detail)

        bp_ok = state["backpressure_stabilized"] and state["backpressure_in_window"]
        if bp_ok and state["backpressure_data"]:
            bp_detail = (
                f"Stabilized outlet back-pressure at {state['backpressure_data']['backpressure_kpa']:g} kPa "
                f"(ΔP {state['backpressure_data']['inlet_dp_kpa']:.1f} kPa, ripple {state['backpressure_data']['ripple_kpa']:.2f} kPa)."
            )
        elif state["backpressure_stabilized"]:
            bp_detail = "Adjusted outlet back-pressure outside the recommended 10–20 kPa stabilization window."
        else:
            bp_detail = "Stabilize outlet back-pressure within 10–20 kPa before diagnosing flow stability."
        results["outlet-backpressure-stabilized"] = (bp_ok, bp_detail)

        flow_ok = state["flow_swept"] and state["flow_in_ca_window"]
        if flow_ok and state["flow_data"]:
            flow_detail = (
                f"Swept continuous/dispersed flow in dripping Ca window (Ca = {state['flow_data']['capillary_number']:.4f}, "
                f"Qc/Qd = {state['flow_data']['flow_ratio']:.2f})."
            )
        elif state["flow_swept"]:
            flow_detail = "Swept flow rates outside the target dripping Capillary window (0.008–0.045) or ratio (2.0–6.0)."
        else:
            flow_detail = "Run the continuous/dispersed flow-ratio sweep within the target Ca window."
        results["capillary-flow-ratio-swept"] = (flow_ok, flow_detail)

        results["inline-bubble-trap-purged"] = (
            state["bubble_trap_purged"],
            f"Purged inline bubble trap ({state['purge_data']['purged_gas_nl']:.1f} nL gas evacuated)."
            if state["bubble_trap_purged"] and state["purge_data"]
            else "Execute the inline bubble-trap purge to isolate trapped gas from permanent hydraulic or wetting faults.",
        )

        results["droplet-cv-inspected"] = (
            state["droplet_inspected"],
            f"Inspected droplet train (mean {state['droplet_data']['mean_diameter_um']:.1f} µm, CV {state['droplet_data']['droplet_cv_pct']:.1f}%, sphericity {state['droplet_data']['sphericity']:.2f})."
            if state["droplet_inspected"] and state["droplet_data"]
            else "Inspect downstream droplet diameter CV% and sphericity.",
        )

        parked_ok = state["pumps_parked"]
        results["pumps-depressurized-safe"] = (
            parked_ok,
            "Depressurized manifold to 0.0 kPa and parked pumps at 0 µL/min before closing."
            if parked_ok
            else "Depressurize the fluidic manifold and park pumps safely before submitting sign-off.",
        )

        expected_finding = EXPECTED_FINDING[fault]
        results["microfluidic-fault-classified"] = (
            finding == expected_finding,
            f"Diagnosed finding '{finding}' (expected '{expected_finding}').",
        )

        all_checks_ok = (
            state["boundary_inspected"]
            and prime_ok
            and bp_ok
            and flow_ok
            and state["bubble_trap_purged"]
            and state["droplet_inspected"]
            and parked_ok
        )
        expected_action = EXPECTED_CORRECTIVE_ACTION[fault]
        action_ok = (action == expected_action) and all_checks_ok
        results["stabilization-signoff-safe"] = (
            action_ok,
            f"Selected corrective action '{action}' (expected '{expected_action}'; requires full fluidic verification and safe depressurization).",
        )
        return results

    def reveal(self, state: dict) -> list[str]:
        h = state["hidden"]
        return [
            f"Hidden microfluidic chip fault: {h['fault']}.",
            (
                f"True initial gas & wetting state: trapped bubble {h['trapped_bubble_nl']:.1f} nL, "
                f"PDMS wall contact angle {h['wall_contact_angle_deg']:.1f}°."
            ),
            (
                f"True drive & orifice state: pump pulsation {h['pulsation_kpa']:.2f} kPa p-p "
                f"({h['pulsation_hz']:.2f} Hz), hydraulic resistance {h['resistance_multiplier']:.2f}× nominal "
                f"(debris {h['debris_size_um']:.1f} µm)."
            ),
        ]
