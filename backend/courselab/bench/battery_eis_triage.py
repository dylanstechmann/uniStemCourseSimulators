"""Synthetic lithium-cell cycling, EIS impedance & thermal-interlock triage."""

from __future__ import annotations

import math
import random

from .engine import ActionRejected, Event, ProtocolModel, coach

FAULTS = (
    "sei-ohmic-rise",
    "cathode-charge-transfer-polarization",
    "cell-imbalance-cutoff",
    "thermocouple-open-interlock",
)

EXPECTED_FINDING = {
    "sei-ohmic-rise": "sei-ohmic-rise",
    "cathode-charge-transfer-polarization": "cathode-charge-transfer-polarization",
    "cell-imbalance-cutoff": "cell-imbalance-cutoff",
    "thermocouple-open-interlock": "thermocouple-open-interlock",
}

EXPECTED_CORRECTIVE_ACTION = {
    "sei-ohmic-rise": "retire-high-ohmic-cell-and-verify-busbar-contacts",
    "cathode-charge-transfer-polarization": "derate-c-rate-and-quarantine-degraded-cathode-cell",
    "cell-imbalance-cutoff": "perform-controlled-top-balance-and-audit-bms-bleed",
    "thermocouple-open-interlock": "repair-open-thermocouple-channel-before-rearming-load",
}

# 12 log-spaced EIS probe frequencies from 10 kHz down to 0.1 Hz (no raw E-notation)
EIS_FREQUENCIES_HZ = (
    10000.0,
    3162.0,
    1000.0,
    316.0,
    100.0,
    31.6,
    10.0,
    3.16,
    1.0,
    0.46,
    0.22,
    0.1,
)

DOUBLE_LAYER_CAP_F = 0.04
WARBURG_SIGMA_MOHM = 4.2


class BatteryEisCapacityTriageModel(ProtocolModel):
    protocol_id = "battery-eis-and-capacity-fade-triage"
    latest_only_readout_fields = {
        "run_eis_sweep": "nyquist_points",
    }

    def checkpoint_ids(self) -> list[str]:
        return [
            "thermal-interlock-boundary-verified",
            "cell-ocv-balance-scanned",
            "thermocouple-continuity-checked",
            "eis-impedance-swept",
            "discharge-pulse-executed",
            "coulombic-efficiency-audited",
            "load-parked-safe",
            "battery-fault-classified",
            "corrective-action-matched",
        ]

    def start(self, rng: random.Random) -> dict:
        fault = rng.choice(FAULTS)

        # 4-cell series pack open-circuit voltages (V) at ~70% nominal SOC
        base_ocv = round(rng.uniform(3.82, 3.87), 3)
        cell_ocvs = [round(base_ocv + rng.uniform(-0.005, 0.005), 3) for _ in range(4)]
        if fault == "cell-imbalance-cutoff":
            # Cell 3 sits far below the other three cells, causing early 3.00 V cutoff
            cell_ocvs[2] = round(base_ocv - rng.uniform(0.22, 0.30), 3)

        # 4-channel Type-K thermocouple continuity (nominal loop ~18–22 ohm, ~24.5 °C)
        ambient_c = round(rng.uniform(23.8, 25.0), 1)
        tc_temps_c: list[float | None] = [
            round(ambient_c + rng.uniform(-0.3, 0.5), 1) for _ in range(4)
        ]
        tc_loop_ohms = [round(rng.uniform(18.0, 22.5), 1) for _ in range(4)]
        open_tc_index: int | None = None
        if fault == "thermocouple-open-interlock":
            open_tc_index = 1  # Cell 2 thermocouple open-circuit
            tc_temps_c[open_tc_index] = None
            tc_loop_ohms[open_tc_index] = 99999.0

        # Randles EIS parameters (mΩ)
        if fault == "sei-ohmic-rise":
            r_s_mohm = round(rng.uniform(70.0, 94.0), 1)
            r_ct_mohm = round(rng.uniform(26.0, 36.0), 1)
            capacity_retention_pct = round(rng.uniform(86.5, 90.5), 1)
            coulombic_eff_pct = round(rng.uniform(99.25, 99.65), 2)
        elif fault == "cathode-charge-transfer-polarization":
            r_s_mohm = round(rng.uniform(19.0, 26.0), 1)
            r_ct_mohm = round(rng.uniform(118.0, 162.0), 1)
            capacity_retention_pct = round(rng.uniform(78.5, 84.5), 1)
            coulombic_eff_pct = round(rng.uniform(96.40, 97.90), 2)
        elif fault == "cell-imbalance-cutoff":
            r_s_mohm = round(rng.uniform(19.0, 26.0), 1)
            r_ct_mohm = round(rng.uniform(25.0, 35.0), 1)
            capacity_retention_pct = round(rng.uniform(73.0, 81.0), 1)
            coulombic_eff_pct = round(rng.uniform(99.20, 99.65), 2)
        else:  # thermocouple-open-interlock
            r_s_mohm = round(rng.uniform(19.0, 25.5), 1)
            r_ct_mohm = round(rng.uniform(24.5, 34.5), 1)
            capacity_retention_pct = round(rng.uniform(95.2, 98.0), 1)
            coulombic_eff_pct = round(rng.uniform(99.45, 99.80), 2)

        return {
            "hidden": {
                "fault": fault,
                "cell_ocvs": cell_ocvs,
                "tc_temps_c": tc_temps_c,
                "tc_loop_ohms": tc_loop_ohms,
                "open_tc_index": open_tc_index,
                "r_s_mohm": r_s_mohm,
                "r_ct_mohm": r_ct_mohm,
                "capacity_retention_pct": capacity_retention_pct,
                "coulombic_eff_pct": coulombic_eff_pct,
            },
            "interlock_verified": False,
            "bus_armed": False,
            "load_parked": False,
            "ocv_scanned": False,
            "ocv_data": None,
            "tc_checked": False,
            "tc_data": None,
            "eis_done": False,
            "eis_data": None,
            "pulse_done": False,
            "pulse_data": None,
            "ce_audited": False,
            "ce_data": None,
            "report": None,
        }

    # Internal guards & electrochemistry helpers ------------------------------

    def _require_tester_ready(self, state: dict) -> None:
        if not state["interlock_verified"]:
            raise ActionRejected(
                "Verify the enclosure thermal-interlock boundary before operating the simulated cell tester"
            )
        if state["load_parked"]:
            raise ActionRejected(
                "Simulated cell tester is parked in safe standby; re-verify the enclosure thermal-interlock boundary before resuming diagnostic actions"
            )

    def _compute_nyquist_points(
        self,
        r_s_mohm: float,
        r_ct_mohm: float,
        nonlinear_distortion: float,
        rng: random.Random,
    ) -> list[dict[str, float]]:
        """Generate 12 synthetic Randles + Warburg Nyquist points (mΩ)."""
        r_ct_ohm = r_ct_mohm / 1000.0
        points: list[dict[str, float]] = []
        for freq_hz in EIS_FREQUENCIES_HZ:
            omega = 2.0 * math.pi * freq_hz
            tau_w = omega * r_ct_ohm * DOUBLE_LAYER_CAP_F
            denom = 1.0 + tau_w * tau_w
            warburg = min(14.0, WARBURG_SIGMA_MOHM / math.sqrt(omega))
            z_real = r_s_mohm + (r_ct_mohm / denom) + warburg
            z_neg_imag = (r_ct_mohm * tau_w / denom) + warburg
            jitter = 1.0 + rng.uniform(-0.015, 0.015) * nonlinear_distortion
            points.append(
                {
                    "freq_hz": freq_hz,
                    "z_real_mohm": round(max(1.0, z_real * jitter), 2),
                    "z_neg_imag_mohm": round(max(0.2, z_neg_imag * jitter), 2),
                }
            )
        return points

    def visible(self, state: dict) -> list[dict]:
        p = self.parameters
        max_amp = float(p["eis_max_small_signal_mv"])
        r_s_lim = float(p["r_s_limit_mohm"])
        r_ct_lim = float(p["r_ct_limit_mohm"])
        ret_min = float(p["capacity_retention_min_pct"])
        ce_min = float(p["coulombic_efficiency_min_pct"])

        if state["interlock_verified"] and not state["load_parked"]:
            boundary_str = "VERIFIED (enclosure closed, synthetic educational cycler armed)"
        elif state["load_parked"]:
            boundary_str = "PARKED SAFE (0.0 A DC load open, standby relay latched)"
        else:
            boundary_str = "NOT VERIFIED (enclosure thermal interlock & scope boundary pending)"

        if state["ocv_data"]:
            o = state["ocv_data"]
            o_flag = "PASS" if o["balance_pass"] else "IMBALANCE ALERT"
            cells_txt = ", ".join(
                f"C{idx + 1} {v:.3f} V" for idx, v in enumerate(o["cell_voltages_v"])
            )
            ocv_str = f"{cells_txt} (spread {o['spread_mv']:.1f} mV, {o_flag})"
        else:
            ocv_str = "not scanned"

        if state["tc_data"]:
            tc = state["tc_data"]
            if tc["tc_pass"]:
                tc_str = (
                    f"4/4 intact (max {tc['max_temp_c']:.1f} °C, loop ≤ {tc['max_loop_ohm']:.1f} Ω, PASS)"
                )
            else:
                tc_str = (
                    f"OPEN CIRCUIT on {tc['open_channel']} (loop > 1000 Ω, INTERLOCK FAULT)"
                )
        else:
            tc_str = "not checked"

        if state["eis_data"]:
            e = state["eis_data"]
            flags = []
            if e["ohmic_alert"]:
                flags.append("OHMIC RISE")
            if e["ct_alert"]:
                flags.append("HIGH R_ct")
            if e["amplitude_alert"]:
                flags.append(f"NONLINEAR >{max_amp:.0f} mV")
            flag_str = ", ".join(flags) if flags else "PASS"
            eis_str = (
                f"{e['ac_amplitude_mv']:.1f} mV AC: R_s {e['r_s_mohm']:.1f} mΩ, "
                f"R_ct {e['r_ct_mohm']:.1f} mΩ ({flag_str})"
            )
        else:
            eis_str = "not swept"

        if state["pulse_data"]:
            pulse = state["pulse_data"]
            if pulse["interlock_tripped"]:
                pulse_str = (
                    f"INTERLOCK TRIP (0.0 A delivered on {pulse['c_rate']:.2f}C request; open TC inhibited load)"
                )
            else:
                p_flag = (
                    "EARLY CUTOFF"
                    if pulse["early_cutoff"]
                    else "HIGH SAG"
                    if pulse["sag_alert"]
                    else "NOMINAL"
                )
                pulse_str = (
                    f"{pulse['c_rate']:.2f}C ({pulse['delivered_current_a']:.2f} A), "
                    f"ohmic ΔV {pulse['ohmic_drop_mv']:.0f} mV, total sag {pulse['total_sag_mv']:.0f} mV, "
                    f"min cell {pulse['min_cell_loaded_v']:.3f} V ({p_flag})"
                )
        else:
            pulse_str = "not run"

        if state["ce_data"]:
            c = state["ce_data"]
            c_flag = "PASS" if c["retention_pass"] and c["ce_pass"] else "FADE / CE ALERT"
            ce_str = (
                f"retention {c['capacity_retention_pct']:.1f}% (limit ≥ {ret_min:.0f}%), "
                f"CE {c['coulombic_eff_pct']:.2f}% (limit ≥ {ce_min:.1f}%) ({c_flag})"
            )
        else:
            ce_str = "not audited"

        panels = [
            {
                "title": "Synthetic lithium-cell cycler & EIS bench",
                "rows": [
                    ["Enclosure thermal interlock", boundary_str],
                    ["4S cell OCV & balance", ocv_str],
                    ["Thermocouple continuity", tc_str],
                    ["EIS Nyquist sweep (0.1 Hz–10 kHz)", eis_str],
                    ["1C reference discharge pulse", pulse_str],
                    ["Capacity retention & CE audit", ce_str],
                ],
            }
        ]
        if state["eis_data"] or state["pulse_data"]:
            rows = []
            if state["eis_data"]:
                e = state["eis_data"]
                rows.append([f"High-freq intercept R_s (limit ≤ {r_s_lim:.0f} mΩ)", f"{e['r_s_mohm']:.1f} mΩ"])
                rows.append([f"Charge-transfer R_ct (limit ≤ {r_ct_lim:.0f} mΩ)", f"{e['r_ct_mohm']:.1f} mΩ"])
                rows.append(["Low-freq total R_s + R_ct", f"{e['r_s_mohm'] + e['r_ct_mohm']:.1f} mΩ"])
            if state["pulse_data"]:
                pulse = state["pulse_data"]
                rows.append(
                    [
                        "Pulse load state",
                        "INHIBITED (0.0 A interlock trip)"
                        if pulse["interlock_tripped"]
                        else f"Active {pulse['delivered_current_a']:.2f} A (min cell {pulse['min_cell_loaded_v']:.3f} V)",
                    ]
                )
            panels.append({"title": "Latest EIS & pulse telemetry", "rows": rows})
        return panels

    # Actions ------------------------------------------------------------------

    def act_verify_enclosure_thermal_interlock(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        state["interlock_verified"] = True
        state["bus_armed"] = True
        state["load_parked"] = False
        state["clock"] += 1.0
        return [
            Event(
                "readout",
                "Enclosure thermal-interlock boundary confirmed (strictly synthetic educational cell-tester model; "
                "non-operational, NOT UL 9540A, UN 38.3, or fire-safety certification): chamber lid closed, "
                "ambient 24.4 °C, low-power diagnostic potentiostat bus armed, DC load relay open.",
                {"interlock_verified": True, "load_parked": False},
            )
        ]

    def act_scan_four_cell_ocv_balance(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        self._require_tester_ready(state)
        h = state["hidden"]
        spread_lim_mv = float(self.parameters["ocv_spread_limit_mv"])
        measured = [
            round(v + rng.uniform(-0.002, 0.002), 3) for v in h["cell_ocvs"]
        ]
        v_max = max(measured)
        v_min = min(measured)
        spread_mv = round((v_max - v_min) * 1000.0, 1)
        pack_v = round(sum(measured), 3)
        balance_pass = spread_mv <= spread_lim_mv
        low_cell_idx = measured.index(v_min) + 1

        state["ocv_scanned"] = True
        state["ocv_data"] = {
            "cell_voltages_v": measured,
            "pack_voltage_v": pack_v,
            "min_cell_v": v_min,
            "max_cell_v": v_max,
            "spread_mv": spread_mv,
            "lowest_cell": f"Cell {low_cell_idx}",
            "balance_pass": balance_pass,
        }
        state["clock"] += 1.0

        status = (
            f"PASS (spread ≤ {spread_lim_mv:.0f} mV)"
            if balance_pass
            else f"IMBALANCE ALERT (Cell {low_cell_idx} trails by {spread_mv:.1f} mV > {spread_lim_mv:.0f} mV limit!)"
        )
        events = [
            Event(
                "readout",
                f"4S pack OCV scan (pack {pack_v:.3f} V): C1={measured[0]:.3f} V, C2={measured[1]:.3f} V, "
                f"C3={measured[2]:.3f} V, C4={measured[3]:.3f} V — max-min spread = {spread_mv:.1f} mV — {status}.",
                dict(state["ocv_data"]),
            )
        ]
        if not balance_pass:
            coach(
                state,
                events,
                "Cell 3 sits well below the other three cells in open-circuit voltage, which will trigger premature lower-voltage cutoff during discharge. Complete the remaining diagnostics before diagnosing cell-imbalance-cutoff.",
            )
        return events

    def act_check_thermocouple_continuity(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        self._require_tester_ready(state)
        h = state["hidden"]
        loop_lim = float(self.parameters["tc_loop_resistance_limit_ohm"])
        open_idx = h["open_tc_index"]

        channels = []
        valid_temps = []
        valid_loops = []
        for idx in range(4):
            if open_idx == idx:
                channels.append(
                    {
                        "cell": f"Cell {idx + 1}",
                        "status": "OPEN",
                        "temp_c": None,
                        "loop_ohm": 99999.0,
                    }
                )
            else:
                temp_val = round(float(h["tc_temps_c"][idx]) + rng.uniform(-0.2, 0.2), 1)
                loop_val = round(h["tc_loop_ohms"][idx] + rng.uniform(-0.4, 0.4), 1)
                valid_temps.append(temp_val)
                valid_loops.append(loop_val)
                channels.append(
                    {
                        "cell": f"Cell {idx + 1}",
                        "status": "OK",
                        "temp_c": temp_val,
                        "loop_ohm": loop_val,
                    }
                )

        tc_pass = open_idx is None and all(r <= loop_lim for r in valid_loops)
        open_channel = f"Cell {open_idx + 1}" if open_idx is not None else None

        state["tc_checked"] = True
        state["tc_data"] = {
            "channels": channels,
            "tc_pass": tc_pass,
            "open_channel": open_channel,
            "max_temp_c": max(valid_temps) if valid_temps else 0.0,
            "max_loop_ohm": max(valid_loops) if valid_loops else 99999.0,
        }
        state["clock"] += 1.0

        chan_summary = ", ".join(
            f"{c['cell']}: OPEN (>1000 Ω)"
            if c["status"] == "OPEN"
            else f"{c['cell']}: {c['temp_c']:.1f} °C ({c['loop_ohm']:.1f} Ω)"
            for c in channels
        )
        status = (
            f"PASS (all 4 Type-K loops ≤ {loop_lim:.0f} Ω, thermal protection healthy)"
            if tc_pass
            else f"OPEN THERMOCOUPLE FAULT ({open_channel} lead open — BMS thermal interlock will inhibit high-current DC discharge!)"
        )
        events = [
            Event(
                "readout",
                f"4-channel thermocouple continuity check: {chan_summary} — {status}.",
                dict(state["tc_data"]),
            )
        ]
        if not tc_pass:
            coach(
                state,
                events,
                f"An open thermocouple lead on {open_channel} breaks closed-loop over-temperature protection and trips the thermal interlock on load requests. Complete EIS, pulse observation, retention audit, and safe park before diagnosing thermocouple-open-interlock.",
            )
        return events

    def act_run_eis_sweep(
        self,
        state: dict,
        rng: random.Random,
        ac_amplitude_mv: float,
    ) -> list[Event]:
        self._require_tester_ready(state)
        h = state["hidden"]
        p = self.parameters
        max_amp = float(p["eis_max_small_signal_mv"])
        r_s_lim = float(p["r_s_limit_mohm"])
        r_ct_lim = float(p["r_ct_limit_mohm"])

        amplitude_alert = ac_amplitude_mv > max_amp
        distortion = 1.0 + max(0.0, (ac_amplitude_mv - max_amp) / 10.0)
        # Excessive excitation amplitude slightly biases fitted R_ct due to Butler-Volmer nonlinearity
        r_s_meas = round(max(5.0, h["r_s_mohm"] + rng.uniform(-0.8, 0.8)), 1)
        ct_bias = 0.92 if amplitude_alert else 1.0
        r_ct_meas = round(max(5.0, h["r_ct_mohm"] * ct_bias + rng.uniform(-1.2, 1.2)), 1)
        ohmic_alert = r_s_meas > r_s_lim
        ct_alert = r_ct_meas > r_ct_lim

        nyquist_points = self._compute_nyquist_points(r_s_meas, r_ct_meas, distortion, rng)
        state["eis_done"] = True
        state["eis_data"] = {
            "ac_amplitude_mv": round(ac_amplitude_mv, 1),
            "r_s_mohm": r_s_meas,
            "r_ct_mohm": r_ct_meas,
            "r_total_mohm": round(r_s_meas + r_ct_meas, 1),
            "ohmic_alert": ohmic_alert,
            "ct_alert": ct_alert,
            "amplitude_alert": amplitude_alert,
            "nyquist_points": nyquist_points,
        }
        state["clock"] += 2.0

        notes = []
        if amplitude_alert:
            notes.append(
                f"NONLINEAR EXCITATION ALERT ({ac_amplitude_mv:.1f} mV > {max_amp:.0f} mV small-signal limit)"
            )
        if ohmic_alert:
            notes.append(f"HIGH OHMIC R_s ({r_s_meas:.1f} mΩ > {r_s_lim:.0f} mΩ limit — SEI/contact rise)")
        if ct_alert:
            notes.append(
                f"ENLARGED R_ct SEMICIRCLE ({r_ct_meas:.1f} mΩ > {r_ct_lim:.0f} mΩ limit — cathode charge-transfer polarization)"
            )
        if not notes:
            notes.append(
                f"NOMINAL RANDLES IMPEDANCE (R_s ≤ {r_s_lim:.0f} mΩ, R_ct ≤ {r_ct_lim:.0f} mΩ)"
            )

        events = [
            Event(
                "readout",
                f"EIS sweep (0.1 Hz–10 kHz @ {ac_amplitude_mv:.1f} mV rms, 12 pts): "
                f"R_s = {r_s_meas:.1f} mΩ, R_ct = {r_ct_meas:.1f} mΩ, "
                f"low-freq R_s + R_ct = {r_s_meas + r_ct_meas:.1f} mΩ — {'; '.join(notes)}.",
                dict(state["eis_data"]),
            )
        ]
        if amplitude_alert:
            coach(
                state,
                events,
                f"AC perturbation ({ac_amplitude_mv:.1f} mV) exceeds the ≤ {max_amp:.0f} mV linear small-signal regime. Re-run the EIS sweep at 5–15 mV (e.g. 10 mV) to satisfy linear impedance standards.",
            )
        elif ohmic_alert:
            coach(
                state,
                events,
                "The entire Nyquist semicircle is shifted far right along Z' (high R_s) while semicircle diameter R_ct stays compact — signature of SEI/ohmic contact resistance rise.",
            )
        elif ct_alert:
            coach(
                state,
                events,
                "The high-frequency R_s intercept is normal, but the mid-frequency semicircle diameter R_ct is heavily expanded — signature of cathode charge-transfer polarization.",
            )
        return events

    def act_run_1c_discharge_pulse(
        self,
        state: dict,
        rng: random.Random,
        c_rate: float,
        cutoff_voltage_v: float,
    ) -> list[Event]:
        self._require_tester_ready(state)
        h = state["hidden"]
        p = self.parameters
        nominal_ah = float(p["nominal_pack_capacity_ah"])
        max_safe_c = float(p["max_safe_pulse_c_rate"])
        min_safe_cutoff = float(p["min_safe_cutoff_v"])
        sag_lim_mv = float(p["pulse_sag_limit_mv"])

        safe_params = (0.5 <= c_rate <= max_safe_c) and (cutoff_voltage_v >= min_safe_cutoff)
        requested_current_a = round(c_rate * nominal_ah, 2)
        interlock_tripped = h["open_tc_index"] is not None

        if interlock_tripped:
            pulse_data = {
                "c_rate": round(c_rate, 2),
                "cutoff_voltage_v": round(cutoff_voltage_v, 2),
                "requested_current_a": requested_current_a,
                "delivered_current_a": 0.0,
                "ohmic_drop_mv": 0.0,
                "polarization_drop_mv": 0.0,
                "total_sag_mv": 0.0,
                "min_cell_loaded_v": min(h["cell_ocvs"]),
                "early_cutoff": False,
                "sag_alert": False,
                "interlock_tripped": True,
                "safe_params": safe_params,
            }
            msg = (
                f"1C discharge pulse ({c_rate:.2f}C / {requested_current_a:.2f} A, cutoff {cutoff_voltage_v:.2f} V): "
                f"BMS THERMAL INTERLOCK TRIP — Cell {h['open_tc_index'] + 1} thermocouple open-circuit inhibited DC load "
                "(0.0 A delivered; relay stayed open to protect pack)."
            )
        else:
            # Instantaneous IR drop from R_s and 30 s polarization drop from R_ct
            ohmic_drop_mv = round(
                requested_current_a * h["r_s_mohm"] + rng.uniform(-4.0, 4.0), 1
            )
            pol_drop_mv = round(
                requested_current_a * (0.78 * h["r_ct_mohm"]) + rng.uniform(-5.0, 5.0), 1
            )
            total_sag_mv = round(ohmic_drop_mv + pol_drop_mv, 1)
            # Worst cell under load
            min_ocv = min(h["cell_ocvs"])
            # For cell-imbalance-cutoff, weak Cell 3 drops steeply into the low-SOC knee
            imbalance_extra_mv = 600.0 if h["fault"] == "cell-imbalance-cutoff" else 0.0
            raw_loaded_v = min_ocv - (total_sag_mv + imbalance_extra_mv) / 1000.0
            min_cell_loaded_v = round(max(cutoff_voltage_v, raw_loaded_v), 3)
            if (
                h["fault"] == "cell-imbalance-cutoff"
                and cutoff_voltage_v >= min_safe_cutoff
                and c_rate >= 0.5
            ):
                min_cell_loaded_v = min(min_cell_loaded_v, round(cutoff_voltage_v, 3))
            early_cutoff = min_cell_loaded_v <= cutoff_voltage_v + 0.015
            sag_alert = total_sag_mv > sag_lim_mv
            pulse_data = {
                "c_rate": round(c_rate, 2),
                "cutoff_voltage_v": round(cutoff_voltage_v, 2),
                "requested_current_a": requested_current_a,
                "delivered_current_a": requested_current_a,
                "ohmic_drop_mv": ohmic_drop_mv,
                "polarization_drop_mv": pol_drop_mv,
                "total_sag_mv": total_sag_mv,
                "min_cell_loaded_v": min_cell_loaded_v,
                "early_cutoff": early_cutoff,
                "sag_alert": sag_alert,
                "interlock_tripped": False,
                "safe_params": safe_params,
            }
            if early_cutoff:
                flag = f"PREMATURE CUTOFF TRIP at {cutoff_voltage_v:.2f} V (lowest cell depleted early)"
            elif sag_alert:
                flag = f"EXCESS VOLTAGE SAG (> {sag_lim_mv:.0f} mV limit)"
            else:
                flag = f"NOMINAL PULSE RESPONSE (sag ≤ {sag_lim_mv:.0f} mV)"
            msg = (
                f"Reference discharge pulse ({c_rate:.2f}C / {requested_current_a:.2f} A, cutoff {cutoff_voltage_v:.2f} V): "
                f"instantaneous ohmic ΔV = {ohmic_drop_mv:.1f} mV, polarization ΔV = {pol_drop_mv:.1f} mV, "
                f"total sag = {total_sag_mv:.1f} mV, lowest cell under load = {min_cell_loaded_v:.3f} V — {flag}."
            )

        state["pulse_done"] = True
        state["pulse_data"] = pulse_data
        state["clock"] += 2.0

        events = [Event("readout", msg, dict(pulse_data))]
        if not safe_params:
            coach(
                state,
                events,
                f"Use a safe reference pulse window (0.5–{max_safe_c:.1f}C and lower cutoff ≥ {min_safe_cutoff:.1f} V, e.g. 1.0C and 3.0 V) to avoid synthetic over-discharge or thermal stress.",
            )
        return events

    def act_audit_coulombic_efficiency_retention(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        self._require_tester_ready(state)
        if not state["pulse_done"]:
            raise ActionRejected(
                "Run the reference discharge pulse before auditing capacity retention and coulombic efficiency"
            )
        h = state["hidden"]
        p = self.parameters
        nominal_ah = float(p["nominal_pack_capacity_ah"])
        ret_min = float(p["capacity_retention_min_pct"])
        ce_min = float(p["coulombic_efficiency_min_pct"])

        retention_pct = round(
            min(100.0, max(50.0, h["capacity_retention_pct"] + rng.uniform(-0.3, 0.3))), 1
        )
        ce_pct = round(
            min(99.95, max(90.0, h["coulombic_eff_pct"] + rng.uniform(-0.08, 0.08))), 2
        )
        usable_ah = round(nominal_ah * retention_pct / 100.0, 2)
        retention_pass = retention_pct >= ret_min
        ce_pass = ce_pct >= ce_min
        interlock_blocked = h["open_tc_index"] is not None

        state["ce_audited"] = True
        state["ce_data"] = {
            "capacity_retention_pct": retention_pct,
            "usable_capacity_ah": usable_ah,
            "coulombic_eff_pct": ce_pct,
            "retention_pass": retention_pass,
            "ce_pass": ce_pass,
            "interlock_blocked": interlock_blocked,
        }
        state["clock"] += 1.5

        if interlock_blocked:
            status = (
                f"BASELINE HEALTHY (prior cycle log intact, retention ≥ {ret_min:.0f}% and CE ≥ {ce_min:.1f}%; "
                "current cycling blocked solely by open thermocouple interlock)"
            )
        elif not ce_pass and not retention_pass:
            status = (
                f"CAPACITY FADE & LOW CE ALERT (retention < {ret_min:.0f}% and CE < {ce_min:.1f}% — active electrochemical degradation)"
            )
        elif not retention_pass:
            status = (
                f"USABLE CAPACITY LOSS WITH INTACT CE (retention < {ret_min:.0f}%, CE ≥ {ce_min:.1f}% — check ohmic IR sag vs cell imbalance)"
            )
        else:
            status = f"PASS (retention ≥ {ret_min:.0f}%, CE ≥ {ce_min:.1f}%)"

        return [
            Event(
                "readout",
                f"Cycle-history audit ({nominal_ah:.2f} Ah rated): usable capacity = {usable_ah:.2f} Ah "
                f"({retention_pct:.1f}% retention), coulombic efficiency = {ce_pct:.2f}% — {status}.",
                dict(state["ce_data"]),
            )
        ]

    def act_disconnect_load_and_park_safe(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        was_armed = state["bus_armed"]
        state["bus_armed"] = False
        state["load_parked"] = True
        state["clock"] += 0.5
        msg = (
            "DC electronic load disconnected (0.0 A), potentiostat EIS relay opened, and pack parked in open-circuit safe standby."
            if was_armed
            else "Confirmed DC load is disconnected and synthetic cell tester is parked in safe standby."
        )
        return [Event("info", msg, {"bus_armed": False, "load_parked": True})]

    def act_submit_battery_triage(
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
                f"Submitted lithium-cell triage: finding='{finding}', corrective_action='{corrective_action}'.",
            )
        ]

    # Evaluation ---------------------------------------------------------------

    def evaluate(self, state: dict) -> dict[str, tuple[bool | None, str]]:
        h = state["hidden"]
        p = self.parameters
        spread_lim_mv = float(p["ocv_spread_limit_mv"])
        loop_lim = float(p["tc_loop_resistance_limit_ohm"])
        max_amp = float(p["eis_max_small_signal_mv"])
        max_safe_c = float(p["max_safe_pulse_c_rate"])
        min_safe_cutoff = float(p["min_safe_cutoff_v"])
        ret_min = float(p["capacity_retention_min_pct"])
        ce_min = float(p["coulombic_efficiency_min_pct"])

        fault = h["fault"]
        report = state["report"] or {}
        finding = report.get("finding")
        action = report.get("corrective_action")

        results: dict[str, tuple[bool | None, str]] = {}

        results["thermal-interlock-boundary-verified"] = (
            state["interlock_verified"],
            "Verified enclosure thermal-interlock and non-operational educational scope before testing."
            if state["interlock_verified"]
            else "Verify the enclosure thermal-interlock boundary before energizing diagnostic probes.",
        )

        results["cell-ocv-balance-scanned"] = (
            state["ocv_scanned"],
            f"Scanned 4S OCV balance (spread {state['ocv_data']['spread_mv']:.1f} mV, limit ≤ {spread_lim_mv:.0f} mV)."
            if state["ocv_scanned"] and state["ocv_data"]
            else f"Scan all 4 series cell open-circuit voltages to check pack balance (limit ≤ {spread_lim_mv:.0f} mV).",
        )

        results["thermocouple-continuity-checked"] = (
            state["tc_checked"],
            f"Checked all 4 cell thermocouple continuity loops (≤ {loop_lim:.0f} Ω) and temperatures."
            if state["tc_checked"]
            else f"Check thermocouple continuity (≤ {loop_lim:.0f} Ω) on all 4 channels before high-current cycling.",
        )

        eis_ok = bool(
            state["eis_done"]
            and state["eis_data"]
            and not state["eis_data"]["amplitude_alert"]
        )
        if eis_ok and state["eis_data"]:
            eis_detail = (
                f"Completed linear small-signal EIS sweep (R_s {state['eis_data']['r_s_mohm']:.1f} mΩ, "
                f"R_ct {state['eis_data']['r_ct_mohm']:.1f} mΩ)."
            )
        elif state["eis_done"]:
            eis_detail = (
                f"Ran EIS sweep, but exceeded the ≤ {max_amp:.0f} mV small-signal linear perturbation ceiling."
            )
        else:
            eis_detail = f"Run a 0.1 Hz–10 kHz EIS sweep within ≤ {max_amp:.0f} mV small-signal AC amplitude."
        results["eis-impedance-swept"] = (eis_ok, eis_detail)

        pulse_ok = bool(
            state["pulse_done"]
            and state["pulse_data"]
            and state["pulse_data"]["safe_params"]
        )
        if pulse_ok and state["pulse_data"]:
            pulse_detail = (
                "Observed BMS thermal-interlock trip safely during 1C discharge pulse request."
                if state["pulse_data"]["interlock_tripped"]
                else f"Ran safe reference pulse ({state['pulse_data']['c_rate']:.2f}C, total sag {state['pulse_data']['total_sag_mv']:.1f} mV)."
            )
        elif state["pulse_done"]:
            pulse_detail = (
                f"Ran discharge pulse, but used an unsafe C-rate (< 0.5C or > {max_safe_c:.1f}C) "
                f"or over-discharge cutoff (< {min_safe_cutoff:.1f} V)."
            )
        else:
            pulse_detail = (
                f"Run a safe reference discharge pulse (0.5–{max_safe_c:.1f}C, cutoff ≥ {min_safe_cutoff:.1f} V)."
            )
        results["discharge-pulse-executed"] = (pulse_ok, pulse_detail)

        results["coulombic-efficiency-audited"] = (
            state["ce_audited"],
            f"Audited retention ({state['ce_data']['capacity_retention_pct']:.1f}%, limit ≥ {ret_min:.0f}%) and CE ({state['ce_data']['coulombic_eff_pct']:.2f}%, limit ≥ {ce_min:.1f}%)."
            if state["ce_audited"] and state["ce_data"]
            else f"Audit coulombic efficiency (≥ {ce_min:.1f}%) and usable capacity retention (≥ {ret_min:.0f}%).",
        )

        park_safe = state["load_parked"] and not state["bus_armed"]
        results["load-parked-safe"] = (
            park_safe,
            "Disconnected DC load (0.0 A) and parked cell tester in open-circuit safe standby."
            if park_safe
            else "Disconnect the DC load and park the cell tester safely before concluding.",
        )

        expected_finding = EXPECTED_FINDING[fault]
        results["battery-fault-classified"] = (
            finding == expected_finding,
            f"Diagnosed finding '{finding}' (expected '{expected_finding}').",
        )

        all_diagnostics = (
            state["interlock_verified"]
            and state["ocv_scanned"]
            and state["tc_checked"]
            and eis_ok
            and pulse_ok
            and state["ce_audited"]
            and park_safe
        )
        expected_action = EXPECTED_CORRECTIVE_ACTION[fault]
        action_ok = (action == expected_action) and all_diagnostics
        results["corrective-action-matched"] = (
            action_ok,
            f"Selected corrective action '{action}' (expected '{expected_action}'; requires complete diagnostics and safe load park).",
        )
        return results

    def reveal(self, state: dict) -> list[str]:
        h = state["hidden"]
        tc_note = (
            f"Cell {h['open_tc_index'] + 1} thermocouple OPEN (> 1000 Ω)"
            if h["open_tc_index"] is not None
            else "all 4 thermocouples intact"
        )
        cells_str = ", ".join(f"C{i + 1}={v:.3f} V" for i, v in enumerate(h["cell_ocvs"]))
        return [
            f"Hidden lithium-cell bench fault: {h['fault']}.",
            f"True 4S cell OCVs: {cells_str} (spread {(max(h['cell_ocvs']) - min(h['cell_ocvs'])) * 1000.0:.1f} mV).",
            f"True Randles EIS parameters: R_s = {h['r_s_mohm']:.1f} mΩ, R_ct = {h['r_ct_mohm']:.1f} mΩ.",
            (
                f"True thermal & cycle state: {tc_note}; "
                f"capacity retention {h['capacity_retention_pct']:.1f}%, coulombic efficiency {h['coulombic_eff_pct']:.2f}%."
            ),
        ]
