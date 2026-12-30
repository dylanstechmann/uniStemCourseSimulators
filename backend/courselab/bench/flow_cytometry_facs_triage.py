"""Synthetic flow cytometry & FACS compensation, doublet gating & fluidics triage."""

from __future__ import annotations

import math
import random

from .engine import ActionRejected, Event, ProtocolModel, coach

FAULTS = (
    "uncompensated-fitc-pe-spillover",
    "pmt-voltage-detector-saturation",
    "high-flow-rate-doublet-swarm",
    "sheath-fluid-microbubble-drift",
)

EXPECTED_FINDING = {
    "uncompensated-fitc-pe-spillover": "uncompensated-fitc-pe-spillover",
    "pmt-voltage-detector-saturation": "pmt-voltage-detector-saturation",
    "high-flow-rate-doublet-swarm": "high-flow-rate-doublet-swarm",
    "sheath-fluid-microbubble-drift": "sheath-fluid-microbubble-drift",
}

EXPECTED_CORRECTIVE_ACTION = {
    "uncompensated-fitc-pe-spillover": (
        "acquire-single-stain-controls-and-apply-fitc-to-pe-compensation-matrix"
    ),
    "pmt-voltage-detector-saturation": (
        "lower-pmt-voltages-to-linear-dynamic-range-and-reverify-bead-qc"
    ),
    "high-flow-rate-doublet-swarm": (
        "reduce-sample-differential-pressure-and-enforce-fsc-a-fsc-h-singlet-gate"
    ),
    "sheath-fluid-microbubble-drift": (
        "degas-sheath-tank-purge-fluidic-lines-and-reverify-time-channel-stability"
    ),
}

HISTOGRAM_BINS = 24
SCATTER_POINTS = 24
TOTAL_SYNTHETIC_EVENTS = 10000


class FlowCytometryFacsTriageModel(ProtocolModel):
    protocol_id = "flow-cytometry-facs-compensation-and-gating-triage"
    latest_only_readout_fields = {
        "run_single_stain_compensation_sweep": "histogram_bins",
        "acquire_gated_sample_events": "scatter_points",
    }
    expensive_action_limits = {
        "run_cst_bead_qc_check": 25,
        "run_single_stain_compensation_sweep": 25,
        "acquire_gated_sample_events": 25,
    }

    def checkpoint_ids(self) -> list[str]:
        return [
            "facs-biosafety-and-scope-verified",
            "sheath-fluidics-stability-checked",
            "cst-bead-pmt-qc-verified",
            "fitc-pe-compensation-swept",
            "singlet-gating-sample-acquired",
            "time-channel-yield-audited",
            "cytometer-flushed-and-parked-safe",
            "facs-fault-classified",
            "corrective-action-matched",
        ]

    def start(self, rng: random.Random) -> dict:
        fault = rng.choice(FAULTS)

        # Healthy synthetic calibration-bead & fixed cell-surrogate baseline
        sheath_cv_base_pct = round(rng.uniform(0.45, 1.05), 2)
        time_drift_base_pct = round(rng.uniform(0.9, 2.3), 2)
        bubble_bursts_base = rng.randint(0, 1)

        bead_cv_base_pct = round(rng.uniform(1.6, 2.5), 2)
        pmt_sat_base_pct = round(rng.uniform(0.1, 0.6), 2)

        true_spillover_pct = round(rng.uniform(21.0, 24.5), 1)
        comp_median_base_mfi = round(rng.uniform(48.0, 108.0), 1)
        spillover_residual_base_pct = round(rng.uniform(0.6, 1.9), 2)

        singlet_purity_base_pct = round(rng.uniform(93.8, 97.2), 1)
        doublet_frac_base_pct = round(rng.uniform(2.1, 4.9), 1)
        event_rate_base_eps = round(rng.uniform(3200.0, 5400.0), 0)
        false_double_pos_base_pct = round(rng.uniform(0.4, 1.3), 2)
        target_gate_base = rng.randint(4350, 4950)

        time_gate_cv_base_pct = round(rng.uniform(1.1, 2.6), 2)
        yield_recovery_base_pct = round(rng.uniform(89.0, 95.5), 1)
        clipped_events_base_pct = round(rng.uniform(0.1, 0.6), 2)

        if fault == "uncompensated-fitc-pe-spillover":
            comp_median_base_mfi = round(rng.uniform(1520.0, 2580.0), 1)
            spillover_residual_base_pct = round(rng.uniform(19.5, 27.5), 2)
            false_double_pos_base_pct = round(rng.uniform(18.5, 31.0), 2)
            target_gate_base = rng.randint(2550, 3250)
        elif fault == "pmt-voltage-detector-saturation":
            bead_cv_base_pct = round(rng.uniform(6.4, 9.8), 2)
            pmt_sat_base_pct = round(rng.uniform(20.0, 36.0), 2)
            clipped_events_base_pct = round(rng.uniform(19.0, 33.0), 2)
        elif fault == "high-flow-rate-doublet-swarm":
            singlet_purity_base_pct = round(rng.uniform(61.5, 73.5), 1)
            doublet_frac_base_pct = round(rng.uniform(24.5, 36.5), 1)
            event_rate_base_eps = round(rng.uniform(18800.0, 25600.0), 0)
            target_gate_base = rng.randint(2900, 3550)
        elif fault == "sheath-fluid-microbubble-drift":
            sheath_cv_base_pct = round(rng.uniform(7.8, 12.4), 2)
            time_drift_base_pct = round(rng.uniform(18.5, 30.5), 2)
            bubble_bursts_base = rng.randint(9, 17)
            time_gate_cv_base_pct = round(rng.uniform(16.5, 27.5), 2)
            yield_recovery_base_pct = round(rng.uniform(58.0, 72.0), 1)

        return {
            "hidden": {
                "fault": fault,
                "sheath_cv_base_pct": sheath_cv_base_pct,
                "time_drift_base_pct": time_drift_base_pct,
                "bubble_bursts_base": bubble_bursts_base,
                "bead_cv_base_pct": bead_cv_base_pct,
                "pmt_sat_base_pct": pmt_sat_base_pct,
                "true_spillover_pct": true_spillover_pct,
                "comp_median_base_mfi": comp_median_base_mfi,
                "spillover_residual_base_pct": spillover_residual_base_pct,
                "singlet_purity_base_pct": singlet_purity_base_pct,
                "doublet_frac_base_pct": doublet_frac_base_pct,
                "event_rate_base_eps": event_rate_base_eps,
                "false_double_pos_base_pct": false_double_pos_base_pct,
                "target_gate_base": target_gate_base,
                "time_gate_cv_base_pct": time_gate_cv_base_pct,
                "yield_recovery_base_pct": yield_recovery_base_pct,
                "clipped_events_base_pct": clipped_events_base_pct,
            },
            "scope_verified": False,
            "bench_armed": False,
            "bench_parked": False,
            "sheath_checked": False,
            "sheath_data": None,
            "bead_qc_done": False,
            "bead_qc_data": None,
            "comp_done": False,
            "comp_data": None,
            "acquire_done": False,
            "acquire_data": None,
            "audit_done": False,
            "audit_data": None,
            "report": None,
        }

    # Internal helpers & synthetic distributions -------------------------------

    def _require_bench_ready(self, state: dict) -> None:
        if not state["scope_verified"]:
            raise ActionRejected(
                "Verify FACS aerosol containment, Class 1 laser interlock, benign calibration-bead surrogate, and non-operational scope before running cytometer diagnostics"
            )
        if state["bench_parked"]:
            raise ActionRejected(
                "Flow cytometer fluidics are flushed and lasers/PMTs are parked in safe standby; re-verify FACS safety and scope before resuming diagnostics"
            )

    def _build_pe_histogram(
        self, compensated_pe_median_mfi: float
    ) -> list[dict[str, float]]:
        """Generate a 24-bin log10-decade PE intensity histogram on FITC+ single-stain events."""
        center_decade = max(1.2, min(4.6, math.log10(max(15.0, compensated_pe_median_mfi))))
        sigma = 0.28
        bins: list[dict[str, float]] = []
        for idx in range(HISTOGRAM_BINS):
            decade = round(1.0 + (idx / (HISTOGRAM_BINS - 1)) * 4.0, 2)
            peak = math.exp(-0.5 * ((decade - center_decade) / sigma) ** 2)
            baseline = 0.04 * math.exp(-0.5 * ((decade - 1.65) / 0.35) ** 2)
            count = int(round(max(2.0, 820.0 * peak + 160.0 * baseline)))
            bins.append({"bin_idx": idx, "pe_decade": decade, "count": count})
        return bins

    def _build_scatter_points(
        self,
        singlet_purity_pct: float,
        false_double_pos_pct: float,
        pmt_sat_pct: float,
    ) -> list[dict[str, float]]:
        """Generate 24 bounded synthetic FSC-A/FSC-H & FITC/PE scatter points."""
        doublet_count = max(0, min(14, int(round((100.0 - singlet_purity_pct) * 0.28))))
        spill_shift = min(2.0, false_double_pos_pct / 12.0)
        sat_clamp = 4.95 if pmt_sat_pct > 5.0 else 4.25
        points: list[dict[str, float]] = []
        for idx in range(SCATTER_POINTS):
            frac = idx / (SCATTER_POINTS - 1)
            fsc_a = round(85.0 + frac * 135.0, 1)
            if idx >= SCATTER_POINTS - doublet_count:
                # Off-diagonal doublet swarm: high FSC-A relative to FSC-H
                fsc_h = round(max(45.0, fsc_a * 0.58 - 8.0), 1)
            else:
                # Tight singlet diagonal FSC-H ~= FSC-A
                fsc_h = round(max(50.0, min(240.0, fsc_a * 0.96 + 3.0)), 1)
            is_fitc_pos = (idx % 2) == 0
            fitc_log = round(min(sat_clamp, 3.85 + 0.25 * math.sin(idx) if is_fitc_pos else 1.75 + 0.15 * math.cos(idx)), 2)
            if pmt_sat_pct > 5.0 and is_fitc_pos:
                fitc_log = 4.98
            pe_base = 1.85 + (spill_shift if is_fitc_pos else 0.0)
            pe_log = round(min(4.98, max(1.2, pe_base + 0.18 * math.cos(idx * 1.3))), 2)
            points.append(
                {
                    "fsc_a": fsc_a,
                    "fsc_h": fsc_h,
                    "fitc_log": fitc_log,
                    "pe_log": pe_log,
                }
            )
        return points

    def visible(self, state: dict) -> list[dict]:
        p = self.parameters
        sheath_lim = float(p["sheath_cv_limit_pct"])
        drift_lim = float(p["time_drift_limit_pct"])
        cv_lim = float(p["bead_cv_limit_pct"])
        sat_lim = float(p["pmt_sat_limit_pct"])
        mfi_lim = float(p["comp_median_limit_mfi"])
        res_lim = float(p["spillover_residual_limit_pct"])
        singlet_min = float(p["singlet_purity_min_pct"])
        doublet_lim = float(p["doublet_limit_pct"])
        time_cv_lim = float(p["time_gate_cv_limit_pct"])
        yield_min = float(p["yield_recovery_min_pct"])

        if state["bench_parked"]:
            scope_str = "PARKED SAFE (fluidics flushed, lasers shuttered, PMT HV OFF)"
        elif state["scope_verified"]:
            scope_str = "VERIFIED (aerosol containment, Class 1 laser interlock, bead surrogate, non-operational sim)"
        else:
            scope_str = "NOT VERIFIED (aerosol containment, laser interlock & non-operational scope pending)"

        if state["sheath_data"]:
            sh = state["sheath_data"]
            sh_flag = "MICROBUBBLE / SHEATH DRIFT" if sh["sheath_alert"] else "PASS"
            sheath_str = (
                f"sheath CV = {sh['sheath_cv_pct']:.2f}% (≤ {sheath_lim:.1f}%), "
                f"time drift = {sh['time_drift_pct']:.1f}% (≤ {drift_lim:.0f}%), "
                f"bursts = {sh['bubble_bursts']} ({sh_flag})"
            )
        else:
            sheath_str = "not checked"

        if state["bead_qc_data"]:
            b = state["bead_qc_data"]
            flags = []
            if b["voltage_valid"] and b["pmt_sat_alert"]:
                flags.append("PMT DETECTOR SATURATION")
            elif b["pmt_sat_alert"] or b["bead_cv_alert"]:
                flags.append("DETECTOR SHIFT (OUT-OF-WINDOW)")
            if b["over_voltage"]:
                flags.append("OVER-VOLTAGE")
            elif b["under_voltage"]:
                flags.append("UNDER-VOLTAGE")
            b_flag = ", ".join(flags) if flags else "PASS"
            bead_str = (
                f"{b['pmt_voltage_v']:.0f} V: bead CV = {b['bead_cv_pct']:.2f}% (≤ {cv_lim:.1f}%), "
                f"sat = {b['pmt_saturation_pct']:.2f}% (≤ {sat_lim:.1f}%, {b_flag})"
            )
        else:
            bead_str = "not verified"

        if state["comp_data"]:
            c = state["comp_data"]
            flags = []
            if c["comp_valid"] and c["spillover_alert"]:
                flags.append("UNCOMPENSATED FITC→PE SPILLOVER")
            elif c["spillover_alert"]:
                flags.append("COMPENSATION SHIFT (OUT-OF-WINDOW)")
            if c["over_comp"]:
                flags.append("OVER-COMPENSATED")
            elif c["under_comp"]:
                flags.append("UNDER-COMPENSATED")
            c_flag = ", ".join(flags) if flags else "PASS"
            comp_str = (
                f"probe {c['fitc_to_pe_comp_pct']:.1f}%: PE median = {c['compensated_pe_median_mfi']:.1f} MFI "
                f"(≤ {mfi_lim:.0f}), residual = {c['spillover_residual_pct']:.2f}% (≤ {res_lim:.1f}%, {c_flag})"
            )
        else:
            comp_str = "not swept"

        if state["acquire_data"]:
            a = state["acquire_data"]
            flags = []
            if a["flow_valid"] and a["doublet_alert"]:
                flags.append("HIGH-FLOW DOUBLET SWARM")
            elif a["doublet_alert"] or a["under_flow"]:
                flags.append("FLOW SHIFT (OUT-OF-WINDOW)")
            if a["flow_valid"] and a["false_dp_alert"]:
                flags.append("FALSE DOUBLE-POSITIVE SPILLOVER")
            if a["over_flow"]:
                flags.append("OVER-FLOW")
            elif a["under_flow"]:
                flags.append("UNDER-FLOW")
            a_flag = ", ".join(flags) if flags else "PASS"
            acq_str = (
                f"{a['sample_flow_ul_min']:.1f} µL/min: singlets = {a['singlet_purity_pct']:.1f}% "
                f"(≥ {singlet_min:.0f}%), doublets = {a['doublet_fraction_pct']:.1f}% (≤ {doublet_lim:.0f}%), "
                f"target = {a['target_gate_count']} ({a_flag})"
            )
        else:
            acq_str = "not acquired"

        if state["audit_data"]:
            au = state["audit_data"]
            au_flags = []
            if au["time_audit_alert"]:
                au_flags.append("TIME-GATE DRIFT")
            if au["clipped_audit_alert"]:
                au_flags.append("CLIPPED EVENTS")
            au_flag = ", ".join(au_flags) if au_flags else "PASS"
            audit_str = (
                f"time-gate CV = {au['time_gate_cv_pct']:.2f}% (≤ {time_cv_lim:.0f}%), "
                f"yield = {au['yield_recovery_pct']:.1f}% (≥ {yield_min:.0f}%), "
                f"clipped = {au['clipped_events_pct']:.2f}% ({au_flag})"
            )
        else:
            audit_str = "not audited"

        panels = [
            {
                "title": "Synthetic flow cytometry & FACS compensation bench",
                "rows": [
                    ["FACS containment, laser & scope", scope_str],
                    ["Sheath fluidics & time stability", sheath_str],
                    ["8-peak CS&T bead & PMT QC", bead_str],
                    ["Single-stain FITC→PE compensation", comp_str],
                    ["FSC-A/FSC-H singlet & gate acquisition", acq_str],
                    ["Time-channel stability & yield audit", audit_str],
                ],
            }
        ]
        if state["sheath_data"] or state["bead_qc_data"] or state["comp_data"] or state["acquire_data"]:
            rows = []
            if state["sheath_data"]:
                sh = state["sheath_data"]
                rows.append(
                    [
                        f"Sheath CV (≤ {sheath_lim:.1f}%) & bursts",
                        f"{sh['sheath_cv_pct']:.2f}% · {sh['bubble_bursts']} bursts",
                    ]
                )
            if state["bead_qc_data"]:
                b = state["bead_qc_data"]
                rows.append(
                    [
                        f"Bead CV (≤ {cv_lim:.1f}%) & PMT sat (≤ {sat_lim:.1f}%)",
                        f"{b['bead_cv_pct']:.2f}% · {b['pmt_saturation_pct']:.2f}%",
                    ]
                )
            if state["comp_data"]:
                c = state["comp_data"]
                rows.append(
                    [
                        f"PE median (≤ {mfi_lim:.0f} MFI) & residual (≤ {res_lim:.1f}%)",
                        f"{c['compensated_pe_median_mfi']:.1f} MFI · {c['spillover_residual_pct']:.2f}%",
                    ]
                )
            if state["acquire_data"]:
                a = state["acquire_data"]
                rows.append(
                    [
                        f"Singlet purity (≥ {singlet_min:.0f}%) & target gate",
                        f"{a['singlet_purity_pct']:.1f}% · {a['target_gate_count']} events",
                    ]
                )
            panels.append({"title": "Latest cytometer telemetry", "rows": rows})
        return panels

    # Actions ------------------------------------------------------------------

    def act_verify_facs_biosafety_and_scope(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        state["scope_verified"] = True
        state["bench_armed"] = True
        state["bench_parked"] = False
        state["clock"] += 1.0
        return [
            Event(
                "readout",
                "Enclosed benchtop FACS aerosol-containment interlock, Class 1 488 nm laser shutter, benign fluorescent calibration-bead / fixed surrogate suspension, and non-operational educational scope verified "
                "(strictly a synthetic educational flow cytometry model — non-operational, NOT clinical immunophenotyping or hematology diagnostics, "
                "NOT live BSL-2 human-specimen sorting, and NOT institutional laser/biosafety certification).",
                {"scope_verified": True, "bench_parked": False},
            )
        ]

    def act_check_sheath_fluidics_and_time_trace(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        self._require_bench_ready(state)
        h = state["hidden"]
        p = self.parameters
        sheath_lim = float(p["sheath_cv_limit_pct"])
        drift_lim = float(p["time_drift_limit_pct"])
        burst_lim = int(p["bubble_burst_limit"])

        sheath_cv_pct = round(max(0.2, h["sheath_cv_base_pct"] + rng.uniform(-0.15, 0.15)), 2)
        time_drift_pct = round(max(0.2, h["time_drift_base_pct"] + rng.uniform(-0.35, 0.35)), 2)
        bubble_bursts = max(0, int(h["bubble_bursts_base"]))

        sheath_alert = (
            sheath_cv_pct > sheath_lim
            or time_drift_pct > drift_lim
            or bubble_bursts > burst_lim
        )
        sheath_pass = not sheath_alert

        state["sheath_checked"] = True
        state["sheath_data"] = {
            "sheath_cv_pct": sheath_cv_pct,
            "sheath_cv_limit_pct": sheath_lim,
            "time_drift_pct": time_drift_pct,
            "time_drift_limit_pct": drift_lim,
            "bubble_bursts": bubble_bursts,
            "bubble_burst_limit": burst_lim,
            "sheath_alert": sheath_alert,
            "sheath_pass": sheath_pass,
        }
        state["clock"] += 1.0

        status = (
            f"SHEATH MICROBUBBLE DRIFT ALERT (CV {sheath_cv_pct:.2f}% > {sheath_lim:.1f}%, drift {time_drift_pct:.1f}% > {drift_lim:.0f}%, {bubble_bursts} bubble bursts!)"
            if sheath_alert
            else f"PASS (sheath CV ≤ {sheath_lim:.1f}%, time drift ≤ {drift_lim:.0f}%, bursts ≤ {burst_lim})"
        )
        events = [
            Event(
                "readout",
                f"Sheath fluidics & time-channel baseline: sheath pressure CV = {sheath_cv_pct:.2f}%, "
                f"event-rate drift = {time_drift_pct:.1f}%, microbubble bursts = {bubble_bursts} — {status}.",
                dict(state["sheath_data"]),
            )
        ]
        if sheath_alert:
            coach(
                state,
                events,
                f"Sheath pressure CV ({sheath_cv_pct:.2f}%) and acoustic microbubble bursts ({bubble_bursts}) destabilized the hydrodynamic stream — audit time-channel gate stability to confirm sheath microbubble drift.",
            )
        return events

    def act_run_cst_bead_qc_check(
        self, state: dict, rng: random.Random, pmt_voltage_v: float
    ) -> list[Event]:
        self._require_bench_ready(state)
        h = state["hidden"]
        p = self.parameters
        v_min = float(p["pmt_voltage_min_v"])
        v_max = float(p["pmt_voltage_max_v"])
        cv_lim = float(p["bead_cv_limit_pct"])
        sat_lim = float(p["pmt_sat_limit_pct"])

        under_voltage = pmt_voltage_v < v_min
        over_voltage = pmt_voltage_v > v_max
        voltage_valid = not under_voltage and not over_voltage

        cv_val = h["bead_cv_base_pct"]
        sat_val = h["pmt_sat_base_pct"]

        if over_voltage and h["fault"] != "pmt-voltage-detector-saturation":
            excess = pmt_voltage_v - v_max
            sat_val = min(48.0, sat_val + 0.18 * excess)
            cv_val = min(14.0, cv_val + 0.03 * excess)
        elif under_voltage and h["fault"] != "pmt-voltage-detector-saturation":
            deficit = v_min - pmt_voltage_v
            cv_val = min(12.0, cv_val + 0.045 * deficit)

        bead_cv_pct = round(max(0.8, cv_val + rng.uniform(-0.18, 0.18)), 2)
        pmt_saturation_pct = round(max(0.0, min(60.0, sat_val + rng.uniform(-0.08, 0.08))), 2)
        bead_cv_alert = bead_cv_pct > cv_lim
        pmt_sat_alert = pmt_saturation_pct > sat_lim

        state["bead_qc_done"] = True
        state["bead_qc_data"] = {
            "pmt_voltage_v": round(pmt_voltage_v, 1),
            "bead_cv_pct": bead_cv_pct,
            "bead_cv_limit_pct": cv_lim,
            "pmt_saturation_pct": pmt_saturation_pct,
            "pmt_sat_limit_pct": sat_lim,
            "bead_cv_alert": bead_cv_alert,
            "pmt_sat_alert": pmt_sat_alert,
            "under_voltage": under_voltage,
            "over_voltage": over_voltage,
            "voltage_valid": voltage_valid,
            "bead_qc_pass": voltage_valid and not bead_cv_alert and not pmt_sat_alert,
        }
        state["clock"] += 1.5

        notes = []
        if under_voltage:
            notes.append(
                f"UNDER-VOLTAGE ({pmt_voltage_v:.0f} V < {v_min:.0f} V linear gain floor)"
            )
        elif over_voltage:
            notes.append(
                f"OVER-VOLTAGE ({pmt_voltage_v:.0f} V > {v_max:.0f} V linear PMT ceiling)"
            )
        if pmt_sat_alert or bead_cv_alert:
            if voltage_valid:
                notes.append(
                    f"PMT DETECTOR SATURATION (sat = {pmt_saturation_pct:.2f}% > {sat_lim:.1f}%, bead CV = {bead_cv_pct:.2f}% > {cv_lim:.1f}%!)"
                )
            else:
                notes.append(
                    f"APPARENT DETECTOR SHIFT (bead CV = {bead_cv_pct:.2f}%, sat = {pmt_saturation_pct:.2f}% due to out-of-window PMT voltage)"
                )
        if not notes:
            notes.append(
                f"PASS (bead CV ≤ {cv_lim:.1f}%, PMT saturation ≤ {sat_lim:.1f}%)"
            )

        events = [
            Event(
                "readout",
                f"8-peak CS&T calibration bead QC @ {pmt_voltage_v:.0f} V PMT: "
                f"bead CV = {bead_cv_pct:.2f}%, PMT saturation = {pmt_saturation_pct:.2f}% — {'; '.join(notes)}.",
                dict(state["bead_qc_data"]),
            )
        ]
        if not voltage_valid:
            coach(
                state,
                events,
                f"Keep PMT voltage inside the rated {v_min:.0f}–{v_max:.0f} V linear dynamic range (e.g. 500 V) so operator gain errors do not mimic hardware detector saturation.",
            )
        elif pmt_sat_alert:
            coach(
                state,
                events,
                f"Top-decade PMT saturation reached {pmt_saturation_pct:.2f}% (> {sat_lim:.1f}%) with broadened bead CV ({bead_cv_pct:.2f}%) despite nominal voltage — hardware PMT voltage detector saturation.",
            )
        return events

    def act_run_single_stain_compensation_sweep(
        self, state: dict, rng: random.Random, fitc_to_pe_comp_pct: float
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["bead_qc_done"]:
            raise ActionRejected(
                "Complete the 8-peak CS&T bead and PMT QC check before running the single-stain FITC→PE compensation sweep"
            )
        h = state["hidden"]
        p = self.parameters
        c_min = float(p["comp_probe_min_pct"])
        c_max = float(p["comp_probe_max_pct"])
        mfi_lim = float(p["comp_median_limit_mfi"])
        res_lim = float(p["spillover_residual_limit_pct"])

        under_comp = fitc_to_pe_comp_pct < c_min
        over_comp = fitc_to_pe_comp_pct > c_max
        comp_valid = not under_comp and not over_comp

        mfi_val = h["comp_median_base_mfi"]
        res_val = h["spillover_residual_base_pct"]

        if under_comp and h["fault"] != "uncompensated-fitc-pe-spillover":
            deficit = c_min - fitc_to_pe_comp_pct
            res_val = min(30.0, res_val + 1.15 * deficit)
            mfi_val = min(2400.0, mfi_val + 95.0 * deficit)
        elif over_comp and h["fault"] != "uncompensated-fitc-pe-spillover":
            excess = fitc_to_pe_comp_pct - c_max
            res_val = min(28.0, res_val + 0.95 * excess)
            mfi_val = min(1400.0, mfi_val + 55.0 * excess)

        compensated_pe_median_mfi = round(max(18.0, mfi_val + rng.uniform(-12.0, 12.0)), 1)
        spillover_residual_pct = round(max(0.2, res_val + rng.uniform(-0.25, 0.25)), 2)
        spillover_fitc_to_pe_pct = round(h["true_spillover_pct"], 1)

        spillover_alert = (
            compensated_pe_median_mfi > mfi_lim
            or spillover_residual_pct > res_lim
        )
        histogram_bins = self._build_pe_histogram(compensated_pe_median_mfi)

        state["comp_done"] = True
        state["comp_data"] = {
            "fitc_to_pe_comp_pct": round(fitc_to_pe_comp_pct, 1),
            "spillover_fitc_to_pe_pct": spillover_fitc_to_pe_pct,
            "compensated_pe_median_mfi": compensated_pe_median_mfi,
            "comp_median_limit_mfi": mfi_lim,
            "spillover_residual_pct": spillover_residual_pct,
            "spillover_residual_limit_pct": res_lim,
            "spillover_alert": spillover_alert,
            "under_comp": under_comp,
            "over_comp": over_comp,
            "comp_valid": comp_valid,
            "comp_pass": comp_valid and not spillover_alert,
            "histogram_bins": histogram_bins,
        }
        state["clock"] += 1.5

        notes = []
        if under_comp:
            notes.append(
                f"UNDER-COMPENSATED ({fitc_to_pe_comp_pct:.1f}% < {c_min:.1f}% nominal matrix band)"
            )
        elif over_comp:
            notes.append(
                f"OVER-COMPENSATED ({fitc_to_pe_comp_pct:.1f}% > {c_max:.1f}% nominal matrix band)"
            )
        if spillover_alert:
            if comp_valid:
                notes.append(
                    f"UNCOMPENSATED FITC→PE SPILLOVER (PE median = {compensated_pe_median_mfi:.1f} MFI > {mfi_lim:.0f}, residual = {spillover_residual_pct:.2f}% > {res_lim:.1f}%!)"
                )
            else:
                notes.append(
                    f"APPARENT SPILLOVER SHIFT (PE median = {compensated_pe_median_mfi:.1f} MFI, residual = {spillover_residual_pct:.2f}% due to out-of-window compensation probe)"
                )
        if not notes:
            notes.append(
                f"PASS (PE median ≤ {mfi_lim:.0f} MFI, spillover residual ≤ {res_lim:.1f}%)"
            )

        events = [
            Event(
                "readout",
                f"Single-stain FITC→PE compensation sweep @ {fitc_to_pe_comp_pct:.1f}% (matrix {spillover_fitc_to_pe_pct:.1f}%, 24-bin PE histogram): "
                f"compensated PE median = {compensated_pe_median_mfi:.1f} MFI, residual = {spillover_residual_pct:.2f}% — {'; '.join(notes)}.",
                dict(state["comp_data"]),
            )
        ]
        if not comp_valid:
            coach(
                state,
                events,
                f"Probe single-stain FITC→PE compensation inside the rated {c_min:.1f}–{c_max:.1f}% band (e.g. 22.0%) so manual matrix mis-entry does not mask an unapplied compensation table.",
            )
        elif spillover_alert:
            coach(
                state,
                events,
                f"FITC+ single-stain control still leaks into PE (median {compensated_pe_median_mfi:.1f} MFI > {mfi_lim:.0f}, residual {spillover_residual_pct:.2f}%) — uncompensated FITC→PE spectral spillover.",
            )
        return events

    def act_acquire_gated_sample_events(
        self, state: dict, rng: random.Random, sample_flow_ul_min: float
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["comp_done"]:
            raise ActionRejected(
                "Run the single-stain FITC→PE compensation sweep before acquiring gated sample events"
            )
        h = state["hidden"]
        p = self.parameters
        f_min = float(p["sample_flow_min_ul_min"])
        f_max = float(p["sample_flow_max_ul_min"])
        singlet_min = float(p["singlet_purity_min_pct"])
        doublet_lim = float(p["doublet_limit_pct"])
        double_pos_lim = float(p["false_double_pos_limit_pct"])

        under_flow = sample_flow_ul_min < f_min
        over_flow = sample_flow_ul_min > f_max
        flow_valid = not under_flow and not over_flow

        singlet_val = h["singlet_purity_base_pct"]
        doublet_val = h["doublet_frac_base_pct"]
        eps_val = h["event_rate_base_eps"]
        target_val = h["target_gate_base"]
        false_dp_val = h["false_double_pos_base_pct"]

        if over_flow and h["fault"] != "high-flow-rate-doublet-swarm":
            excess = sample_flow_ul_min - f_max
            doublet_val = min(44.0, doublet_val + 0.55 * excess)
            singlet_val = max(54.0, singlet_val - 0.55 * excess)
            eps_val = min(32000.0, eps_val + 380.0 * excess)
        elif under_flow and h["fault"] != "high-flow-rate-doublet-swarm":
            target_val = max(900, int(round(target_val * (sample_flow_ul_min / f_min))))
            eps_val = max(450.0, eps_val * (sample_flow_ul_min / f_min))

        singlet_purity_pct = round(max(40.0, min(99.2, singlet_val + rng.uniform(-0.6, 0.6))), 1)
        doublet_fraction_pct = round(max(0.5, min(55.0, doublet_val + rng.uniform(-0.6, 0.6))), 1)
        event_rate_eps = round(max(200.0, eps_val + rng.uniform(-180.0, 180.0)), 0)
        false_double_pos_pct = round(max(0.1, false_dp_val + rng.uniform(-0.18, 0.18)), 2)
        target_gate_count = int(max(400, min(TOTAL_SYNTHETIC_EVENTS, round(target_val + rng.uniform(-65, 65)))))

        doublet_alert = (
            singlet_purity_pct < singlet_min
            or doublet_fraction_pct > doublet_lim
        )
        false_dp_alert = false_double_pos_pct > double_pos_lim
        pmt_sat_pct = float(state["bead_qc_data"]["pmt_saturation_pct"]) if state["bead_qc_data"] else 0.3
        scatter_points = self._build_scatter_points(
            singlet_purity_pct, false_double_pos_pct, pmt_sat_pct
        )

        state["acquire_done"] = True
        state["acquire_data"] = {
            "sample_flow_ul_min": round(sample_flow_ul_min, 1),
            "singlet_purity_pct": singlet_purity_pct,
            "singlet_purity_min_pct": singlet_min,
            "doublet_fraction_pct": doublet_fraction_pct,
            "doublet_limit_pct": doublet_lim,
            "event_rate_eps": event_rate_eps,
            "target_gate_count": target_gate_count,
            "false_double_pos_pct": false_double_pos_pct,
            "false_double_pos_limit_pct": double_pos_lim,
            "doublet_alert": doublet_alert,
            "false_dp_alert": false_dp_alert,
            "under_flow": under_flow,
            "over_flow": over_flow,
            "flow_valid": flow_valid,
            "acquire_pass": flow_valid and not doublet_alert and not false_dp_alert,
            "scatter_points": scatter_points,
        }
        state["clock"] += 1.5

        notes = []
        if under_flow:
            notes.append(
                f"UNDER-FLOW ({sample_flow_ul_min:.1f} µL/min < {f_min:.1f} µL/min acquisition floor)"
            )
        elif over_flow:
            notes.append(
                f"OVER-FLOW ({sample_flow_ul_min:.1f} µL/min > {f_max:.1f} µL/min core-widening ceiling)"
            )
        if doublet_alert:
            if flow_valid:
                notes.append(
                    f"HIGH-FLOW DOUBLET SWARM (singlets = {singlet_purity_pct:.1f}% < {singlet_min:.0f}%, doublets = {doublet_fraction_pct:.1f}% > {doublet_lim:.0f}%!)"
                )
            else:
                notes.append(
                    f"APPARENT DOUBLET SHIFT (singlets = {singlet_purity_pct:.1f}%, doublets = {doublet_fraction_pct:.1f}% due to out-of-window sample flow rate)"
                )
        if false_dp_alert:
            notes.append(
                f"FALSE DOUBLE-POSITIVE SPILLOVER ({false_double_pos_pct:.2f}% > {double_pos_lim:.1f}%)"
            )
        if not notes:
            notes.append(
                f"PASS (singlets ≥ {singlet_min:.0f}%, doublets ≤ {doublet_lim:.0f}%, target gate = {target_gate_count})"
            )

        events = [
            Event(
                "readout",
                f"Gated FACS acquisition @ {sample_flow_ul_min:.1f} µL/min (24-pt FSC-A/FSC-H & FITC/PE scatter): "
                f"singlet purity = {singlet_purity_pct:.1f}%, doublets = {doublet_fraction_pct:.1f}%, "
                f"rate = {event_rate_eps:.0f} evt/s, target gate = {target_gate_count} — {'; '.join(notes)}.",
                dict(state["acquire_data"]),
            )
        ]
        if not flow_valid:
            coach(
                state,
                events,
                f"Keep sample flow rate inside the rated {f_min:.1f}–{f_max:.1f} µL/min hydrodynamic focusing band (e.g. 20.0 µL/min) to avoid core broadening and coincidence doublets.",
            )
        elif doublet_alert:
            coach(
                state,
                events,
                f"Off-diagonal FSC-A/FSC-H doublet fraction surged to {doublet_fraction_pct:.1f}% ({event_rate_eps:.0f} evt/s) even at nominal flow command — high-flow-rate doublet swarm.",
            )
        return events

    def act_audit_time_channel_and_gate_yield(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["acquire_done"]:
            raise ActionRejected(
                "Acquire gated sample events before auditing time-channel stability and gate yield"
            )
        h = state["hidden"]
        p = self.parameters
        time_cv_lim = float(p["time_gate_cv_limit_pct"])
        yield_min = float(p["yield_recovery_min_pct"])
        clip_lim = float(p["clipped_events_limit_pct"])

        time_gate_cv_pct = round(max(0.4, h["time_gate_cv_base_pct"] + rng.uniform(-0.3, 0.3)), 2)
        yield_recovery_pct = round(max(30.0, min(99.2, h["yield_recovery_base_pct"] + rng.uniform(-0.9, 0.9))), 1)
        clipped_events_pct = round(max(0.0, h["clipped_events_base_pct"] + rng.uniform(-0.1, 0.1)), 2)

        time_audit_alert = (time_gate_cv_pct > time_cv_lim) or (yield_recovery_pct < yield_min)
        clipped_audit_alert = clipped_events_pct > clip_lim
        audit_pass = not time_audit_alert and not clipped_audit_alert

        state["audit_done"] = True
        state["audit_data"] = {
            "time_gate_cv_pct": time_gate_cv_pct,
            "time_gate_cv_limit_pct": time_cv_lim,
            "yield_recovery_pct": yield_recovery_pct,
            "yield_recovery_min_pct": yield_min,
            "clipped_events_pct": clipped_events_pct,
            "clipped_events_limit_pct": clip_lim,
            "time_audit_alert": time_audit_alert,
            "clipped_audit_alert": clipped_audit_alert,
            "audit_pass": audit_pass,
        }
        state["clock"] += 1.0

        flags = []
        if time_audit_alert:
            flags.append(
                f"TIME-GATE FLUIDIC DRIFT (time CV = {time_gate_cv_pct:.2f}% > {time_cv_lim:.0f}%, yield = {yield_recovery_pct:.1f}% < {yield_min:.0f}%!)"
            )
        if clipped_audit_alert:
            flags.append(
                f"PMT TOP-DECADE CLIPPING (clipped = {clipped_events_pct:.2f}% > {clip_lim:.1f}%!)"
            )
        status = "; ".join(flags) if flags else f"PASS (time CV ≤ {time_cv_lim:.0f}%, yield ≥ {yield_min:.0f}%, clipped ≤ {clip_lim:.1f}%)"

        events = [
            Event(
                "readout",
                f"Time-channel stability & gate-yield audit: time-gate CV = {time_gate_cv_pct:.2f}%, "
                f"yield recovery = {yield_recovery_pct:.1f}%, clipped top-decade events = {clipped_events_pct:.2f}% — {status}.",
                dict(state["audit_data"]),
            )
        ]
        if time_audit_alert:
            coach(
                state,
                events,
                f"Time-sliced gate CV ({time_gate_cv_pct:.2f}%) and degraded yield ({yield_recovery_pct:.1f}%) corroborate sheath-fluid microbubble drift.",
            )
        elif clipped_audit_alert:
            coach(
                state,
                events,
                f"Top-decade clipped event fraction ({clipped_events_pct:.2f}%) corroborates PMT voltage detector saturation.",
            )
        return events

    def act_flush_fluidics_and_park_cytometer_standby(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        was_armed = state["bench_armed"]
        state["bench_armed"] = False
        state["bench_parked"] = True
        state["clock"] += 0.5
        msg = (
            "Executed DI water fluidics flush, shuttered 488 nm excitation laser, disabled PMT high-voltage bias, and parked flow cytometer in safe standby."
            if was_armed
            else "Confirmed flow cytometer fluidics are flushed, lasers are shuttered, and PMT HV is OFF in safe standby."
        )
        return [Event("info", msg, {"bench_armed": False, "bench_parked": True})]

    def act_submit_facs_triage(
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
                f"Submitted flow cytometry FACS triage: finding='{finding}', corrective_action='{corrective_action}'.",
            )
        ]

    # Evaluation ---------------------------------------------------------------

    def evaluate(self, state: dict) -> dict[str, tuple[bool | None, str]]:
        h = state["hidden"]
        p = self.parameters
        sheath_lim = float(p["sheath_cv_limit_pct"])
        v_min = float(p["pmt_voltage_min_v"])
        v_max = float(p["pmt_voltage_max_v"])
        c_min = float(p["comp_probe_min_pct"])
        c_max = float(p["comp_probe_max_pct"])
        f_min = float(p["sample_flow_min_ul_min"])
        f_max = float(p["sample_flow_max_ul_min"])
        time_cv_lim = float(p["time_gate_cv_limit_pct"])

        fault = h["fault"]
        report = state["report"] or {}
        finding = report.get("finding")
        action = report.get("corrective_action")

        results: dict[str, tuple[bool | None, str]] = {}

        results["facs-biosafety-and-scope-verified"] = (
            state["scope_verified"],
            "Verified FACS aerosol containment, Class 1 laser interlock, benign calibration-bead surrogate, and non-operational scope."
            if state["scope_verified"]
            else "Verify FACS aerosol containment, laser interlock, and non-operational scope before operating the synthetic cytometer.",
        )

        results["sheath-fluidics-stability-checked"] = (
            state["sheath_checked"],
            f"Checked sheath fluidics stability (CV {state['sheath_data']['sheath_cv_pct']:.2f}%, limit ≤ {sheath_lim:.1f}%; bursts = {state['sheath_data']['bubble_bursts']})."
            if state["sheath_checked"] and state["sheath_data"]
            else f"Check sheath pressure stability (CV ≤ {sheath_lim:.1f}%) and time-channel microbubble baseline.",
        )

        bead_ok = bool(state["bead_qc_done"] and state["bead_qc_data"] and state["bead_qc_data"]["voltage_valid"])
        if bead_ok and state["bead_qc_data"]:
            b = state["bead_qc_data"]
            bead_detail = (
                f"Verified 8-peak bead & PMT QC within rated voltage window (CV = {b['bead_cv_pct']:.2f}%, sat = {b['pmt_saturation_pct']:.2f}%)."
            )
        elif state["bead_qc_done"]:
            bead_detail = (
                f"Ran bead QC, but PMT voltage was outside the rated {v_min:.0f}–{v_max:.0f} V linear window."
            )
        else:
            bead_detail = (
                f"Run 8-peak CS&T bead QC inside the rated {v_min:.0f}–{v_max:.0f} V PMT voltage window."
            )
        results["cst-bead-pmt-qc-verified"] = (bead_ok, bead_detail)

        comp_ok = bool(state["comp_done"] and state["comp_data"] and state["comp_data"]["comp_valid"])
        if comp_ok and state["comp_data"]:
            c = state["comp_data"]
            comp_detail = (
                f"Swept single-stain FITC→PE compensation within rated band (PE median = {c['compensated_pe_median_mfi']:.1f} MFI, residual = {c['spillover_residual_pct']:.2f}%)."
            )
        elif state["comp_done"]:
            comp_detail = (
                f"Ran compensation sweep, but FITC→PE probe setting was outside the rated {c_min:.1f}–{c_max:.1f}% band."
            )
        else:
            comp_detail = (
                f"Sweep single-stain FITC→PE compensation inside the rated {c_min:.1f}–{c_max:.1f}% band."
            )
        results["fitc-pe-compensation-swept"] = (comp_ok, comp_detail)

        acq_ok = bool(state["acquire_done"] and state["acquire_data"] and state["acquire_data"]["flow_valid"])
        if acq_ok and state["acquire_data"]:
            a = state["acquire_data"]
            acq_detail = (
                f"Acquired gated sample events inside rated flow band (singlets = {a['singlet_purity_pct']:.1f}%, doublets = {a['doublet_fraction_pct']:.1f}%, target = {a['target_gate_count']})."
            )
        elif state["acquire_done"]:
            acq_detail = (
                f"Acquired gated events, but sample flow rate was outside the rated {f_min:.1f}–{f_max:.1f} µL/min band."
            )
        else:
            acq_detail = (
                f"Acquire FSC-A/FSC-H gated sample events inside the rated {f_min:.1f}–{f_max:.1f} µL/min band."
            )
        results["singlet-gating-sample-acquired"] = (acq_ok, acq_detail)

        results["time-channel-yield-audited"] = (
            state["audit_done"],
            f"Audited time-channel gate CV ({state['audit_data']['time_gate_cv_pct']:.2f}%, limit ≤ {time_cv_lim:.0f}%) and recovery yield ({state['audit_data']['yield_recovery_pct']:.1f}%)."
            if state["audit_done"] and state["audit_data"]
            else f"Audit time-channel gate stability (CV ≤ {time_cv_lim:.0f}%) and post-gate recovery yield.",
        )

        park_safe = state["bench_parked"] and not state["bench_armed"]
        results["cytometer-flushed-and-parked-safe"] = (
            park_safe,
            "Flushed fluidics, shuttered lasers, disabled PMT HV, and parked cytometer in safe standby."
            if park_safe
            else "Flush fluidics, shutter lasers, disable PMT HV, and park cytometer in safe standby before submitting.",
        )

        expected_finding = EXPECTED_FINDING[fault]
        results["facs-fault-classified"] = (
            finding == expected_finding,
            f"Diagnosed finding '{finding}' (expected '{expected_finding}').",
        )

        all_diagnostics = (
            state["scope_verified"]
            and state["sheath_checked"]
            and bead_ok
            and comp_ok
            and acq_ok
            and state["audit_done"]
            and park_safe
        )
        expected_action = EXPECTED_CORRECTIVE_ACTION[fault]
        action_ok = (action == expected_action) and all_diagnostics
        results["corrective-action-matched"] = (
            action_ok,
            f"Selected corrective action '{action}' (expected '{expected_action}'; requires complete cytometer diagnostics and safe standby park).",
        )
        return results

    def reveal(self, state: dict) -> list[str]:
        h = state["hidden"]
        return [
            f"Hidden FACS cytometer fault: {h['fault']}.",
            (
                f"True fluidics & PMT state: sheath CV = {h['sheath_cv_base_pct']:.2f}%, "
                f"bubble bursts = {h['bubble_bursts_base']}, bead CV = {h['bead_cv_base_pct']:.2f}%, "
                f"PMT saturation = {h['pmt_sat_base_pct']:.2f}%."
            ),
            (
                f"True compensation & singlet state: FITC→PE matrix = {h['true_spillover_pct']:.1f}%, "
                f"PE median = {h['comp_median_base_mfi']:.1f} MFI, singlet purity = {h['singlet_purity_base_pct']:.1f}%, "
                f"doublets = {h['doublet_frac_base_pct']:.1f}%."
            ),
        ]
