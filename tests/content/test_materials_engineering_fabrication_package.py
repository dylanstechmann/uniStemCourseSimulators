"""Independent checks for the synthetic fabrication design-review package.

All 54 base numeric answers and 54 authored variants are recomputed from first
principles, with misconception and tolerance-boundary checks. All three public
CSVs are recomputed row by row. Agent-run checks are not engineering,
statistical, metrology, standards, supplier or production-release review.
"""
from __future__ import annotations

import csv
import json
import math
import re
from pathlib import Path

import jsonschema
import pytest
from referencing import Registry, Resource

from courselab.grading import grade
from courselab.schemas import AttemptRequest
from courselab.variants import resolve_variant

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/materials-engineering-fabrication"
CID = "materials-engineering-fabrication"
MANIFEST = json.loads((COURSE / "course.json").read_text(encoding="utf-8"))
BANK = {q["id"]: q for q in json.loads((COURSE / "question-banks/practice.json").read_text())["questions"]}
CARDS = json.loads((COURSE / "question-banks/retrieval-cards.json").read_text())["cards"]
CASES = json.loads((COURSE / "rubrics/case-studio.json").read_text())["cases"]
REGISTRY = {s["id"]: s for s in json.loads((ROOT / "content/sources/registry.json").read_text())["sources"]}
CURRICULUM = json.loads((ROOT / "content/curriculum-map.json").read_text())
LESSONS = [lesson for module in MANIFEST["modules"] for lesson in module["lessons"]]
READINGS = {lesson["id"]: (COURSE / lesson["reading"]).read_text(encoding="utf-8") for lesson in LESSONS}
OBJECTIVES = {o["id"]: o for o in MANIFEST["lesson_objectives"]}
OUTCOMES = {o["id"] for o in MANIFEST["outcomes"]}


def load_csv(relative):
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def item_id(key):
    lesson, slug = key.split(":")
    return f"{CID}-{lesson}:{slug}"


# (base expected, base misconception, variant expected, variant misconception).
# Every formula is independent of the authoring generator and its solution text.
NUMERIC_FORMS = {
    "1:annual-cost": (12000 + 4000 * 3, 12000 * 4000 + 3, 18000 + 6000 * 2.5, 18000 * 6000 + 2.5),
    "1:good-throughput": (min(80, 60, 100) * 0.95, max(80, 60, 100) * 0.95, min(90, 72, 110) * 0.90, max(90, 72, 110) * 0.90),
    "1:lifecycle-energy": (500 * (40 + 12 - 4), 500 * (40 - 4), 750 * (35 + 15 - 5), 750 * (35 - 5)),
    "2:property-change": ((230 - 200) / 200 * 100, 230 / 200 * 100, (207 - 180) / 180 * 100, 207 / 180 * 100),
    "2:residual-stress": (120 + (-45), 120 - (-45), 150 + (-60), 150 - (-60)),
    "2:porosity-strength": (250 * (1 - 0.04) ** 2, 250 * (1 - 0.04), 300 * (1 - 0.03) ** 2, 300 * (1 - 0.03)),
    "3:route-yield": (0.98 * 0.95 * 0.90 * 100, (0.98 + 0.95 + 0.90) / 3 * 100, 0.97 * 0.96 * 0.92 * 100, (0.97 + 0.96 + 0.92) / 3 * 100),
    "3:powder-input": (100 / 0.92, 100 * 0.92, 80 / 0.94, 80 * 0.94),
    "3:cost-crossover": ((15000 - 5000) / (8 - 5), (15000 - 5000) / (8 + 5), (18000 - 6000) / (9 - 6), (18000 - 6000) / (9 + 6)),
    "4:wc-clearance": (10.20 - 10.10, 10.20 - 10.00, 12.30 - 12.12, 12.30 - 12.00),
    "4:wc-interference": (10.16 - 10.00, 10.16 - 10.10, 20.20 - 20.02, 20.20 - 20.10),
    "4:wc-rss-difference": (
        0.02 + 0.03 + 0.04 - math.sqrt(0.02**2 + 0.03**2 + 0.04**2),
        math.sqrt(0.02**2 + 0.03**2 + 0.04**2),
        0.025 + 0.03 + 0.045 - math.sqrt(0.025**2 + 0.03**2 + 0.045**2),
        math.sqrt(0.025**2 + 0.03**2 + 0.045**2),
    ),
    "5:tolerance-resolution": (0.20 / 0.01, 0.20 * 0.01, 0.30 / 0.02, 0.30 * 0.02),
    "5:cp": ((10.2 - 9.8) / (6 * 0.05), (10.2 - 9.8) / (3 * 0.05), (20.3 - 19.8) / (6 * 0.06), (20.3 - 19.8) / (3 * 0.06)),
    "5:cpk": (
        min((10.2 - 10.1) / (3 * 0.04), (10.1 - 9.8) / (3 * 0.04)),
        (10.2 - 9.8) / (6 * 0.04),
        min((20.2 - 20.12) / (3 * 0.05), (20.12 - 19.8) / (3 * 0.05)),
        (20.2 - 19.8) / (6 * 0.05),
    ),
    "6:risk-priority": (8 * 4 * 5, 8 + 4 + 5, 9 * 3 * 6, 9 + 3 + 6),
    "6:first-articles": (18 / 24 * 100, 6 / 24 * 100, 21 / 28 * 100, 7 / 28 * 100),
    "6:verified-closure": (6 / 12 * 100, 6 / 6 * 100, 8 / 16 * 100, 8 / 8 * 100),
    "7:p03-clearance": (10.06 - 9.98, 10.06 + 9.98, 10.10 - 10.01, 10.10 + 10.01),
    "7:l02-cpk": (
        min((10.10 - 10.01) / (3 * 0.02), (10.01 - 9.90) / (3 * 0.02)),
        (10.10 - 9.90) / (6 * 0.02),
        min((10.10 - 10.04) / (3 * 0.025), (10.04 - 9.90) / (3 * 0.025)),
        (10.10 - 9.90) / (6 * 0.025),
    ),
    "7:l01-yield": (4 / 4 * 100, 4 / 8 * 100, 3 / 4 * 100, 3 / 8 * 100),
    "8:r02-wc-clearance": (10.04 - 10.00, 10.04 + 10.00, 10.15 - 10.00, 10.15 + 10.00),
    "8:r04-rss": (math.sqrt(0.01**2 + 0.02**2 + 0.02**2), 0.01 + 0.02 + 0.02, math.sqrt(0.02**2 + 0.02**2 + 0.03**2), 0.02 + 0.02 + 0.03),
    "8:r05-lot-yield": (18 / 20 * 100, 2 / 20 * 100, 22 / 25 * 100, 3 / 25 * 100),
    "9:catalog-slicer-gap": (45.0 - 36.0, 45.0 + 36.0, 68.0 - 56.0, 68.0 + 56.0),
    "9:solid-mass-bound": (40.0 * 1.25, 40.0 / 1.25, 60.0 * 1.20, 60.0 / 1.20),
    "9:measured-slicer-error": (
        abs(40.0 - 36.0) / 40.0 * 100,
        abs(40.0 - 36.0) / 36.0 * 100,
        abs(64.0 - 56.0) / 64.0 * 100,
        abs(64.0 - 56.0) / 56.0 * 100,
    ),
    "10:chvorinov-time": (
        2.5 * (240 / 120) ** 2,
        2.5 * (240 / 120),
        3.2 * (450 / 150) ** 2,
        3.2 * (450 / 150),
    ),
    "10:pattern-allowance": (
        150 * (1 + 0.06 / 3),
        150 * (1 + 0.06),
        200 * (1 + 0.045 / 3),
        200 * (1 + 0.045),
    ),
    "10:thermal-mismatch-stress": (
        80000 * abs(22 - 12) * 1e-6 * 150,
        80000 * (22 + 12) * 1e-6 * 150,
        100000 * abs(18 - 10) * 1e-6 * 125,
        100000 * (18 + 10) * 1e-6 * 125,
    ),
    "11:degree-of-conversion": (
        1 - 48 / 400,
        48 / 400,
        1 - 54 / 360,
        54 / 360,
    ),
    "11:laminate-voigt-modulus": (
        0.60 * 230 + 0.40 * 4,
        1 / (0.60 / 230 + 0.40 / 4),
        0.55 * 240 + 0.45 * 3.5,
        1 / (0.55 / 240 + 0.45 / 3.5),
    ),
    "11:bilayer-cure-warpage": (
        3 * 0.004 * 100**2 / (16 * 2.0),
        0.004 * 100**2 / 2.0,
        3 * 0.003 * 120**2 / (16 * 1.5),
        0.003 * 120**2 / 1.5,
    ),
    "12:merchant-shear-force": (
        800 * 0.8 - 300 * 0.6,
        800 * 0.8 + 300 * 0.6,
        950 * 0.8 - 400 * 0.6,
        950 * 0.8 + 400 * 0.6,
    ),
    "12:cusp-height": (
        0.40**2 / (8 * 5.0) * 1000,
        0.40**2 / 5.0 * 1000,
        0.48**2 / (8 * 4.0) * 1000,
        0.48**2 / 4.0 * 1000,
    ),
    "12:fatigue-notch-factor": (
        1 + 0.75 * (2.6 - 1),
        0.75 * 2.6,
        1 + 0.65 * (3.0 - 1),
        0.65 * 3.0,
    ),
    "13:weld-dilution": (
        12 / (12 + 28) * 100,
        12 / 28 * 100,
        14 / (14 + 26) * 100,
        14 / 26 * 100,
    ),
    "13:volkersen-decay-length": (
        math.sqrt(72000 * 2.5 * 0.20 / (2 * 500)),
        math.sqrt(72000 * 2.5 * 0.20 / 500),
        math.sqrt(64000 * 2.0 * 0.25 / (2 * 250)),
        math.sqrt(64000 * 2.0 * 0.25 / 250),
    ),
    "13:nde-combined-pod": (
        (1 - (1 - 0.80) * (1 - 0.85)) * 100,
        (0.80 + 0.85) / 2 * 100,
        (1 - (1 - 0.75) * (1 - 0.80)) * 100,
        (0.75 + 0.80) / 2 * 100,
    ),
    "14:weibull-survival": (
        math.exp(-((150 / 300) ** 4)),
        math.exp(-(150 / 300)),
        math.exp(-((125 / 250) ** 5)),
        math.exp(-(125 / 250)),
    ),
    "14:corrosion-wall-margin": (
        (6.0 - 0.08 * 15) - 4.0,
        6.0 - 0.08 * 15,
        (8.0 - 0.12 * 10) - 5.5,
        8.0 - 0.12 * 10,
    ),
    "14:series-system-survival": (
        0.96 * 0.95 * 0.98 * 100,
        min(0.96, 0.95, 0.98) * 100,
        0.94 * 0.97 * 0.95 * 100,
        min(0.94, 0.97, 0.95) * 100,
    ),
    "1:ashby-beam-index": (
        (math.sqrt(64.0) / 2.0) / (math.sqrt(196.0) / 7.0),
        (64.0 / 2.0) / (196.0 / 7.0),
        (math.sqrt(81.0) / 1.8) / (math.sqrt(225.0) / 7.5),
        (81.0 / 1.8) / (225.0 / 7.5),
    ),
    "2:hall-petch-yield": (
        120.0 + 0.60 / math.sqrt(16.0e-6),
        120.0 + 0.60 / math.sqrt(16.0),
        140.0 + 0.45 / math.sqrt(9.0e-6),
        140.0 + 0.45 / math.sqrt(9.0),
    ),
    "3:scrap-adjusted-unit-cost": (
        27.0 / (0.90 * 0.80) + 16.0 / 0.80,
        27.0 / 0.90 + 16.0 / 0.80,
        30.0 / (0.80 * 0.75) + 18.0 / 0.75,
        30.0 / 0.80 + 18.0 / 0.75,
    ),
    "4:correlated-stack-sigma": (
        math.sqrt(0.03**2 + 0.05**2 + 2.0 * 0.50 * 0.03 * 0.05),
        math.sqrt(0.03**2 + 0.05**2),
        math.sqrt(0.04**2 + 0.06**2 + 2.0 * 0.25 * 0.04 * 0.06),
        math.sqrt(0.04**2 + 0.06**2),
    ),
    "5:observed-capability-grr": (
        0.45 / (6.0 * math.sqrt(0.04**2 + 0.018**2 + 0.024**2)),
        0.45 / (6.0 * 0.04),
        0.936 / (6.0 * math.sqrt(0.12**2 + 0.03**2 + 0.04**2)),
        0.936 / (6.0 * 0.12),
    ),
    "6:zero-defect-upper-bound": (
        (1.0 - (1.0 - 0.90) ** (1.0 / 20.0)) * 100.0,
        1.0 / 20.0 * 100.0,
        (1.0 - (1.0 - 0.95) ** (1.0 / 30.0)) * 100.0,
        1.0 / 30.0 * 100.0,
    ),
    "9:infill-mass-prediction": (
        1.25 * (18.0 + 0.25 * (50.0 - 18.0)),
        1.25 * 0.25 * 50.0,
        1.20 * (24.0 + 0.25 * (80.0 - 24.0)),
        1.20 * 0.25 * 80.0,
    ),
    "10:biaxial-thermal-stress": (
        (140000.0 / (1.0 - 0.30)) * abs(8.0 - 15.0) * 1e-6 * 200.0,
        140000.0 * abs(8.0 - 15.0) * 1e-6 * 200.0,
        (150000.0 / (1.0 - 0.25)) * abs(9.0 - 17.0) * 1e-6 * 150.0,
        150000.0 * abs(9.0 - 17.0) * 1e-6 * 150.0,
    ),
    "11:reuss-transverse-modulus": (
        1.0 / (0.60 / 24.0 + 0.40 / 4.0),
        0.60 * 24.0 + 0.40 * 4.0,
        1.0 / (0.50 / 15.0 + 0.50 / 3.0),
        0.50 * 15.0 + 0.50 * 3.0,
    ),
    "12:goodman-residual-fatigue": (
        (300.0 / 2.0) * (1.0 - 120.0 / 600.0),
        300.0 / 2.0,
        (360.0 / 2.4) * (1.0 - 200.0 / 800.0),
        360.0 / 2.4,
    ),
    "13:critical-flaw-size": (
        ((44.0 / (1.10 * 200.0)) ** 2 / math.pi) * 1000.0,
        (44.0 / (1.10 * 200.0)) ** 2 * 1000.0,
        ((54.0 / (1.20 * 250.0)) ** 2 / math.pi) * 1000.0,
        (54.0 / (1.20 * 250.0)) ** 2 * 1000.0,
    ),
    "14:weibull-volume-scaling": (
        240.0 * (10.0 / 160.0) ** (1.0 / 4.0),
        240.0 * (10.0 / 160.0),
        270.0 * (8.0 / 216.0) ** (1.0 / 3.0),
        270.0 * (8.0 / 216.0),
    ),
}

CORE_LESSON_NUMBERS = {1, 2, 3, 4, 5, 6, 9, 10, 11, 12, 13, 14}


def test_structure_assessment_links_and_generated_schemas():
    assert (MANIFEST["title"], MANIFEST["version"]) == ("Materials Engineering for Fabrication", "0.6.0")
    assert [entry["version"] for entry in MANIFEST["history"]] == ["0.1.0", "0.2.0", "0.3.0", "0.4.0", "0.5.0", "0.5.1", "0.6.0"]
    assert (MANIFEST["maturity"], MANIFEST["review"]["status"]) == ("partial", "unreviewed")
    assert MANIFEST["license"] == "CC-BY-4.0" and MANIFEST["content_origin"]["kind"] == "original"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert "partial advanced university/industry design-review survey" in MANIFEST["description"]
    assert MANIFEST["prerequisites"]["course_ids"] == ["materials-science", "statics-materials"]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == ["statistics", "lab-measurement", "chemical-engineering-foundations"]
    assert len(MANIFEST["outcomes"]) == 14 and len(OBJECTIVES) == 42
    assert len(MANIFEST["modules"]) == 12 and len(LESSONS) == 14
    assert [len(m["lessons"]) for m in MANIFEST["modules"]] == [1, 1, 1, 1, 1, 3, 1, 1, 1, 1, 1, 1]
    assert len(BANK) == 101 and len(CARDS) == 54 and len(CASES) == 6
    assert sum(1 for q in BANK.values() if q["type"] == "symbolic") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "graph") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "structured") == 1
    assert sum(q["points"] for q in BANK.values()) == 121
    assert MANIFEST["duration"]["instructional_weeks"] == 14
    assert len(MANIFEST["duration"]["weeks"]) == 14
    assert len([case for case in CASES if ":project-m" in case["id"]]) == 5
    assert all(case["mode"] == "self-assessment" for case in CASES)
    assert all(criterion["points"] == 0 for case in CASES for criterion in case["rubric"])
    assert len({criterion["id"] for case in CASES for criterion in case["rubric"]}) == sum(len(case["rubric"]) for case in CASES)
    scheduled = [lid for week in MANIFEST["duration"]["weeks"] for lid in week["lesson_ids"]]
    assert sorted(scheduled) == sorted(lesson["id"] for lesson in LESSONS)
    extra_questions = {1: 1, 4: 1, 5: 2, 7: 1}
    extra_points = {1: 3, 4: 1, 5: 4, 7: 3}
    for number, lesson in enumerate(LESSONS, start=1):
        assert lesson["id"] == (f"{CID}-project-guide" if number == 8 else f"{CID}-{number}")
        expected_q = (7 if number in CORE_LESSON_NUMBERS else 6) + extra_questions.get(number, 0)
        expected_c = 4 if number in CORE_LESSON_NUMBERS else 3
        expected_pts = (8 if number in CORE_LESSON_NUMBERS else 7) + extra_points.get(number, 0)
        assert len(lesson["objectives"]) == 3 and len(lesson["question_ids"]) == expected_q and len(lesson["card_ids"]) == expected_c
        aid = f"{CID}-project-rehearsal-practice" if number == 8 else f"{CID}-{number}-practice"
        assessment = next(a for a in MANIFEST["assessments"] if a["id"] == aid)
        assert assessment["mode"] == "practice" and assessment["points"] == expected_pts
        assert set(assessment["question_ids"]) == set(lesson["question_ids"])
        assert set(assessment["objective_ids"]) == {*lesson["objectives"], f"{CID}-outcome-{number}"}
    mapped = {oid for a in MANIFEST["assessments"] for oid in a["objective_ids"]}
    assert set(OBJECTIVES) <= mapped and OUTCOMES <= mapped
    assert {oid for q in BANK.values() for oid in q["objective_ids"]} == set(OBJECTIVES)
    for case in CASES:
        assert set(case["objective_ids"]) <= set(OBJECTIVES)
        assert len(case["rubric"]) >= 3
    project = next(a for a in MANIFEST["assessments"] if a["type"] == "project")
    assert (project["points"], project["mode"], project["question_ids"]) == (0, "self-assessment", [])
    question_schema = json.loads((ROOT / "content/schemas/question.schema.json").read_text())
    registry = Registry().with_resource("urn:uni-stem-course-simulators:schema:question:1.1", Resource.from_contents(question_schema))
    for schema, value in [
        ("course.schema.json", MANIFEST),
        ("question-bank.schema.json", {"schema_version": "1.0", "course_id": CID, "license": "CC-BY-4.0", "questions": list(BANK.values())}),
        ("curriculum-map.schema.json", CURRICULUM),
        ("source.schema.json", {"schema_version": "1.0", "sources": list(REGISTRY.values())}),
    ]:
        validator = jsonschema.Draft202012Validator(json.loads((ROOT / "content/schemas" / schema).read_text()), registry=registry)
        validator.validate(value)


def test_every_objective_has_cards_and_original_practice_provenance():
    assert {oid for card in CARDS for oid in card["objective_ids"]} == set(OBJECTIVES)
    for card in CARDS:
        assert card["lesson_id"] in READINGS and card["license"] == "CC-BY-4.0"
    for item in BANK.values():
        assert item["visibility"] == "public-practice-authoring"
        assert item["provenance"]["kind"] == "original"
        assert "synthetic" in item["provenance"]["modifications"][0]
        assert "no external problem, code or dataset imported" in item["provenance"]["modifications"][0]
        assert set(item["feedback"]["lesson_ids"]) <= set(READINGS)


def test_all_base_and_variant_numeric_keys_misconceptions_and_precision_boundaries():
    numeric = {qid for qid, item in BANK.items() if item["type"] == "numeric"}
    assert numeric == {item_id(key) for key in NUMERIC_FORMS}
    assert len(numeric) == 54
    for key, (base_answer, base_wrong, variant_answer, variant_wrong) in NUMERIC_FORMS.items():
        item = BANK[item_id(key)]
        forms = [("base", base_answer, base_wrong), ("alternate-1", variant_answer, variant_wrong)]
        assert item["randomization"]["seeded"] is True
        assert item["randomization"]["generator_id"] == "authored-variants-v1"
        assert len(item["randomization"]["variants"]) == 1
        for variant_id, expected, wrong in forms:
            resolved = resolve_variant(item, variant_id)
            spec = resolved["solution_spec"]
            assert spec["answer"] == pytest.approx(expected, abs=spec["tolerance"] + 1e-12), (key, variant_id)
            assert spec["tolerance"] > 0
            assert (spec["unit_required"], spec["significant_figures"], spec["dimensions"]) == (False, None, None)
            assert resolved["prompt"].endswith("Enter the number only.")
            assert grade(resolved, AttemptRequest(response=str(spec["answer"]))).correct, (key, variant_id)
            assert not grade(resolved, AttemptRequest(response=str(wrong))).correct, (key, variant_id)
            assert not grade(resolved, AttemptRequest(response=str(spec["answer"] + 2 * spec["tolerance"]))).correct
            assert not grade(resolved, AttemptRequest(response=str(spec["answer"] - 2 * spec["tolerance"]))).correct


def test_choice_keys_partial_credit_and_grader_misconceptions_are_executable():
    for qid, item in BANK.items():
        if item["type"] == "single_choice":
            accepted = [i for i in range(len(item["options"])) if grade(item, AttemptRequest(response=str(i))).correct]
            assert accepted == [item["solution_spec"]["answer"]], qid
            wrong = next(i for i in range(len(item["options"])) if i != item["solution_spec"]["answer"])
            assert not grade(item, AttemptRequest(response=str(wrong))).correct
        elif item["type"] == "multiple_select":
            key = item["solution_spec"]["answer"]
            wrong = next(i for i in range(len(item["options"])) if i not in key)
            assert item["points"] == 2
            assert grade(item, AttemptRequest(response=key)).score == pytest.approx(2)
            assert grade(item, AttemptRequest(response=[*key, wrong])).score < 2
            assert grade(item, AttemptRequest(response=[wrong])).score == 0


def test_verified_comparator_reused_and_owner_source_links():
    expected = {
        "mit-ocw-2-008-spring-2025-calendar": "https://ocw.mit.edu/courses/2-008-design-and-manufacturing-ii-spring-2025/pages/calendar/",
        "mit-ocw-2-830j-spring-2008-calendar": "https://ocw.mit.edu/courses/2-830j-control-of-manufacturing-processes-sma-6303-spring-2008/pages/calendar/",
        "mit-ocw-3-032-fall-2007-syllabus": "https://ocw.mit.edu/courses/3-032-mechanical-behavior-of-materials-fall-2007/pages/syllabus/",
        "nist-sematech-process-monitoring-control": "https://www.itl.nist.gov/div898/handbook/pmc/pmc.htm",
    }
    for sid, url in expected.items():
        source = REGISTRY[sid]
        assert source["url"] == url and source["reuse_mode"] in {"link-only-comparator", "link-only-reference"}
        assert source["permissions"] == {"linking": True, "quotation": False, "adaptation": False, "redistribution": False}
        expected_courses = [CID, "chemical-process-design-scale-up"] if sid in {"mit-ocw-3-032-fall-2007-syllabus", "nist-sematech-process-monitoring-control"} else ([CID, "robotics"] if sid == "owner-machine-cad-agent" else [CID])
        assert source["mapped_courses"] == expected_courses and source["imported_assets"] == []
        assert source["accessed_at"] == "2026-11-26"
    reused = {
        "mit-ocw-3-091sc-fall-2010-syllabus": ("materials-science", f"{CID}-module-2"),
        "mit-ocw-3-012-fall-2005-calendar": ("materials-science", f"{CID}-module-2"),
        "mechanics": ("statics-materials", f"{CID}-module-1"),
        "statistics": ("statistics", f"{CID}-module-5"),
        "owner-open-construction-equipment": ("agriculture-construction-habitats", f"{CID}-module-6"),
    }
    for sid, (old_course, new_module) in reused.items():
        source = REGISTRY[sid]
        assert old_course in source["mapped_courses"] and CID in source["mapped_courses"]
        assert new_module in source["mapped_modules"]
    for sid, repo in [("owner-machine-cad-agent", "machine-cad-agent"), ("owner-diaper-changing-machines", "diaper-changing-machines")]:
        source = REGISTRY[sid]
        assert source["url"] == f"https://github.com/dylanstechmann/{repo}"
        expected_courses = [CID, "chemical-process-design-scale-up"] if sid in {"mit-ocw-3-032-fall-2007-syllabus", "nist-sematech-process-monitoring-control"} else ([CID, "robotics"] if sid == "owner-machine-cad-agent" else [CID])
        assert source["mapped_courses"] == expected_courses and source["imported_assets"] == []
    module7_owners = {
        "owner-open-construction-equipment": ("open-construction-equipment", {"agriculture-construction-habitats", "robotics"}),
        "owner-follow-me-drone-agent": ("follow-me-drone-agent", {"agriculture-construction-habitats"}),
        "owner-bioprinting-workbench": ("bioprinting-workbench", {"biomaterials", "bioreactors"}),
    }
    for sid, (repo, preserved_courses) in module7_owners.items():
        source = REGISTRY[sid]
        assert source["url"] == f"https://github.com/dylanstechmann/{repo}"
        assert source["reuse_mode"] == "link-only-reference"
        assert source["permissions"] == {"linking": True, "quotation": False, "adaptation": False, "redistribution": False}
        assert source["imported_assets"] == []
        assert CID in source["mapped_courses"] and preserved_courses <= set(source["mapped_courses"])
        assert f"{CID}-module-7" in source["mapped_modules"]
    fab2_expected = {
        "fab2-mit-ocw-3-044-spring-2013-syllabus": "https://ocw.mit.edu/courses/3-044-materials-processing-spring-2013/pages/syllabus/",
        "fab2-mit-ocw-3-063-spring-2007-syllabus": "https://ocw.mit.edu/courses/3-063-polymer-physics-spring-2007/pages/syllabus/",
        "fab2-mit-ocw-3-11-fall-1999-syllabus": "https://ocw.mit.edu/courses/3-11-mechanics-of-materials-fall-1999/pages/syllabus/",
        "fab2-mit-ocw-2-002-spring-2004-syllabus": "https://ocw.mit.edu/courses/2-002-mechanics-and-materials-ii-spring-2004/pages/syllabus/",
        "fab2-mit-ocw-3-37-fall-2002-syllabus": "https://ocw.mit.edu/courses/3-37-welding-and-joining-processes-fall-2002/pages/syllabus/",
        "fab2-nist-sematech-product-reliability": "https://www.itl.nist.gov/div898/handbook/apr/apr.htm",
    }
    mapping = json.loads((COURSE / "source-map.json").read_text())
    assert len(mapping["modules"]) == 12 and all(m["original_content"] for m in mapping["modules"])
    fab2_registered = set(fab2_expected) <= set(REGISTRY)
    for module in mapping["modules"]:
        assert (COURSE / module["reading"]).is_file()
        if fab2_registered or not all(sid.startswith("fab2-") for sid in module["source_ids"]):
            assert set(module["source_ids"]) <= set(REGISTRY)
        else:
            assert set(module["source_ids"]) <= set(fab2_expected)
        assert "no source prose" in module["modifications"][0]
    crosswalk = (COURSE / "scope-crosswalk.md").read_text()
    for url in (*expected.values(), *fab2_expected.values()):
        assert url in crosswalk
    if set(fab2_expected) <= set(REGISTRY):
        for sid, url in fab2_expected.items():
            source = REGISTRY[sid]
            assert source["url"] == url and source["reuse_mode"] == "link-only-comparator"
            assert source["permissions"] == {"linking": True, "quotation": False, "adaptation": False, "redistribution": False}
            assert source["mapped_courses"] == [CID] and source["imported_assets"] == []
    assert "Absent/deferred" in crosswalk and "Shallow" in crosswalk and "HTTP 404" in crosswalk


def test_mechanical_pathway_related_node_and_acyclic_crosslink_preserve_planning_scope():
    assert len(CURRICULUM["pathways"]) >= 10 and CURRICULUM["catalog_only"] == []
    pathway = next(p for p in CURRICULUM["pathways"] if p["id"] == "mechanical-engineering-robotics")
    assert CID in pathway["course_ids"]
    node = json.loads((ROOT / "content/courses/mechanical-design/course.json").read_text())
    assert node["maturity"] == "partial"
    assert CID in node["prerequisites"]["recommended_course_ids"]
    assert CID not in node["prerequisites"]["course_ids"]
    chemical = next(n for n in (ROOT / "content/courses").glob("*/course.json") if json.loads(n.read_text())["id"] == "chemical-engineering-foundations")
    chemical_manifest = json.loads(chemical.read_text())
    assert CID not in chemical_manifest["prerequisites"]["course_ids"]
    assert CID not in chemical_manifest["prerequisites"]["recommended_course_ids"]


def test_lab_csv_recomputes_every_clearance_capability_yield_and_lot_structure():
    rows = load_csv("labs/fabrication-evidence.csv")
    assert len(rows) == 16 and len({r["part_id"] for r in rows}) == 16
    assert {r["lot_id"] for r in rows} == {"L01", "L02", "L03", "L04"}
    assert all(r["data_status"] == "synthetic-original" for r in rows)
    assert all("repeated-reading-is-not-independent-part" in r["record_relation"] for r in rows)
    clearances = {}
    for row in rows:
        clearance = float(row["hole_actual_mm"]) - float(row["shaft_actual_mm"])
        clearances[row["part_id"]] = clearance
        assert clearance > 0
        assert float(row["repeat_reading_mm"]) == pytest.approx(float(row["dimension_mm"]) + 0.005)
    assert clearances["P03"] == pytest.approx(NUMERIC_FORMS["7:p03-clearance"][0])
    assert clearances["P07"] == pytest.approx(NUMERIC_FORMS["7:p03-clearance"][2])
    yields = {}
    for lot in ("L01", "L02", "L03", "L04"):
        group = [r for r in rows if r["lot_id"] == lot]
        assert len(group) == 4
        accepted = sum(float(r["lsl_mm"]) <= float(r["dimension_mm"]) <= float(r["usl_mm"]) for r in group)
        yields[lot] = accepted / len(group) * 100
    assert yields == {"L01": 100, "L02": 100, "L03": 100, "L04": 75}
    assert yields["L01"] == NUMERIC_FORMS["7:l01-yield"][0] and yields["L04"] == NUMERIC_FORMS["7:l01-yield"][2]
    capabilities = {}
    for lot in ("L01", "L02", "L03"):
        row = next(r for r in rows if r["lot_id"] == lot)
        assert row["process_state"] == "stable-declared"
        mean, sigma = float(row["summary_mean_mm"]), float(row["within_sigma_mm"])
        lower, upper = float(row["lsl_mm"]), float(row["usl_mm"])
        cp = (upper - lower) / (6 * sigma)
        cpk = min((upper - mean) / (3 * sigma), (mean - lower) / (3 * sigma))
        capabilities[lot] = (cp, cpk)
    assert capabilities["L02"] == pytest.approx((5 / 3, NUMERIC_FORMS["7:l02-cpk"][0]))
    assert capabilities["L03"] == pytest.approx((4 / 3, NUMERIC_FORMS["7:l02-cpk"][2]))
    for row in rows:
        if row["lot_id"] == "L04":
            assert row["process_state"] == "special-cause-signal"
            assert row["capability_interpretation"] == "withheld-unstable-special-cause"
            assert row["summary_mean_mm"] == row["within_sigma_mm"] == ""
            assert row["nonconformance_status"] == "open"
    p16 = next(r for r in rows if r["part_id"] == "P16")
    assert float(p16["dimension_mm"]) > float(p16["usl_mm"])


def test_rehearsal_csv_recomputes_all_stacks_yields_and_hold_dispositions():
    rows = load_csv("assignments/release-gap-rehearsal.csv")
    assert len(rows) == 5 and all(r["data_status"] == "synthetic-original" for r in rows)
    derived = {}
    complete_values = {"complete-synthetic", "closed-verified-synthetic", "named-synthetic-role"}
    gate_fields = ["drawing_bom_alignment", "engineering_safety_review", "material_process_qualification", "calibrated_inspection_msa", "lot_traceability", "first_article_evidence", "nonconformance_closure", "change_control", "authorized_release_role_requirement"]
    for row in rows:
        sid = row["scenario_id"]
        wc = float(row["hole_lower_limit_mm"]) - float(row["shaft_upper_limit_mm"])
        terms = [float(row[f"rss_term_{i}_mm"]) for i in range(1, 4)]
        assert row["independence_declared"] == "yes"
        rss = math.sqrt(math.fsum(term * term for term in terms))
        observed_yield = int(row["accepted_parts"]) / int(row["inspected_parts"]) * 100
        complete = all(row[field] in complete_values for field in gate_fields)
        disposition = "synthetic_review_complete" if complete else "evidence_gaps_remain"
        assert disposition == row["expected_disposition"], sid
        derived[sid] = (wc, rss, observed_yield)
    assert derived["R02"][0] == pytest.approx(NUMERIC_FORMS["8:r02-wc-clearance"][0])
    assert derived["R03"][0] == pytest.approx(NUMERIC_FORMS["8:r02-wc-clearance"][2])
    assert derived["R04"][1] == pytest.approx(NUMERIC_FORMS["8:r04-rss"][0])
    assert derived["R05"][1] == pytest.approx(NUMERIC_FORMS["8:r04-rss"][2])
    assert derived["R05"][2] == NUMERIC_FORMS["8:r05-lot-yield"][0]
    assert derived["R03"][2] == NUMERIC_FORMS["8:r05-lot-yield"][2]
    assert [r["scenario_id"] for r in rows if r["expected_disposition"] == "synthetic_review_complete"] == ["R04"]
    by_id = {r["scenario_id"]: r for r in rows}
    assert by_id["R02"]["calibrated_inspection_msa"] == "missing"
    assert by_id["R03"]["nonconformance_closure"] == "open"
    assert by_id["R05"]["material_process_qualification"] == "missing"
    assert all(r["expected_disposition"] in {"synthetic_review_complete", "evidence_gaps_remain"} for r in rows)


def test_readiness_ladder_csv_recomputes_bounds_ceilings_and_holds():
    rows = load_csv("labs/readiness-ladder.csv")
    assert len(rows) == 10 and len({r["record_id"] for r in rows}) == 10
    assert all(r["data_status"] == "synthetic-original" for r in rows)
    by_id = {r["record_id"]: r for r in rows}

    # Concept / visual / geometry-flagged rows stay non-printable and capped at R0/R1
    assert by_id["RL01"]["artifact_kind"] == "full_scale_concept_cad"
    assert by_id["RL01"]["slicing_applicable"] == "false" and by_id["RL01"]["max_allowed_level"] in {"R0", "R1"}
    assert by_id["RL02"]["artifact_kind"] == "illustrative_scene_unit_mesh"
    assert by_id["RL02"]["slicing_applicable"] == "false" and by_id["RL02"]["max_allowed_level"] == "R0"
    assert by_id["RL03"]["artifact_kind"] == "geometry_flagged_cad"
    assert by_id["RL03"]["slicing_applicable"] == "false" and by_id["RL03"]["max_allowed_level"] == "R1"

    # Recompute bounds, gaps, slicer errors, ceilings, and automatic hold rules per row
    bounds, gaps, errors = {}, {}, {}
    for row in rows:
        rid = row["record_id"]
        if row["evidence_source"] == "tool-slicer-estimator":
            assert row["max_allowed_level"] == "R2", rid
        if row["solid_volume_cm3"]:
            bound = float(row["solid_volume_cm3"]) * float(row["nominal_density_g_cm3"])
            assert float(row["solid_mass_bound_g"]) == pytest.approx(bound, abs=1e-9), rid
            bounds[rid] = bound
            if row["slicer_estimated_mass_g"]:
                assert float(row["slicer_estimated_mass_g"]) <= bound, rid
        if row["catalog_mass_g"] and row["slicer_estimated_mass_g"]:
            gap = float(row["catalog_mass_g"]) - float(row["slicer_estimated_mass_g"])
            assert float(row["catalog_slicer_gap_g"]) == pytest.approx(gap, abs=1e-9), rid
            gaps[rid] = gap
        if row["measured_mass_g"] and row["slicer_estimated_mass_g"]:
            err = abs(float(row["measured_mass_g"]) - float(row["slicer_estimated_mass_g"])) / float(row["measured_mass_g"]) * 100
            assert float(row["measured_slicer_error_pct"]) == pytest.approx(err, abs=1e-5), rid
            errors[rid] = err

        missing_uncertainty = row["claimed_level"] in {"R3", "R4"} and (
            not row["grams_uncertainty_g"]
            or not row["dimension_uncertainty_mm"]
            or float(row["grams_uncertainty_g"]) <= 0
            or float(row["dimension_uncertainty_mm"]) <= 0
        )
        has_pii = bool(re.search(r"@|\b\d{3}[-.]\d{4}\b", row["operator_role"])) or row["pii_flag"] != "none"
        claimed_r5 = row["claimed_level"] == "R5"
        exceeds_ceiling = int(row["claimed_level"][1:]) > int(row["max_allowed_level"][1:])
        rule_hold = missing_uncertainty or has_pii or claimed_r5 or exceeds_ceiling
        assert row["row_validation_status"] == ("hold-rule-violation" if rule_hold else "valid-at-stage-ceiling"), rid
        expected_disp = (
            "evidence_gaps_remain"
            if (rule_hold or row["claimed_level"] != "R4" or row["functional_test_status"] != "passed-synthetic")
            else "synthetic_review_complete"
        )
        assert row["expected_disposition"] == expected_disp, rid

    assert (gaps["RL04"], gaps["RL05"]) == pytest.approx((NUMERIC_FORMS["9:catalog-slicer-gap"][0], NUMERIC_FORMS["9:catalog-slicer-gap"][2]))
    assert (bounds["RL04"], bounds["RL05"]) == pytest.approx((NUMERIC_FORMS["9:solid-mass-bound"][0], NUMERIC_FORMS["9:solid-mass-bound"][2]))
    assert (errors["RL06"], errors["RL07"]) == pytest.approx((NUMERIC_FORMS["9:measured-slicer-error"][0], NUMERIC_FORMS["9:measured-slicer-error"][2]))
    assert [r["record_id"] for r in rows if r["row_validation_status"] == "hold-rule-violation"] == ["RL08", "RL09", "RL10"]
    assert all(by_id[rid]["expected_disposition"] == "evidence_gaps_remain" for rid in ("RL08", "RL09", "RL10"))
    assert [r["record_id"] for r in rows if r["expected_disposition"] == "synthetic_review_complete"] == ["RL07"]
    assert "production_approved" not in {r["expected_disposition"] for r in rows}


def test_original_substantive_readings_resources_cases_and_no_release_boundaries():
    assert len(READINGS) == 14
    for lid, text in READINGS.items():
        assert len(text.split()) >= 700, lid
        assert "synthetic" in text.lower() and "fictional" in text.lower(), lid
        assert "unreviewed" in text and "formative-only" in text, lid
    for number in sorted(CORE_LESSON_NUMBERS):
        reading = READINGS[f"{CID}-{number}"]
        word_count = len(reading.split())
        assert 1300 <= word_count <= 1650, (number, word_count)
        display_delimiters = reading.count("$$")
        assert display_delimiters >= 8 and display_delimiters % 2 == 0, (number, display_delimiters)
        inline_only = re.sub(r"\$\$[\s\S]*?\$\$", "", reading).replace(r"\$", "")
        assert inline_only.count("$") % 2 == 0, number
        assert not re.search(r"[0-9A-Za-z]\*[0-9A-Za-z]", reading), number
        assert "| --- |" in reading, number
    assert MANIFEST["learner_resources"] == ["labs/fabrication-evidence.csv", "assignments/release-gap-rehearsal.csv", "labs/readiness-ladder.csv"]
    assert all((COURSE / reference).is_file() for reference in MANIFEST["learner_resources"])
    assert "zero-point" in READINGS[f"{CID}-project-guide"]
    lesson9 = READINGS[f"{CID}-9"]
    for url in (
        "https://github.com/dylanstechmann/follow-me-drone-agent",
        "https://github.com/dylanstechmann/open-construction-equipment",
        "https://github.com/dylanstechmann/bioprinting-workbench",
        "#/course/agriculture-construction-habitats/lesson/agriculture-construction-habitats-15",
        "#/course/agriculture-construction-habitats/lesson/agriculture-construction-habitats-16",
        "#/course/agriculture-construction-habitats/lesson/agriculture-construction-habitats-17",
    ):
        assert url in lesson9, url
    limitations = " ".join(MANIFEST["limitations"])
    assert "Fabrication readiness is the review objective, never an achieved claim" in limitations
    assert "54 base numerical answers and 54 authored variant numerical answers" in limitations
    assert "Repeated gauge measurements are not independent parts" in limitations
    assert "Mechanical Design remains a broader catalog-only planning node" in limitations
    combined = "\n".join(p.read_text(encoding="utf-8") for p in COURSE.rglob("*") if p.is_file()).lower()
    forbidden = [
        r"\bASTM\s*[A-Z]", r"\bISO\s*\d{3,}", r"\bG0[01]\b", r"\bM0[36]\b",
        r"\bset (?:the )?(?:feed|speed|spindle|voltage|current|laser|nozzle|cure)\b",
        r"\bcure (?:at|for) \d+\s*(?:°?c|h|min)", r"\bweld (?:at|with) \d+\s*(?:a|amps|v)\b",
        r"\bapproved for (?:production|service|fabrication)\b", r"\bcertified (?:safe|compliant|production-ready)\b",
    ]
    assert not {pattern: re.findall(pattern, combined) for pattern in forbidden if re.search(pattern, combined)}
    assert "no feeds/speeds" in combined and "standard-specific compliance" in combined
    assert "named authorized human release" in combined
    for case in CASES:
        serialized = json.dumps(case).lower()
        assert "production_approved" not in serialized or case["id"] == f"{CID}:case"
        assert "not a grade" in case["limitations"][0]
    rehearsal = load_csv("assignments/release-gap-rehearsal.csv")
    assert "production_approved" not in {r["expected_disposition"] for r in rehearsal}


def test_materials_engineering_fabrication_symbolic_and_graph_items_grade():
    symbolic_cases = [
        (
            f"{CID}-5:symbolic-process-capability-cp",
            "USL / (6 * sigma) - LSL / (6 * sigma)",
            "(USL - LSL) / (3 * sigma)",
        ),
        (
            f"{CID}-4:symbolic-worst-case-tolerance-stack",
            "(t3 + t1) + t2",
            "2 * (t1 + t2 + t3)",
        ),
    ]
    for qid, equiv_expr, wrong_expr in symbolic_cases:
        item = BANK[qid]
        assert item["type"] == "symbolic"
        spec = item["solution_spec"]
        v0 = spec["variables"][0]

        canonical_res = grade(item, AttemptRequest(response=spec["expression"]))
        assert canonical_res.correct is True and canonical_res.score == pytest.approx(item["points"]), qid

        equiv_res = grade(item, AttemptRequest(response=equiv_expr))
        assert equiv_res.correct is True and equiv_res.score == pytest.approx(item["points"]), qid

        wrong_res = grade(item, AttemptRequest(response=wrong_expr))
        assert wrong_res.correct is False and wrong_res.feedback.diagnosis == "symbolic_mismatch", qid

        disallowed_res = grade(item, AttemptRequest(response=f"sin({v0})"))
        assert disallowed_res.correct is False and disallowed_res.feedback.diagnosis == "malformed_response", qid

    for qid in (
        f"{CID}-5:graph-cp-vs-sigma",
        f"{CID}-1:graph-cantilever-stiffness-thickness",
    ):
        item = BANK[qid]
        assert item["type"] == "graph"
        pts = item["solution_spec"]["points"]
        obs = {o["id"]: o for o in item["graph_spec"]["observations"]}
        for p in pts:
            assert p["x"] == pytest.approx(obs[p["id"]]["x"], abs=p["x_tolerance"]), (qid, p["id"])
            mean_y = sum(obs[p["id"]]["values"]) / len(obs[p["id"]]["values"])
            assert p["y"] == pytest.approx(mean_y, abs=max(p["y_tolerance"], 1e-9)), (qid, p["id"])

        full_resp = {
            **{f"{p['id']}_x": str(p["x"]) for p in pts},
            **{f"{p['id']}_y": str(p["y"]) for p in pts},
        }
        full_res = grade(item, AttemptRequest(response=full_resp))
        assert full_res.correct is True
        assert full_res.score == pytest.approx(item["points"])
        assert full_res.feedback.diagnosis == "graph_coordinates_complete"

        first = pts[0]
        partial_res = grade(
            item,
            AttemptRequest(response={f"{first['id']}_x": str(first["x"]), f"{first['id']}_y": str(first["y"])}),
        )
        assert partial_res.correct is False
        assert 0 < partial_res.score < item["points"]
        assert partial_res.feedback.diagnosis == "graph_coordinates_partial"

        wrong_resp = {
            **{f"{p['id']}_x": str(p["x"] + max(p["x_tolerance"], 1.0) * 10 + 100.0) for p in pts},
            **{f"{p['id']}_y": str(p["y"] + max(p["y_tolerance"], 1.0) * 10 + 100.0) for p in pts},
        }
        wrong_res = grade(item, AttemptRequest(response=wrong_resp))
        assert wrong_res.correct is False
        assert wrong_res.score == 0
        assert wrong_res.feedback.diagnosis == "graph_coordinates_incorrect"
