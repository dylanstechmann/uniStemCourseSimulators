"""Laboratory Safety and Biosafety 0.5.0: recomputed keys, stated source facts, schedule, project route and grading.

Numeric keys are recomputed here (probability × consequence, fault-tree common-cause floor, well-mixed ACH room
clearance, Q = v × A, two-stage HEPA LRV, C₁V₁ = C₂V₂, N = N₀ × 10^(−t/D) with heating lag and Bigelow z-scaling,
repeated-exposure cumulative risk, steady-state vapor box model) or checked against the paragraph of the federal text
the item cites. Same-AI checks, not human review.
"""

from __future__ import annotations

import csv
import json
import math
from pathlib import Path

import pytest

from courselab.grading import grade
from courselab.schemas import AttemptRequest
from courselab.variants import resolve_variant
from tests.content._symbolic_graph_helpers import (
    assert_structured_rubric_items,
    assert_symbolic_and_graph_items,
)

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/lab-biosafety"
MANIFEST = json.loads((COURSE / "course.json").read_text(encoding="utf-8"))
BANK = {q["id"]: q for q in json.loads((COURSE / "question-banks/practice.json").read_text(encoding="utf-8"))["questions"]}
CARDS = json.loads((COURSE / "question-banks/retrieval-cards.json").read_text(encoding="utf-8"))["cards"]
CASES = json.loads((COURSE / "rubrics/case-studio.json").read_text(encoding="utf-8"))["cases"]
READINGS = {lesson["id"]: (COURSE / lesson["reading"]).read_text(encoding="utf-8")
            for module in MANIFEST["modules"] for lesson in module["lessons"]}
SYLLABUS = (COURSE / "syllabus.md").read_text(encoding="utf-8")
CROSSWALK = (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
REGISTRY = {s["id"]: s for s in json.loads((ROOT / "content/sources/registry.json").read_text(encoding="utf-8"))["sources"]}
SOURCE_MAP = {entry["module_id"]: entry for entry in json.loads((COURSE / "source-map.json").read_text(encoding="utf-8"))["modules"]}
MATRIX_PATH = COURSE / "labs/oversight-triage-matrix.csv"


def stated(text, *phrases):
    missing = [phrase for phrase in phrases if phrase not in text]
    assert not missing, missing


# Recomputed key and a named misconception for every numeric item.
KEYS = {
    "1:risk-score": (4 * 3, 4 + 3),  # adding the scores
    "1:residual-score": (2 * 3, 4 * 3),  # forgetting the control
    "1:aerosol-release": (5e8 * 2.0 * 1e-6, 5e8 * 1e-6),  # ignoring the volume
    "3:inflow-volume": (100 * 6.0 * 8.0 / 12, 100 * 6.0 * 8.0),  # inches left as feet
    "3:raised-sash": (400 / (6.0 * 12.0 / 12), 100.0),  # assuming velocity is unchanged
    "3:a1-exhaust": (0.30 * 600, 0.70 * 600),  # the recirculated share
    "3:uv-threshold": (40, 400),
    "4:bleach-volume": (2000 * 1000 / 60000, 2000 * 1000 / 6000),  # 6% read as 6,000 ppm
    "4:bleach-ppm": (75000 / 50, 7.5 / 50 * 1000),
    "4:sal-time": (12 * 1.8, 6 * 1.8),  # to one survivor only
    "4:survivors": (1e6 * 10 ** (-9.0 / 1.8), 1e6 * 10 ** (-1.8 / 9.0)),  # inverted exponent
    "4:lag": (22 + 12 * 1.5, 12 * 1.5),  # ignoring the lag
    "5:hbv-days": (10, 30),
    "5:medical-records": (8 + 30, 30),  # forgetting the employment period
    "5:training-records": (3, 30),
    "6:sds-ppe": (8, 2),
    "6:sds-spill": (6, 4),
    "6:un-category-b": (3373, 2814),  # the Category A number
    "6:pressure": (95, 9.5),
    "project:rehearsal-ranking": (12, 7),
    "project:rehearsal-inflow": (100 * 5.0 * 10.0 / 12, 100 * 5.0 * 10.0),
    "project:rehearsal-bleach": (500 * 5000 / 75000, 500 * 5000 / 7500),
    "project:rehearsal-autoclave": (20 + 12 * 1.5, 12 * 1.5),
    # Wave 6M synthetic derivation-level additions (one per core module).
    "1:layered-barrier-ccf": (
        (0.00125 + (1 - 0.00125) * 0.12 * 0.050 * 0.10) * 100,
        0.12 * 0.050 * 0.10 * 100,  # ignoring common-cause failure floor
    ),
    "2:room-ach-clearance": (math.log(1000) / 12.0 * 60.0, math.log10(1000) / 12.0 * 60.0),  # log10 instead of ln
    "3:hepa-two-stage-lrv": (
        -math.log10((1 - 0.9997) * (1 - 0.9999)),
        -math.log10(1 - 0.9997),  # single stage only
    ),
    "4:bigelow-z-cold-spot": (
        12 * 1.80 * 10 ** ((121.0 - 117.0) / 10.0),
        12 * 1.80 * 10 ** ((117.0 - 121.0) / 10.0),  # reversed temperature sign
    ),
    "5:cumulative-exposure-prob": ((1 - (1 - 0.00250) ** 120) * 100, 120 * 0.00250 * 100),  # linear sum n*p
    "6:vapor-box-steady-state": ((180.0 / (12.0 * 0.500)) * 24.45 / 80.0, (180.0 / 12.0) * 24.45 / 80.0),  # no K_mix
    # Wave 23 awareness-level additions (Lesson 7 exposure monitoring, Lesson 8 oversight triage).
    "7:twa-two-segments": (2.25, 18.0 / 6.0),  # dividing by sampled hours only
    "7:sample-air-concentration": (0.90 / 0.090, 0.0100),  # leaving the volume in litres
    "7:percent-of-limit": (30.0, 8.00 / 2.40 * 100.0),  # inverting the limit-to-TWA ratio
    "8:total-large-scale-volume": (3 * 4.0, 4.0 / 3.0),  # dividing by vessel count instead of multiplying
    "8:triage-matrix-ibc-fraction": (7 / 8 * 100.0, 100.0),  # counting every row as requiring IBC review
}


def item_id(key):
    lesson, slug = key.split(":")
    return f"lab-biosafety-{lesson}:{slug}"


def shown(value, sig):
    if not sig:
        return f"{value:g}"
    return f"{value:.{max(0, sig - 1 - math.floor(math.log10(abs(value))))}f}"


def test_every_numeric_item_has_a_recomputed_key():
    assert {qid for qid, q in BANK.items() if q["type"] == "numeric"} == {item_id(key) for key in KEYS}


@pytest.mark.parametrize("key", sorted(KEYS))
def test_numeric_keys_and_misconceptions(key):
    raw_item = BANK[item_id(key)]
    item = resolve_variant(raw_item, "base") if "randomization" in raw_item else raw_item
    spec = item["solution_spec"]
    sig = spec["significant_figures"]
    value, wrong = KEYS[key]
    if sig:
        assert float(shown(value, sig)) == pytest.approx(spec["answer"], rel=1e-9)
        assert item["prompt"].endswith("to three significant figures.")
        assert not grade(item, AttemptRequest(response=shown(spec["answer"], sig) + "0")).correct
    else:
        assert value == pytest.approx(spec["answer"]) and item["prompt"].endswith("Enter the number only.")
    assert grade(item, AttemptRequest(response=shown(spec["answer"], sig))).correct
    assert not grade(item, AttemptRequest(response=shown(wrong, sig))).correct


def test_choice_items_accept_only_the_key():
    for qid, item in BANK.items():
        if item["type"] == "single_choice":
            accepted = [i for i in range(len(item["options"])) if grade(item, AttemptRequest(response=str(i))).correct]
            assert accepted == [item["solution_spec"]["answer"]], qid
        elif item["type"] == "multiple_select":
            key = item["solution_spec"]["answer"]
            wrong = next(i for i in range(len(item["options"])) if i not in key)
            assert grade(item, AttemptRequest(response=key)).score == pytest.approx(2.0)
            assert grade(item, AttemptRequest(response=[*key, wrong])).score < 2.0, qid


def test_readings_state_the_sourced_facts():
    stated(READINGS["lab-biosafety-1"], "six-step", "less than 20%", "correlate with, but do not equate to")
    stated(READINGS["lab-biosafety-2"], "immunocompetent adult humans", "self-closing, lockable doors", "in-line HEPA filters")
    stated(READINGS["lab-biosafety-3"], "75 linear feet per minute", "100 lfm", "1,200 cubic feet per minute", "0.5 inches of water",
           "40 µW/cm²", "never be used for cell culture materials", "Q = 100 × 2.67 = 267", "80 lfm")
    stated(READINGS["lab-biosafety-4"], "20 minutes at 121 °C", "less than one in a million", "500–6000 mg/L", "83.3 mL", "30.3 mL",
           "18 + 24 = 42 min")
    stated(READINGS["lab-biosafety-5"], "within 10 working days", "duration of employment plus 30 years", "training records for 3 years",
           "at least annually", "(d)(4)(iii)(A)", "BSL-2 practices, engineering controls and facilities")
    stated(READINGS["lab-biosafety-6"], "at least annually", "Chemical Hygiene Officer", "UN 2814", "UN 3373", "95 kPa", "−40 °C to +55 °C",
           "| 8 | Exposure controls/personal protection |")
    stated(READINGS["lab-biosafety-7"], "awareness-level extension", "respirator selection", "hierarchy of controls",
           "medical evaluation", "fit testing", "tuberculosis", "occupational-health", "respiratory protection program",
           "exposure monitoring", "time-weighted average", "2.25", "10.0", "30.0%")
    stated(READINGS["lab-biosafety-8"], "awareness-level", "NIH Guidelines", "Institutional Biosafety Committee", "select agents and toxins",
           "CDC Import Permit Program", "USDA APHIS", "BSL-3", "ABSL-3", "large-scale", "biosafety officer", "responsible official",
           "regulator", "labs/oversight-triage-matrix.csv", "12.0", "87.5%", "synthetic-original")


def test_worked_example_arithmetic():
    assert round(100 * 5.0 * 10.0 / 12) == 417 and round(100 * 4.0 * 8.0 / 12) == 267
    assert round(267 / (4.0 * 10.0 / 12)) == 80
    assert round(1000 * 5000 / 60000, 1) == 83.3 and round(500 * 5000 / 82500, 1) == 30.3
    assert 18 + 12 * 2.0 == 42 and 15 + 12 * 2.0 == 39 and 20 + 12 * 1.5 == 38
    stated(READINGS["lab-biosafety-project-guide"], "417 cubic feet per minute", "33.3 mL", "38 min", "4 × 3 = 12", "2 × 3 = 6")
    assert (6.0 * 2.0 + 1.5 * 4.0) / 8.0 == 2.25 and (8.0 * 1.5 + 2.0 * 5.0) / 8.0 == 2.75
    assert 0.90 / 0.090 == 10.0 and 1.20 / 0.150 == 8.0
    assert 2.40 / 8.00 * 100 == 30.0 and 3.00 / 12.0 * 100 == 25.0
    assert 3 * 4.0 == 12.0 and 5 * 2.5 == 12.5 and 7 / 8 * 100 == 87.5


def test_oversight_triage_matrix_is_synthetic_and_consistent():
    with MATRIX_PATH.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == 8 and len({row["case_id"] for row in rows}) == 8
    assert all(row["data_status"] == "synthetic-original" for row in rows)
    yes = [row["case_id"] for row in rows if row["ibc_review_before_work"] == "yes"]
    no = [row["case_id"] for row in rows if row["ibc_review_before_work"] == "no"]
    assert yes == ["OT-02", "OT-03", "OT-04", "OT-05", "OT-06", "OT-07", "OT-08"]
    assert no == ["OT-01"]
    assert len(yes) / len(rows) * 100 == pytest.approx(BANK["lab-biosafety-8:triage-matrix-ibc-fraction"]["solution_spec"]["answer"])
    large = next(row for row in rows if row["case_id"] == "OT-08")
    vessels = int(large["vessels"])
    per_vessel = float(large["litres_per_vessel"])
    total = float(large["total_litres"])
    assert vessels == 3 and per_vessel == 4.0 and total == pytest.approx(vessels * per_vessel) == 12.0
    assert total > 10.0
    assert BANK["lab-biosafety-8:total-large-scale-volume"]["solution_spec"]["answer"] == pytest.approx(3 * 4.0)
    assert "synthetic-original" in READINGS["lab-biosafety-8"]


def test_schedule_project_and_policy():
    weeks = MANIFEST["duration"]["weeks"]
    scheduled = [lesson for week in weeks for lesson in week["lesson_ids"]]
    lessons = [lesson["id"] for module in MANIFEST["modules"] for lesson in module["lessons"]]
    assert len(weeks) == 8 and MANIFEST["duration"]["instructional_weeks"] == 8
    assert sorted(scheduled) == sorted(lessons) == sorted(set(lessons))
    assert len(lessons) == len(MANIFEST["modules"]) == 9
    assert len(MANIFEST["outcomes"]) == 6 and len(MANIFEST["lesson_objectives"]) == 30
    assert MANIFEST["maturity"] == "partial" and MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["review"]["status"] == "unreviewed" and MANIFEST["workload"]["estimated_total_hours"] is None
    assert len([c for c in CASES if ":project-m" in c["id"]]) == 5
    assert all(c["points"] == 0 for case in CASES for c in case["rubric"])
    assert "#/bench/class-ii-bsc-session-with-spill" in READINGS["lab-biosafety-3"]


def test_sources_and_comparator():
    for sid in ("osha-29cfr1910-1030-bloodborne-pathogens", "osha-29cfr1910-1450-laboratory-standard",
                "osha-29cfr1910-1200-hazard-communication", "cdc-nih-bmbl-6"):
        assert REGISTRY[sid]["reuse_mode"] == "adapted" and "lab-biosafety" in REGISTRY[sid]["mapped_courses"]
    comparator = REGISTRY["absa-cbsp-examination-content"]
    assert comparator["reuse_mode"] == "link-only-comparator" and not comparator["permissions"]["quotation"]
    stated(CROSSWALK, "agent-run comparison", "Absent by design", "establishes no equivalence, eligibility, credit or endorsement")


def test_wave_6m_deepening_inventory_and_derivations():
    assert MANIFEST["version"] == "0.5.0"
    assert f"Version: {MANIFEST['version']}." in SYLLABUS
    assert len(BANK) == 99
    assert sum(1 for q in BANK.values() if q["type"] == "symbolic") == 4
    assert sum(1 for q in BANK.values() if q["type"] == "graph") == 3
    assert sum(1 for q in BANK.values() if q["type"] == "structured") == 3
    numeric = [q for q in BANK.values() if q["type"] == "numeric"]
    sig = sum(1 for q in numeric if q["solution_spec"]["significant_figures"])
    assert len(numeric) == 34 and sig == 16
    assert sum(1 for q in BANK.values() if "randomization" in q) == 24
    assert f"Of the {len(numeric)} numerical answers, 0 require units, {sig} check significant figures" in " ".join(
        MANIFEST["limitations"]
    )
    assert len(CARDS) == 40
    assert len(CASES) == 6
    assert MANIFEST["learner_resources"] == ["labs/oversight-triage-matrix.csv"]
    history = [entry for entry in MANIFEST["history"] if entry["version"] == "0.5.0"]
    assert len(history) == 1 and history[0]["date"] == "2027-01-01"
    stated(history[0]["summary"], "Lessons 7", "8 (oversight beyond BSL-2", "75 -> 99", "32 -> 40", "partial", "unreviewed", "formative-only")
    stated(CROSSWALK, "version 0.5.0", "2027-01-01", "75 → 99", "32 → 40")
    for i in range(1, 7):
        text = READINGS[f"lab-biosafety-{i}"]
        dd = text.count("$$")
        assert dd >= 6 and dd % 2 == 0
        assert r"\right](" not in text
        stated(text, "## First-principles derivation", "## Quantitative scaling and regime comparison",
               "## Model breakdown and operational confounders")
    for assessment in MANIFEST["assessments"]:
        if assessment["question_ids"]:
            assert assessment["points"] == sum(BANK[qid]["points"] for qid in assessment["question_ids"])


def test_lab_biosafety_symbolic_and_graph_items_grade():
    assert_symbolic_and_graph_items(
        BANK,
        [
            (
                "lab-biosafety-2:symbolic-room-air-changes-per-hour",
                "Q_m3h * (1 / V_room)",
                "V_room / Q_m3h",
            ),
            (
                "lab-biosafety-3:symbolic-hepa-penetration-fraction",
                "-eta_hepa + 1",
                "1 / eta_hepa",
            ),
            (
                "lab-biosafety-7:symbolic-twa-expression",
                "t_s * C_s / T_shift",
                "C_s * T_shift / t_s",
            ),
            (
                "lab-biosafety-8:symbolic-total-culture-volume",
                "V_each * n_vessels",
                "V_each / n_vessels",
            ),
        ],
        (
            "lab-biosafety-3:graph-bsc-face-velocity-vs-sash-height",
            "lab-biosafety-4:graph-bleach-stock-volume-vs-target-ppm",
            "lab-biosafety-7:graph-twa-vs-sampled-duration",
        ),
    )


def test_lab_biosafety_structured_items_grade():
    assert_structured_rubric_items(
        BANK,
        (
            "lab-biosafety-4:decontamination-log-reduction-audit-structured",
            "lab-biosafety-7:respiratory-exposure-awareness-triage-structured",
            "lab-biosafety-8:oversight-triage-audit-structured",
        ),
    )


def test_new_lesson_sources_and_scope_guardrails():
    assert set(SOURCE_MAP["lab-biosafety-module-7"]["source_ids"]) == {
        "osha-respiratory-protection", "cdc-nih-bmbl-6", "absa-cbsp-examination-content"
    }
    assert set(SOURCE_MAP["lab-biosafety-module-8"]["source_ids"]) == {
        "nih-biosafety-biosecurity-policy", "cdc-aphis-federal-select-agent-program",
        "cdc-import-permit-program", "usda-aphis-biotechnology-permits",
        "cdc-nih-bmbl-6", "absa-cbsp-examination-content",
    }
    assert len([entry for entry in MANIFEST["modules"] if entry["id"] in {"lab-biosafety-module-7", "lab-biosafety-module-8"}]) == 2
    lesson7 = READINGS["lab-biosafety-7"].casefold()
    lesson8 = READINGS["lab-biosafety-8"].casefold()
    for phrase in ("does not teach respirator selection", "fit-test", "medical", "gives no medical advice", "no operational"):
        assert phrase in lesson7, phrase
    for phrase in ("strictly awareness-level and non-operational", "does not provide the select-agent list",
                   "not legal advice", "does not give construction specifications"):
        assert phrase in lesson8, phrase
    forbidden_agent_names = (
        "bacillus anthracis", "yersinia pestis", "francisella tularensis", "ebola virus",
        "variola virus", "botulinum", "ricin", "burkholderia pseudomallei",
    )
    for name in forbidden_agent_names:
        assert name not in lesson8 and name not in lesson7, name
    for assessment_id in ("lab-biosafety-7-practice", "lab-biosafety-8-practice"):
        assessment = next(a for a in MANIFEST["assessments"] if a["id"] == assessment_id)
        assert assessment["points"] == sum(BANK[qid]["points"] for qid in assessment["question_ids"])
    for lesson_id in ("lab-biosafety-7", "lab-biosafety-8"):
        lesson = next(
            lesson for module in MANIFEST["modules"] for lesson in module["lessons"]
            if lesson["id"] == lesson_id
        )
        assert len(lesson["objectives"]) == 3
        assert all(q["feedback"]["lesson_ids"] == [lesson_id] for qid, q in BANK.items() if qid.startswith(f"{lesson_id}:"))
        assert all(qid in BANK for qid in lesson["question_ids"])
        assert {card["lesson_id"] for card in CARDS if card["id"] in lesson["card_ids"]} == {lesson_id}

