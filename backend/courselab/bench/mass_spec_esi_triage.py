"""Synthetic ESI-TOF mass-spec tuning, mass calibration & vacuum triage."""

from __future__ import annotations

import copy
import math
import random

from .engine import ActionRejected, Event, ProtocolModel, coach

FAULTS = (
    "nominal",
    "mass-axis-drift",
    "esi-ion-suppression",
    "vacuum-manifold-leak",
)

EXPECTED_FINDING = {
    "nominal": "nominal",
    "mass-axis-drift": "mass-axis-drift",
    "esi-ion-suppression": "esi-ion-suppression",
    "vacuum-manifold-leak": "vacuum-manifold-leak",
}

EXPECTED_CORRECTIVE_ACTION = {
    "nominal": "confirm-esi-tof-calibrated-and-release-for-teaching-acquisition",
    "mass-axis-drift": "recalibrate-tof-mass-axis-with-lock-mass-standard-and-reverify-ppm",
    "esi-ion-suppression": "dilute-and-desalt-matrix-sample-and-reverify-post-column-tic-ratio",
    "vacuum-manifold-leak": "isolate-vacuum-manifold-replace-leaking-seal-and-reverify-base-pressure",
}

CALIBRANT_MZ_REF = 556.2771
MZ_PROFILE_POINTS = 24
TIC_TRACE_POINTS = 24


class MassSpecEsiTriageModel(ProtocolModel):
    protocol_id = "mass-spec-esi-tuning-and-mass-calibration-triage"

    def checkpoint_ids(self) -> list[str]:
        return [
            "esi-interlocks-and-scope-verified",
            "vacuum-manifold-gauges-checked",
            "neat-calibrant-mass-axis-scanned",
            "matrix-suppression-ratio-measured",
            "tof-resolving-power-checked",
            "detector-linearity-verified",
            "esi-hv-disabled-and-parked-safe",
            "ms-fault-classified",
            "corrective-action-matched",
        ]

    def start(self, rng: random.Random) -> dict:
        fault = rng.choice(FAULTS)

        # Healthy synthetic ESI-TOF bench baseline (using mTorr and µTorr — zero e-notation)
        foreline_mtorr = round(rng.uniform(19.0, 33.0), 1)
        analyzer_utorr = round(rng.uniform(1.6, 4.1), 2)
        turbo_speed_pct = round(rng.uniform(99.2, 100.0), 1)

        mass_error_base_ppm = round(rng.uniform(-1.9, 1.9), 2)
        neat_tic_base_kcps = round(rng.uniform(690.0, 910.0), 1)
        suppression_drop_base_pct = round(rng.uniform(7.0, 18.5), 1)
        resolving_power_base = round(rng.uniform(27000.0, 33000.0), 0)
        asymmetry_base = round(rng.uniform(1.03, 1.13), 2)

        baseline_noise_cps = round(rng.uniform(28.0, 62.0), 1)
        linearity_r2 = round(rng.uniform(0.9972, 0.9996), 4)

        if fault == "mass-axis-drift":
            sign = -1.0 if rng.random() < 0.5 else 1.0
            mass_error_base_ppm = round(sign * rng.uniform(14.5, 24.5), 2)
        elif fault == "esi-ion-suppression":
            suppression_drop_base_pct = round(rng.uniform(72.0, 84.5), 1)
        elif fault == "vacuum-manifold-leak":
            foreline_mtorr = round(rng.uniform(148.0, 232.0), 1)
            analyzer_utorr = round(rng.uniform(44.0, 82.0), 2)
            turbo_speed_pct = round(rng.uniform(94.5, 97.2), 1)
            neat_tic_base_kcps = round(rng.uniform(470.0, 610.0), 1)
            resolving_power_base = round(rng.uniform(6600.0, 10600.0), 0)
            asymmetry_base = round(rng.uniform(1.80, 2.42), 2)

        return {
            "hidden": {
                "fault": fault,
                "foreline_mtorr": foreline_mtorr,
                "analyzer_utorr": analyzer_utorr,
                "turbo_speed_pct": turbo_speed_pct,
                "mass_error_base_ppm": mass_error_base_ppm,
                "neat_tic_base_kcps": neat_tic_base_kcps,
                "suppression_drop_base_pct": suppression_drop_base_pct,
                "resolving_power_base": resolving_power_base,
                "asymmetry_base": asymmetry_base,
                "baseline_noise_cps": baseline_noise_cps,
                "linearity_r2": linearity_r2,
            },
            "scope_verified": False,
            "bench_armed": False,
            "bench_parked": False,
            "vacuum_checked": False,
            "vacuum_data": None,
            "calibrant_done": False,
            "calibrant_data": None,
            "suppression_done": False,
            "suppression_data": None,
            "resolution_done": False,
            "resolution_data": None,
            "detector_done": False,
            "detector_data": None,
            "report": None,
        }

    # Internal guards & synthetic ESI-TOF physics ------------------------------

    def _require_bench_ready(self, state: dict) -> None:
        if not state["scope_verified"]:
            raise ActionRejected(
                "Verify ESI enclosure HV interlock, exhaust vent, benign calibrant mix, and non-operational educational scope before running MS diagnostics"
            )
        if state["bench_parked"]:
            raise ActionRejected(
                "ESI HV is disabled and mass spectrometer is parked in standby; re-verify interlocks and scope before resuming diagnostics"
            )

    def _build_mz_peak_profile(
        self,
        mass_error_ppm: float,
        resolving_power: float,
        asymmetry: float,
    ) -> list[dict[str, float]]:
        """Generate a 24-point m/z peak profile around m/z 556.2771 (-60..+55 mDa)."""
        center_mda = (mass_error_ppm * CALIBRANT_MZ_REF) / 1000.0
        fwhm_mda = max(12.0, (CALIBRANT_MZ_REF / max(3000.0, resolving_power)) * 1000.0)
        sigma_left = fwhm_mda / 2.355
        sigma_right = sigma_left * max(1.0, asymmetry)
        points: list[dict[str, float]] = []
        for idx in range(MZ_PROFILE_POINTS):
            dmz_mda = round(-60.0 + idx * 5.0, 1)
            delta = dmz_mda - center_mda
            sigma = sigma_right if delta >= 0.0 else sigma_left
            rel_int = round(math.exp(-0.5 * (delta / sigma) ** 2), 3)
            points.append({"dmz_mda": dmz_mda, "rel_intensity": rel_int})
        return points

    def _build_tic_trace(
        self, neat_kcps: float, matrix_kcps: float
    ) -> list[dict[str, float]]:
        """Generate a 24-point neat vs. matrix-spiked infusion TIC trace (0–115 s)."""
        points: list[dict[str, float]] = []
        for idx in range(TIC_TRACE_POINTS):
            t_s = round(idx * 5.0, 1)
            ripple = 1.0 + 0.025 * math.sin(idx * 0.7)
            points.append(
                {
                    "time_s": t_s,
                    "neat_kcps": round(max(10.0, neat_kcps * ripple), 1),
                    "matrix_kcps": round(max(5.0, matrix_kcps * ripple), 1),
                }
            )
        return points

    def visible(self, state: dict) -> list[dict]:
        p = self.parameters
        fore_lim = float(p["foreline_limit_mtorr"])
        ana_lim = float(p["analyzer_limit_utorr"])
        ppm_lim = float(p["mass_error_limit_ppm"])
        tic_min = float(p["neat_tic_min_kcps"])
        sup_lim = float(p["suppression_drop_limit_pct"])
        rp_min = float(p["resolving_power_min"])
        asym_lim = float(p["tailing_limit"])
        r2_min = float(p["linearity_r2_min"])

        if state["bench_parked"]:
            scope_str = "PARKED SAFE (ESI HV 0.0 kV, syringe stopped, turbo standby)"
        elif state["scope_verified"]:
            scope_str = "VERIFIED (ESI HV interlock armed, synthetic calibrant mix, non-operational sim)"
        else:
            scope_str = "NOT VERIFIED (ESI HV interlock & non-operational scope pending)"

        if state["vacuum_data"]:
            v = state["vacuum_data"]
            v_flag = "VACUUM LEAK" if v["vacuum_alert"] else "PASS"
            vac_str = (
                f"foreline {v['foreline_mtorr']:.1f} mTorr (≤ {fore_lim:.0f}), "
                f"analyzer {v['analyzer_utorr']:.2f} µTorr (≤ {ana_lim:.0f}, {v_flag})"
            )
        else:
            vac_str = "not checked"

        if state["calibrant_data"]:
            c = state["calibrant_data"]
            flags = []
            if c["kv_valid"] and c["mass_error_alert"]:
                flags.append("MASS AXIS DRIFT")
            elif c["mass_error_alert"]:
                flags.append("PPM SHIFT (OUT-OF-WINDOW)")
            if c["kv_valid"] and c["neat_tic_alert"]:
                flags.append("LOW NEAT TIC")
            if c["over_kv"]:
                flags.append("OVER-KV")
            elif c["under_kv"]:
                flags.append("UNDER-KV")
            c_flag = ", ".join(flags) if flags else "PASS"
            cal_str = (
                f"{c['spray_kv']:.1f} kV: Δm/z = {c['mass_error_ppm']:+.2f} ppm (±{ppm_lim:.0f}), "
                f"TIC = {c['neat_tic_kcps']:.0f} kcps (≥ {tic_min:.0f}, {c_flag})"
            )
        else:
            cal_str = "not scanned"

        if state["suppression_data"]:
            s = state["suppression_data"]
            flags = []
            if s["flow_valid"] and s["suppression_alert"]:
                flags.append("ESI ION SUPPRESSION")
            elif s["suppression_alert"]:
                flags.append("TIC DROP (OUT-OF-WINDOW)")
            if s["over_flow"]:
                flags.append("OVER-FLOW")
            elif s["under_flow"]:
                flags.append("UNDER-FLOW")
            s_flag = ", ".join(flags) if flags else "PASS"
            sup_str = (
                f"{s['flow_ul_min']:.0f} µL/min: TIC drop = {s['suppression_drop_pct']:.1f}% "
                f"(≤ {sup_lim:.0f}%, recovery {s['matrix_recovery_pct']:.1f}%, {s_flag})"
            )
        else:
            sup_str = "not measured"

        if state["resolution_data"]:
            r = state["resolution_data"]
            flags = []
            if r["temp_valid"] and (r["resolution_alert"] or r["tailing_alert"]):
                flags.append("PEAK TAILING / LOW R")
            elif r["resolution_alert"] or r["tailing_alert"]:
                flags.append("BROADENED (OUT-OF-WINDOW)")
            if r["over_temp"]:
                flags.append("OVER-TEMP")
            elif r["under_temp"]:
                flags.append("UNDER-TEMP")
            r_flag = ", ".join(flags) if flags else "PASS"
            res_str = (
                f"{r['desolv_temp_c']:.0f} °C: R = {r['resolving_power']:.0f} (≥ {rp_min:.0f}), "
                f"asymmetry = {r['peak_asymmetry']:.2f} (≤ {asym_lim:.2f}, {r_flag})"
            )
        else:
            res_str = "not checked"

        if state["detector_data"]:
            d = state["detector_data"]
            det_str = (
                f"baseline {d['baseline_noise_cps']:.1f} cps, R² = {d['linearity_r2']:.4f} "
                f"(≥ {r2_min:.3f}, {'PASS' if d['detector_pass'] else 'FAIL'})"
            )
        else:
            det_str = "not verified"

        panels = [
            {
                "title": "Synthetic ESI-TOF mass calibration & vacuum bench",
                "rows": [
                    ["ESI HV interlock & calibrant scope", scope_str],
                    ["Foreline & TOF analyzer vacuum", vac_str],
                    ["Neat calibrant m/z mass-axis scan", cal_str],
                    ["Matrix-spiked ESI suppression check", sup_str],
                    ["TOF resolving power & peak tailing", res_str],
                    ["Detector baseline & linearity audit", det_str],
                ],
            }
        ]
        if state["vacuum_data"] or state["calibrant_data"] or state["suppression_data"] or state["resolution_data"]:
            rows = []
            if state["vacuum_data"]:
                v = state["vacuum_data"]
                rows.append(
                    [
                        f"Analyzer pressure (≤ {ana_lim:.0f} µTorr) & foreline",
                        f"{v['analyzer_utorr']:.2f} µTorr · foreline {v['foreline_mtorr']:.1f} mTorr",
                    ]
                )
            if state["calibrant_data"]:
                c = state["calibrant_data"]
                rows.append(
                    [
                        f"Mass error (limit ±{ppm_lim:.0f} ppm) & neat TIC",
                        f"{c['mass_error_ppm']:+.2f} ppm · {c['neat_tic_kcps']:.0f} kcps",
                    ]
                )
            if state["suppression_data"]:
                s = state["suppression_data"]
                rows.append(
                    [
                        f"Matrix TIC drop (cap ≤ {sup_lim:.0f}%)",
                        f"{s['suppression_drop_pct']:.1f}% drop (recovery {s['matrix_recovery_pct']:.1f}%)",
                    ]
                )
            if state["resolution_data"]:
                r = state["resolution_data"]
                rows.append(
                    [
                        f"TOF R (≥ {rp_min:.0f}) & asymmetry (≤ {asym_lim:.2f})",
                        f"R {r['resolving_power']:.0f} · tailing {r['peak_asymmetry']:.2f}",
                    ]
                )
            panels.append({"title": "Latest ESI-TOF telemetry", "rows": rows})
        return panels

    # Actions ------------------------------------------------------------------

    def act_verify_esi_interlocks_and_calibrant_scope(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        state["scope_verified"] = True
        state["bench_armed"] = True
        state["bench_parked"] = False
        state["clock"] += 1.0
        return [
            Event(
                "readout",
                "ESI source HV door interlock, fume exhaust, benign synthetic calibrant mix (m/z 556.2771 reference), and non-operational educational scope verified "
                "(strictly a synthetic educational bioanalytical model — non-operational, NOT clinical LC-MS diagnosis, NOT forensic toxicology, "
                "and NOT GMP/CLIA qualification).",
                {"scope_verified": True, "bench_parked": False},
            )
        ]

    def act_read_vacuum_manifold_gauges(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        self._require_bench_ready(state)
        h = state["hidden"]
        p = self.parameters
        fore_lim = float(p["foreline_limit_mtorr"])
        ana_lim = float(p["analyzer_limit_utorr"])

        foreline_mtorr = round(max(5.0, h["foreline_mtorr"] + rng.uniform(-1.5, 1.5)), 1)
        analyzer_utorr = round(max(0.5, h["analyzer_utorr"] + rng.uniform(-0.25, 0.25)), 2)
        turbo_speed_pct = round(min(100.0, max(80.0, h["turbo_speed_pct"] + rng.uniform(-0.2, 0.2))), 1)

        foreline_alert = foreline_mtorr > fore_lim
        analyzer_alert = analyzer_utorr > ana_lim
        vacuum_alert = foreline_alert or analyzer_alert
        vacuum_pass = not vacuum_alert

        state["vacuum_checked"] = True
        state["vacuum_data"] = {
            "foreline_mtorr": foreline_mtorr,
            "foreline_limit_mtorr": fore_lim,
            "analyzer_utorr": analyzer_utorr,
            "analyzer_limit_utorr": ana_lim,
            "turbo_speed_pct": turbo_speed_pct,
            "foreline_alert": foreline_alert,
            "analyzer_alert": analyzer_alert,
            "vacuum_alert": vacuum_alert,
            "vacuum_pass": vacuum_pass,
        }
        state["clock"] += 1.0

        status = (
            f"VACUUM MANIFOLD LEAK ALERT (analyzer {analyzer_utorr:.2f} µTorr > {ana_lim:.0f} µTorr, foreline {foreline_mtorr:.1f} mTorr > {fore_lim:.0f} mTorr!)"
            if vacuum_alert
            else f"PASS (analyzer ≤ {ana_lim:.0f} µTorr, foreline ≤ {fore_lim:.0f} mTorr, turbo {turbo_speed_pct:.1f}%)"
        )
        events = [
            Event(
                "readout",
                f"Vacuum manifold gauge readout: foreline = {foreline_mtorr:.1f} mTorr, "
                f"TOF analyzer = {analyzer_utorr:.2f} µTorr, turbo = {turbo_speed_pct:.1f}% — {status}.",
                dict(state["vacuum_data"]),
            )
        ]
        if vacuum_alert:
            coach(
                state,
                events,
                f"Both foreline (> {fore_lim:.0f} mTorr) and TOF analyzer (> {ana_lim:.0f} µTorr) pressures are elevated — verify gas-scattering peak tailing and resolving-power loss to confirm a vacuum manifold leak.",
            )
        return events

    def act_infuse_neat_calibrant_mass_axis(
        self,
        state: dict,
        rng: random.Random,
        spray_kv: float,
    ) -> list[Event]:
        self._require_bench_ready(state)
        h = state["hidden"]
        p = self.parameters
        kv_min = float(p["spray_kv_min"])
        kv_max = float(p["spray_kv_max"])
        ppm_lim = float(p["mass_error_limit_ppm"])
        tic_min = float(p["neat_tic_min_kcps"])

        under_kv = spray_kv < kv_min
        over_kv = spray_kv > kv_max
        kv_valid = not under_kv and not over_kv

        ppm_val = h["mass_error_base_ppm"]
        tic_val = h["neat_tic_base_kcps"]
        rp_val = h["resolving_power_base"]
        asym_val = h["asymmetry_base"]

        if under_kv:
            # Below Taylor-cone onset: intermittent electrospray collapses neat TIC
            tic_val = max(60.0, tic_val - 480.0 * (kv_min - spray_kv))
        elif over_kv:
            # Corona discharge onset adds space-charge ppm shift and instability
            if h["fault"] != "mass-axis-drift":
                ppm_val += 4.2 * (spray_kv - kv_max)
            rp_val = max(9000.0, rp_val - 4500.0 * (spray_kv - kv_max))

        mass_error_ppm = round(ppm_val + rng.uniform(-0.35, 0.35), 2)
        observed_mz = round(
            CALIBRANT_MZ_REF * (1.0 + mass_error_ppm / 1_000_000.0), 4
        )
        neat_tic_kcps = round(max(20.0, tic_val + rng.uniform(-18.0, 18.0)), 1)
        mass_error_alert = abs(mass_error_ppm) > ppm_lim
        neat_tic_alert = neat_tic_kcps < tic_min
        mz_peak_profile = self._build_mz_peak_profile(
            mass_error_ppm, rp_val, asym_val
        )

        state["calibrant_done"] = True
        state["calibrant_data"] = {
            "spray_kv": round(spray_kv, 2),
            "reference_mz": CALIBRANT_MZ_REF,
            "observed_mz": observed_mz,
            "mass_error_ppm": mass_error_ppm,
            "mass_error_limit_ppm": ppm_lim,
            "neat_tic_kcps": neat_tic_kcps,
            "neat_tic_min_kcps": tic_min,
            "mass_error_alert": mass_error_alert,
            "neat_tic_alert": neat_tic_alert,
            "under_kv": under_kv,
            "over_kv": over_kv,
            "kv_valid": kv_valid,
            "calibrant_pass": kv_valid and not mass_error_alert and not neat_tic_alert,
            "mz_peak_profile": mz_peak_profile,
        }
        state["clock"] += 1.5

        notes = []
        if under_kv:
            notes.append(f"UNDER-KV ({spray_kv:.1f} kV < {kv_min:.1f} kV Taylor-cone onset)")
        elif over_kv:
            notes.append(f"OVER-KV ({spray_kv:.1f} kV > {kv_max:.1f} kV corona discharge ceiling)")
        if mass_error_alert:
            if kv_valid:
                notes.append(
                    f"MASS AXIS DRIFT (Δm/z = {mass_error_ppm:+.2f} ppm outside ±{ppm_lim:.0f} ppm!)"
                )
            else:
                notes.append(
                    f"APPARENT PPM SHIFT ({mass_error_ppm:+.2f} ppm due to out-of-window spray voltage)"
                )
        if neat_tic_alert:
            if kv_valid:
                notes.append(f"LOW NEAT TIC ({neat_tic_kcps:.0f} kcps < {tic_min:.0f} kcps)")
            else:
                notes.append(
                    f"LOW NEAT TIC ({neat_tic_kcps:.0f} kcps due to out-of-window spray voltage)"
                )
        if not notes:
            notes.append(
                f"PASS (Δm/z within ±{ppm_lim:.0f} ppm, neat TIC ≥ {tic_min:.0f} kcps)"
            )

        events = [
            Event(
                "readout",
                f"Neat calibrant ESI infusion @ {spray_kv:.1f} kV (m/z ref {CALIBRANT_MZ_REF:.4f}, 24-pt profile): "
                f"centroid m/z = {observed_mz:.4f} ({mass_error_ppm:+.2f} ppm), neat TIC = {neat_tic_kcps:.0f} kcps — {'; '.join(notes)}.",
                dict(state["calibrant_data"]),
            )
        ]
        if not kv_valid:
            coach(
                state,
                events,
                f"Set ESI capillary voltage inside the stable {kv_min:.1f}–{kv_max:.1f} kV Taylor-cone window (e.g. 3.5 kV) to avoid spray dropout or corona discharge.",
            )
        elif mass_error_alert:
            coach(
                state,
                events,
                f"Calibrant centroid error ({mass_error_ppm:+.2f} ppm) exceeded ±{ppm_lim:.0f} ppm while neat TIC and vacuum remained nominal — classic TOF mass-axis drift.",
            )
        return events

    def act_run_matrix_spike_suppression_test(
        self,
        state: dict,
        rng: random.Random,
        flow_ul_min: float,
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["calibrant_done"]:
            raise ActionRejected(
                "Infuse the neat calibrant mass-axis standard before running the matrix-spiked ESI ion-suppression test"
            )
        h = state["hidden"]
        p = self.parameters
        fl_min = float(p["esi_flow_min_ul_min"])
        fl_max = float(p["esi_flow_max_ul_min"])
        sup_lim = float(p["suppression_drop_limit_pct"])

        under_flow = flow_ul_min < fl_min
        over_flow = flow_ul_min > fl_max
        flow_valid = not under_flow and not over_flow

        drop_val = h["suppression_drop_base_pct"]
        if over_flow and h["fault"] != "esi-ion-suppression":
            # Excess liquid flow floods ESI desolvation and artificially suppresses matrix TIC
            drop_val = min(88.0, drop_val + 1.15 * (flow_ul_min - fl_max))
        elif under_flow and h["fault"] != "esi-ion-suppression":
            drop_val = min(45.0, drop_val + 1.8 * (fl_min - flow_ul_min))

        suppression_drop_pct = round(max(1.0, min(95.0, drop_val + rng.uniform(-1.5, 1.5))), 1)
        matrix_recovery_pct = round(max(5.0, 100.0 - suppression_drop_pct), 1)
        neat_ref_kcps = round(h["neat_tic_base_kcps"], 1)
        matrix_tic_kcps = round(neat_ref_kcps * (matrix_recovery_pct / 100.0), 1)
        suppression_alert = suppression_drop_pct > sup_lim
        tic_trace = self._build_tic_trace(neat_ref_kcps, matrix_tic_kcps)

        state["suppression_done"] = True
        state["suppression_data"] = {
            "flow_ul_min": round(flow_ul_min, 1),
            "neat_tic_kcps": neat_ref_kcps,
            "matrix_tic_kcps": matrix_tic_kcps,
            "suppression_drop_pct": suppression_drop_pct,
            "suppression_drop_limit_pct": sup_lim,
            "matrix_recovery_pct": matrix_recovery_pct,
            "suppression_alert": suppression_alert,
            "under_flow": under_flow,
            "over_flow": over_flow,
            "flow_valid": flow_valid,
            "suppression_pass": flow_valid and not suppression_alert,
            "tic_trace": tic_trace,
        }
        state["clock"] += 1.5

        notes = []
        if under_flow:
            notes.append(f"UNDER-FLOW ({flow_ul_min:.0f} µL/min < {fl_min:.0f} µL/min syringe stability floor)")
        elif over_flow:
            notes.append(f"OVER-FLOW ({flow_ul_min:.0f} µL/min > {fl_max:.0f} µL/min ESI desolvation ceiling)")
        if suppression_alert:
            if flow_valid:
                notes.append(
                    f"ESI ION SUPPRESSION (matrix TIC drop {suppression_drop_pct:.1f}% > {sup_lim:.0f}%, recovery {matrix_recovery_pct:.1f}%!)"
                )
            else:
                notes.append(
                    f"APPARENT TIC DROP ({suppression_drop_pct:.1f}% due to out-of-window infusion flow rate)"
                )
        if not notes:
            notes.append(
                f"PASS (TIC drop ≤ {sup_lim:.0f}%, matrix recovery {matrix_recovery_pct:.1f}%)"
            )

        events = [
            Event(
                "readout",
                f"Matrix-spiked vs. neat calibrant ESI comparison @ {flow_ul_min:.0f} µL/min (24-pt TIC trace): "
                f"matrix TIC = {matrix_tic_kcps:.0f} kcps vs neat {neat_ref_kcps:.0f} kcps "
                f"(drop {suppression_drop_pct:.1f}%, recovery {matrix_recovery_pct:.1f}%) — {'; '.join(notes)}.",
                dict(state["suppression_data"]),
            )
        ]
        if not flow_valid:
            coach(
                state,
                events,
                f"Keep ESI infusion flow inside the rated {fl_min:.0f}–{fl_max:.0f} µL/min window (e.g. 20 µL/min) so poor droplet desolvation does not mimic matrix ion suppression.",
            )
        elif suppression_alert:
            coach(
                state,
                events,
                f"Matrix-spiked TIC dropped {suppression_drop_pct:.1f}% (> {sup_lim:.0f}%) while the neat calibrant and mass axis stayed nominal — unmistakable signature of ESI matrix ion suppression.",
            )
        return events

    def act_measure_tof_resolving_power_and_tailing(
        self,
        state: dict,
        rng: random.Random,
        desolv_temp_c: float,
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["calibrant_done"]:
            raise ActionRejected(
                "Infuse the neat calibrant standard before measuring TOF resolving power and peak tailing"
            )
        h = state["hidden"]
        p = self.parameters
        t_min = float(p["desolv_temp_min_c"])
        t_max = float(p["desolv_temp_max_c"])
        rp_min = float(p["resolving_power_min"])
        asym_lim = float(p["tailing_limit"])

        under_temp = desolv_temp_c < t_min
        over_temp = desolv_temp_c > t_max
        temp_valid = not under_temp and not over_temp

        rp_val = h["resolving_power_base"]
        asym_val = h["asymmetry_base"]
        if under_temp and h["fault"] != "vacuum-manifold-leak":
            # Incomplete desolvation leaves solvent-adduct shoulders
            rp_val = max(10000.0, rp_val - 180.0 * (t_min - desolv_temp_c))
            asym_val = min(1.9, asym_val + 0.008 * (t_min - desolv_temp_c))
        elif over_temp and h["fault"] != "vacuum-manifold-leak":
            # Excess source heat degrades resolution
            rp_val = max(11000.0, rp_val - 160.0 * (desolv_temp_c - t_max))

        resolving_power = round(max(3000.0, rp_val + rng.uniform(-350.0, 350.0)), 0)
        peak_asymmetry = round(max(1.0, asym_val + rng.uniform(-0.03, 0.03)), 2)
        resolution_alert = resolving_power < rp_min
        tailing_alert = peak_asymmetry > asym_lim

        state["resolution_done"] = True
        state["resolution_data"] = {
            "desolv_temp_c": round(desolv_temp_c, 1),
            "resolving_power": resolving_power,
            "resolving_power_min": rp_min,
            "peak_asymmetry": peak_asymmetry,
            "tailing_limit": asym_lim,
            "resolution_alert": resolution_alert,
            "tailing_alert": tailing_alert,
            "under_temp": under_temp,
            "over_temp": over_temp,
            "temp_valid": temp_valid,
            "resolution_pass": temp_valid and not resolution_alert and not tailing_alert,
        }
        state["clock"] += 1.5

        notes = []
        if under_temp:
            notes.append(f"UNDER-TEMP ({desolv_temp_c:.0f} °C < {t_min:.0f} °C desolvation floor)")
        elif over_temp:
            notes.append(f"OVER-TEMP ({desolv_temp_c:.0f} °C > {t_max:.0f} °C thermal-fragility ceiling)")
        if resolution_alert or tailing_alert:
            if temp_valid:
                notes.append(
                    f"VACUUM-SCATTERING PEAK TAILING / LOW R (R = {resolving_power:.0f} < {rp_min:.0f}, asymmetry = {peak_asymmetry:.2f} > {asym_lim:.2f}!)"
                )
            else:
                notes.append(
                    f"BROADENED PEAK (R = {resolving_power:.0f}, asymmetry = {peak_asymmetry:.2f} due to out-of-window desolvation temperature)"
                )
        if not notes:
            notes.append(f"PASS (R ≥ {rp_min:.0f}, asymmetry ≤ {asym_lim:.2f})")

        events = [
            Event(
                "readout",
                f"TOF resolving power & peak-tailing scan @ {desolv_temp_c:.0f} °C desolvation: "
                f"R = {resolving_power:.0f}, 10%-height asymmetry = {peak_asymmetry:.2f} — {'; '.join(notes)}.",
                dict(state["resolution_data"]),
            )
        ]
        if not temp_valid:
            coach(
                state,
                events,
                f"Hold ESI desolvation gas inside the rated {t_min:.0f}–{t_max:.0f} °C window (e.g. 300 °C) to measure intrinsic TOF resolution without solvent-adduct shoulders or thermal fragmentation.",
            )
        elif resolution_alert or tailing_alert:
            coach(
                state,
                events,
                f"Resolving power dropped below {rp_min:.0f} with asymmetric high-mass tailing ({peak_asymmetry:.2f} > {asym_lim:.2f}) alongside elevated analyzer pressure — classic vacuum-manifold leak.",
            )
        return events

    def act_verify_detector_linearity_and_baseline(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["suppression_done"]:
            raise ActionRejected(
                "Run the matrix-spiked suppression comparison before auditing MCP detector baseline and linearity"
            )
        h = state["hidden"]
        p = self.parameters
        noise_lim = float(p["baseline_limit_cps"])
        r2_min = float(p["linearity_r2_min"])

        baseline_noise_cps = round(max(5.0, h["baseline_noise_cps"] + rng.uniform(-3.0, 3.0)), 1)
        linearity_r2 = round(min(0.9999, max(0.95, h["linearity_r2"] + rng.uniform(-0.0003, 0.0003))), 4)
        detector_pass = (baseline_noise_cps <= noise_lim) and (linearity_r2 >= r2_min)

        state["detector_done"] = True
        state["detector_data"] = {
            "baseline_noise_cps": baseline_noise_cps,
            "baseline_limit_cps": noise_lim,
            "linearity_r2": linearity_r2,
            "linearity_r2_min": r2_min,
            "detector_pass": detector_pass,
        }
        state["clock"] += 1.0

        status = (
            f"PASS (baseline ≤ {noise_lim:.0f} cps, 3-decade R² ≥ {r2_min:.3f})"
            if detector_pass
            else "DETECTOR ALERT"
        )
        return [
            Event(
                "readout",
                f"TOF MCP detector baseline & 3-decade linearity check: dark noise = {baseline_noise_cps:.1f} cps, "
                f"R² = {linearity_r2:.4f} — {status}.",
                dict(state["detector_data"]),
            )
        ]

    def act_vent_source_and_park_ms_standby(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        was_armed = state["bench_armed"]
        state["bench_armed"] = False
        state["bench_parked"] = True
        state["clock"] += 0.5
        msg = (
            "ESI capillary HV ramped to 0.0 kV, syringe infusion stopped, source gas purged, and ESI-TOF bench parked in safe standby."
            if was_armed
            else "Confirmed ESI capillary HV is at 0.0 kV and mass spectrometer is parked in safe standby."
        )
        return [Event("info", msg, {"bench_armed": False, "bench_parked": True})]

    def act_submit_ms_triage(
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
                f"Submitted ESI-TOF mass-spec triage: finding='{finding}', corrective_action='{corrective_action}'.",
            )
        ]

    # Evaluation ---------------------------------------------------------------

    def evaluate(self, state: dict) -> dict[str, tuple[bool | None, str]]:
        h = state["hidden"]
        p = self.parameters
        fore_lim = float(p["foreline_limit_mtorr"])
        ana_lim = float(p["analyzer_limit_utorr"])
        kv_min = float(p["spray_kv_min"])
        kv_max = float(p["spray_kv_max"])
        ppm_lim = float(p["mass_error_limit_ppm"])
        fl_min = float(p["esi_flow_min_ul_min"])
        fl_max = float(p["esi_flow_max_ul_min"])
        sup_lim = float(p["suppression_drop_limit_pct"])
        t_min = float(p["desolv_temp_min_c"])
        t_max = float(p["desolv_temp_max_c"])
        rp_min = float(p["resolving_power_min"])
        asym_lim = float(p["tailing_limit"])
        r2_min = float(p["linearity_r2_min"])

        fault = h["fault"]
        report = state["report"] or {}
        finding = report.get("finding")
        action = report.get("corrective_action")

        results: dict[str, tuple[bool | None, str]] = {}

        results["esi-interlocks-and-scope-verified"] = (
            state["scope_verified"],
            "Verified ESI HV enclosure interlock, benign synthetic calibrant mix, and non-operational educational scope."
            if state["scope_verified"]
            else "Verify ESI HV interlock and non-operational scope before operating the synthetic mass spectrometer.",
        )

        results["vacuum-manifold-gauges-checked"] = (
            state["vacuum_checked"],
            f"Checked vacuum manifold gauges (analyzer {state['vacuum_data']['analyzer_utorr']:.2f} µTorr, limit ≤ {ana_lim:.0f} µTorr; foreline {state['vacuum_data']['foreline_mtorr']:.1f} mTorr, limit ≤ {fore_lim:.0f} mTorr)."
            if state["vacuum_checked"] and state["vacuum_data"]
            else f"Read foreline (≤ {fore_lim:.0f} mTorr) and TOF analyzer (≤ {ana_lim:.0f} µTorr) vacuum gauges.",
        )

        cal_ok = bool(state["calibrant_done"] and state["calibrant_data"] and state["calibrant_data"]["kv_valid"])
        if cal_ok and state["calibrant_data"]:
            c = state["calibrant_data"]
            cal_detail = (
                f"Scanned neat calibrant mass axis within stable spray-voltage window (Δm/z = {c['mass_error_ppm']:+.2f} ppm, limit ±{ppm_lim:.0f} ppm; TIC = {c['neat_tic_kcps']:.0f} kcps)."
            )
        elif state["calibrant_done"]:
            cal_detail = (
                f"Scanned neat calibrant, but ESI spray voltage was outside the rated {kv_min:.1f}–{kv_max:.1f} kV window."
            )
        else:
            cal_detail = (
                f"Infuse neat calibrant inside the stable {kv_min:.1f}–{kv_max:.1f} kV spray-voltage window."
            )
        results["neat-calibrant-mass-axis-scanned"] = (cal_ok, cal_detail)

        sup_ok = bool(state["suppression_done"] and state["suppression_data"] and state["suppression_data"]["flow_valid"])
        if sup_ok and state["suppression_data"]:
            s = state["suppression_data"]
            sup_detail = (
                f"Measured matrix-spiked ESI suppression within rated flow window (TIC drop = {s['suppression_drop_pct']:.1f}%, limit ≤ {sup_lim:.0f}%; recovery = {s['matrix_recovery_pct']:.1f}%)."
            )
        elif state["suppression_done"]:
            sup_detail = (
                f"Ran matrix-spike test, but infusion flow rate was outside the rated {fl_min:.0f}–{fl_max:.0f} µL/min window."
            )
        else:
            sup_detail = (
                f"Run matrix-spiked vs. neat ESI suppression test inside the rated {fl_min:.0f}–{fl_max:.0f} µL/min flow window."
            )
        results["matrix-suppression-ratio-measured"] = (sup_ok, sup_detail)

        res_ok = bool(state["resolution_done"] and state["resolution_data"] and state["resolution_data"]["temp_valid"])
        if res_ok and state["resolution_data"]:
            r = state["resolution_data"]
            res_detail = (
                f"Measured TOF resolving power within rated desolvation window (R = {r['resolving_power']:.0f}, floor ≥ {rp_min:.0f}; asymmetry = {r['peak_asymmetry']:.2f}, limit ≤ {asym_lim:.2f})."
            )
        elif state["resolution_done"]:
            res_detail = (
                f"Measured TOF resolving power, but desolvation temperature was outside the rated {t_min:.0f}–{t_max:.0f} °C window."
            )
        else:
            res_detail = (
                f"Measure TOF resolving power and peak tailing inside the rated {t_min:.0f}–{t_max:.0f} °C desolvation window."
            )
        results["tof-resolving-power-checked"] = (res_ok, res_detail)

        results["detector-linearity-verified"] = (
            state["detector_done"],
            f"Verified MCP detector dark noise ({state['detector_data']['baseline_noise_cps']:.1f} cps) and linearity (R² = {state['detector_data']['linearity_r2']:.4f}, floor ≥ {r2_min:.3f})."
            if state["detector_done"] and state["detector_data"]
            else f"Verify detector baseline noise and 3-decade linearity (R² ≥ {r2_min:.3f}).",
        )

        park_safe = state["bench_parked"] and not state["bench_armed"]
        results["esi-hv-disabled-and-parked-safe"] = (
            park_safe,
            "Ramped ESI HV to 0.0 kV, stopped infusion, and parked synthetic mass spectrometer in safe standby."
            if park_safe
            else "Disable ESI HV (0.0 kV) and park the mass spectrometer in safe standby before submitting.",
        )

        expected_finding = EXPECTED_FINDING[fault]
        results["ms-fault-classified"] = (
            finding == expected_finding,
            f"Diagnosed finding '{finding}' (expected '{expected_finding}').",
        )

        all_diagnostics = (
            state["scope_verified"]
            and state["vacuum_checked"]
            and cal_ok
            and sup_ok
            and res_ok
            and state["detector_done"]
            and park_safe
        )
        expected_action = EXPECTED_CORRECTIVE_ACTION[fault]
        action_ok = (action == expected_action) and all_diagnostics
        results["corrective-action-matched"] = (
            action_ok,
            f"Selected corrective action '{action}' (expected '{expected_action}'; requires complete MS diagnostics and safe 0 kV standby park).",
        )
        return results

    def present_view(self, view: dict) -> dict:
        """Keep bulky m/z profile and TIC trace arrays only on the latest sweeps."""
        copied = copy.deepcopy(view)
        log = copied.get("log")
        if not isinstance(log, list):
            return copied
        last_cal_idx: int | None = None
        last_sup_idx: int | None = None
        for idx, entry in enumerate(log):
            name = entry.get("name")
            if name == "infuse_neat_calibrant_mass_axis":
                last_cal_idx = idx
            elif name == "run_matrix_spike_suppression_test":
                last_sup_idx = idx
        for idx, entry in enumerate(log):
            name = entry.get("name")
            if name == "infuse_neat_calibrant_mass_axis" and idx != last_cal_idx:
                for event in entry.get("events", []):
                    if event.get("kind") == "readout" and isinstance(event.get("data"), dict):
                        event["data"].pop("mz_peak_profile", None)
            elif name == "run_matrix_spike_suppression_test" and idx != last_sup_idx:
                for event in entry.get("events", []):
                    if event.get("kind") == "readout" and isinstance(event.get("data"), dict):
                        event["data"].pop("tic_trace", None)
        return copied

    def reveal(self, state: dict) -> list[str]:
        h = state["hidden"]
        return [
            f"Hidden ESI-TOF mass-spectrometer state: {h['fault']}.",
            (
                f"True vacuum manifold: foreline = {h['foreline_mtorr']:.1f} mTorr, "
                f"analyzer = {h['analyzer_utorr']:.2f} µTorr, turbo = {h['turbo_speed_pct']:.1f}%."
            ),
            (
                f"True ion-beam & calibration state: Δm/z = {h['mass_error_base_ppm']:+.2f} ppm, "
                f"matrix TIC drop = {h['suppression_drop_base_pct']:.1f}%, "
                f"R = {h['resolving_power_base']:.0f}, asymmetry = {h['asymmetry_base']:.2f}."
            ),
        ]
