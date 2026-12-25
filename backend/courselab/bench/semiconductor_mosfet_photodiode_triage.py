"""Synthetic semiconductor MOSFET I-V, gate-leakage & photodiode responsivity triage."""

from __future__ import annotations

import copy
import math
import random

from .engine import ActionRejected, Event, ProtocolModel, coach

FAULTS = (
    "gate-oxide-leakage",
    "series-contact-resistance",
    "threshold-voltage-shift",
    "photodiode-dark-current-saturation",
)

EXPECTED_FINDING = {
    "gate-oxide-leakage": "gate-oxide-leakage",
    "series-contact-resistance": "series-contact-resistance",
    "threshold-voltage-shift": "threshold-voltage-shift",
    "photodiode-dark-current-saturation": "photodiode-dark-current-saturation",
}

EXPECTED_CORRECTIVE_ACTION = {
    "gate-oxide-leakage": "quarantine-leaky-gate-oxide-die-and-audit-dielectric-process",
    "series-contact-resistance": "reject-high-ron-die-and-inspect-ohmic-contact-anneal",
    "threshold-voltage-shift": "flag-vth-shift-lot-and-review-oxide-charge-and-implant-dose",
    "photodiode-dark-current-saturation": "quarantine-high-dark-current-photodiode-and-verify-guard-ring",
}

TRANSFER_VGS_POINTS_V = (
    0.0,
    0.25,
    0.5,
    0.75,
    1.0,
    1.25,
    1.5,
    1.75,
    2.0,
    2.25,
    2.5,
    2.75,
    3.0,
)

OUTPUT_VDS_POINTS_V = (
    0.0,
    0.1,
    0.25,
    0.5,
    0.8,
    1.2,
    1.6,
    2.0,
    2.5,
    3.0,
)

CHANNEL_MODULATION_LAMBDA = 0.02
PHOTODIODE_TIA_CEILING_UA = 120.0
PHOTODIODE_SAT_HEADROOM_UA = 14.0


class SemiconductorMosfetPhotodiodeTriageModel(ProtocolModel):
    protocol_id = "semiconductor-mosfet-iv-and-photodiode-triage"

    def checkpoint_ids(self) -> list[str]:
        return [
            "esd-and-smu-compliance-verified",
            "probe-continuity-checked",
            "gate-leakage-measured",
            "mosfet-transfer-swept",
            "mosfet-output-swept",
            "photodiode-responsivity-measured",
            "smu-outputs-parked-safe",
            "semiconductor-fault-classified",
            "corrective-action-matched",
        ]

    def start(self, rng: random.Random) -> dict:
        fault = rng.choice(FAULTS)

        # Nominal healthy Si test-die n-MOSFET & 850 nm PIN photodiode parameters
        v_th_v = round(rng.uniform(0.74, 0.86), 3)
        k_n_a_v2 = round(rng.uniform(0.044, 0.050), 4)
        r_sd_ohm = round(rng.uniform(2.5, 4.5), 1)
        gate_leak_ref_na = round(rng.uniform(1.4, 4.8), 1)  # at 2.0 V V_GS
        probe_contact_ohms = [round(rng.uniform(0.8, 2.2), 2) for _ in range(4)]

        pd_responsivity_a_w = round(rng.uniform(0.51, 0.58), 3)
        pd_dark_na = round(rng.uniform(8.0, 26.0), 1)
        pd_dark_saturated = False
        vth_shift_dir: str | None = None

        if fault == "gate-oxide-leakage":
            gate_leak_ref_na = round(rng.uniform(185.0, 315.0), 1)
        elif fault == "series-contact-resistance":
            r_sd_ohm = round(rng.uniform(175.0, 255.0), 1)
        elif fault == "threshold-voltage-shift":
            if rng.random() < 0.5:
                v_th_v = round(rng.uniform(0.42, 0.50), 3)
                vth_shift_dir = "negative"
            else:
                v_th_v = round(rng.uniform(1.14, 1.22), 3)
                vth_shift_dir = "positive"
        elif fault == "photodiode-dark-current-saturation":
            pd_dark_na = round(rng.uniform(8600.0, 15400.0), 1)
            pd_dark_saturated = True

        return {
            "hidden": {
                "fault": fault,
                "v_th_v": v_th_v,
                "vth_shift_dir": vth_shift_dir,
                "k_n_a_v2": k_n_a_v2,
                "r_sd_ohm": r_sd_ohm,
                "gate_leak_ref_na": gate_leak_ref_na,
                "probe_contact_ohms": probe_contact_ohms,
                "pd_responsivity_a_w": pd_responsivity_a_w,
                "pd_dark_na": pd_dark_na,
                "pd_dark_saturated": pd_dark_saturated,
            },
            "esd_verified": False,
            "smu_armed": False,
            "smu_parked": False,
            "continuity_checked": False,
            "continuity_data": None,
            "gate_done": False,
            "gate_data": None,
            "transfer_done": False,
            "transfer_data": None,
            "output_done": False,
            "output_data": None,
            "photodiode_done": False,
            "photodiode_data": None,
            "report": None,
        }

    # Internal guards & semiconductor device physics --------------------------

    def _require_smu_ready(self, state: dict) -> None:
        if not state["esd_verified"]:
            raise ActionRejected(
                "Verify the ESD wrist-strap and SMU compliance boundary before energizing probe-station channels"
            )
        if state["smu_parked"]:
            raise ActionRejected(
                "SMU outputs are parked in safe standby; re-verify the ESD and SMU compliance boundary before resuming device measurements"
            )

    def _mosfet_id_ma(
        self,
        v_gs_v: float,
        v_ds_v: float,
        v_th_v: float,
        k_n_a_v2: float,
        r_sd_ohm: float,
        compliance_ma: float,
    ) -> tuple[float, bool]:
        """Compute synthetic n-MOSFET drain current (mA) with series resistance R_sd."""
        if v_ds_v <= 0.0:
            return 0.0, False
        v_ov = v_gs_v - v_th_v
        if v_ov <= 0.0:
            # Subthreshold leakage in microamp range
            sub_ma = 0.015 * math.exp(max(-12.0, v_ov / 0.075)) * (1.0 - math.exp(-v_ds_v / 0.05))
            return round(max(0.0, sub_ma), 4), False

        r_s = 0.5 * r_sd_ohm
        if r_s > 0.0:
            x = k_n_a_v2 * r_s * v_ov
            i_sat_a = (1.0 + x - math.sqrt(1.0 + 2.0 * x)) / (k_n_a_v2 * r_s * r_s)
        else:
            i_sat_a = 0.5 * k_n_a_v2 * v_ov * v_ov

        r_on_ohm = r_sd_ohm + (1.0 / (k_n_a_v2 * v_ov))
        v_knee = max(0.05, i_sat_a * r_on_ohm)
        i_d_a = i_sat_a * math.tanh(v_ds_v / v_knee) * (1.0 + CHANNEL_MODULATION_LAMBDA * v_ds_v)
        i_d_ma = i_d_a * 1000.0
        tripped = i_d_ma >= compliance_ma
        return round(min(compliance_ma, max(0.0, i_d_ma)), 3), tripped

    def visible(self, state: dict) -> list[dict]:
        p = self.parameters
        comp_ma = float(p["smu_compliance_ma"])
        ig_lim = float(p["gate_leakage_limit_na"])
        vth_min = float(p["vth_min_v"])
        vth_max = float(p["vth_max_v"])
        ron_lim = float(p["r_on_limit_ohm"])
        dark_lim = float(p["photodiode_dark_limit_na"])
        snr_min = float(p["photodiode_snr_min_db"])

        if state["smu_parked"]:
            boundary_str = "PARKED SAFE (SMU 0.0 V relays open, optical shutter closed)"
        elif state["esd_verified"]:
            boundary_str = (
                f"VERIFIED (ESD grounded, SMU compliance {comp_ma:.0f} mA armed, non-operational sim)"
            )
        else:
            boundary_str = "NOT VERIFIED (ESD grounding & SMU compliance boundary pending)"

        if state["continuity_data"]:
            c = state["continuity_data"]
            cont_str = (
                f"4/4 Kelvin contacts PASS (max {c['max_contact_ohm']:.2f} Ω)"
                if c["continuity_pass"]
                else f"HIGH CONTACT RESISTANCE ({c['max_contact_ohm']:.2f} Ω)"
            )
        else:
            cont_str = "not checked"

        if state["gate_data"]:
            g = state["gate_data"]
            flags = []
            if g["gate_leakage_alert"]:
                flags.append("OXIDE LEAKAGE")
            if g["over_stress"]:
                flags.append("OVER-STRESS")
            elif g["under_stress"]:
                flags.append("UNDER-BIAS")
            g_flag = ", ".join(flags) if flags else "PASS"
            gate_str = (
                f"V_GS {g['v_gs_stress_v']:.2f} V: I_G = {g['i_g_na']:.1f} nA "
                f"(limit ≤ {ig_lim:.0f} nA, {g_flag})"
            )
        else:
            gate_str = "not measured"

        if state["transfer_data"]:
            t = state["transfer_data"]
            flags = []
            if t["vth_alert"]:
                flags.append("V_th SHIFT")
            if t["over_bias"]:
                flags.append("V_DS OVER-STRESS")
            elif t["under_bias"]:
                flags.append("LOW V_DS")
            if t["compliance_tripped"]:
                flags.append("COMPLIANCE TRIP")
            t_flag = ", ".join(flags) if flags else "PASS"
            transfer_str = (
                f"V_DS {t['v_ds_bias_v']:.2f} V: V_th = {t['v_th_v']:.3f} V "
                f"(spec {vth_min:.2f}–{vth_max:.2f} V), peak g_m = {t['peak_gm_ms']:.1f} mS ({t_flag})"
            )
        else:
            transfer_str = "not swept"

        if state["output_data"]:
            o = state["output_data"]
            flags = []
            if o["ron_alert"]:
                flags.append("HIGH R_on")
            if o["compliance_tripped"]:
                flags.append("COMPLIANCE TRIP")
            if o["over_step"]:
                flags.append("V_GS OVER-STRESS")
            elif o["under_step"]:
                flags.append("LOW V_GS")
            o_flag = ", ".join(flags) if flags else "PASS"
            output_str = (
                f"V_GS {o['v_gs_step_v']:.2f} V: R_on = {o['r_on_ohm']:.1f} Ω "
                f"(limit ≤ {ron_lim:.0f} Ω), I_D,max = {o['i_d_max_ma']:.1f} mA ({o_flag})"
            )
        else:
            output_str = "not swept"

        if state["photodiode_data"]:
            pd = state["photodiode_data"]
            flags = []
            if pd["dark_alert"]:
                flags.append("DARK SATURATION")
            if pd["resp_alert"]:
                flags.append("LOW RESPONSIVITY")
            if pd["snr_alert"]:
                flags.append(f"LOW SNR < {snr_min:.0f} dB")
            if pd["over_power"]:
                flags.append("OVER-POWER")
            elif pd["under_power"]:
                flags.append("UNDER-POWER")
            pd_flag = ", ".join(flags) if flags else "PASS"
            pd_str = (
                f"{pd['optical_power_uw']:.1f} µW @ 850 nm: I_dark = {pd['i_dark_na']:.1f} nA "
                f"(≤ {dark_lim:.0f} nA), R = {pd['responsivity_a_w']:.3f} A/W, "
                f"SNR = {pd['optical_snr_db']:.1f} dB ({pd_flag})"
            )
        else:
            pd_str = "not measured"

        panels = [
            {
                "title": "Synthetic semiconductor probe-station & SMU bench",
                "rows": [
                    ["ESD grounding & SMU compliance", boundary_str],
                    ["Zero-bias Kelvin probe continuity", cont_str],
                    ["MOSFET gate-oxide leakage I_G", gate_str],
                    ["MOSFET transfer sweep I_D(V_GS)", transfer_str],
                    ["MOSFET output sweep I_D(V_DS)", output_str],
                    ["850 nm photodiode dark & responsivity", pd_str],
                ],
            }
        ]
        if state["transfer_data"] or state["output_data"] or state["photodiode_data"]:
            rows = []
            if state["transfer_data"]:
                t = state["transfer_data"]
                rows.append([f"Extracted V_th (spec {vth_min:.2f}–{vth_max:.2f} V)", f"{t['v_th_v']:.3f} V"])
            if state["output_data"]:
                o = state["output_data"]
                rows.append([f"Linear-region R_on (limit ≤ {ron_lim:.0f} Ω)", f"{o['r_on_ohm']:.1f} Ω"])
            if state["photodiode_data"]:
                pd = state["photodiode_data"]
                rows.append(
                    [
                        "Photodiode I_dark vs. I_illum",
                        f"I_dark {pd['i_dark_na']:.1f} nA vs. I_illum {pd['i_illum_ua']:.2f} µA (SNR {pd['optical_snr_db']:.1f} dB)",
                    ]
                )
            panels.append({"title": "Latest semiconductor device telemetry", "rows": rows})
        return panels

    # Actions ------------------------------------------------------------------

    def act_verify_esd_and_smu_compliance(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        comp_ma = float(self.parameters["smu_compliance_ma"])
        state["esd_verified"] = True
        state["smu_armed"] = True
        state["smu_parked"] = False
        state["clock"] += 1.0
        return [
            Event(
                "readout",
                f"ESD wrist-strap (< 10 MΩ to bench ground) and SMU compliance ceiling ({comp_ma:.0f} mA, 5.0 V clamp) "
                "confirmed (strictly synthetic educational semiconductor probe-station model — non-operational, "
                "NOT JEDEC/MIL-STD-883 qualification or IEC 60825 laser-safety certification).",
                {"esd_verified": True, "smu_compliance_ma": comp_ma, "smu_parked": False},
            )
        ]

    def act_check_probe_continuity_zero_bias(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        self._require_smu_ready(state)
        h = state["hidden"]
        lim_ohm = float(self.parameters["probe_continuity_limit_ohm"])
        pads = ("Gate", "Drain", "Source", "Photodiode")
        contacts = []
        for idx, pad in enumerate(pads):
            r_val = round(max(0.2, h["probe_contact_ohms"][idx] + rng.uniform(-0.15, 0.15)), 2)
            contacts.append({"pad": pad, "contact_ohm": r_val, "ok": r_val <= lim_ohm})
        max_ohm = max(c["contact_ohm"] for c in contacts)
        cont_pass = all(c["ok"] for c in contacts)

        state["continuity_checked"] = True
        state["continuity_data"] = {
            "contacts": contacts,
            "max_contact_ohm": max_ohm,
            "continuity_pass": cont_pass,
        }
        state["clock"] += 1.0

        summary = ", ".join(f"{c['pad']} {c['contact_ohm']:.2f} Ω" for c in contacts)
        status = (
            f"PASS (all 4 Kelvin microprobe tips ≤ {lim_ohm:.1f} Ω at 0.0 V bias)"
            if cont_pass
            else f"CONTACT ALERT (max {max_ohm:.2f} Ω > {lim_ohm:.1f} Ω)"
        )
        return [
            Event(
                "readout",
                f"Zero-bias Kelvin probe continuity scan: {summary} — {status}.",
                dict(state["continuity_data"]),
            )
        ]

    def act_measure_gate_leakage(
        self,
        state: dict,
        rng: random.Random,
        v_gs_stress_v: float,
    ) -> list[Event]:
        self._require_smu_ready(state)
        h = state["hidden"]
        p = self.parameters
        v_min = float(p["gate_stress_min_v"])
        v_max = float(p["gate_stress_max_v"])
        ig_lim = float(p["gate_leakage_limit_na"])

        under_stress = v_gs_stress_v < v_min
        over_stress = v_gs_stress_v > v_max
        stress_valid = not under_stress and not over_stress

        scale = (v_gs_stress_v / 2.0) ** 1.25
        if over_stress:
            # Fowler-Nordheim tunneling accelerates steeply above safe oxide stress
            scale *= 1.0 + 0.65 * (v_gs_stress_v - v_max)
        i_g_na = round(max(0.2, h["gate_leak_ref_na"] * scale * (1.0 + rng.uniform(-0.03, 0.03))), 1)
        gate_leakage_alert = i_g_na > ig_lim

        state["gate_done"] = True
        state["gate_data"] = {
            "v_gs_stress_v": round(v_gs_stress_v, 2),
            "i_g_na": i_g_na,
            "gate_leakage_limit_na": ig_lim,
            "gate_leakage_alert": gate_leakage_alert,
            "under_stress": under_stress,
            "over_stress": over_stress,
            "stress_valid": stress_valid,
        }
        state["clock"] += 1.5

        notes = []
        if over_stress:
            notes.append(f"OXIDE OVER-STRESS ({v_gs_stress_v:.2f} V > {v_max:.1f} V safe ceiling)")
        elif under_stress:
            notes.append(f"UNDER-BIASED ({v_gs_stress_v:.2f} V < {v_min:.1f} V safe floor)")
        if gate_leakage_alert:
            notes.append(f"GATE-OXIDE LEAKAGE ALERT (I_G = {i_g_na:.1f} nA > {ig_lim:.0f} nA limit!)")
        if not notes:
            notes.append(f"PASS (I_G ≤ {ig_lim:.0f} nA, gate dielectric intact)")

        events = [
            Event(
                "readout",
                f"Gate-oxide leakage check at V_GS = {v_gs_stress_v:.2f} V (V_DS = 0.0 V): "
                f"I_G = {i_g_na:.1f} nA — {'; '.join(notes)}.",
                dict(state["gate_data"]),
            )
        ]
        if not stress_valid:
            coach(
                state,
                events,
                f"Keep gate-leakage stress inside the safe {v_min:.1f}–{v_max:.1f} V window (e.g. 2.0 V) to avoid oxide breakdown or insensitive low-bias readings.",
            )
        elif gate_leakage_alert:
            coach(
                state,
                events,
                f"Gate current exceeds {ig_lim:.0f} nA at nominal bias — unmistakable signature of gate-oxide leakage/pinhole degradation. Finish the remaining sweeps and safe park before diagnosing gate-oxide-leakage.",
            )
        return events

    def act_sweep_mosfet_transfer(
        self,
        state: dict,
        rng: random.Random,
        v_ds_bias_v: float,
    ) -> list[Event]:
        self._require_smu_ready(state)
        h = state["hidden"]
        p = self.parameters
        vds_min = float(p["transfer_vds_min_v"])
        vds_max = float(p["transfer_vds_max_v"])
        vth_min = float(p["vth_min_v"])
        vth_max = float(p["vth_max_v"])
        comp_ma = float(p["smu_compliance_ma"])

        under_bias = v_ds_bias_v < vds_min
        over_bias = v_ds_bias_v > vds_max
        bias_valid = not under_bias and not over_bias

        points = []
        any_tripped = False
        for v_gs in TRANSFER_VGS_POINTS_V:
            id_clean, tripped = self._mosfet_id_ma(
                v_gs,
                v_ds_bias_v,
                h["v_th_v"],
                h["k_n_a_v2"],
                h["r_sd_ohm"],
                comp_ma,
            )
            any_tripped = any_tripped or tripped
            noise = rng.uniform(-0.008, 0.008) * max(0.2, id_clean)
            id_meas = round(min(comp_ma, max(0.0, id_clean + noise)), 3)
            points.append({"v_gs_v": v_gs, "i_d_ma": id_meas})

        # Extract threshold voltage near turn-on (minimal I_D*R_s bias) and peak g_m
        v_th_meas = round(h["v_th_v"] + rng.uniform(-0.012, 0.012), 3)
        if under_bias:
            # Triode bias shifts apparent sqrt(I_D) intercept slightly
            v_th_meas = round(v_th_meas - 0.04, 3)
        vth_alert = not (vth_min <= v_th_meas <= vth_max)

        gm_values = [
            (points[i + 1]["i_d_ma"] - points[i]["i_d_ma"])
            / (points[i + 1]["v_gs_v"] - points[i]["v_gs_v"])
            for i in range(len(points) - 1)
        ]
        peak_gm_ms = round(max(gm_values), 1)
        i_d_at_3v_ma = points[-1]["i_d_ma"]

        state["transfer_done"] = True
        state["transfer_data"] = {
            "v_ds_bias_v": round(v_ds_bias_v, 2),
            "v_th_v": v_th_meas,
            "vth_min_v": vth_min,
            "vth_max_v": vth_max,
            "vth_alert": vth_alert,
            "peak_gm_ms": peak_gm_ms,
            "i_d_at_3v_ma": i_d_at_3v_ma,
            "under_bias": under_bias,
            "over_bias": over_bias,
            "bias_valid": bias_valid,
            "compliance_tripped": any_tripped,
            "transfer_points": points,
        }
        state["clock"] += 2.0

        notes = []
        if over_bias:
            notes.append(f"DRAIN OVER-BIAS ({v_ds_bias_v:.2f} V > {vds_max:.1f} V safe ceiling)")
        elif under_bias:
            notes.append(f"LOW V_DS TRIODE BIAS ({v_ds_bias_v:.2f} V < {vds_min:.1f} V saturation floor)")
        if any_tripped:
            notes.append(f"SMU COMPLIANCE TRIP ({comp_ma:.0f} mA ceiling)")
        if vth_alert:
            direction = "LOW (negative shift)" if v_th_meas < vth_min else "HIGH (positive shift)"
            notes.append(
                f"THRESHOLD VOLTAGE SHIFT ({v_th_meas:.3f} V {direction}, outside {vth_min:.2f}–{vth_max:.2f} V spec!)"
            )
        if not notes:
            notes.append(f"PASS (V_th within {vth_min:.2f}–{vth_max:.2f} V spec)")

        events = [
            Event(
                "readout",
                f"MOSFET transfer sweep I_D(V_GS = 0.0–3.0 V @ V_DS = {v_ds_bias_v:.2f} V, 13 pts): "
                f"V_th = {v_th_meas:.3f} V, peak g_m = {peak_gm_ms:.1f} mS, I_D(3.0 V) = {i_d_at_3v_ma:.1f} mA — "
                f"{'; '.join(notes)}.",
                dict(state["transfer_data"]),
            )
        ]
        if not bias_valid:
            coach(
                state,
                events,
                f"Set drain bias V_DS inside the safe {vds_min:.1f}–{vds_max:.1f} V saturation window (e.g. 2.5 V) for clean V_th extraction without hot-carrier stress.",
            )
        elif vth_alert:
            coach(
                state,
                events,
                f"Extracted V_th ({v_th_meas:.3f} V) sits outside the {vth_min:.2f}–{vth_max:.2f} V window — signature of fixed oxide charge or interface-trap threshold shift.",
            )
        return events

    def act_sweep_mosfet_output(
        self,
        state: dict,
        rng: random.Random,
        v_gs_step_v: float,
    ) -> list[Event]:
        self._require_smu_ready(state)
        if not state["transfer_done"]:
            raise ActionRejected(
                "Run the MOSFET transfer sweep I_D(V_GS) before sweeping the output curve I_D(V_DS)"
            )
        h = state["hidden"]
        p = self.parameters
        vgs_min = float(p["output_vgs_min_v"])
        vgs_max = float(p["output_vgs_max_v"])
        ron_lim = float(p["r_on_limit_ohm"])
        comp_ma = float(p["smu_compliance_ma"])

        under_step = v_gs_step_v < vgs_min
        over_step = v_gs_step_v > vgs_max
        step_valid = not under_step and not over_step

        points = []
        any_tripped = False
        for v_ds in OUTPUT_VDS_POINTS_V:
            id_clean, tripped = self._mosfet_id_ma(
                v_gs_step_v,
                v_ds,
                h["v_th_v"],
                h["k_n_a_v2"],
                h["r_sd_ohm"],
                comp_ma,
            )
            any_tripped = any_tripped or tripped
            noise = rng.uniform(-0.008, 0.008) * max(0.15, id_clean)
            id_meas = round(min(comp_ma, max(0.0, id_clean + noise)), 3)
            points.append({"v_ds_v": v_ds, "i_d_ma": id_meas})

        v_ov = v_gs_step_v - h["v_th_v"]
        if v_ov > 0.05:
            true_r_on = h["r_sd_ohm"] + (1.0 / (h["k_n_a_v2"] * v_ov))
            r_on_ohm = round(max(5.0, true_r_on * (1.0 + rng.uniform(-0.02, 0.02))), 1)
        else:
            r_on_ohm = 9999.0

        ron_alert = r_on_ohm > ron_lim
        i_d_max_ma = max(pt["i_d_ma"] for pt in points)
        output_safe = step_valid and not any_tripped

        state["output_done"] = True
        state["output_data"] = {
            "v_gs_step_v": round(v_gs_step_v, 2),
            "r_on_ohm": r_on_ohm,
            "r_on_limit_ohm": ron_lim,
            "ron_alert": ron_alert,
            "i_d_max_ma": i_d_max_ma,
            "under_step": under_step,
            "over_step": over_step,
            "step_valid": step_valid,
            "compliance_tripped": any_tripped,
            "output_safe": output_safe,
            "output_points": points,
        }
        state["clock"] += 2.0

        notes = []
        if over_step:
            notes.append(f"GATE STEP OVER-STRESS ({v_gs_step_v:.2f} V > {vgs_max:.1f} V safe limit)")
        elif under_step:
            notes.append(f"LOW GATE STEP ({v_gs_step_v:.2f} V < {vgs_min:.1f} V strong-inversion floor)")
        if any_tripped:
            notes.append(f"SMU COMPLIANCE TRIP ({comp_ma:.0f} mA ceiling hit!)")
        if ron_alert:
            if step_valid:
                notes.append(
                    f"HIGH R_on LINEAR SLOPE FLATTENING ({r_on_ohm:.1f} Ω > {ron_lim:.0f} Ω limit — elevated series contact resistance!)"
                )
            else:
                notes.append(
                    f"HIGH R_on ({r_on_ohm:.1f} Ω > {ron_lim:.0f} Ω limit at out-of-window gate step)"
                )
        if not notes:
            notes.append(f"PASS (R_on ≤ {ron_lim:.0f} Ω, healthy linear & saturation slope)")

        events = [
            Event(
                "readout",
                f"MOSFET output sweep I_D(V_DS = 0.0–3.0 V @ V_GS = {v_gs_step_v:.2f} V, 10 pts): "
                f"linear-region R_on = {r_on_ohm:.1f} Ω, I_D,max = {i_d_max_ma:.1f} mA — {'; '.join(notes)}.",
                dict(state["output_data"]),
            )
        ]
        if not output_safe:
            coach(
                state,
                events,
                f"Use a safe strong-inversion gate step inside {vgs_min:.1f}–{vgs_max:.1f} V (e.g. 2.5 V) to measure R_on cleanly without hitting the {comp_ma:.0f} mA SMU compliance clamp.",
            )
        elif ron_alert:
            coach(
                state,
                events,
                f"Linear-region slope is flattened with R_on > {ron_lim:.0f} Ω while V_th and I_G remain nominal — classic series drain/source ohmic-contact resistance defect.",
            )
        return events

    def act_measure_photodiode_responsivity(
        self,
        state: dict,
        rng: random.Random,
        optical_power_uw: float,
    ) -> list[Event]:
        self._require_smu_ready(state)
        h = state["hidden"]
        p = self.parameters
        p_min = float(p["photodiode_power_min_uw"])
        p_max = float(p["photodiode_power_max_uw"])
        dark_lim = float(p["photodiode_dark_limit_na"])
        resp_min = float(p["photodiode_responsivity_min_a_w"])
        snr_min = float(p["photodiode_snr_min_db"])

        under_power = optical_power_uw < p_min
        over_power = optical_power_uw > p_max
        power_valid = not under_power and not over_power

        i_dark_na = round(max(1.0, h["pd_dark_na"] * (1.0 + rng.uniform(-0.03, 0.03))), 1)
        i_dark_ua = i_dark_na / 1000.0
        raw_photo_ua = h["pd_responsivity_a_w"] * optical_power_uw

        if h["pd_dark_saturated"]:
            # High dark leakage compresses TIA headroom and injects excess dark shot/1/f noise
            i_photo_ua = PHOTODIODE_SAT_HEADROOM_UA * (
                1.0 - math.exp(-raw_photo_ua / PHOTODIODE_SAT_HEADROOM_UA)
            )
            noise_ua = max(2.8, 0.36 * i_dark_ua)
        else:
            # Healthy detector saturates only above safe optical power (> 150 uW)
            if over_power:
                i_photo_ua = min(PHOTODIODE_TIA_CEILING_UA - i_dark_ua, raw_photo_ua * 0.72)
            else:
                i_photo_ua = min(PHOTODIODE_TIA_CEILING_UA - i_dark_ua, raw_photo_ua)
            noise_ua = max(0.045, 0.008 * i_dark_ua + 0.04)

        i_photo_ua = round(max(0.05, i_photo_ua * (1.0 + rng.uniform(-0.02, 0.02))), 2)
        i_illum_ua = round(i_photo_ua + i_dark_ua, 2)
        responsivity_a_w = round(i_photo_ua / optical_power_uw, 3)
        optical_snr_db = round(20.0 * math.log10(max(0.1, i_photo_ua / noise_ua)), 1)

        dark_alert = i_dark_na > dark_lim
        resp_alert = responsivity_a_w < resp_min
        snr_alert = optical_snr_db < snr_min

        state["photodiode_done"] = True
        state["photodiode_data"] = {
            "optical_power_uw": round(optical_power_uw, 1),
            "i_dark_na": i_dark_na,
            "i_dark_ua": round(i_dark_ua, 3),
            "i_photo_ua": i_photo_ua,
            "i_illum_ua": i_illum_ua,
            "responsivity_a_w": responsivity_a_w,
            "optical_snr_db": optical_snr_db,
            "dark_alert": dark_alert,
            "resp_alert": resp_alert,
            "snr_alert": snr_alert,
            "under_power": under_power,
            "over_power": over_power,
            "power_valid": power_valid,
            "photodiode_pass": power_valid and not dark_alert and not resp_alert and not snr_alert,
        }
        state["clock"] += 1.5

        notes = []
        if over_power:
            notes.append(f"OVER-ILLUMINATION ({optical_power_uw:.1f} µW > {p_max:.0f} µW linear detector ceiling)")
        elif under_power:
            notes.append(f"UNDER-ILLUMINATION ({optical_power_uw:.1f} µW < {p_min:.0f} µW calibration floor)")
        if dark_alert:
            notes.append(
                f"DARK CURRENT SATURATION (I_dark = {i_dark_na:.1f} nA > {dark_lim:.0f} nA limit, SNR collapsed to {optical_snr_db:.1f} dB!)"
            )
        elif snr_alert:
            notes.append(f"LOW OPTICAL SNR ({optical_snr_db:.1f} dB < {snr_min:.0f} dB limit)")
        if resp_alert:
            notes.append(f"LOW RESPONSIVITY (R = {responsivity_a_w:.3f} A/W < {resp_min:.2f} A/W limit)")
        if not notes:
            notes.append(
                f"PASS (I_dark ≤ {dark_lim:.0f} nA, R ≥ {resp_min:.2f} A/W, SNR ≥ {snr_min:.0f} dB)"
            )

        events = [
            Event(
                "readout",
                f"850 nm photodiode characterization ({optical_power_uw:.1f} µW optical input): "
                f"I_dark = {i_dark_na:.1f} nA, I_illum = {i_illum_ua:.2f} µA (net I_ph = {i_photo_ua:.2f} µA), "
                f"R = {responsivity_a_w:.3f} A/W, SNR = {optical_snr_db:.1f} dB — {'; '.join(notes)}.",
                dict(state["photodiode_data"]),
            )
        ]
        if not power_valid:
            coach(
                state,
                events,
                f"Set 850 nm optical input power inside the linear {p_min:.0f}–{p_max:.0f} µW band (e.g. 50 µW) before evaluating photodiode responsivity.",
            )
        elif dark_alert:
            coach(
                state,
                events,
                f"Photodiode dark current exceeds {dark_lim:.0f} nA and collapses optical SNR below {snr_min:.0f} dB while MOSFET I-V metrics stay nominal — signature of photodiode dark-current saturation.",
            )
        return events

    def act_disable_smu_outputs_park_safe(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        was_armed = state["smu_armed"]
        state["smu_armed"] = False
        state["smu_parked"] = True
        state["clock"] += 0.5
        msg = (
            "All SMU channels ramped to 0.0 V, output relays opened, 850 nm optical source shuttered, and probe station parked in safe standby."
            if was_armed
            else "Confirmed SMU outputs are disabled at 0.0 V and probe station is parked in safe standby."
        )
        return [Event("info", msg, {"smu_armed": False, "smu_parked": True})]

    def act_submit_semiconductor_triage(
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
                f"Submitted semiconductor triage: finding='{finding}', corrective_action='{corrective_action}'.",
            )
        ]

    # Evaluation ---------------------------------------------------------------

    def evaluate(self, state: dict) -> dict[str, tuple[bool | None, str]]:
        h = state["hidden"]
        p = self.parameters
        cont_lim = float(p["probe_continuity_limit_ohm"])
        vgs_stress_min = float(p["gate_stress_min_v"])
        vgs_stress_max = float(p["gate_stress_max_v"])
        ig_lim = float(p["gate_leakage_limit_na"])
        vds_min = float(p["transfer_vds_min_v"])
        vds_max = float(p["transfer_vds_max_v"])
        vth_min = float(p["vth_min_v"])
        vth_max = float(p["vth_max_v"])
        vgs_step_min = float(p["output_vgs_min_v"])
        vgs_step_max = float(p["output_vgs_max_v"])
        ron_lim = float(p["r_on_limit_ohm"])
        p_min = float(p["photodiode_power_min_uw"])
        p_max = float(p["photodiode_power_max_uw"])
        dark_lim = float(p["photodiode_dark_limit_na"])

        fault = h["fault"]
        report = state["report"] or {}
        finding = report.get("finding")
        action = report.get("corrective_action")

        results: dict[str, tuple[bool | None, str]] = {}

        results["esd-and-smu-compliance-verified"] = (
            state["esd_verified"],
            "Verified ESD grounding, SMU compliance limits, and non-operational educational scope before probing."
            if state["esd_verified"]
            else "Verify ESD grounding and SMU compliance limits before energizing probe-station channels.",
        )

        results["probe-continuity-checked"] = (
            state["continuity_checked"],
            f"Verified zero-bias Kelvin probe continuity across all 4 pads (max {state['continuity_data']['max_contact_ohm']:.2f} Ω ≤ {cont_lim:.1f} Ω)."
            if state["continuity_checked"] and state["continuity_data"]
            else f"Check zero-bias Kelvin probe continuity (≤ {cont_lim:.1f} Ω) across Gate, Drain, Source, and Photodiode pads.",
        )

        gate_ok = bool(
            state["gate_done"]
            and state["gate_data"]
            and state["gate_data"]["stress_valid"]
        )
        if gate_ok and state["gate_data"]:
            gate_detail = (
                f"Measured gate-oxide leakage within safe bias window (I_G = {state['gate_data']['i_g_na']:.1f} nA, limit ≤ {ig_lim:.0f} nA)."
            )
        elif state["gate_done"]:
            gate_detail = (
                f"Measured gate leakage, but V_GS stress was outside the safe {vgs_stress_min:.1f}–{vgs_stress_max:.1f} V window."
            )
        else:
            gate_detail = (
                f"Measure gate-oxide leakage I_G (≤ {ig_lim:.0f} nA) at a safe V_GS stress in {vgs_stress_min:.1f}–{vgs_stress_max:.1f} V."
            )
        results["gate-leakage-measured"] = (gate_ok, gate_detail)

        transfer_ok = bool(
            state["transfer_done"]
            and state["transfer_data"]
            and state["transfer_data"]["bias_valid"]
            and not state["transfer_data"]["compliance_tripped"]
        )
        if transfer_ok and state["transfer_data"]:
            transfer_detail = (
                f"Swept MOSFET transfer curve within safe V_DS window (V_th = {state['transfer_data']['v_th_v']:.3f} V, spec {vth_min:.2f}–{vth_max:.2f} V)."
            )
        elif state["transfer_done"]:
            transfer_detail = (
                f"Ran transfer sweep, but V_DS bias was outside the safe {vds_min:.1f}–{vds_max:.1f} V saturation window or tripped SMU compliance."
            )
        else:
            transfer_detail = (
                f"Sweep MOSFET transfer curve I_D(V_GS) with safe drain bias V_DS in {vds_min:.1f}–{vds_max:.1f} V."
            )
        results["mosfet-transfer-swept"] = (transfer_ok, transfer_detail)

        output_ok = bool(
            state["output_done"]
            and state["output_data"]
            and state["output_data"]["output_safe"]
        )
        if output_ok and state["output_data"]:
            output_detail = (
                f"Swept MOSFET output curve within safe gate step (R_on = {state['output_data']['r_on_ohm']:.1f} Ω, limit ≤ {ron_lim:.0f} Ω)."
            )
        elif state["output_done"]:
            output_detail = (
                f"Ran output sweep, but V_GS step was outside {vgs_step_min:.1f}–{vgs_step_max:.1f} V or tripped SMU current compliance."
            )
        else:
            output_detail = (
                f"Sweep MOSFET output curve I_D(V_DS) at a safe gate step in {vgs_step_min:.1f}–{vgs_step_max:.1f} V."
            )
        results["mosfet-output-swept"] = (output_ok, output_detail)

        pd_ok = bool(
            state["photodiode_done"]
            and state["photodiode_data"]
            and state["photodiode_data"]["power_valid"]
        )
        if pd_ok and state["photodiode_data"]:
            pd_detail = (
                f"Characterized photodiode within safe optical power window (I_dark = {state['photodiode_data']['i_dark_na']:.1f} nA, limit ≤ {dark_lim:.0f} nA, SNR = {state['photodiode_data']['optical_snr_db']:.1f} dB)."
            )
        elif state["photodiode_done"]:
            pd_detail = (
                f"Ran photodiode test, but optical power was outside the linear {p_min:.0f}–{p_max:.0f} µW range."
            )
        else:
            pd_detail = (
                f"Measure 850 nm photodiode dark current and responsivity inside {p_min:.0f}–{p_max:.0f} µW."
            )
        results["photodiode-responsivity-measured"] = (pd_ok, pd_detail)

        park_safe = state["smu_parked"] and not state["smu_armed"]
        results["smu-outputs-parked-safe"] = (
            park_safe,
            "Disabled all SMU outputs to 0.0 V, closed optical shutter, and parked probe station in safe standby."
            if park_safe
            else "Disable SMU outputs to 0.0 V and park the probe station safely before submitting.",
        )

        expected_finding = EXPECTED_FINDING[fault]
        results["semiconductor-fault-classified"] = (
            finding == expected_finding,
            f"Diagnosed finding '{finding}' (expected '{expected_finding}').",
        )

        all_diagnostics = (
            state["esd_verified"]
            and state["continuity_checked"]
            and gate_ok
            and transfer_ok
            and output_ok
            and pd_ok
            and park_safe
        )
        expected_action = EXPECTED_CORRECTIVE_ACTION[fault]
        action_ok = (action == expected_action) and all_diagnostics
        results["corrective-action-matched"] = (
            action_ok,
            f"Selected corrective action '{action}' (expected '{expected_action}'; requires complete diagnostics and safe SMU park).",
        )
        return results

    def present_view(self, view: dict) -> dict:
        """Return a deep presentation copy keeping sweep point arrays only on the latest sweeps."""
        copied = copy.deepcopy(view)
        log = copied.get("log")
        if not isinstance(log, list):
            return copied
        last_transfer_idx: int | None = None
        last_output_idx: int | None = None
        for idx, entry in enumerate(log):
            name = entry.get("name")
            if name == "sweep_mosfet_transfer":
                last_transfer_idx = idx
            elif name == "sweep_mosfet_output":
                last_output_idx = idx
        for idx, entry in enumerate(log):
            name = entry.get("name")
            if name == "sweep_mosfet_transfer" and idx != last_transfer_idx:
                for event in entry.get("events", []):
                    if event.get("kind") == "readout" and isinstance(event.get("data"), dict):
                        event["data"].pop("transfer_points", None)
            elif name == "sweep_mosfet_output" and idx != last_output_idx:
                for event in entry.get("events", []):
                    if event.get("kind") == "readout" and isinstance(event.get("data"), dict):
                        event["data"].pop("output_points", None)
        return copied

    def reveal(self, state: dict) -> list[str]:
        h = state["hidden"]
        vth_note = (
            f"V_th = {h['v_th_v']:.3f} V ({h['vth_shift_dir']} shift)"
            if h["vth_shift_dir"]
            else f"V_th = {h['v_th_v']:.3f} V (nominal)"
        )
        return [
            f"Hidden semiconductor probe-station fault: {h['fault']}.",
            (
                f"True MOSFET parameters: {vth_note}, k_n = {h['k_n_a_v2'] * 1000.0:.1f} mA/V², "
                f"series contact R_sd = {h['r_sd_ohm']:.1f} Ω, I_G(2.0 V) = {h['gate_leak_ref_na']:.1f} nA."
            ),
            (
                f"True 850 nm photodiode parameters: I_dark = {h['pd_dark_na']:.1f} nA, "
                f"intrinsic R = {h['pd_responsivity_a_w']:.3f} A/W, dark-saturated = {h['pd_dark_saturated']}."
            ),
        ]
