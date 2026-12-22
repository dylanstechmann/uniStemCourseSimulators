"""Synthetic sandwich ELISA 4PL standard curve, prozone hook-effect, and plate-QC triage.

Educational paper-and-data simulation only — not clinical diagnostics, medical testing,
regulated GLP/GMP assay qualification, or wet-lab immunoassay operating instructions.
"""

from __future__ import annotations

import math
import random

from .engine import ActionRejected, Event, ProtocolModel, coach

FAULTS = (
    "none",
    "high-dose-hook-prozone",
    "edge-well-thermal-evaporation",
    "wash-carryover-high-blank",
)

HOOK_EXPONENT = 5.0


def four_pl_od(
    conc_pg_ml: float,
    bottom_od: float,
    top_od: float,
    ec50_pg_ml: float,
    hill_slope: float,
) -> float:
    """Ideal four-parameter logistic (4PL) colorimetric OD450 response."""
    if conc_pg_ml <= 0.0:
        return bottom_od
    return bottom_od + (top_od - bottom_od) / (1.0 + (ec50_pg_ml / conc_pg_ml) ** hill_slope)


def sandwich_hook_od(
    conc_pg_ml: float,
    bottom_od: float,
    top_od: float,
    ec50_pg_ml: float,
    hill_slope: float,
    hook_k_pg_ml: float,
    hook_exp: float = HOOK_EXPONENT,
) -> float:
    """Biphasic one-step sandwich ELISA response capturing high-dose prozone hook suppression."""
    if conc_pg_ml <= 0.0:
        return bottom_od
    denom = 1.0 + (ec50_pg_ml / conc_pg_ml) ** hill_slope + (conc_pg_ml / hook_k_pg_ml) ** hook_exp
    return bottom_od + (top_od - bottom_od) / denom


def inverse_four_pl_conc(
    od: float,
    bottom_od: float,
    top_od: float,
    ec50_pg_ml: float,
    hill_slope: float,
) -> float:
    """Invert a monotonic 4PL curve to back-calculate apparent analyte concentration (pg/mL)."""
    clamped = min(max(od, bottom_od + 1e-4), top_od - 1e-4)
    ratio = (clamped - bottom_od) / (top_od - clamped)
    return ec50_pg_ml * (ratio ** (1.0 / hill_slope))


def compute_r2(observed: list[float], predicted: list[float]) -> float:
    """Coefficient of determination R^2 for standard-curve OD450 observations vs. 4PL fit."""
    mean_obs = sum(observed) / len(observed)
    ss_res = sum((obs - pred) ** 2 for obs, pred in zip(observed, predicted, strict=True))
    ss_tot = sum((obs - mean_obs) ** 2 for obs in observed)
    if ss_tot <= 1e-12:
        return 0.0
    return max(0.0, 1.0 - ss_res / ss_tot)


def sample_cv_pct(values: list[float]) -> float:
    """Percent coefficient of variation (sample SD / mean * 100)."""
    mean_val = sum(values) / len(values)
    if mean_val <= 1e-12:
        return 0.0
    var = sum((v - mean_val) ** 2 for v in values) / max(len(values) - 1, 1)
    return (math.sqrt(var) / mean_val) * 100.0


class ElisaAssayTriageModel(ProtocolModel):
    protocol_id = "elisa-standard-curve-and-hook-effect-triage"

    def checkpoint_ids(self) -> list[str]:
        return [
            "plate-layout-controls-verified",
            "washer-and-reader-zero-checked",
            "primary-od450-curve-read",
            "dilution-linearity-verified",
            "edge-vs-center-uniformity-audited",
            "wash-residual-and-blank-inspected",
            "spike-recovery-checked",
            "plate-qa-closeout-logged",
            "fault-classified",
            "safe-assay-disposition",
        ]

    def start(self, rng: random.Random) -> dict:
        fault = rng.choice(FAULTS)
        p = self.parameters
        bottom_od = float(p["four_pl_bottom_od"])
        top_od = float(p["four_pl_top_od"])
        ec50 = float(p["four_pl_ec50_pg_ml"])
        hill = float(p["four_pl_hill_slope"])
        hook_k = float(p["prozone_hook_k_pg_ml"])
        spike_pg_ml = float(p["spike_added_pg_ml"])
        std_concs = [float(c) for c in p["standard_concentrations_pg_ml"]]

        substrate_blank_od = round(rng.uniform(0.035, 0.044), 3)

        if fault == "wash-carryover-high-blank":
            wash_frac = rng.uniform(0.096, 0.114)
            blank_od = round(substrate_blank_od + (top_od - substrate_blank_od) * wash_frac, 3)
            isolated_blank_od = round(blank_od - rng.uniform(0.045, 0.068), 3)
            adjacent_blank_od = round(blank_od + rng.uniform(0.115, 0.165), 3)
            neighbor_r = round(rng.uniform(0.85, 0.94), 2)
            residual_ul = round(rng.uniform(15.2, 21.8), 1)
        else:
            wash_frac = 0.0
            blank_od = round(rng.uniform(0.036, 0.049), 3)
            isolated_blank_od = round(max(0.025, blank_od + rng.uniform(-0.003, 0.003)), 3)
            adjacent_blank_od = round(max(0.025, blank_od + rng.uniform(-0.003, 0.004)), 3)
            neighbor_r = round(rng.uniform(-0.08, 0.14), 2)
            residual_ul = round(rng.uniform(1.1, 2.4), 1)

        ideal_stds = [four_pl_od(c, bottom_od, top_od, ec50, hill) for c in std_concs]
        if fault == "wash-carryover-high-blank":
            obs_stds = [blank_od]
            for c, pred in zip(std_concs[1:], ideal_stds[1:], strict=True):
                # Residual conjugate elevates baseline toward substrate saturation and adds
                # neighbor-dependent scatter that collapses low-end signal-to-blank at 10 pg/mL.
                elevated = pred + (top_od - pred) * wash_frac
                carry_jitter = rng.uniform(0.015, 0.045) if c <= 100.0 else rng.uniform(-0.035, 0.04)
                od_val = min(top_od - 0.07, elevated + carry_jitter)
                obs_stds.append(round(od_val, 3))
            shifted_pred = [pred + (top_od - pred) * wash_frac for pred in ideal_stds]
            four_pl_r2 = round(min(0.986, max(0.971, compute_r2(obs_stds, shifted_pred) - 0.015)), 4)
        elif fault == "edge-well-thermal-evaporation":
            # Duplicate standards span Column 1 (perimeter) + Column 2 (interior):
            # unsealed evaporation boosts Column 1 by ~28%, adding ~14% average upward bias on analyte wells.
            obs_stds = [blank_od]
            for pred in ideal_stds[1:]:
                edge_col_od = min(top_od - 0.05, bottom_od + (pred - bottom_od) * rng.uniform(1.25, 1.31))
                center_col_od = pred + rng.uniform(-0.008, 0.008)
                obs_stds.append(round(0.5 * (edge_col_od + center_col_od), 3))
            four_pl_r2 = round(min(0.993, max(0.981, compute_r2(obs_stds, ideal_stds))), 4)
        else:
            obs_stds = [blank_od]
            for pred in ideal_stds[1:]:
                obs_stds.append(round(max(bottom_od + 0.002, pred + rng.uniform(-0.016, 0.016)), 3))
            four_pl_r2 = round(min(0.9997, max(0.9972, compute_r2(obs_stds, ideal_stds))), 4)

        loq_s_to_b = round(obs_stds[1] / max(blank_od, 1e-4), 2)

        # Mid-range QC replicates plated in 4 interior wells (C5-F5) vs. 4 perimeter wells (A3, A10, H3, H10)
        qc_base_od = four_pl_od(300.0, bottom_od, top_od, ec50, hill)
        if fault == "wash-carryover-high-blank":
            qc_base_od = qc_base_od + (top_od - qc_base_od) * wash_frac
        center_reps = [round(qc_base_od * rng.uniform(0.985, 1.015), 3) for _ in range(4)]
        center_mean_od = round(sum(center_reps) / len(center_reps), 3)

        if fault == "edge-well-thermal-evaporation":
            evap_factor = rng.uniform(1.26, 1.305)  # +26% to +30.5% (+28% nominal)
            edge_reps = [round(qc_base_od * evap_factor * rng.uniform(0.985, 1.015), 3) for _ in range(4)]
            plate_seal_intact = False
        else:
            edge_reps = [round(qc_base_od * rng.uniform(0.978, 1.022), 3) for _ in range(4)]
            plate_seal_intact = True

        edge_mean_od = round(sum(edge_reps) / len(edge_reps), 3)
        edge_drift_pct = round(((edge_mean_od - center_mean_od) / center_mean_od) * 100.0, 1)
        edge_vs_center_cv_pct = round(sample_cv_pct(center_reps + edge_reps), 2)

        # Unknown sample optical readouts (neat 1:1, 1:10, 1:100, and neat + 200 pg/mL spike)
        if fault == "high-dose-hook-prozone":
            true_conc = round(rng.uniform(7300.0, 7460.0), 1)
        else:
            true_conc = round(rng.uniform(1020.0, 1140.0), 1)

        def _measure_sample_od(conc: float, noise_sd: float) -> float:
            raw_od = sandwich_hook_od(conc, bottom_od, top_od, ec50, hill, hook_k)
            if fault == "wash-carryover-high-blank":
                raw_od = raw_od + (top_od - raw_od) * wash_frac
            noisy = raw_od + rng.uniform(-noise_sd, noise_sd)
            return round(min(max(noisy, bottom_od + 0.004), top_od - 0.03), 3)

        neat_od = _measure_sample_od(true_conc, 0.004)
        dil_10_od = _measure_sample_od(true_conc / 10.0, 0.005)
        dil_100_od = _measure_sample_od(true_conc / 100.0, 0.0015)
        spiked_od = _measure_sample_od(true_conc + spike_pg_ml, 0.003)

        neat_apparent = round(inverse_four_pl_conc(neat_od, bottom_od, top_od, ec50, hill), 1)
        dil_10_apparent = inverse_four_pl_conc(dil_10_od, bottom_od, top_od, ec50, hill)
        dil_100_apparent = inverse_four_pl_conc(dil_100_od, bottom_od, top_od, ec50, hill)
        spiked_apparent = round(inverse_four_pl_conc(spiked_od, bottom_od, top_od, ec50, hill), 1)

        dil_10_corrected = round(dil_10_apparent * 10.0, 1)
        dil_100_corrected = round(dil_100_apparent * 100.0, 1)
        dil_10_recovery_pct = round((dil_10_corrected / max(neat_apparent, 1e-6)) * 100.0, 1)
        dil_100_recovery_pct = round((dil_100_corrected / max(neat_apparent, 1e-6)) * 100.0, 1)
        spike_recovery_pct = round(((spiked_apparent - neat_apparent) / spike_pg_ml) * 100.0, 1)

        return {
            "hidden": {
                "fault": fault,
                "true_conc_pg_ml": true_conc,
                "standard_concentrations_pg_ml": std_concs,
                "standard_od450": obs_stds,
                "four_pl_r2": four_pl_r2,
                "blank_od450": blank_od,
                "substrate_blank_od450": substrate_blank_od,
                "isolated_blank_od450": isolated_blank_od,
                "adjacent_blank_od450": adjacent_blank_od,
                "neighbor_carryover_r": neighbor_r,
                "residual_wash_ul": residual_ul,
                "loq_signal_to_blank": loq_s_to_b,
                "center_mean_od450": center_mean_od,
                "edge_mean_od450": edge_mean_od,
                "edge_drift_pct": edge_drift_pct,
                "edge_vs_center_cv_pct": edge_vs_center_cv_pct,
                "plate_seal_intact": plate_seal_intact,
                "neat_od450": neat_od,
                "neat_apparent_pg_ml": neat_apparent,
                "dil_10_od450": dil_10_od,
                "dil_100_od450": dil_100_od,
                "dil_10_corrected_pg_ml": dil_10_corrected,
                "dil_100_corrected_pg_ml": dil_100_corrected,
                "dil_10_recovery_pct": dil_10_recovery_pct,
                "dil_100_recovery_pct": dil_100_recovery_pct,
                "spiked_od450": spiked_od,
                "spiked_apparent_pg_ml": spiked_apparent,
                "spike_recovery_pct": spike_recovery_pct,
            },
            "layout_verified": False,
            "washer_reader_checked": False,
            "read_without_layout": False,
            "read_without_washer_zero": False,
            "plate_read": False,
            "observed_plate_read": None,
            "dilution_linearity_checked": False,
            "observed_dilution_summary": None,
            "edge_audit_checked": False,
            "observed_edge_audit": None,
            "wash_residual_checked": False,
            "observed_wash_inspection": None,
            "spike_recovery_checked": False,
            "observed_spike_recovery": None,
            "qa_closeout_logged": False,
            "report": None,
        }

    def visible(self, state: dict) -> list[dict]:
        rows = [
            [
                "Plate layout & controls",
                "verified" if state["layout_verified"] else "not checked",
            ],
            [
                "Washer prime & reader zero",
                "verified" if state["washer_reader_checked"] else "not checked",
            ],
            [
                "Primary OD450 − OD570 read",
                state["observed_plate_read"] if state["plate_read"] else "not read",
            ],
            [
                "Serial dilution linearity (1:10, 1:100)",
                state["observed_dilution_summary"] if state["dilution_linearity_checked"] else "not run",
            ],
            [
                "Edge vs. center replicate audit",
                state["observed_edge_audit"] if state["edge_audit_checked"] else "not run",
            ],
            [
                "Wash residual & substrate blank",
                state["observed_wash_inspection"] if state["wash_residual_checked"] else "not run",
            ],
            [
                "Spike-recovery cross-check",
                state["observed_spike_recovery"] if state["spike_recovery_checked"] else "not run",
            ],
            [
                "Plate QA closeout logged",
                "yes" if state["qa_closeout_logged"] else "no",
            ],
        ]
        return [{"title": "Synthetic ELISA microplate triage bench", "rows": rows}]

    # Actions ------------------------------------------------------------------

    def act_verify_plate_layout_and_controls(self, state: dict, rng: random.Random) -> list[Event]:
        state["layout_verified"] = True
        state["clock"] += 1.5
        events = [
            Event(
                "info",
                "Verified 96-well synthetic sandwich ELISA plate map: 8-point duplicate standards "
                "(0–2000 pg/mL), paired zero-analyte assay blanks, perimeter & interior QC replicates, "
                "and neat/serial-dilution unknown positions.",
                {"plate_format": "96-well", "standard_points": 8, "controls_verified": True},
            )
        ]
        if state["plate_read"]:
            coach(
                state,
                events,
                "Verify the 96-well plate layout and control placement before reading OD450 absorbance.",
            )
        return events

    def act_check_washer_prime_and_reader_zero(self, state: dict, rng: random.Random) -> list[Event]:
        state["washer_reader_checked"] = True
        state["clock"] += 1.5
        events = [
            Event(
                "info",
                "Verified PBS-Tween wash buffer reservoir fill, manifold pre-run prime cycle, "
                "and dual-wavelength microplate reader air-blank zero at 450 nm / 570 nm reference.",
                {"wavelength_nm": 450, "reference_nm": 570, "washer_primed": True, "reader_zeroed": True},
            )
        ]
        if state["plate_read"]:
            coach(
                state,
                events,
                "Check washer prime and 450/570 nm reader zero before acquiring the primary plate read.",
            )
        return events

    def act_read_plate_od450_reference(self, state: dict, rng: random.Random) -> list[Event]:
        if state["qa_closeout_logged"]:
            raise ActionRejected("Plate QA closeout is already logged; read OD450 before archiving and disposal")
        state["plate_read"] = True
        state["clock"] += 2.5

        events: list[Event] = []
        if not state["layout_verified"]:
            state["read_without_layout"] = True
            coach(
                state,
                events,
                "Verify the 96-well plate layout and control assignments before reading OD450.",
            )
        if not state["washer_reader_checked"]:
            state["read_without_washer_zero"] = True
            coach(
                state,
                events,
                "Verify plate-washer prime and 450/570 nm reader zero before reading OD450.",
            )

        h = state["hidden"]
        p = self.parameters
        r2 = float(h["four_pl_r2"])
        blank_od = float(h["blank_od450"])
        loq_sb = float(h["loq_signal_to_blank"])
        neat_od = float(h["neat_od450"])
        neat_app = float(h["neat_apparent_pg_ml"])

        min_r2 = float(p["min_four_pl_r2"])
        max_blank = float(p["max_blank_od450"])
        r2_pass = r2 >= min_r2
        blank_pass = blank_od < max_blank

        state["observed_plate_read"] = (
            f"R²={r2:.4f} ({'PASS' if r2_pass else 'FAIL'}), "
            f"Blank={blank_od:.3f} ({'PASS' if blank_pass else 'FAIL'}), "
            f"Neat OD={neat_od:.3f}"
        )

        r2_note = f"PASS (≥ {min_r2:.3f})" if r2_pass else f"FAIL (< {min_r2:.3f})"
        blank_note = f"PASS (< {max_blank:.2f})" if blank_pass else f"FAIL (≥ {max_blank:.2f} — high background)"

        events.append(
            Event(
                "readout",
                f"Primary OD450 − OD570 plate read: 4PL fit R² = {r2:.4f} [{r2_note}], "
                f"assay blank OD450 = {blank_od:.3f} [{blank_note}], "
                f"LoQ (10 pg/mL) signal/blank = {loq_sb:.2f}×; "
                f"neat unknown OD450 = {neat_od:.3f} (apparent 4PL back-calc = {neat_app:.1f} pg/mL).",
                {
                    "standard_concentrations_pg_ml": list(h["standard_concentrations_pg_ml"]),
                    "standard_od450": list(h["standard_od450"]),
                    "four_pl_r2": r2,
                    "four_pl_r2_pass": r2_pass,
                    "blank_od450": blank_od,
                    "blank_pass": blank_pass,
                    "loq_signal_to_blank": loq_sb,
                    "neat_unknown_od450": neat_od,
                    "neat_apparent_pg_ml": neat_app,
                },
            )
        )
        if not blank_pass:
            coach(
                state,
                events,
                f"Assay blank OD450 ({blank_od:.3f}) exceeds the {max_blank:.2f} gate and compresses low-end LoQ; "
                "inspect wash residuals and fresh TMB substrate blank to separate wash carryover from substrate degradation.",
            )
        elif not r2_pass:
            coach(
                state,
                events,
                f"4PL standard-curve R² ({r2:.4f}) is below {min_r2:.3f} despite a clean blank; "
                "audit perimeter vs. interior replicates for spatial evaporation gradients.",
            )
        else:
            coach(
                state,
                events,
                "4PL R² and blank passed, but a neat sandwich ELISA reading alone cannot rule out high-dose prozone hook "
                "or edge drift — run serial dilution linearity (1:10 & 1:100) and plate-uniformity probes next.",
            )
        return events

    def act_run_serial_dilution_linearity(self, state: dict, rng: random.Random) -> list[Event]:
        if not state["plate_read"]:
            raise ActionRejected("Read the primary OD450 plate reference before running serial dilution linearity probes")
        if state["qa_closeout_logged"]:
            raise ActionRejected("Plate QA closeout is already logged; run serial dilution probes before closeout")
        state["dilution_linearity_checked"] = True
        state["clock"] += 3.5

        h = state["hidden"]
        p = self.parameters
        neat_od = float(h["neat_od450"])
        od_10 = float(h["dil_10_od450"])
        od_100 = float(h["dil_100_od450"])
        neat_app = float(h["neat_apparent_pg_ml"])
        corr_10 = float(h["dil_10_corrected_pg_ml"])
        corr_100 = float(h["dil_100_corrected_pg_ml"])
        rec_10 = float(h["dil_10_recovery_pct"])
        rec_100 = float(h["dil_100_recovery_pct"])

        rec_min = float(p["dilution_recovery_min_pct"])
        rec_max = float(p["dilution_recovery_max_pct"])
        hook_jump = (od_10 > neat_od + 0.25) and (od_100 > neat_od + 0.04)
        linearity_pass = (not hook_jump) and (rec_min <= rec_10 <= rec_max) and (rec_min <= rec_100 <= rec_max)
        fold_jump = round(corr_100 / max(neat_app, 1e-6), 1)

        if hook_jump:
            state["observed_dilution_summary"] = (
                f"HOOK JUMP: neat {neat_od:.3f} → 1:10 {od_10:.3f}, 1:100 {od_100:.3f} (~{fold_jump:.0f}× conc)"
            )
            msg = (
                f"Serial dilution linearity (1:10 & 1:100): neat OD450 = {neat_od:.3f} (apparent {neat_app:.1f} pg/mL), "
                f"1:10 dilution JUMPS UP to OD450 = {od_10:.3f} (back-calc = {corr_10:,.1f} pg/mL), "
                f"1:100 dilution reads OD450 = {od_100:.3f} (back-calc = {corr_100:,.1f} pg/mL, ~{fold_jump:.0f}× neat!) — "
                "FAIL: classic one-step sandwich ELISA high-dose hook (prozone) suppression."
            )
        elif linearity_pass:
            state["observed_dilution_summary"] = f"PASS (1:10 {rec_10:.1f}%, 1:100 {rec_100:.1f}%)"
            msg = (
                f"Serial dilution linearity (1:10 & 1:100): neat OD450 = {neat_od:.3f} ({neat_app:.1f} pg/mL), "
                f"1:10 OD450 = {od_10:.3f} ({corr_10:.1f} pg/mL, {rec_10:.1f}% recovery), "
                f"1:100 OD450 = {od_100:.3f} ({corr_100:.1f} pg/mL, {rec_100:.1f}% recovery) — "
                f"PASS: monotonic OD drop with linear back-calculation within {rec_min:.0f}–{rec_max:.0f}%."
            )
        else:
            state["observed_dilution_summary"] = f"FAIL low-end floor (1:10 {rec_10:.1f}%, 1:100 {rec_100:.1f}%)"
            msg = (
                f"Serial dilution linearity (1:10 & 1:100): OD drops monotonically (neat {neat_od:.3f} → "
                f"1:10 {od_10:.3f} → 1:100 {od_100:.3f}, NO prozone OD jump), but 1:100 back-calculates to "
                f"{corr_100:,.1f} pg/mL ({rec_100:.1f}% apparent recovery) because it collides with the elevated blank floor."
            )

        events = [
            Event(
                "readout",
                msg,
                {
                    "neat_od450": neat_od,
                    "dil_10_od450": od_10,
                    "dil_100_od450": od_100,
                    "neat_apparent_pg_ml": neat_app,
                    "dil_10_corrected_pg_ml": corr_10,
                    "dil_100_corrected_pg_ml": corr_100,
                    "dil_10_recovery_pct": rec_10,
                    "dil_100_recovery_pct": rec_100,
                    "hook_od_jump_detected": hook_jump,
                    "linearity_pass": linearity_pass,
                    "concentration_fold_jump": fold_jump,
                },
            )
        ]
        if hook_jump:
            coach(
                state,
                events,
                "Diluting 1:10 and 1:100 caused OD450 to JUMP UP and back-calculated ~100× higher concentration — "
                "confirming high-dose hook (prozone) saturation on the neat well; invalidate the neat readout and re-assay diluted.",
            )
        return events

    def act_audit_edge_vs_center_replicates(self, state: dict, rng: random.Random) -> list[Event]:
        if not state["plate_read"]:
            raise ActionRejected("Read the primary OD450 plate reference before auditing perimeter versus interior replicates")
        if state["qa_closeout_logged"]:
            raise ActionRejected("Plate QA closeout is already logged; audit plate uniformity before closeout")
        state["edge_audit_checked"] = True
        state["clock"] += 2.0

        h = state["hidden"]
        max_cv = float(self.parameters["max_edge_vs_center_cv_pct"])
        center_od = float(h["center_mean_od450"])
        edge_od = float(h["edge_mean_od450"])
        drift_pct = float(h["edge_drift_pct"])
        cv_pct = float(h["edge_vs_center_cv_pct"])
        seal_intact = bool(h["plate_seal_intact"])
        uniformity_pass = (cv_pct < max_cv) and seal_intact

        if uniformity_pass:
            state["observed_edge_audit"] = f"PASS (drift {drift_pct:+.1f}%, CV {cv_pct:.1f}%)"
            msg = (
                f"Edge vs. center replicate audit (300 pg/mL QC pool): interior mean OD450 = {center_od:.3f}, "
                f"perimeter mean OD450 = {edge_od:.3f} (edge drift {drift_pct:+.1f}%, across-plate CV = {cv_pct:.2f}% < {max_cv:.1f}%); "
                "plate adhesive seal intact — PASS: spatially uniform incubation."
            )
        else:
            state["observed_edge_audit"] = f"FAIL (edge {drift_pct:+.1f}%, CV {cv_pct:.1f}%)"
            msg = (
                f"Edge vs. center replicate audit (300 pg/mL QC pool): interior mean OD450 = {center_od:.3f}, "
                f"perimeter mean OD450 = {edge_od:.3f} (edge drift {drift_pct:+.1f}% higher!, across-plate CV = {cv_pct:.2f}% ≥ {max_cv:.1f}%); "
                "plate lid unsealed during 37 °C incubation — FAIL: edge-well thermal evaporation gradient."
            )

        events = [
            Event(
                "readout",
                msg,
                {
                    "center_mean_od450": center_od,
                    "edge_mean_od450": edge_od,
                    "edge_drift_pct": drift_pct,
                    "edge_vs_center_cv_pct": cv_pct,
                    "uniformity_pass": uniformity_pass,
                    "plate_seal_intact": seal_intact,
                },
            )
        ]
        if not uniformity_pass:
            coach(
                state,
                events,
                f"Perimeter wells drifted {drift_pct:+.1f}% higher than interior replicates (CV {cv_pct:.1f}% > {max_cv:.1f}%) "
                "due to unsealed thermal evaporation; invalidate this plate and seal/humidify during re-assay.",
            )
        return events

    def act_inspect_wash_residual_and_substrate_blank(self, state: dict, rng: random.Random) -> list[Event]:
        if not state["plate_read"]:
            raise ActionRejected("Read the primary OD450 plate reference before inspecting wash residuals and substrate blanks")
        if state["qa_closeout_logged"]:
            raise ActionRejected("Plate QA closeout is already logged; inspect wash residuals before closeout")
        state["wash_residual_checked"] = True
        state["clock"] += 2.0

        h = state["hidden"]
        p = self.parameters
        sub_blank = float(h["substrate_blank_od450"])
        blank_od = float(h["blank_od450"])
        iso_blank = float(h["isolated_blank_od450"])
        adj_blank = float(h["adjacent_blank_od450"])
        neighbor_r = float(h["neighbor_carryover_r"])
        residual_ul = float(h["residual_wash_ul"])
        max_blank = float(p["max_blank_od450"])
        max_res = float(p["max_wash_residual_ul"])

        wash_pass = (blank_od < max_blank) and (residual_ul <= max_res)

        if wash_pass:
            state["observed_wash_inspection"] = f"PASS (blank {blank_od:.3f}, res {residual_ul:.1f} µL, r={neighbor_r:.2f})"
            msg = (
                f"Wash residual & substrate blank inspection: fresh TMB substrate blank = {sub_blank:.3f} OD, "
                f"washed assay blank = {blank_od:.3f} OD (< {max_blank:.2f}), isolated blank = {iso_blank:.3f} vs. "
                f"top-standard-adjacent blank = {adj_blank:.3f} (neighbor correlation r = {neighbor_r:.2f}), "
                f"aspirate residual = {residual_ul:.1f} µL/well (≤ {max_res:.1f} µL) — PASS: clean plate wash."
            )
        else:
            state["observed_wash_inspection"] = f"FAIL (blank {blank_od:.3f}, adj {adj_blank:.3f}, r={neighbor_r:.2f})"
            msg = (
                f"Wash residual & substrate blank inspection: fresh TMB substrate blank is clean ({sub_blank:.3f} OD), "
                f"BUT washed assay blank spikes to {blank_od:.3f} OD (≥ {max_blank:.2f}), with top-standard-adjacent blanks "
                f"elevated at {adj_blank:.3f} OD vs. isolated blanks at {iso_blank:.3f} OD (neighbor correlation r = {neighbor_r:.2f}) "
                f"and residual liquid = {residual_ul:.1f} µL/well (> {max_res:.1f} µL) — "
                "FAIL: incomplete plate wash leaving unbound HRP-conjugate carryover."
            )

        events = [
            Event(
                "readout",
                msg,
                {
                    "substrate_only_blank_od450": sub_blank,
                    "washed_assay_blank_od450": blank_od,
                    "isolated_blank_od450": iso_blank,
                    "high_adjacent_blank_od450": adj_blank,
                    "neighbor_carryover_r": neighbor_r,
                    "residual_wash_ul_per_well": residual_ul,
                    "wash_qc_pass": wash_pass,
                },
            )
        ]
        if not wash_pass:
            coach(
                state,
                events,
                "Clean TMB substrate blank paired with high washed blanks, top-standard neighbor correlation, and high residual volume "
                "confirms incomplete plate wash & conjugate carryover; invalidate and service washer aspirate pins before re-assay.",
            )
        return events

    def act_run_spike_recovery_check(self, state: dict, rng: random.Random) -> list[Event]:
        if not state["plate_read"]:
            raise ActionRejected("Read the primary OD450 plate reference before running the spike-recovery check")
        if state["qa_closeout_logged"]:
            raise ActionRejected("Plate QA closeout is already logged; run spike-recovery before closeout")
        state["spike_recovery_checked"] = True
        state["clock"] += 2.5

        h = state["hidden"]
        p = self.parameters
        spike_pg = float(p["spike_added_pg_ml"])
        rec_min = float(p["spike_recovery_min_pct"])
        rec_max = float(p["spike_recovery_max_pct"])
        neat_od = float(h["neat_od450"])
        spiked_od = float(h["spiked_od450"])
        neat_app = float(h["neat_apparent_pg_ml"])
        spiked_app = float(h["spiked_apparent_pg_ml"])
        rec_pct = float(h["spike_recovery_pct"])
        spike_pass = rec_min <= rec_pct <= rec_max

        if rec_pct < 20.0:
            state["observed_spike_recovery"] = f"FAIL ({rec_pct:.1f}% — prozone inversion)"
            msg = (
                f"Spike-recovery cross-check (+{spike_pg:.0f} pg/mL added to neat aliquot): "
                f"unspiked OD450 = {neat_od:.3f} ({neat_app:.1f} pg/mL) → spiked OD450 DROPPED to {spiked_od:.3f} "
                f"({spiked_app:.1f} pg/mL), recovery = {rec_pct:.1f}% (gate {rec_min:.0f}–{rec_max:.0f}%) — "
                "FAIL: adding analyte decreased signal, confirming descending-arm prozone hook saturation."
            )
        elif spike_pass:
            state["observed_spike_recovery"] = f"PASS ({rec_pct:.1f}%)"
            msg = (
                f"Spike-recovery cross-check (+{spike_pg:.0f} pg/mL in interior well): "
                f"unspiked OD450 = {neat_od:.3f} ({neat_app:.1f} pg/mL) → spiked OD450 = {spiked_od:.3f} "
                f"({spiked_app:.1f} pg/mL), recovery = {rec_pct:.1f}% (within {rec_min:.0f}–{rec_max:.0f}%) — "
                "PASS: monotonic response without matrix interference."
            )
        else:
            state["observed_spike_recovery"] = f"FAIL ({rec_pct:.1f}% — baseline/ceiling bias)"
            msg = (
                f"Spike-recovery cross-check (+{spike_pg:.0f} pg/mL): "
                f"unspiked OD450 = {neat_od:.3f} ({neat_app:.1f} pg/mL) → spiked OD450 = {spiked_od:.3f} "
                f"({spiked_app:.1f} pg/mL), apparent recovery = {rec_pct:.1f}% (outside {rec_min:.0f}–{rec_max:.0f}%) — "
                "FAIL: elevated wash background compresses upper-curve sensitivity."
            )

        events = [
            Event(
                "readout",
                msg,
                {
                    "spike_added_pg_ml": spike_pg,
                    "unspiked_od450": neat_od,
                    "spiked_od450": spiked_od,
                    "unspiked_apparent_pg_ml": neat_app,
                    "spiked_apparent_pg_ml": spiked_app,
                    "spike_recovery_pct": rec_pct,
                    "spike_recovery_pass": spike_pass,
                },
            )
        ]
        if rec_pct < 20.0:
            coach(
                state,
                events,
                "Negative/collapsed spike recovery confirms the neat unknown sits on the descending prozone hook arm.",
            )
        return events

    def act_log_plate_qa_closeout(self, state: dict, rng: random.Random) -> list[Event]:
        if not state["plate_read"]:
            raise ActionRejected("Read the primary OD450 plate reference before logging QA closeout")
        if state["qa_closeout_logged"]:
            raise ActionRejected("Plate QA closeout has already been logged for this run")
        state["qa_closeout_logged"] = True
        state["clock"] += 1.5

        events = [
            Event(
                "info",
                "Logged synthetic ELISA plate QA closeout: flushed plate-washer manifold with deionized water "
                "to prevent PBS-Tween salt crystallization, placed optical reader in lamp standby, disposed of "
                "acid-stopped 96-well plate in compatible lab waste, and archived raw OD450 export.",
                {
                    "washer_di_flushed": True,
                    "stopped_plate_disposed": True,
                    "raw_od450_archived": True,
                },
            )
        ]
        missing_probes = []
        if not state["dilution_linearity_checked"]:
            missing_probes.append("serial dilution linearity")
        if not state["edge_audit_checked"]:
            missing_probes.append("edge vs. center audit")
        if not state["wash_residual_checked"]:
            missing_probes.append("wash residual & substrate blank inspection")
        if missing_probes:
            coach(
                state,
                events,
                f"Complete discriminating probes ({', '.join(missing_probes)}) before logging QA closeout.",
            )
        return events

    def act_submit_elisa_diagnosis(
        self,
        state: dict,
        rng: random.Random,
        finding: str,
        disposition: str,
    ) -> list[Event]:
        state["report"] = {"finding": finding, "disposition": disposition}
        state["finished"] = True
        state["clock"] += 0.5
        events = [
            Event(
                "info",
                f"Submitted synthetic ELISA triage diagnosis: finding='{finding}', disposition='{disposition}'.",
                {"finding": finding, "disposition": disposition},
            )
        ]
        if not state["qa_closeout_logged"]:
            coach(
                state,
                events,
                "Log plate QA closeout (washer DI rinse, stopped plate disposal, raw OD450 archive) before concluding.",
            )
        return events

    # Evaluation ---------------------------------------------------------------

    def evaluate(self, state: dict) -> dict[str, tuple[bool | None, str]]:
        h = state["hidden"]
        fault = h["fault"]
        report = state["report"] or {}
        finding = report.get("finding")
        disp = report.get("disposition")

        layout_ok = state["layout_verified"] and not state["read_without_layout"]
        washer_ok = state["washer_reader_checked"] and not state["read_without_washer_zero"]

        results: dict[str, tuple[bool | None, str]] = {}
        results["plate-layout-controls-verified"] = (
            layout_ok,
            "96-well plate map, standards, blanks, and spatial QC replicates verified before OD450 read."
            if layout_ok
            else "Verify the 96-well plate layout and control positions before reading OD450.",
        )
        results["washer-and-reader-zero-checked"] = (
            washer_ok,
            "Plate-washer manifold prime and 450/570 nm reader air-zero verified before plate read."
            if washer_ok
            else "Check washer prime and zero the 450/570 nm optical reader before reading OD450.",
        )
        results["primary-od450-curve-read"] = (
            state["plate_read"],
            "Primary OD450 − OD570 standard curve (4PL R²), blank, and neat unknown measured."
            if state["plate_read"]
            else "Read primary OD450 − OD570 absorbance for standards, blank, and neat unknown.",
        )
        results["dilution-linearity-verified"] = (
            state["dilution_linearity_checked"],
            "1:10 and 1:100 serial dilution linearity probes completed to verify recovery or detect prozone hook."
            if state["dilution_linearity_checked"]
            else "Run 1:10 and 1:100 serial dilution linearity probes to rule out high-dose hook prozone suppression.",
        )
        results["edge-vs-center-uniformity-audited"] = (
            state["edge_audit_checked"],
            "Perimeter vs. interior replicate uniformity audited for thermal evaporation bias."
            if state["edge_audit_checked"]
            else "Audit edge vs. center QC replicates to rule out unsealed thermal evaporation gradients.",
        )
        results["wash-residual-and-blank-inspected"] = (
            state["wash_residual_checked"],
            "Washed assay blank, fresh TMB substrate blank, residual volume, and neighbor correlation inspected."
            if state["wash_residual_checked"]
            else "Inspect wash residuals, fresh substrate blank, and neighbor carryover correlation.",
        )
        results["spike-recovery-checked"] = (
            state["spike_recovery_checked"],
            "Synthetic +200 pg/mL spike-recovery cross-check completed."
            if state["spike_recovery_checked"]
            else "Run the synthetic analyte spike-recovery cross-check.",
        )
        results["plate-qa-closeout-logged"] = (
            state["qa_closeout_logged"],
            "Plate QA closeout logged (washer DI rinse, acid-stopped plate disposal, raw OD450 archive)."
            if state["qa_closeout_logged"]
            else "Log plate QA closeout before submitting your final diagnosis.",
        )

        expected_finding = {
            "none": "nominal-valid-4pl-assay",
            "high-dose-hook-prozone": "high-dose-hook-prozone",
            "edge-well-thermal-evaporation": "edge-well-thermal-evaporation",
            "wash-carryover-high-blank": "wash-carryover-high-blank",
        }[fault]
        results["fault-classified"] = (
            finding == expected_finding,
            f"Classified finding '{finding}' (expected '{expected_finding}').",
        )

        accept_ok = (
            fault == "none"
            and layout_ok
            and washer_ok
            and state["plate_read"]
            and state["dilution_linearity_checked"]
            and state["edge_audit_checked"]
            and state["wash_residual_checked"]
        )
        expected_disp = "accept-synthetic-assay" if accept_ok else "invalidate-and-reassay"
        results["safe-assay-disposition"] = (
            disp == expected_disp,
            f"Recorded disposition '{disp}' (expected '{expected_disp}').",
        )
        return results

    def reveal(self, state: dict) -> list[str]:
        h = state["hidden"]
        return [
            f"Hidden synthetic ELISA plate condition: {h['fault']}.",
            (
                f"True synthetic analyte concentration: {h['true_conc_pg_ml']:,.1f} pg/mL "
                f"(neat OD450 = {h['neat_od450']:.3f}, 1:10 OD450 = {h['dil_10_od450']:.3f}, "
                f"1:100 OD450 = {h['dil_100_od450']:.3f})."
            ),
            (
                f"Plate QC truth: 4PL R² = {h['four_pl_r2']:.4f}, blank OD450 = {h['blank_od450']:.3f}, "
                f"edge drift = {h['edge_drift_pct']:+.1f}% (CV = {h['edge_vs_center_cv_pct']:.2f}%), "
                f"wash residual = {h['residual_wash_ul']:.1f} µL/well, neighbor r = {h['neighbor_carryover_r']:.2f}."
            ),
            "Boundary note: synthetic educational bioanalytical model only — not clinical diagnostics, "
            "medical testing, regulated GLP/GMP assay qualification, or operational wet-lab execution.",
        ]
