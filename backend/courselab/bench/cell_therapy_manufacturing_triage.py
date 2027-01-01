"""Synthetic CAR-T cell-therapy manufacturing, expansion & release-awareness triage."""

from __future__ import annotations

import math
import random

from .engine import ActionRejected, Event, ProtocolModel, coach

FAULTS = (
    "suboptimal-cd3-cd28-activation",
    "low-moi-vector-transduction",
    "excessive-expansion-t-cell-exhaustion",
    "release-panel-out-of-specification",
)

EXPECTED_FINDING = {fault: fault for fault in FAULTS}

EXPECTED_CORRECTIVE_ACTION = {
    "suboptimal-cd3-cd28-activation": (
        "re-establish-cd3-cd28-activation-at-1-to-1-ratio"
    ),
    "low-moi-vector-transduction": (
        "raise-lentiviral-moi-into-5-to-20-window-and-recheck-car-expression"
    ),
    "excessive-expansion-t-cell-exhaustion": (
        "shorten-expansion-to-7-to-14-days-and-rest-exhausted-phenotype"
    ),
    "release-panel-out-of-specification": (
        "hold-the-batch-and-investigate-sterility-endotoxin-vector-copy-before-release"
    ),
}

EXPANSION_CURVE_POINTS = 24


class CellTherapyManufacturingTriageModel(ProtocolModel):
    protocol_id = "car-t-cell-therapy-manufacturing-release-triage"
    latest_only_readout_fields = {
        "expand_in_instrumented_bioreactor": "expansion_curve_points",
    }
    expensive_action_limits = {
        "expand_in_instrumented_bioreactor": 25,
        "measure_car_expression_by_flow": 25,
        "run_release_awareness_panel": 25,
    }

    def checkpoint_ids(self) -> list[str]:
        return [
            "manufacturing-awareness-and-scope-verified",
            "activation-bead-ratio-in-window",
            "transduction-moi-in-window",
            "expansion-window-and-fold-assessed",
            "car-expression-measured",
            "release-panel-assessed",
            "identity-chain-audited",
            "bioreactor-parked-safe",
            "manufacturing-fault-classified",
            "corrective-action-matched",
        ]

    def start(self, rng: random.Random) -> dict:
        fault = rng.choice(FAULTS)

        activation_base_pct = round(rng.uniform(90.0, 97.0), 1)
        transduction_base_pct = round(rng.uniform(62.0, 82.0), 1)
        expansion_fold_base = round(rng.uniform(70.0, 140.0), 1)
        viability_base_pct = round(rng.uniform(86.0, 94.0), 1)
        car_expression_base_pct = round(rng.uniform(52.0, 76.0), 1)
        exhausted_base_pct = round(rng.uniform(5.0, 14.0), 1)
        vector_copy_base = round(rng.uniform(1.2, 3.4), 2)

        sterility_positive = False
        endotoxin_base = round(rng.uniform(0.08, 0.28), 2)
        release_note = ""

        if fault == "suboptimal-cd3-cd28-activation":
            activation_base_pct = round(rng.uniform(48.0, 62.0), 1)
            transduction_base_pct = round(rng.uniform(30.0, 44.0), 1)
            expansion_fold_base = round(rng.uniform(8.0, 20.0), 1)
            car_expression_base_pct = round(rng.uniform(15.0, 28.0), 1)
        elif fault == "low-moi-vector-transduction":
            transduction_base_pct = round(rng.uniform(18.0, 32.0), 1)
            car_expression_base_pct = round(rng.uniform(12.0, 25.0), 1)
        elif fault == "excessive-expansion-t-cell-exhaustion":
            expansion_fold_base = round(rng.uniform(120.0, 220.0), 1)
            exhausted_base_pct = round(rng.uniform(28.0, 42.0), 1)
            viability_base_pct = round(rng.uniform(76.0, 84.0), 1)
        elif fault == "release-panel-out-of-specification":
            sterility_positive = True
            endotoxin_base = round(rng.uniform(1.2, 3.0), 2)
            release_note = "synthetic sterility/endotoxin positive"

        return {
            "hidden": {
                "fault": fault,
                "activation_base_pct": activation_base_pct,
                "transduction_base_pct": transduction_base_pct,
                "expansion_fold_base": expansion_fold_base,
                "viability_base_pct": viability_base_pct,
                "car_expression_base_pct": car_expression_base_pct,
                "exhausted_base_pct": exhausted_base_pct,
                "vector_copy_base": vector_copy_base,
                "sterility_positive": sterility_positive,
                "endotoxin_base": endotoxin_base,
                "release_note": release_note,
            },
            "scope_verified": False,
            "bench_armed": False,
            "bench_parked": False,
            "activation_done": False,
            "activation_data": None,
            "transduce_done": False,
            "transduce_data": None,
            "expansion_done": False,
            "expansion_data": None,
            "count_done": False,
            "count_data": None,
            "flow_done": False,
            "flow_data": None,
            "release_done": False,
            "release_data": None,
            "identity_done": False,
            "identity_data": None,
            "expansion_penalty_fold": 0.0,
            "car_penalty_pct": 0.0,
            "viability_penalty_pct": 0.0,
            "exhaustion_penalty_pct": 0.0,
            "report": None,
        }

    # Internal helpers ---------------------------------------------------------

    def _require_bench_ready(self, state: dict) -> None:
        if not state["scope_verified"]:
            raise ActionRejected(
                "Verify non-operational manufacturing scope, gowning, waste segregation, and the benign teaching-cell/model-vector boundary before running batch diagnostics"
            )
        if state["bench_parked"]:
            raise ActionRejected(
                "The bioreactor is parked and waste is segregated; re-verify manufacturing awareness and scope before resuming diagnostics"
            )

    def _build_expansion_curve(
        self, expansion_fold: float, exhausted_fraction_pct: float
    ) -> list[dict[str, float]]:
        """Generate 24 deterministic expansion samples across a 21-day culture."""
        points: list[dict[str, float]] = []
        max_days = 21.0
        fold_target = max(1.0, expansion_fold)
        for idx in range(EXPANSION_CURVE_POINTS):
            day = round((idx / (EXPANSION_CURVE_POINTS - 1)) * max_days, 1)
            progress = day / max_days
            growth = 1.0 + (fold_target - 1.0) / (1.0 + math.exp(-7.0 * (progress - 0.45)))
            exhaustion = 1.0 - min(0.55, exhausted_fraction_pct / 100.0) * max(0.0, progress - 0.55)
            viable_fold = round(max(0.5, growth * exhaustion), 1)
            points.append(
                {
                    "day": day,
                    "viable_fold": viable_fold,
                    "exhausted_fraction_pct": round(
                        min(65.0, exhausted_fraction_pct * max(0.15, progress)), 1
                    ),
                }
            )
        return points

    def visible(self, state: dict) -> list[dict]:
        p = self.parameters
        bead_min = float(p["bead_ratio_min"])
        bead_max = float(p["bead_ratio_max"])
        moi_min = float(p["moi_min"])
        moi_max = float(p["moi_max"])
        day_min = float(p["expansion_days_min"])
        day_max = float(p["expansion_days_max"])
        viability_min = float(p["viability_min_pct"])
        fold_min = float(p["expansion_fold_min"])
        car_min = float(p["car_expression_min_pct"])
        exh_max = float(p["exhausted_fraction_max_pct"])
        endo_max = float(p["endotoxin_max_eu_ml"])
        vcn_max = float(p["vector_copy_max_per_cell"])

        if state["bench_parked"]:
            scope_str = "PARKED SAFE (bioreactor parked, waste segregated, suite standby)"
        elif state["scope_verified"]:
            scope_str = "VERIFIED (non-operational scope, gowning, benign cells & model vector)"
        else:
            scope_str = "NOT VERIFIED (scope, gowning & teaching-cell boundary pending)"

        if state["activation_data"]:
            ac = state["activation_data"]
            ac_flag = "ACTIVATION ALERT" if ac["activation_alert"] else "PASS"
            activation_str = (
                f"bead ratio = {ac['bead_to_cell_ratio']:.2f} ({bead_min:.1f}–{bead_max:.1f}), "
                f"activation = {ac['activation_pct']:.1f}% ({ac_flag})"
            )
        else:
            activation_str = "not activated"

        if state["transduce_data"]:
            tr = state["transduce_data"]
            tr_flag = "TRANSDUCTION ALERT" if tr["transduce_alert"] else "PASS"
            transduce_str = (
                f"MOI = {tr['moi']:.1f} ({moi_min:.0f}–{moi_max:.0f}), "
                f"transduction = {tr['transduction_pct']:.1f}%, VCN = {tr['vector_copy_number']:.2f} ({tr_flag})"
            )
        else:
            transduce_str = "not transduced"

        if state["expansion_data"]:
            ex = state["expansion_data"]
            ex_flag = "EXPANSION / EXHAUSTION ALERT" if ex["expansion_alert"] else "PASS"
            expansion_str = (
                f"days = {ex['expansion_days']:.0f} ({day_min:.0f}–{day_max:.0f}), "
                f"fold = {ex['expansion_fold']:.1f}× (≥ {fold_min:.0f}), "
                f"viability = {ex['viability_pct']:.1f}% (≥ {viability_min:.0f}), "
                f"exhausted = {ex['exhausted_fraction_pct']:.1f}% (≤ {exh_max:.0f}, {ex_flag})"
            )
        else:
            expansion_str = "not expanded"

        if state["flow_data"]:
            fl = state["flow_data"]
            fl_flag = "CAR EXPRESSION ALERT" if fl["car_alert"] else "PASS"
            flow_str = (
                f"CAR-positive = {fl['car_expression_pct']:.1f}% (≥ {car_min:.0f}), "
                f"viable CD3+ = {fl['viable_cd3_pct']:.1f}% ({fl_flag})"
            )
        else:
            flow_str = "not measured"

        if state["release_data"]:
            rl = state["release_data"]
            rl_flag = "RELEASE OUT OF SPECIFICATION" if not rl["release_pass"] else "PASS"
            release_str = (
                f"sterility = {'POSITIVE' if rl['sterility_positive'] else 'negative'}, "
                f"endotoxin = {rl['endotoxin_eu_ml']:.2f} EU/mL (≤ {endo_max:.1f}), "
                f"VCN = {rl['vector_copy_number']:.2f} (≤ {vcn_max:.0f}, {rl_flag})"
            )
        else:
            release_str = "not run"

        if state["identity_data"]:
            idn = state["identity_data"]
            identity_str = (
                f"{idn['records_audited']} records audited, chain of identity = "
                f"{'INTACT' if idn['identity_pass'] else 'BROKEN'}"
            )
        else:
            identity_str = "not audited"

        panels = [
            {
                "title": "Synthetic CAR-T manufacturing awareness suite",
                "rows": [
                    ["Scope, gowning & waste segregation", scope_str],
                    ["CD3/CD28 activation", activation_str],
                    ["Model-vector transduction", transduce_str],
                    ["Bioreactor expansion & phenotype", expansion_str],
                    ["CAR expression by flow", flow_str],
                    ["Release-awareness panel", release_str],
                    ["Chain of identity & traceability", identity_str],
                ],
            }
        ]
        if state["expansion_data"] or state["flow_data"]:
            rows = []
            if state["expansion_data"]:
                ex = state["expansion_data"]
                rows.append(
                    [
                        f"Expansion (≥ {fold_min:.0f}×) & viability (≥ {viability_min:.0f}%)",
                        f"{ex['expansion_fold']:.1f}× · {ex['viability_pct']:.1f}%",
                    ]
                )
            if state["flow_data"]:
                fl = state["flow_data"]
                rows.append(
                    [
                        f"CAR expression (≥ {car_min:.0f}%) & exhaustion (≤ {exh_max:.0f}%)",
                        f"{fl['car_expression_pct']:.1f}% · {fl['exhausted_fraction_pct']:.1f}%",
                    ]
                )
            panels.append({"title": "Latest manufacturing telemetry", "rows": rows})
        return panels

    # Actions ------------------------------------------------------------------

    def act_verify_manufacturing_awareness_and_scope(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        state["scope_verified"] = True
        state["bench_armed"] = True
        state["bench_parked"] = False
        state["clock"] += 1.0
        return [
            Event(
                "readout",
                "Verified non-operational manufacturing scope, gowning, waste segregation, and the benign immortalized teaching-cell/non-replicating model-vector boundary "
                "(strictly a synthetic cell-therapy manufacturing awareness model — NOT patient-cell manufacturing, cGMP production, or a clinical release decision).",
                {"scope_verified": True, "bench_parked": False},
            )
        ]

    def act_thaw_and_activate_t_cells(
        self, state: dict, rng: random.Random, bead_to_cell_ratio: float
    ) -> list[Event]:
        self._require_bench_ready(state)
        h = state["hidden"]
        p = self.parameters
        bead_min = float(p["bead_ratio_min"])
        bead_max = float(p["bead_ratio_max"])

        under_ratio = bead_to_cell_ratio < bead_min
        over_ratio = bead_to_cell_ratio > bead_max
        activation_valid = not under_ratio and not over_ratio

        activation_pct = round(max(15.0, min(99.0, h["activation_base_pct"] + rng.uniform(-1.5, 1.5))), 1)
        if under_ratio:
            deficit = bead_min - bead_to_cell_ratio
            activation_pct = round(max(10.0, activation_pct - 18.0 * deficit), 1)
            state["expansion_penalty_fold"] += 9.0 * deficit
            state["car_penalty_pct"] += 7.0 * deficit
        elif over_ratio:
            excess = bead_to_cell_ratio - bead_max
            activation_pct = round(min(99.0, activation_pct + 1.5 * excess), 1)
            state["exhaustion_penalty_pct"] += 1.2 * excess
        activation_alert = (not activation_valid) or activation_pct < 70.0

        state["activation_done"] = True
        state["activation_data"] = {
            "bead_to_cell_ratio": round(bead_to_cell_ratio, 2),
            "activation_pct": activation_pct,
            "under_ratio": under_ratio,
            "over_ratio": over_ratio,
            "activation_valid": activation_valid,
            "activation_alert": activation_alert,
            "activation_pass": activation_valid and not activation_alert,
        }
        state["clock"] += 1.0

        notes = []
        if under_ratio:
            notes.append(f"UNDER-STIMULATION ({bead_to_cell_ratio:.2f} < {bead_min:.1f} beads/cell)")
        elif over_ratio:
            notes.append(f"OVER-STIMULATION ({bead_to_cell_ratio:.2f} > {bead_max:.1f} beads/cell)")
        if activation_pct < 70.0:
            notes.append(f"LOW ACTIVATION ({activation_pct:.1f}% < 70%)")
        if not notes:
            notes.append("PASS (bead ratio in window, activation ≥ 70%)")

        events = [
            Event(
                "readout",
                f"T-cell activation @ {bead_to_cell_ratio:.2f} beads/cell: activation = {activation_pct:.1f}% — {'; '.join(notes)}.",
                dict(state["activation_data"]),
            )
        ]
        if not activation_valid:
            coach(
                state,
                events,
                f"Activate inside the rated {bead_min:.1f}–{bead_max:.1f} bead-to-cell ratio (e.g. 1.0) so under- or over-stimulation does not confound expansion.",
            )
        return events

    def act_transduce_with_model_vector(
        self, state: dict, rng: random.Random, moi: float
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["activation_done"]:
            raise ActionRejected(
                "Thaw and activate the teaching T cells before transducing with the model vector"
            )
        h = state["hidden"]
        p = self.parameters
        moi_min = float(p["moi_min"])
        moi_max = float(p["moi_max"])

        under_moi = moi < moi_min
        over_moi = moi > moi_max
        moi_valid = not under_moi and not over_moi

        transduction_pct = round(max(5.0, min(99.0, h["transduction_base_pct"] + rng.uniform(-2.0, 2.0))), 1)
        vector_copy_number = round(max(0.1, h["vector_copy_base"] + rng.uniform(-0.15, 0.15)), 2)
        if under_moi and h["fault"] != "low-moi-vector-transduction":
            deficit = moi_min - moi
            transduction_pct = round(max(3.0, transduction_pct - 1.8 * deficit), 1)
            state["car_penalty_pct"] += 2.2 * deficit
        elif over_moi:
            excess = moi - moi_max
            vector_copy_number = round(min(18.0, vector_copy_number + 0.18 * excess), 2)
            state["viability_penalty_pct"] += 0.9 * excess
            state["car_penalty_pct"] -= 0.4 * excess
        transduce_alert = (not moi_valid) or transduction_pct < 40.0 or vector_copy_number > 5.0

        state["transduce_done"] = True
        state["transduce_data"] = {
            "moi": round(moi, 1),
            "transduction_pct": transduction_pct,
            "vector_copy_number": vector_copy_number,
            "under_moi": under_moi,
            "over_moi": over_moi,
            "moi_valid": moi_valid,
            "transduce_alert": transduce_alert,
            "transduce_pass": moi_valid and not transduce_alert,
        }
        state["clock"] += 1.5

        notes = []
        if under_moi:
            notes.append(f"UNDER-MOI ({moi:.1f} < {moi_min:.0f} TU/cell)")
        elif over_moi:
            notes.append(f"OVER-MOI ({moi:.1f} > {moi_max:.0f} TU/cell)")
        if transduction_pct < 40.0:
            notes.append(f"LOW TRANSDUCTION ({transduction_pct:.1f}% < 40%)")
        if vector_copy_number > 5.0:
            notes.append(f"VCN TOO HIGH ({vector_copy_number:.2f} > 5.0)")
        if not notes:
            notes.append("PASS (MOI in window, transduction ≥ 40%, VCN ≤ 5)")

        events = [
            Event(
                "readout",
                f"Model-vector transduction @ MOI {moi:.1f}: transduction = {transduction_pct:.1f}%, "
                f"VCN = {vector_copy_number:.2f} — {'; '.join(notes)}.",
                dict(state["transduce_data"]),
            )
        ]
        if not moi_valid:
            coach(
                state,
                events,
                f"Transduce inside the rated MOI {moi_min:.0f}–{moi_max:.0f} window (e.g. 10) so dose errors do not mimic a poor vector lot.",
            )
        return events

    def act_expand_in_instrumented_bioreactor(
        self, state: dict, rng: random.Random, expansion_days: float
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["transduce_done"]:
            raise ActionRejected(
                "Transduce with the model vector before expanding the culture in the bioreactor"
            )
        h = state["hidden"]
        p = self.parameters
        day_min = float(p["expansion_days_min"])
        day_max = float(p["expansion_days_max"])

        under_days = expansion_days < day_min
        over_days = expansion_days > day_max
        days_valid = not under_days and not over_days

        expansion_fold = max(1.0, h["expansion_fold_base"] - state["expansion_penalty_fold"])
        viability_val = h["viability_base_pct"] - state["viability_penalty_pct"]
        exhausted_val = h["exhausted_base_pct"] + state["exhaustion_penalty_pct"]
        if under_days:
            expansion_fold *= 0.55
        elif over_days:
            excess = expansion_days - day_max
            expansion_fold *= 1.0 + 0.045 * excess
            exhausted_val += 2.2 * excess
            viability_val -= 0.6 * excess

        expansion_fold = round(max(1.0, min(420.0, expansion_fold + rng.uniform(-3.0, 3.0))), 1)
        viability_pct = round(max(10.0, min(99.0, viability_val + rng.uniform(-1.5, 1.5))), 1)
        exhausted_fraction_pct = round(max(0.5, min(65.0, exhausted_val + rng.uniform(-1.2, 1.2))), 1)
        expansion_alert = (not days_valid) or expansion_fold < 50.0 or viability_pct < 80.0 or exhausted_fraction_pct > 20.0
        curve = self._build_expansion_curve(expansion_fold, exhausted_fraction_pct)

        state["expansion_done"] = True
        state["expansion_data"] = {
            "expansion_days": round(expansion_days, 1),
            "expansion_fold": expansion_fold,
            "viability_pct": viability_pct,
            "exhausted_fraction_pct": exhausted_fraction_pct,
            "under_days": under_days,
            "over_days": over_days,
            "days_valid": days_valid,
            "expansion_alert": expansion_alert,
            "expansion_pass": days_valid and not expansion_alert,
            "expansion_curve_points": curve,
        }
        state["clock"] += 4.0

        notes = []
        if under_days:
            notes.append(f"UNDER-EXPANSION ({expansion_days:.0f} d < {day_min:.0f} d)")
        elif over_days:
            notes.append(f"OVER-EXPANSION ({expansion_days:.0f} d > {day_max:.0f} d)")
        if expansion_fold < 50.0:
            notes.append(f"LOW FOLD ({expansion_fold:.1f}× < 50×)")
        if viability_pct < 80.0:
            notes.append(f"LOW VIABILITY ({viability_pct:.1f}% < 80%)")
        if exhausted_fraction_pct > 20.0:
            notes.append(f"EXHAUSTED PHENOTYPE ({exhausted_fraction_pct:.1f}% > 20%)")
        if not notes:
            notes.append("PASS (7–14 d, fold ≥ 50×, viability ≥ 80%, exhausted ≤ 20%)")

        events = [
            Event(
                "readout",
                f"Bioreactor expansion @ {expansion_days:.0f} d (24-point growth curve): fold = {expansion_fold:.1f}×, "
                f"viability = {viability_pct:.1f}%, exhausted = {exhausted_fraction_pct:.1f}% — {'; '.join(notes)}.",
                dict(state["expansion_data"]),
            )
        ]
        if not days_valid:
            coach(
                state,
                events,
                f"Expand inside the rated {day_min:.0f}–{day_max:.0f} day window (e.g. 10 d) so duration does not confound growth and exhaustion.",
            )
        elif exhausted_fraction_pct > 20.0:
            coach(
                state,
                events,
                f"Expansion continued to {expansion_days:.0f} d and exhausted fraction reached {exhausted_fraction_pct:.1f}% — shorten culture and rest the phenotype.",
            )
        return events

    def act_sample_and_count_viability(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["expansion_done"]:
            raise ActionRejected(
                "Expand the culture in the bioreactor before sampling and counting viability"
            )
        ex = state["expansion_data"]
        viable_cells = int(max(1000, round(2.0e6 * ex["expansion_fold"] * ex["viability_pct"] / 100.0)))
        viable_cd3_pct = round(max(50.0, min(99.0, ex["viability_pct"] + 2.0 + rng.uniform(-1.0, 1.0))), 1)

        state["count_done"] = True
        state["count_data"] = {
            "viable_cells": viable_cells,
            "viability_pct": ex["viability_pct"],
            "expansion_fold": ex["expansion_fold"],
            "viable_cd3_pct": viable_cd3_pct,
        }
        state["clock"] += 1.0
        return [
            Event(
                "readout",
                f"Harvest sample: {viable_cells:,} viable cells, viability = {ex['viability_pct']:.1f}%, "
                f"expansion = {ex['expansion_fold']:.1f}×, viable CD3+ = {viable_cd3_pct:.1f}%.",
                dict(state["count_data"]),
            )
        ]

    def act_measure_car_expression_by_flow(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["count_done"]:
            raise ActionRejected(
                "Sample and count the expanded culture before measuring CAR expression by flow cytometry"
            )
        h = state["hidden"]
        p = self.parameters
        car_min = float(p["car_expression_min_pct"])

        car_expression_pct = round(
            max(1.0, min(99.0, h["car_expression_base_pct"] + state["car_penalty_pct"] + rng.uniform(-1.5, 1.5))),
            1,
        )
        exhausted_fraction_pct = float(state["expansion_data"]["exhausted_fraction_pct"])
        viable_cd3_pct = float(state["count_data"]["viable_cd3_pct"])
        car_alert = car_expression_pct < car_min

        state["flow_done"] = True
        state["flow_data"] = {
            "car_expression_pct": car_expression_pct,
            "car_expression_min_pct": car_min,
            "viable_cd3_pct": viable_cd3_pct,
            "exhausted_fraction_pct": exhausted_fraction_pct,
            "car_alert": car_alert,
            "car_pass": not car_alert,
        }
        state["clock"] += 1.5

        status = (
            f"CAR EXPRESSION ALERT ({car_expression_pct:.1f}% < {car_min:.0f}%)"
            if car_alert
            else f"PASS (CAR ≥ {car_min:.0f}%)"
        )
        events = [
            Event(
                "readout",
                f"Flow cytometry: CAR-positive = {car_expression_pct:.1f}%, viable CD3+ = {viable_cd3_pct:.1f}%, "
                f"exhausted = {exhausted_fraction_pct:.1f}% — {status}.",
                dict(state["flow_data"]),
            )
        ]
        if car_alert:
            coach(
                state,
                events,
                f"Only {car_expression_pct:.1f}% of cells are CAR-positive — check activation, MOI, and vector lot before release.",
            )
        return events

    def act_run_release_awareness_panel(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["flow_done"]:
            raise ActionRejected(
                "Measure CAR expression by flow cytometry before running the release-awareness panel"
            )
        h = state["hidden"]
        p = self.parameters
        endo_max = float(p["endotoxin_max_eu_ml"])
        vcn_max = float(p["vector_copy_max_per_cell"])
        viability_min = float(p["viability_min_pct"])

        endotoxin_eu_ml = round(max(0.02, h["endotoxin_base"] + rng.uniform(-0.03, 0.03)), 2)
        vector_copy_number = round(
            max(0.1, float(state["transduce_data"]["vector_copy_number"]) + rng.uniform(-0.1, 0.1)), 2
        )
        sterility_positive = bool(h["sterility_positive"])
        viability_pct = float(state["expansion_data"]["viability_pct"])
        oos_fields = []
        if sterility_positive:
            oos_fields.append("sterility")
        if endotoxin_eu_ml > endo_max:
            oos_fields.append("endotoxin")
        if vector_copy_number > vcn_max:
            oos_fields.append("vector_copy")
        if viability_pct < viability_min:
            oos_fields.append("viability")
        release_pass = not oos_fields

        state["release_done"] = True
        state["release_data"] = {
            "sterility_positive": sterility_positive,
            "endotoxin_eu_ml": endotoxin_eu_ml,
            "endotoxin_max_eu_ml": endo_max,
            "vector_copy_number": vector_copy_number,
            "vector_copy_max_per_cell": vcn_max,
            "viability_pct": viability_pct,
            "viability_min_pct": viability_min,
            "oos_fields": oos_fields,
            "release_pass": release_pass,
        }
        state["clock"] += 2.0

        status = (
            f"RELEASE OUT OF SPECIFICATION ({', '.join(oos_fields)})"
            if oos_fields
            else "PASS (sterility negative, endotoxin/VCN/viability in window)"
        )
        events = [
            Event(
                "readout",
                f"Release-awareness panel: sterility = {'POSITIVE' if sterility_positive else 'negative'}, "
                f"endotoxin = {endotoxin_eu_ml:.2f} EU/mL, VCN = {vector_copy_number:.2f}, "
                f"viability = {viability_pct:.1f}% — {status}.",
                dict(state["release_data"]),
            )
        ]
        if oos_fields:
            coach(
                state,
                events,
                f"Release result is out of specification for {', '.join(oos_fields)} — hold the batch and investigate before any mock release.",
            )
        return events

    def act_audit_chain_of_identity_and_traceability(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        self._require_bench_ready(state)
        if not state["release_done"]:
            raise ActionRejected(
                "Run the release-awareness panel before auditing chain of identity and traceability"
            )
        records_audited = 12
        identity_pass = True
        state["identity_done"] = True
        state["identity_data"] = {
            "records_audited": records_audited,
            "identity_pass": identity_pass,
        }
        state["clock"] += 1.0
        return [
            Event(
                "readout",
                f"Chain-of-identity audit: {records_audited} batch records reviewed from thaw to harvest; chain of identity intact.",
                dict(state["identity_data"]),
            )
        ]

    def act_park_bioreactor_and_segregate_waste(
        self, state: dict, rng: random.Random
    ) -> list[Event]:
        was_armed = state["bench_armed"]
        state["bench_armed"] = False
        state["bench_parked"] = True
        state["clock"] += 0.5
        msg = (
            "Parked the instrumented bioreactor, segregated vector-containing waste, and returned the manufacturing suite to safe standby."
            if was_armed
            else "Confirmed the bioreactor is parked, waste is segregated, and the suite is in safe standby."
        )
        return [Event("info", msg, {"bench_armed": False, "bench_parked": True})]

    def act_submit_cell_therapy_manufacturing_triage(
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
                f"Submitted CAR-T manufacturing triage: finding='{finding}', corrective_action='{corrective_action}'.",
            )
        ]

    # Evaluation ---------------------------------------------------------------

    def evaluate(self, state: dict) -> dict[str, tuple[bool | None, str]]:
        h = state["hidden"]
        p = self.parameters
        bead_min = float(p["bead_ratio_min"])
        bead_max = float(p["bead_ratio_max"])
        moi_min = float(p["moi_min"])
        moi_max = float(p["moi_max"])
        day_min = float(p["expansion_days_min"])
        day_max = float(p["expansion_days_max"])
        viability_min = float(p["viability_min_pct"])
        fold_min = float(p["expansion_fold_min"])
        car_min = float(p["car_expression_min_pct"])
        exh_max = float(p["exhausted_fraction_max_pct"])

        fault = h["fault"]
        report = state["report"] or {}
        finding = report.get("finding")
        action = report.get("corrective_action")

        results: dict[str, tuple[bool | None, str]] = {}

        results["manufacturing-awareness-and-scope-verified"] = (
            state["scope_verified"],
            "Verified non-operational scope, gowning, waste segregation, and the benign teaching-cell/model-vector boundary."
            if state["scope_verified"]
            else "Verify non-operational scope, gowning, waste segregation, and the teaching-cell boundary before running the suite.",
        )

        activation_ok = bool(
            state["activation_done"]
            and state["activation_data"]
            and state["activation_data"]["activation_valid"]
        )
        if activation_ok and state["activation_data"]:
            ac = state["activation_data"]
            activation_detail = (
                f"Activated inside the rated {bead_min:.1f}–{bead_max:.1f} bead-to-cell window (activation = {ac['activation_pct']:.1f}%)."
            )
        elif state["activation_done"]:
            activation_detail = (
                f"Activated, but the bead ratio was outside the rated {bead_min:.1f}–{bead_max:.1f} window."
            )
        else:
            activation_detail = (
                f"Activate inside the rated {bead_min:.1f}–{bead_max:.1f} CD3/CD28 bead-to-cell window."
            )
        results["activation-bead-ratio-in-window"] = (activation_ok, activation_detail)

        transduce_ok = bool(
            state["transduce_done"]
            and state["transduce_data"]
            and state["transduce_data"]["moi_valid"]
        )
        if transduce_ok and state["transduce_data"]:
            tr = state["transduce_data"]
            transduce_detail = (
                f"Transduced inside the rated MOI window (transduction = {tr['transduction_pct']:.1f}%, VCN = {tr['vector_copy_number']:.2f})."
            )
        elif state["transduce_done"]:
            transduce_detail = (
                f"Transduced, but MOI was outside the rated {moi_min:.0f}–{moi_max:.0f} window."
            )
        else:
            transduce_detail = (
                f"Transduce inside the rated MOI {moi_min:.0f}–{moi_max:.0f} window."
            )
        results["transduction-moi-in-window"] = (transduce_ok, transduce_detail)

        expansion_ok = bool(
            state["expansion_done"]
            and state["expansion_data"]
            and state["expansion_data"]["days_valid"]
        )
        if expansion_ok and state["expansion_data"]:
            ex = state["expansion_data"]
            expansion_detail = (
                f"Expanded inside the rated window (fold = {ex['expansion_fold']:.1f}×, viability = {ex['viability_pct']:.1f}%, exhausted = {ex['exhausted_fraction_pct']:.1f}%)."
            )
        elif state["expansion_done"] and state["expansion_data"]:
            ex = state["expansion_data"]
            expansion_detail = (
                f"Expanded, but fold ({ex['expansion_fold']:.1f}×), viability ({ex['viability_pct']:.1f}%), exhausted fraction ({ex['exhausted_fraction_pct']:.1f}%), or duration was outside the rated window."
            )
        else:
            expansion_detail = (
                f"Expand {day_min:.0f}–{day_max:.0f} d and confirm fold ≥ {fold_min:.0f}×, viability ≥ {viability_min:.0f}%, exhausted ≤ {exh_max:.0f}%."
            )
        results["expansion-window-and-fold-assessed"] = (expansion_ok, expansion_detail)

        flow_ok = bool(
            state["flow_done"]
            and state["flow_data"]
        )
        if flow_ok and state["flow_data"]:
            fl = state["flow_data"]
            flow_detail = (
                f"Measured CAR expression inside the release window (CAR-positive = {fl['car_expression_pct']:.1f}%)."
            )
        elif state["flow_done"]:
            flow_detail = (
                f"Measured CAR expression, but CAR-positive fraction was below {car_min:.0f}%."
            )
        else:
            flow_detail = (
                f"Measure CAR surface expression by flow cytometry (≥ {car_min:.0f}% CAR-positive)."
            )
        results["car-expression-measured"] = (flow_ok, flow_detail)

        release_ok = bool(
            state["release_done"]
            and state["release_data"]
        )
        if release_ok and state["release_data"]:
            rl = state["release_data"]
            release_detail = (
                f"Release-awareness panel passed (sterility negative, endotoxin = {rl['endotoxin_eu_ml']:.2f} EU/mL, VCN = {rl['vector_copy_number']:.2f})."
            )
        elif state["release_done"] and state["release_data"]:
            release_detail = (
                f"Release-awareness panel out of specification: {', '.join(state['release_data']['oos_fields'])}."
            )
        else:
            release_detail = "Run the release-awareness panel before any mock release review."
        results["release-panel-assessed"] = (release_ok, release_detail)

        identity_ok = bool(
            state["identity_done"]
            and state["identity_data"]
            and state["identity_data"]["identity_pass"]
        )
        if identity_ok and state["identity_data"]:
            identity_detail = (
                f"Audited {state['identity_data']['records_audited']} batch records and confirmed chain of identity."
            )
        else:
            identity_detail = "Audit chain of identity and traceability from thaw to harvest."
        results["identity-chain-audited"] = (identity_ok, identity_detail)

        park_safe = state["bench_parked"] and not state["bench_armed"]
        results["bioreactor-parked-safe"] = (
            park_safe,
            "Parked the bioreactor, segregated waste, and returned the suite to safe standby."
            if park_safe
            else "Park the bioreactor, segregate waste, and return the suite to safe standby before submitting.",
        )

        expected_finding = EXPECTED_FINDING[fault]
        results["manufacturing-fault-classified"] = (
            finding == expected_finding,
            f"Diagnosed finding '{finding}' (expected '{expected_finding}').",
        )

        all_diagnostics = (
            state["scope_verified"]
            and activation_ok
            and transduce_ok
            and state["expansion_done"]
            and state["expansion_data"] is not None
            and state["expansion_data"]["days_valid"]
            and state["count_done"]
            and state["flow_done"]
            and state["release_done"]
            and state["identity_done"]
            and park_safe
        )
        expected_action = EXPECTED_CORRECTIVE_ACTION[fault]
        action_ok = (action == expected_action) and all_diagnostics
        results["corrective-action-matched"] = (
            action_ok,
            f"Selected corrective action '{action}' (expected '{expected_action}'; requires complete manufacturing diagnostics and safe bioreactor park).",
        )
        return results

    def reveal(self, state: dict) -> list[str]:
        h = state["hidden"]
        return [
            f"Hidden cell-therapy manufacturing fault: {h['fault']}.",
            (
                f"True activation & transduction state: activation = {h['activation_base_pct']:.1f}%, "
                f"transduction = {h['transduction_base_pct']:.1f}%, VCN = {h['vector_copy_base']:.2f}."
            ),
            (
                f"True expansion & release state: fold = {h['expansion_fold_base']:.1f}×, "
                f"viability = {h['viability_base_pct']:.1f}%, exhausted = {h['exhausted_base_pct']:.1f}%, "
                f"sterility positive = {h['sterility_positive']}, endotoxin = {h['endotoxin_base']:.2f} EU/mL."
            ),
        ]
