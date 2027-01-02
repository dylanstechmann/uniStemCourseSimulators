"""Synthetic CRISPR RNP electroporation, editing efficiency & viability triage."""

from __future__ import annotations

import math
import random

from .engine import ActionRejected, Event, ProtocolModel, coach

FAULTS = (
    "degraded-guide-rna",
    "excess-rnp-over-electroporation",
    "delayed-rnp-assembly",
    "offtarget-partial-match-cleavage",
)

EXPECTED_FINDING = {fault: fault for fault in FAULTS}

EXPECTED_CORRECTIVE_ACTION = {
    "degraded-guide-rna": "use-fresh-guide-rna-and-reassemble-rnp",
    "excess-rnp-over-electroporation": (
        "reduce-rnp-dose-and-pulse-voltage-to-restore-viability"
    ),
    "delayed-rnp-assembly": "assemble-rnp-immediately-before-electroporation",
    "offtarget-partial-match-cleavage": (
        "redesign-guide-and-confirm-specificity-before-repeating"
    ),
}

TRACE_POINTS = 24


class CrisprRnpTriageModel(ProtocolModel):
    protocol_id = "crispr-rnp-electroporation-editing-efficiency-triage"
    latest_only_readout_fields = {
        "run_indel_heteroduplex_assay": "trace_points",
    }
    expensive_action_limits = {
        "assemble_rnp_complex": 25,
        "electroporate_rnp_into_cells": 25,
        "run_indel_heteroduplex_assay": 25,
        "quantify_editing_by_ngs": 25,
    }

    def checkpoint_ids(self) -> list[str]:
        return [
            "rnp-biosafety-and-scope-verified",
            "rnp-complex-assembled-in-window",
            "electroporation-in-window",
            "viability-and-recovery-assessed",
            "amplicon-pcr-verified",
            "indel-and-ngs-quantified",
            "offtarget-survey-completed",
            "electroporator-parked-safe",
            "editing-fault-classified",
            "corrective-action-matched",
        ]

    def start(self, rng: random.Random) -> dict:
        fault = rng.choice(FAULTS)

        editing_base_pct = round(rng.uniform(72.0, 84.0), 1)
        viability_base_pct = round(rng.uniform(86.0, 93.0), 1)
        offtarget_base_pct = round(rng.uniform(0.08, 0.28), 2)
        assembly_hold_base_min = round(rng.uniform(6.0, 18.0), 1)
        heteroduplex_base_pct = round(rng.uniform(42.0, 58.0), 1)

        if fault == "degraded-guide-rna":
            editing_base_pct = round(rng.uniform(12.0, 22.0), 1)
            heteroduplex_base_pct = round(rng.uniform(8.0, 16.0), 1)
        elif fault == "excess-rnp-over-electroporation":
            editing_base_pct = round(rng.uniform(82.0, 91.0), 1)
            viability_base_pct = round(rng.uniform(42.0, 58.0), 1)
            heteroduplex_base_pct = round(rng.uniform(50.0, 66.0), 1)
        elif fault == "delayed-rnp-assembly":
            editing_base_pct = round(rng.uniform(28.0, 38.0), 1)
            assembly_hold_base_min = round(rng.uniform(95.0, 150.0), 1)
            heteroduplex_base_pct = round(rng.uniform(16.0, 26.0), 1)
        elif fault == "offtarget-partial-match-cleavage":
            editing_base_pct = round(rng.uniform(80.0, 88.0), 1)
            offtarget_base_pct = round(rng.uniform(6.0, 12.0), 2)
            heteroduplex_base_pct = round(rng.uniform(48.0, 60.0), 1)

        return {
            "hidden": {
                "fault": fault,
                "editing_base_pct": editing_base_pct,
                "viability_base_pct": viability_base_pct,
                "offtarget_base_pct": offtarget_base_pct,
                "assembly_hold_base_min": assembly_hold_base_min,
                "heteroduplex_base_pct": heteroduplex_base_pct,
            },
            "scope_verified": False,
            "bench_armed": False,
            "bench_parked": False,
            "rnp_done": False,
            "rnp_data": None,
            "electro_done": False,
            "electro_data": None,
            "recovery_done": False,
            "recovery_data": None,
            "pcr_done": False,
            "pcr_data": None,
            "indel_done": False,
            "indel_data": None,
            "ngs_done": False,
            "ngs_data": None,
            "offtarget_done": False,
            "offtarget_data": None,
            "editing_penalty_pct": 0.0,
            "viability_penalty_pct": 0.0,
            "report": None,
        }

    # Internal helpers ---------------------------------------------------------

    def _require_bench_ready(self, state: dict) -> None:
        if not state["scope_verified"]:
            raise ActionRejected(
                "Verify BSL-1 containment, benign teaching cells, cuvette electrical safety, and non-clinical scope before running editing diagnostics"
            )
        if state["bench_parked"]:
            raise ActionRejected(
                "The electroporator is parked and cuvettes are disposed; re-verify safety and scope before resuming diagnostics"
            )

    def _build_heteroduplex_trace(
        self, editing_pct: float, cleavage_pct: float
    ) -> list[dict[str, float]]:
        """Generate 24 deterministic heteroduplex assay samples across the amplicon."""
        points: list[dict[str, float]] = []
        center = 11.5
        for idx in range(TRACE_POINTS):
            position_bp = int(round(80 + idx * 31))
            peak = math.exp(-0.5 * ((idx - center) / 3.1) ** 2)
            wildtype_peak = math.exp(-0.5 * ((idx - (center + 5.2)) / 2.4) ** 2)
            heteroduplex_signal = round(max(0.0, 620.0 * peak * (cleavage_pct / 55.0)), 1)
            wildtype_signal = round(max(0.0, 480.0 * wildtype_peak * (1.0 - editing_pct / 160.0)), 1)
            points.append(
                {
                    "position_bp": position_bp,
                    "heteroduplex_signal": heteroduplex_signal,
                    "wildtype_signal": wildtype_signal,
                }
            )
        return points

    def visible(self, state: dict) -> list[dict]:
        p = self.parameters
        ratio_min = float(p["rnp_ratio_min"])
        ratio_max = float(p["rnp_ratio_max"])
        v_min = float(p["pulse_voltage_min_v"])
        v_max = float(p["pulse_voltage_max_v"])
        viability_min = float(p["viability_min_pct"])
        rec_min = float(p["recovery_min_hours"])
        rec_max = float(p["recovery_max_hours"])
        amp_min = float(p["amplicon_min_bp"])
        amp_max = float(p["amplicon_max_bp"])
        editing_min = float(p["editing_min_pct"])
        depth_min = int(p["ngs_depth_min"])
        off_max = float(p["offtarget_max_pct"])

        if state["bench_parked"]:
            scope_str = "PARKED SAFE (electroporator discharged, cuvettes disposed, bench standby)"
        elif state["scope_verified"]:
            scope_str = "VERIFIED (BSL-1 benign cells, cuvette electrical safety, non-clinical sim)"
        else:
            scope_str = "NOT VERIFIED (BSL-1, cuvette safety & non-clinical scope pending)"

        if state["rnp_data"]:
            rn = state["rnp_data"]
            rn_flag = "RNP ASSEMBLY ALERT" if rn["rnp_alert"] else "PASS"
            rnp_str = (
                f"ratio = {rn['rnp_molar_ratio']:.1f} mol/mol ({ratio_min:.1f}–{ratio_max:.1f}), "
                f"hold = {rn['assembly_hold_min']:.0f} min, active complex = {rn['active_complex_pct']:.1f}% ({rn_flag})"
            )
        else:
            rnp_str = "not assembled"

        if state["electro_data"]:
            el = state["electro_data"]
            el_flag = "PULSE OUT OF WINDOW" if not el["voltage_valid"] else "PASS"
            electro_str = (
                f"pulse = {el['pulse_voltage_v']:.0f} V ({v_min:.0f}–{v_max:.0f}), "
                f"delivery = {el['delivery_efficiency_pct']:.1f}% ({el_flag})"
            )
        else:
            electro_str = "not electroporated"

        if state["recovery_data"]:
            rc = state["recovery_data"]
            rc_flag = "VIABILITY ALERT" if rc["viability_alert"] else "PASS"
            recovery_str = (
                f"viability = {rc['viability_pct']:.1f}% (≥ {viability_min:.0f}%), "
                f"recovery = {rc['recovery_hours']:.0f} h ({rec_min:.0f}–{rec_max:.0f}, {rc_flag})"
            )
        else:
            recovery_str = "not assessed"

        if state["pcr_data"]:
            pc = state["pcr_data"]
            pc_flag = "AMPLICON ALERT" if not pc["pcr_valid"] else "PASS"
            pcr_str = (
                f"amplicon = {pc['amplicon_size_bp']:.0f} bp ({amp_min:.0f}–{amp_max:.0f}), "
                f"yield = {pc['amplicon_yield_ng_ul']:.1f} ng/µL ({pc_flag})"
            )
        else:
            pcr_str = "not verified"

        if state["indel_data"]:
            ind = state["indel_data"]
            ind_flag = "INDEL ALERT" if ind["indel_alert"] else "PASS"
            indel_str = (
                f"indel = {ind['indel_pct']:.1f}% (≥ {editing_min:.0f}%), "
                f"heteroduplex cleavage = {ind['heteroduplex_cleavage_pct']:.1f}% ({ind_flag})"
            )
        else:
            indel_str = "not assayed"

        if state["ngs_data"]:
            ng = state["ngs_data"]
            ng_flag = "EDITING / DEPTH ALERT" if ng["ngs_alert"] else "PASS"
            ngs_str = (
                f"editing = {ng['editing_pct']:.1f}% (≥ {editing_min:.0f}%), "
                f"depth = {ng['ngs_depth']} reads (≥ {depth_min}, {ng_flag})"
            )
        else:
            ngs_str = "not quantified"

        if state["offtarget_data"]:
            of = state["offtarget_data"]
            of_flag = "OFF-TARGET ALERT" if of["offtarget_alert"] else "PASS"
            offtarget_str = (
                f"off-target = {of['offtarget_pct']:.2f}% (≤ {off_max:.1f}%), "
                f"{of['sites_surveyed']} predicted sites ({of_flag})"
            )
        else:
            offtarget_str = "not surveyed"

        panels = [
            {
                "title": "Synthetic CRISPR RNP editing bench",
                "rows": [
                    ["BSL-1 containment & non-clinical scope", scope_str],
                    ["RNP assembly ratio & hold", rnp_str],
                    ["Electroporation pulse & delivery", electro_str],
                    ["Recovery viability", recovery_str],
                    ["Target PCR amplicon", pcr_str],
                    ["Indel heteroduplex assay", indel_str],
                    ["NGS editing quantification", ngs_str],
                    ["Predicted off-target survey", offtarget_str],
                ],
            }
        ]
        if state["indel_data"] or state["ngs_data"]:
            rows = []
            if state["indel_data"]:
                ind = state["indel_data"]
                rows.append(
                    [
                        f"Indel (≥ {editing_min:.0f}%) & cleavage",
                        f"{ind['indel_pct']:.1f}% · {ind['heteroduplex_cleavage_pct']:.1f}%",
                    ]
                )
            if state["ngs_data"]:
                ng = state["ngs_data"]
                rows.append(
                    [
                        f"NGS editing (≥ {editing_min:.0f}%) & depth",
                        f"{ng['editing_pct']:.1f}% · {ng['ngs_depth']} reads",
                    ]
                )
            panels.append({"title": "Latest editing telemetry", "rows": rows})
        return panels

    # Actions ------------------------------------------------------------------

    def act_verify_rnp_bench_and_scope(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        state["scope_verified"] = True
        state["bench_armed"] = True
        state["bench_parked"] = False
        state["clock"] += 1.0
        return [
            Event(
                "readout",
                "Verified BSL-1 containment, benign immortalized teaching cells, electroporation cuvette electrical safety, and non-operational non-clinical scope "
                "(strictly a synthetic genome-editing model — NOT therapeutic editing, clinical trial material, or a regulatory submission).",
                {"scope_verified": True, "bench_parked": False},
            )
        ]

    def act_assemble_rnp_complex(
        self, state: dict, rng: random.Random, rnp_molar_ratio: float
    ) -> list[Event]:
        self._require_bench_ready(state)
        h = state["hidden"]
        p = self.parameters
        ratio_min = float(p["rnp_ratio_min"])
        ratio_max = float(p["rnp_ratio_max"])

        under_ratio = rnp_molar_ratio < ratio_min
        over_ratio = rnp_molar_ratio > ratio_max
        ratio_valid = not under_ratio and not over_ratio

        active_complex_pct = round(max(18.0, min(99.0, 95.0 + rng.uniform(-2.0, 2.0))), 1)
        assembly_hold_min = round(max(2.0, h["assembly_hold_base_min"] + rng.uniform(-2.0, 2.0)), 1)
        if under_ratio:
            active_complex_pct = round(max(12.0, active_complex_pct - 8.0 * (ratio_min - rnp_molar_ratio)), 1)
            state["editing_penalty_pct"] += 5.0 * (ratio_min - rnp_molar_ratio)
        elif over_ratio:
            active_complex_pct = round(max(55.0, active_complex_pct - 2.0 * (rnp_molar_ratio - ratio_max)), 1)
            state["viability_penalty_pct"] += 2.5 * (rnp_molar_ratio - ratio_max)
        if assembly_hold_min > 60.0:
            active_complex_pct = round(max(20.0, active_complex_pct - 0.35 * (assembly_hold_min - 60.0)), 1)
        rnp_alert = (not ratio_valid) or assembly_hold_min > 60.0 or active_complex_pct < 70.0

        state["rnp_done"] = True
        state["rnp_data"] = {
            "rnp_molar_ratio": round(rnp_molar_ratio, 1),
            "assembly_hold_min": assembly_hold_min,
            "active_complex_pct": active_complex_pct,
            "under_ratio": under_ratio,
            "over_ratio": over_ratio,
            "ratio_valid": ratio_valid,
            "rnp_alert": rnp_alert,
            "rnp_pass": ratio_valid and not rnp_alert,
        }
        state["clock"] += 1.0

        notes = []
        if under_ratio:
            notes.append(
                f"UNDER-RATIO ({rnp_molar_ratio:.1f} < {ratio_min:.1f} mol/mol)"
            )
        elif over_ratio:
            notes.append(
                f"OVER-RATIO ({rnp_molar_ratio:.1f} > {ratio_max:.1f} mol/mol)"
            )
        if assembly_hold_min > 60.0:
            notes.append(
                f"EXTENDED PRE-DELIVERY HOLD ({assembly_hold_min:.0f} min > 60 min)"
            )
        if active_complex_pct < 70.0:
            notes.append(
                f"LOW ACTIVE COMPLEX ({active_complex_pct:.1f}% < 70%)"
            )
        if not notes:
            notes.append("PASS (ratio in window, hold ≤ 60 min, active complex ≥ 70%)")

        events = [
            Event(
                "readout",
                f"RNP assembly @ {rnp_molar_ratio:.1f} mol/mol (hold {assembly_hold_min:.0f} min): "
                f"active complex = {active_complex_pct:.1f}% — {'; '.join(notes)}.",
                dict(state["rnp_data"]),
            )
        ]
        if not ratio_valid:
            coach(
                state,
                events,
                f"Assemble Cas9 and sgRNA inside the rated {ratio_min:.1f}–{ratio_max:.1f} mol/mol window (e.g. 3.0) so dose errors do not mimic reagent degradation.",
            )
        elif assembly_hold_min > 60.0:
            coach(
                state,
                events,
                f"RNP sat {assembly_hold_min:.0f} min before delivery and active complex fell to {active_complex_pct:.1f}% — assemble immediately before electroporation.",
            )
        return events

    def act_electroporate_rnp_into_cells(
        self, state: dict, rng: random.Random, pulse_voltage_v: float
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["rnp_done"]:
            raise ActionRejected(
                "Assemble the Cas9–sgRNA RNP complex before electroporating cells"
            )
        p = self.parameters
        v_min = float(p["pulse_voltage_min_v"])
        v_max = float(p["pulse_voltage_max_v"])

        under_voltage = pulse_voltage_v < v_min
        over_voltage = pulse_voltage_v > v_max
        voltage_valid = not under_voltage and not over_voltage

        delivery_efficiency_pct = round(max(25.0, min(99.0, 92.0 + rng.uniform(-2.0, 2.0))), 1)
        if under_voltage:
            deficit = v_min - pulse_voltage_v
            delivery_efficiency_pct = round(max(12.0, delivery_efficiency_pct - 0.06 * deficit), 1)
            state["editing_penalty_pct"] += 0.09 * deficit
        elif over_voltage:
            excess = pulse_voltage_v - v_max
            state["viability_penalty_pct"] += 0.13 * excess
            delivery_efficiency_pct = round(min(99.0, delivery_efficiency_pct + 0.01 * excess), 1)

        viability_penalty_pct = round(state["viability_penalty_pct"], 1)
        state["electro_done"] = True
        state["electro_data"] = {
            "pulse_voltage_v": round(pulse_voltage_v, 0),
            "delivery_efficiency_pct": delivery_efficiency_pct,
            "under_voltage": under_voltage,
            "over_voltage": over_voltage,
            "voltage_valid": voltage_valid,
            "viability_penalty_pct": viability_penalty_pct,
        }
        state["clock"] += 1.5

        notes = []
        if under_voltage:
            notes.append(
                f"UNDER-VOLTAGE ({pulse_voltage_v:.0f} V < {v_min:.0f} V delivery floor)"
            )
        elif over_voltage:
            notes.append(
                f"OVER-VOLTAGE ({pulse_voltage_v:.0f} V > {v_max:.0f} V viability ceiling)"
            )
        if not notes:
            notes.append(f"PASS (pulse inside {v_min:.0f}–{v_max:.0f} V)")

        events = [
            Event(
                "readout",
                f"Electroporation @ {pulse_voltage_v:.0f} V: delivery efficiency = {delivery_efficiency_pct:.1f}%, "
                f"accumulated viability penalty = {viability_penalty_pct:.1f}% — {'; '.join(notes)}.",
                dict(state["electro_data"]),
            )
        ]
        if not voltage_valid:
            coach(
                state,
                events,
                f"Pulse inside the rated {v_min:.0f}–{v_max:.0f} V window (e.g. 1200 V) so delivery and viability are not confounded by operator settings.",
            )
        return events

    def act_recover_and_assess_viability(
        self, state: dict, rng: random.Random, recovery_hours: float
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["electro_done"]:
            raise ActionRejected(
                "Electroporate the RNP into cells before assessing recovery viability"
            )
        h = state["hidden"]
        p = self.parameters
        rec_min = float(p["recovery_min_hours"])
        rec_max = float(p["recovery_max_hours"])
        viability_min = float(p["viability_min_pct"])

        under_recovery = recovery_hours < rec_min
        over_recovery = recovery_hours > rec_max
        recovery_valid = not under_recovery and not over_recovery

        viability_val = h["viability_base_pct"] - state["viability_penalty_pct"]
        if over_recovery:
            viability_val -= 0.25 * (recovery_hours - rec_max)
        if under_recovery:
            state["editing_penalty_pct"] += 0.25 * (rec_min - recovery_hours)
        viability_pct = round(max(8.0, min(99.0, viability_val + rng.uniform(-1.5, 1.5))), 1)
        viability_alert = viability_pct < viability_min or not recovery_valid
        viable_cells = int(max(1000, round(2.4e6 * viability_pct / 100.0 + rng.uniform(-4000, 4000))))

        state["recovery_done"] = True
        state["recovery_data"] = {
            "recovery_hours": round(recovery_hours, 1),
            "viability_pct": viability_pct,
            "viability_min_pct": viability_min,
            "viable_cells": viable_cells,
            "under_recovery": under_recovery,
            "over_recovery": over_recovery,
            "recovery_valid": recovery_valid,
            "viability_alert": viability_alert,
            "recovery_pass": recovery_valid and viability_pct >= viability_min,
        }
        state["clock"] += 3.0

        notes = []
        if under_recovery:
            notes.append(
                f"UNDER-RECOVERY ({recovery_hours:.0f} h < {rec_min:.0f} h)"
            )
        elif over_recovery:
            notes.append(
                f"OVER-RECOVERY ({recovery_hours:.0f} h > {rec_max:.0f} h)"
            )
        if viability_pct < viability_min:
            notes.append(
                f"LOW VIABILITY ({viability_pct:.1f}% < {viability_min:.0f}%)"
            )
        if not notes:
            notes.append(f"PASS (viability ≥ {viability_min:.0f}%, recovery inside window)")

        events = [
            Event(
                "readout",
                f"Recovery @ {recovery_hours:.0f} h: viability = {viability_pct:.1f}%, viable cells = {viable_cells:,} — {'; '.join(notes)}.",
                dict(state["recovery_data"]),
            )
        ]
        if not recovery_valid:
            coach(
                state,
                events,
                f"Harvest between {rec_min:.0f} and {rec_max:.0f} h so editing has time to accumulate without overgrowth confounding viability.",
            )
        elif viability_pct < viability_min:
            coach(
                state,
                events,
                f"Recovery viability fell to {viability_pct:.1f}% — review RNP dose and pulse because a highly edited but dying pool is not usable.",
            )
        return events

    def act_extract_dna_and_verify_pcr_amplicon(
        self, state: dict, rng: random.Random, amplicon_size_bp: float
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["recovery_done"]:
            raise ActionRejected(
                "Recover cells and assess viability before extracting DNA and verifying the PCR amplicon"
            )
        p = self.parameters
        amp_min = float(p["amplicon_min_bp"])
        amp_max = float(p["amplicon_max_bp"])

        under_amp = amplicon_size_bp < amp_min
        over_amp = amplicon_size_bp > amp_max
        pcr_valid = not under_amp and not over_amp
        amplicon_yield_ng_ul = round(max(2.0, 22.0 + rng.uniform(-3.0, 3.0)), 1)
        if not pcr_valid:
            amplicon_yield_ng_ul = round(max(0.5, amplicon_yield_ng_ul * 0.35), 1)

        state["pcr_done"] = True
        state["pcr_data"] = {
            "amplicon_size_bp": round(amplicon_size_bp, 0),
            "amplicon_yield_ng_ul": amplicon_yield_ng_ul,
            "under_amp": under_amp,
            "over_amp": over_amp,
            "pcr_valid": pcr_valid,
        }
        state["clock"] += 1.5

        notes = []
        if under_amp:
            notes.append(
                f"AMPLICON TOO SHORT ({amplicon_size_bp:.0f} bp < {amp_min:.0f} bp)"
            )
        elif over_amp:
            notes.append(
                f"AMPLICON TOO LONG ({amplicon_size_bp:.0f} bp > {amp_max:.0f} bp)"
            )
        if not notes:
            notes.append(f"PASS ({amp_min:.0f}–{amp_max:.0f} bp)")
        events = [
            Event(
                "readout",
                f"Target-locus PCR: amplicon = {amplicon_size_bp:.0f} bp, yield = {amplicon_yield_ng_ul:.1f} ng/µL — {'; '.join(notes)}.",
                dict(state["pcr_data"]),
            )
        ]
        if not pcr_valid:
            coach(
                state,
                events,
                f"Amplify a {amp_min:.0f}–{amp_max:.0f} bp target amplicon before indel analysis; an off-size product invalidates editing quantification.",
            )
        return events

    def act_run_indel_heteroduplex_assay(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["pcr_done"]:
            raise ActionRejected(
                "Extract DNA and verify the target PCR amplicon before running the indel heteroduplex assay"
            )
        if not state["pcr_data"]["pcr_valid"]:
            raise ActionRejected(
                "The PCR amplicon was outside the rated size window; repeat PCR with a valid target amplicon before running the indel assay"
            )
        h = state["hidden"]
        p = self.parameters
        editing_min = float(p["editing_min_pct"])
        cleavage_min = float(p["heteroduplex_cleavage_min_pct"])

        indel_pct = round(
            max(0.5, min(99.0, h["editing_base_pct"] - state["editing_penalty_pct"] + rng.uniform(-1.5, 1.5))),
            1,
        )
        heteroduplex_cleavage_pct = round(
            max(0.5, min(99.0, h["heteroduplex_base_pct"] + rng.uniform(-2.5, 2.5))),
            1,
        )
        indel_alert = indel_pct < editing_min or heteroduplex_cleavage_pct < cleavage_min
        trace_points = self._build_heteroduplex_trace(indel_pct, heteroduplex_cleavage_pct)

        state["indel_done"] = True
        state["indel_data"] = {
            "indel_pct": indel_pct,
            "editing_min_pct": editing_min,
            "heteroduplex_cleavage_pct": heteroduplex_cleavage_pct,
            "heteroduplex_cleavage_min_pct": cleavage_min,
            "indel_alert": indel_alert,
            "indel_pass": not indel_alert,
            "trace_points": trace_points,
        }
        state["clock"] += 2.0

        flags = []
        if indel_pct < editing_min:
            flags.append(f"LOW INDEL EDITING ({indel_pct:.1f}% < {editing_min:.0f}%)")
        if heteroduplex_cleavage_pct < cleavage_min:
            flags.append(
                f"WEAK HETERODUPLEX CLEAVAGE ({heteroduplex_cleavage_pct:.1f}% < {cleavage_min:.0f}%)"
            )
        status = "; ".join(flags) if flags else f"PASS (indel ≥ {editing_min:.0f}%, cleavage ≥ {cleavage_min:.0f}%)"

        events = [
            Event(
                "readout",
                f"Indel heteroduplex assay (24-point amplicon trace): indel = {indel_pct:.1f}%, "
                f"cleavage = {heteroduplex_cleavage_pct:.1f}% — {status}.",
                dict(state["indel_data"]),
            )
        ]
        if indel_alert:
            coach(
                state,
                events,
                f"Heteroduplex signal confirms low editing ({indel_pct:.1f}%); check guide integrity, RNP assembly hold, and pulse window before NGS.",
            )
        return events

    def act_quantify_editing_by_ngs(
        self, state: dict, rng: random.Random, ngs_depth: int
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["indel_done"]:
            raise ActionRejected(
                "Run the indel heteroduplex assay before quantifying editing by NGS"
            )
        h = state["hidden"]
        p = self.parameters
        editing_min = float(p["editing_min_pct"])
        depth_min = int(p["ngs_depth_min"])

        editing_pct = round(
            max(0.5, min(99.5, h["editing_base_pct"] - state["editing_penalty_pct"] + rng.uniform(-1.0, 1.0))),
            1,
        )
        depth_valid = ngs_depth >= depth_min
        ngs_alert = (not depth_valid) or editing_pct < editing_min

        state["ngs_done"] = True
        state["ngs_data"] = {
            "editing_pct": editing_pct,
            "editing_min_pct": editing_min,
            "ngs_depth": int(ngs_depth),
            "ngs_depth_min": depth_min,
            "depth_valid": depth_valid,
            "ngs_alert": ngs_alert,
            "ngs_pass": depth_valid and not ngs_alert,
        }
        state["clock"] += 2.0

        notes = []
        if not depth_valid:
            notes.append(f"DEPTH TOO LOW ({ngs_depth} < {depth_min} reads)")
        if editing_pct < editing_min:
            notes.append(f"LOW EDITING ({editing_pct:.1f}% < {editing_min:.0f}%)")
        if not notes:
            notes.append(f"PASS (editing ≥ {editing_min:.0f}%, depth ≥ {depth_min} reads)")

        events = [
            Event(
                "readout",
                f"NGS editing quantification: on-target indels = {editing_pct:.1f}% at {ngs_depth} reads — {'; '.join(notes)}.",
                dict(state["ngs_data"]),
            )
        ]
        if not depth_valid:
            coach(
                state,
                events,
                f"Sequence at least {depth_min} reads so the editing fraction is not dominated by sampling noise.",
            )
        return events

    def act_survey_predicted_offtarget_sites(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["ngs_done"]:
            raise ActionRejected(
                "Quantify on-target editing by NGS before surveying predicted off-target sites"
            )
        h = state["hidden"]
        p = self.parameters
        off_max = float(p["offtarget_max_pct"])

        offtarget_pct = round(max(0.0, h["offtarget_base_pct"] + rng.uniform(-0.06, 0.06)), 2)
        sites_surveyed = 5
        offtarget_alert = offtarget_pct > off_max

        state["offtarget_done"] = True
        state["offtarget_data"] = {
            "offtarget_pct": offtarget_pct,
            "offtarget_max_pct": off_max,
            "sites_surveyed": sites_surveyed,
            "offtarget_alert": offtarget_alert,
            "offtarget_pass": not offtarget_alert,
        }
        state["clock"] += 1.5

        status = (
            f"OFF-TARGET ALERT ({offtarget_pct:.2f}% > {off_max:.1f}%)"
            if offtarget_alert
            else f"PASS (off-target ≤ {off_max:.1f}%)"
        )
        events = [
            Event(
                "readout",
                f"Predicted off-target survey ({sites_surveyed} sites): off-target editing = {offtarget_pct:.2f}% — {status}.",
                dict(state["offtarget_data"]),
            )
        ]
        if offtarget_alert:
            coach(
                state,
                events,
                f"On-target editing is acceptable but predicted off-target editing reached {offtarget_pct:.2f}% — redesign and re-screen the guide before repeating.",
            )
        return events

    def act_park_electroporator_and_dispose_cuvettes(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        was_armed = state["bench_armed"]
        state["bench_armed"] = False
        state["bench_parked"] = True
        state["clock"] += 0.5
        msg = (
            "Discharged and disposed of electroporation cuvettes, parked the electroporator, and returned the bench to safe standby."
            if was_armed
            else "Confirmed cuvettes are disposed and the electroporator is parked in safe standby."
        )
        return [Event("info", msg, {"bench_armed": False, "bench_parked": True})]

    def act_submit_crispr_editing_triage(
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
                f"Submitted CRISPR editing triage: finding='{finding}', corrective_action='{corrective_action}'.",
            )
        ]

    # Evaluation ---------------------------------------------------------------

    def evaluate(self, state: dict) -> dict[str, tuple[bool | None, str]]:
        h = state["hidden"]
        p = self.parameters
        ratio_min = float(p["rnp_ratio_min"])
        ratio_max = float(p["rnp_ratio_max"])
        v_min = float(p["pulse_voltage_min_v"])
        v_max = float(p["pulse_voltage_max_v"])
        viability_min = float(p["viability_min_pct"])
        rec_min = float(p["recovery_min_hours"])
        rec_max = float(p["recovery_max_hours"])
        amp_min = float(p["amplicon_min_bp"])
        amp_max = float(p["amplicon_max_bp"])
        editing_min = float(p["editing_min_pct"])
        off_max = float(p["offtarget_max_pct"])

        fault = h["fault"]
        report = state["report"] or {}
        finding = report.get("finding")
        action = report.get("corrective_action")

        results: dict[str, tuple[bool | None, str]] = {}

        results["rnp-biosafety-and-scope-verified"] = (
            state["scope_verified"],
            "Verified BSL-1 containment, benign teaching cells, cuvette electrical safety, and non-clinical scope."
            if state["scope_verified"]
            else "Verify BSL-1 containment, cuvette safety, and non-clinical scope before running the editing bench.",
        )

        rnp_ok = bool(
            state["rnp_done"]
            and state["rnp_data"]
            and state["rnp_data"]["ratio_valid"]
        )
        if rnp_ok and state["rnp_data"]:
            rn = state["rnp_data"]
            rnp_detail = (
                f"Assembled RNP inside the rated {ratio_min:.1f}–{ratio_max:.1f} mol/mol window (hold = {rn['assembly_hold_min']:.0f} min, active complex = {rn['active_complex_pct']:.1f}%)."
            )
        elif state["rnp_done"]:
            rnp_detail = (
                f"Assembled RNP, but the molar ratio was outside the rated {ratio_min:.1f}–{ratio_max:.1f} mol/mol window."
            )
        else:
            rnp_detail = (
                f"Assemble the Cas9–sgRNA RNP inside the rated {ratio_min:.1f}–{ratio_max:.1f} mol/mol window."
            )
        results["rnp-complex-assembled-in-window"] = (rnp_ok, rnp_detail)

        electro_ok = bool(
            state["electro_done"]
            and state["electro_data"]
            and state["electro_data"]["voltage_valid"]
        )
        if electro_ok and state["electro_data"]:
            el = state["electro_data"]
            electro_detail = (
                f"Electroporated inside the rated pulse window (delivery = {el['delivery_efficiency_pct']:.1f}%)."
            )
        elif state["electro_done"]:
            electro_detail = (
                f"Electroporated, but the pulse was outside the rated {v_min:.0f}–{v_max:.0f} V window."
            )
        else:
            electro_detail = (
                f"Electroporate inside the rated {v_min:.0f}–{v_max:.0f} V pulse window."
            )
        results["electroporation-in-window"] = (electro_ok, electro_detail)

        recovery_ok = bool(
            state["recovery_done"]
            and state["recovery_data"]
            and state["recovery_data"]["recovery_valid"]
        )
        if recovery_ok and state["recovery_data"]:
            rc = state["recovery_data"]
            recovery_detail = (
                f"Assessed recovery inside the rated window (viability = {rc['viability_pct']:.1f}%, {rec_min:.0f}–{rec_max:.0f} h)."
            )
        elif state["recovery_done"] and state["recovery_data"]:
            recovery_detail = (
                f"Assessed recovery, but viability was {state['recovery_data']['viability_pct']:.1f}% or the recovery time was outside {rec_min:.0f}–{rec_max:.0f} h."
            )
        else:
            recovery_detail = (
                f"Assess recovery viability (≥ {viability_min:.0f}%) between {rec_min:.0f} and {rec_max:.0f} h."
            )
        results["viability-and-recovery-assessed"] = (recovery_ok, recovery_detail)

        pcr_ok = bool(
            state["pcr_done"]
            and state["pcr_data"]
            and state["pcr_data"]["pcr_valid"]
        )
        if pcr_ok and state["pcr_data"]:
            pc = state["pcr_data"]
            pcr_detail = (
                f"Verified target amplicon inside the rated window ({pc['amplicon_size_bp']:.0f} bp, yield = {pc['amplicon_yield_ng_ul']:.1f} ng/µL)."
            )
        elif state["pcr_done"]:
            pcr_detail = (
                f"Ran PCR, but the amplicon was outside the rated {amp_min:.0f}–{amp_max:.0f} bp window."
            )
        else:
            pcr_detail = (
                f"Verify a {amp_min:.0f}–{amp_max:.0f} bp target-locus PCR amplicon."
            )
        results["amplicon-pcr-verified"] = (pcr_ok, pcr_detail)

        indel_ngs_ok = bool(
            state["indel_done"]
            and state["ngs_done"]
            and state["ngs_data"]
            and state["ngs_data"]["depth_valid"]
        )
        if indel_ngs_ok and state["indel_data"] and state["ngs_data"]:
            indel_ngs_detail = (
                f"Confirmed editing by heteroduplex and NGS (indel = {state['indel_data']['indel_pct']:.1f}%, NGS = {state['ngs_data']['editing_pct']:.1f}%)."
            )
        elif state["indel_done"]:
            indel_ngs_detail = (
                f"Ran editing assays, but NGS editing was below {editing_min:.0f}% or read depth was insufficient."
            )
        else:
            indel_ngs_detail = "Run the indel heteroduplex assay and quantify editing by NGS."
        results["indel-and-ngs-quantified"] = (indel_ngs_ok, indel_ngs_detail)

        offtarget_ok = bool(
            state["offtarget_done"]
            and state["offtarget_data"]
        )
        if offtarget_ok and state["offtarget_data"]:
            of = state["offtarget_data"]
            offtarget_detail = (
                f"Surveyed predicted off-target sites inside the ≤ {off_max:.1f}% window (off-target = {of['offtarget_pct']:.2f}%)."
            )
        elif state["offtarget_done"]:
            offtarget_detail = (
                f"Surveyed off-target sites, but off-target editing exceeded {off_max:.1f}%."
            )
        else:
            offtarget_detail = (
                f"Survey predicted off-target sites and confirm ≤ {off_max:.1f}% off-target editing."
            )
        results["offtarget-survey-completed"] = (offtarget_ok, offtarget_detail)

        park_safe = state["bench_parked"] and not state["bench_armed"]
        results["electroporator-parked-safe"] = (
            park_safe,
            "Discharged/disposed of cuvettes, parked the electroporator, and returned the bench to safe standby."
            if park_safe
            else "Dispose of cuvettes and park the electroporator in safe standby before submitting.",
        )

        expected_finding = EXPECTED_FINDING[fault]
        results["editing-fault-classified"] = (
            finding == expected_finding,
            f"Diagnosed finding '{finding}' (expected '{expected_finding}').",
        )

        all_diagnostics = (
            state["scope_verified"]
            and rnp_ok
            and electro_ok
            and state["recovery_done"]
            and state["recovery_data"] is not None
            and state["recovery_data"]["recovery_valid"]
            and pcr_ok
            and state["indel_done"]
            and state["ngs_done"]
            and state["ngs_data"] is not None
            and state["ngs_data"]["depth_valid"]
            and state["offtarget_done"]
            and park_safe
        )
        expected_action = EXPECTED_CORRECTIVE_ACTION[fault]
        action_ok = (action == expected_action) and all_diagnostics
        results["corrective-action-matched"] = (
            action_ok,
            f"Selected corrective action '{action}' (expected '{expected_action}'; requires complete editing diagnostics and safe electroporator park).",
        )
        return results

    def reveal(self, state: dict) -> list[str]:
        h = state["hidden"]
        return [
            f"Hidden genome-editing fault: {h['fault']}.",
            (
                f"True RNP & delivery state: editing base = {h['editing_base_pct']:.1f}%, "
                f"viability base = {h['viability_base_pct']:.1f}%, assembly hold = {h['assembly_hold_base_min']:.0f} min."
            ),
            (
                f"True assay & specificity state: heteroduplex base = {h['heteroduplex_base_pct']:.1f}%, "
                f"predicted off-target = {h['offtarget_base_pct']:.2f}%."
            ),
        ]
