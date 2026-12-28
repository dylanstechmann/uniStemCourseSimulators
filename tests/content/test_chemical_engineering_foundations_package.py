"""Chemical Engineering Foundations: independent numeric/CSV/model-domain checks.

All 24 original 0.1.0 base numeric answers, all 16 0.2.0 base+variant numeric
items, and all 12 new 0.3.0 derivation base+variant numeric items (plus 2
data_interpretation items with 4 numeric fields) are recomputed independently
from displayed synthetic inputs, with misconception and precision-boundary
checks. Both public CSVs are recomputed row by row. These agent-run checks are
not scientific, engineering, process-safety, operability or release review.
"""
from __future__ import annotations

import csv
import json
import math
import os
import re
from pathlib import Path

import jsonschema
import pytest
from referencing import Registry, Resource

from courselab.grading import grade
from courselab.schemas import AttemptRequest
from courselab.variants import resolve_variant
from tests.content._symbolic_graph_helpers import assert_structured_rubric_items

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/chemical-engineering-foundations"
CID = "chemical-engineering-foundations"
MANIFEST = json.loads((COURSE / "course.json").read_text(encoding="utf-8"))
BANK = {q["id"]: q for q in json.loads((COURSE / "question-banks/practice.json").read_text())["questions"]}
CARDS = json.loads((COURSE / "question-banks/retrieval-cards.json").read_text())["cards"]
CASES = json.loads((COURSE / "rubrics/case-studio.json").read_text())["cases"]
REGISTRY_PATH = Path(os.environ["SOURCE_REGISTRY"]) if os.environ.get("SOURCE_REGISTRY") else ROOT / "content/sources/registry.json"
REGISTRY = {s["id"]: s for s in json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))["sources"]}
CURRICULUM = json.loads((ROOT / "content/curriculum-map.json").read_text())
LESSONS = [lesson for module in MANIFEST["modules"] for lesson in module["lessons"]]
READINGS = {lesson["id"]: (COURSE / lesson["reading"]).read_text(encoding="utf-8") for lesson in LESSONS}
OBJECTIVES = {o["id"]: o for o in MANIFEST["lesson_objectives"]}
OUTCOMES = {o["id"] for o in MANIFEST["outcomes"]}

NEW_020_SOURCES = {
    "chemeng2-mit-ocw-10-40-fall-2003-calendar": "https://ocw.mit.edu/courses/10-40-chemical-engineering-thermodynamics-fall-2003/pages/calendar/",
    "chemeng2-mit-ocw-10-302-fall-2004-calendar": "https://ocw.mit.edu/courses/10-302-transport-processes-fall-2004/pages/calendar/",
    "chemeng2-mit-ocw-2-51-fall-2008-syllabus": "https://ocw.mit.edu/courses/2-51-intermediate-heat-and-mass-transfer-fall-2008/pages/syllabus/",
    "chemeng2-mit-ocw-10-37-spring-2007-lecture-notes": "https://ocw.mit.edu/courses/10-37-chemical-and-biological-reaction-engineering-spring-2007/pages/lecture-notes/",
    "chemeng2-mit-ocw-10-32-spring-2005-calendar": "https://ocw.mit.edu/courses/10-32-separation-processes-spring-2005/pages/calendar/",
    "chemeng2-mit-ocw-10-450-spring-2006-syllabus": "https://ocw.mit.edu/courses/10-450-process-dynamics-operations-and-control-spring-2006/pages/syllabus/",
    "chemeng2-mit-ocw-10-34-fall-2015-syllabus": "https://ocw.mit.edu/courses/10-34-numerical-methods-applied-to-chemical-engineering-fall-2015/pages/syllabus/",
}


def load_csv(relative):
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def item_id(key):
    lesson, slug = key.split(":")
    return f"{CID}-{lesson}:{slug}"


# Independent correct arithmetic and one independently derived misconception each (0.1.0 base items).
NUMERIC_KEYS = {
    "1:unit-scale": (2.5 * 3600, 2.5 / 3600),
    "1:outlet-total": (40 + 60, 40 + 60 - 20),
    "1:degrees-of-freedom": (3 - 2, 3 - 1),
    "2:conversion": ((80 - 20) / 80 * 100, 20 / 80 * 100),
    "2:selectivity": (36 / 60 * 100, 36 / 80 * 100),
    "2:overall-yield": (36 / 80 * 100, 36 / 60 * 100),
    "3:energy-duty": (5 * 2 * (20 - 8), 5 * 2 * (20 + 8)),
    "3:flash-vapor-fraction": ((0.9 - 0.24) / (0.54 + 0.36), 0.6),
    "3:flash-vapor-composition": (2.5 * (0.6 / (1 + (11 / 15) * 1.5)), 0.6 / (1 + (11 / 15) * 1.5)),
    "4:continuity-speed": (0.020 / 0.005, 0.020 * 0.005),
    "4:friction-head": (0.020 * 100 * 2**2 / (2 * 10), 0.020 * 100 * 2**2),
    "4:lmtd": ((40 - 20) / math.log(40 / 20), (40 + 20) / 2),
    "5:batch-conversion": (1 - math.exp(-0.2 * 10), math.exp(-0.2 * 10)),
    "5:cstr-conversion": (0.2 * 5 / (1 + 0.2 * 5), 1 - math.exp(-0.2 * 5)),
    "5:pfr-conversion": (1 - math.exp(-0.2 * 5), 0.2 * 5 / (1 + 0.2 * 5)),
    "6:a-recovery": (80 / 100 * 100, (100 - 80) / 100 * 100),
    "6:product-purity": (80 / (80 + 15 + 5) * 100, 80 / (80 + 15) * 100),
    "6:extraction-fraction": (3 * 2 / (1 + 3 * 2) * 100, 1 / (1 + 3 * 2) * 100),
    "7:lab01-product-a": (20 + 18, 41),
    "7:lab02-total-residual": (102 - 100, 102),
    "7:lab03-product-b": (12 + 35, 13),
    "8:r01-recovered-b": (42 * 0.90, 42 * (1 - 0.90)),
    "8:r02-selectivity": (48 / (48 + 24) * 100, 48 / 120 * 100),
    "8:r03-overall-yield": (24 / 90 * 100, 30 / 90 * 100),
}

# Independent base + alternate-1 answers and misconceptions for 0.2.0 numeric items (lessons 9..14).
NUMERIC_FORMS_020 = {
    "9:margules-gamma": (
        math.exp(1.25 * 0.60**2),
        math.exp(1.25 * 0.40**2),
        math.exp(1.00 * 0.70**2),
        math.exp(1.00 * 0.30**2),
    ),
    "9:bubble-pressure": (
        0.40 * 1.50 * 120 + 0.60 * 1.20 * 50,
        0.40 * 120 + 0.60 * 50,
        0.50 * 1.40 * 140 + 0.50 * 1.10 * 60,
        0.50 * 140 + 0.50 * 60,
    ),
    "9:dew-pressure": (
        1.0 / (0.60 / 150.0 + 0.40 / 50.0),
        0.60 * 150.0 + 0.40 * 50.0,
        1.0 / (0.75 / 150.0 + 0.25 / 50.0),
        0.75 * 150.0 + 0.25 * 50.0,
    ),
    "10:hagen-poiseuille": (
        1e6 * math.pi * (0.005**4) * 640.0 / (8.0 * 0.004 * 2.0),
        1e6 * math.pi * (0.005**4) * 640.0 / (4.0 * 0.004 * 2.0),
        1e6 * math.pi * (0.006**4) * 750.0 / (8.0 * 0.003 * 3.0),
        1e6 * math.pi * (0.006**4) * 750.0 / (4.0 * 0.003 * 3.0),
    ),
    "10:ergun-dp": (
        2.0 * (150.0 * (0.6**2 / 0.4**3) * (0.001 * 0.2 / 0.005**2) + 1.75 * (0.6 / 0.4**3) * (800.0 * 0.2**2 / 0.005)) / 1000.0,
        2.0 * (150.0 * (0.6**2 / 0.4**3) * (0.001 * 0.2 / 0.005**2)) / 1000.0,
        1.5 * (150.0 * (0.5**2 / 0.5**3) * (0.002 * 0.15 / 0.004**2) + 1.75 * (0.5 / 0.5**3) * (900.0 * 0.15**2 / 0.004)) / 1000.0,
        1.5 * (150.0 * (0.5**2 / 0.5**3) * (0.002 * 0.15 / 0.004**2)) / 1000.0,
    ),
    "10:mach-limit": (
        (2.0 / 2.40) ** (1.40 / 0.40),
        2.0 / 2.40,
        (2.0 / 2.67) ** (1.67 / 0.67),
        2.0 / 2.67,
    ),
    "11:biot-number": (
        25.0 * (0.03 / 3.0) / 5.0,
        25.0 * 0.03 / 5.0,
        30.0 * (0.06 / 3.0) / 10.0,
        30.0 * 0.06 / 10.0,
    ),
    "11:lumped-transient": (
        300.0 + 100.0 * math.exp(-0.05 * 10.0),
        100.0 * math.exp(-0.05 * 10.0),
        310.0 + 140.0 * math.exp(-0.04 * 15.0),
        140.0 * math.exp(-0.04 * 15.0),
    ),
    "12:series-tau-opt": (
        math.log(0.1 / 0.4) / (0.1 - 0.4),
        1.0 / (0.4 + 0.1),
        math.log(0.2 / 0.6) / (0.2 - 0.6),
        1.0 / (0.6 + 0.2),
    ),
    "12:reversible-xeq": (
        3.0 / (1.0 + 3.0) * 100.0,
        1.0 / (1.0 + 3.0) * 100.0,
        4.0 / (1.0 + 4.0) * 100.0,
        1.0 / (1.0 + 4.0) * 100.0,
    ),
    "12:adiabatic-temp-rise": (
        320.0 + (60.0 * 2.0 / 4.0) * 0.70,
        320.0 + (60.0 * 2.0 / 4.0),
        310.0 + (80.0 * 1.5 / 3.0) * 0.65,
        310.0 + (80.0 * 1.5 / 3.0),
    ),
    "13:qline-slope": (
        0.60 / (0.60 - 1.0),
        (0.60 - 1.0) / 0.60,
        0.75 / (0.75 - 1.0),
        (0.75 - 1.0) / 0.75,
    ),
    "13:min-reflux": (
        (0.92 - 0.62) / (0.62 - 0.42),
        (0.92 - 0.62) / (0.92 - 0.42),
        (0.95 - 0.60) / (0.60 - 0.35),
        (0.95 - 0.60) / (0.95 - 0.35),
    ),
    "13:kremser-recovery": (
        (1.50**4 - 1.50) / (1.50**4 - 1.0) * 100.0,
        (1.50**3 - 1.50) / (1.50**3 - 1.0) * 100.0,
        (2.00**4 - 2.00) / (2.00**4 - 1.0) * 100.0,
        (2.00**3 - 2.00) / (2.00**3 - 1.0) * 100.0,
    ),
    "14:surge-step": (
        4.0 + 2.0 * (1.0 - math.exp(-3.0 / 3.0)),
        4.0 + 2.0 * math.exp(-3.0 / 3.0),
        5.0 + 3.0 * (1.0 - math.exp(-6.0 / 3.0)),
        5.0 + 3.0 * math.exp(-6.0 / 3.0),
    ),
    "14:frequency-attenuation": (
        1.0 / math.sqrt(1.0 + 4.0**2),
        1.0 / (1.0 + 4.0**2),
        1.0 / math.sqrt(1.0 + 3.0**2),
        1.0 / (1.0 + 3.0**2),
    ),
}

# Independent base + alternate-1 answers and misconceptions for 0.3.0 derivation items (1 per core module).
NUMERIC_FORMS_030 = {
    "1:lever-feed-split": (
        120.0 * (0.45 - 0.25) / (0.70 - 0.25),
        120.0 * (0.70 - 0.45) / (0.70 - 0.25),
        150.0 * (0.36 - 0.20) / (0.60 - 0.20),
        150.0 * (0.60 - 0.36) / (0.60 - 0.20),
    ),
    "2:recycle-purge-overall-conversion": (
        0.40 / (0.40 + 0.15 * (1.0 - 0.40)) * 100.0,
        0.40 / (1.0 - 0.15) * 100.0,
        0.30 / (0.30 + 0.10 * (1.0 - 0.30)) * 100.0,
        0.30 / (1.0 - 0.10) * 100.0,
    ),
    "3:sensible-latent-duty": (
        4.0 * (2.5 * (360.0 - 300.0) + 0.65 * 400.0),
        4.0 * (2.5 * (360.0 - 300.0) + 400.0),
        3.0 * (2.2 * (360.0 - 310.0) + 0.50 * 460.0),
        3.0 * (2.2 * (360.0 - 310.0) + 460.0),
    ),
    "4:countercurrent-ntu-effectiveness": (
        (1.0 - math.exp(-2.0 * (1.0 - 0.50))) / (1.0 - 0.50 * math.exp(-2.0 * (1.0 - 0.50))),
        (1.0 - math.exp(-2.0 * (1.0 + 0.50))) / (1.0 + 0.50),
        (1.0 - math.exp(-3.0 * (1.0 - 0.60))) / (1.0 - 0.60 * math.exp(-3.0 * (1.0 - 0.60))),
        (1.0 - math.exp(-3.0 * (1.0 + 0.60))) / (1.0 + 0.60),
    ),
    "5:tanks-in-series-conversion": (
        1.0 - (1.0 + 0.25 * 6.0 / 3.0) ** (-3),
        (0.25 * 6.0) / (1.0 + 0.25 * 6.0),
        1.0 - (1.0 + 0.20 * 10.0 / 4.0) ** (-4),
        (0.20 * 10.0) / (1.0 + 0.20 * 10.0),
    ),
    "6:crosscurrent-extraction-recovery": (
        (1.0 - (1.0 + 3.0 * 2.0 / 3.0) ** (-3)) * 100.0,
        (3.0 * 2.0 / (1.0 + 3.0 * 2.0)) * 100.0,
        (1.0 - (1.0 + 4.0 * 3.0 / 4.0) ** (-4)) * 100.0,
        (4.0 * 3.0 / (1.0 + 4.0 * 3.0)) * 100.0,
    ),
    "9:margules-azeotrope-composition": (
        0.5 * (1.0 + math.log(120.0 / 80.0) / 1.60),
        0.5 * (1.0 - math.log(120.0 / 80.0) / 1.60),
        0.5 * (1.0 + math.log(140.0 / 70.0) / 1.50),
        0.5 * (1.0 - math.log(140.0 / 70.0) / 1.50),
    ),
    "10:ergun-inertial-fraction": (
        (1.75 * (800.0 * 0.090 * 0.0040 / (0.0020 * 0.60)))
        / (150.0 + 1.75 * (800.0 * 0.090 * 0.0040 / (0.0020 * 0.60)))
        * 100.0,
        (1.75 * (800.0 * 0.090 * 0.0040 / 0.0020))
        / (150.0 + 1.75 * (800.0 * 0.090 * 0.0040 / 0.0020))
        * 100.0,
        (1.75 * (900.0 * 0.050 * 0.0030 / (0.0015 * 0.60)))
        / (150.0 + 1.75 * (900.0 * 0.050 * 0.0030 / (0.0015 * 0.60)))
        * 100.0,
        (1.75 * (900.0 * 0.050 * 0.0030 / 0.0015))
        / (150.0 + 1.75 * (900.0 * 0.050 * 0.0030 / 0.0015))
        * 100.0,
    ),
    "11:higbie-penetration-kc": (
        2.0 * math.sqrt(4.0e-9 / (math.pi * 0.25)) * 1000.0,
        math.sqrt(4.0e-9 / (math.pi * 0.25)) * 1000.0,
        2.0 * math.sqrt(9.0e-9 / (math.pi * 0.36)) * 1000.0,
        math.sqrt(9.0e-9 / (math.pi * 0.36)) * 1000.0,
    ),
    "12:series-cstr-peak-yield": (
        100.0 / (1.0 + math.sqrt(0.10 / 0.40)) ** 2,
        100.0 * (0.10 / 0.40) ** ((0.10 / 0.40) / (1.0 - 0.10 / 0.40)),
        100.0 / (1.0 + math.sqrt(0.05 / 0.45)) ** 2,
        100.0 * (0.05 / 0.45) ** ((0.05 / 0.45) / (1.0 - 0.05 / 0.45)),
    ),
    "13:fenske-min-stages": (
        math.log((0.95 / 0.05) * (0.95 / 0.05)) / math.log(2.50),
        math.log(0.95 / 0.05) / math.log(2.50),
        math.log((0.96 / 0.04) * (0.96 / 0.04)) / math.log(2.00),
        math.log(0.96 / 0.04) / math.log(2.00),
    ),
    "14:surge-min-holdup-for-attenuation": (
        (6.0 / 1.5) * math.sqrt(1.0 / (0.50**2) - 1.0),
        (6.0 / 1.5) / 0.50,
        (8.0 / 2.0) * math.sqrt(1.0 / (0.40**2) - 1.0),
        (8.0 / 2.0) / 0.40,
    ),
}

DATA_INTERPRETATION_020 = {
    "11:sherwood-analogy": {
        "sh_value": (60.0 * (1.20 / 0.90), 60.0 * (1.728 / 0.729)),
        "kc_mm_s": (80.0 * 2.0e-5 / 0.08 * 1000.0, 80.0 * 2.0e-5 / 0.08),
    },
    "14:flowsheet-dynamics-synthesis": {
        "surge_tau_h": (10.0 / 5.0, 5.0 / 10.0),
        "scaled_flux": (0.45 * 400.0, 400.0 / 0.45),
    },
}

DISPLAY_FRAGMENTS = {
    "3:flash-vapor-fraction": "0.7333333",
    "3:flash-vapor-composition": "0.7142857",
    "4:lmtd": "28.8539008",
    "5:batch-conversion": "0.8646647",
    "5:pfr-conversion": "0.6321206",
    "6:extraction-fraction": "85.7142857",
    "8:r02-selectivity": "66.6666667",
    "8:r03-overall-yield": "26.6666667",
}


def test_structure_assessment_links_and_generated_schemas():
    assert (MANIFEST["title"], MANIFEST["version"]) == ("Chemical Engineering Foundations", "0.5.1")
    assert [entry["version"] for entry in MANIFEST["history"]] == ["0.1.0", "0.2.0", "0.3.0", "0.4.0", "0.5.0", "0.5.1"]
    assert (MANIFEST["maturity"], MANIFEST["review"]["status"]) == ("partial", "unreviewed")
    assert MANIFEST["license"] == "CC-BY-4.0" and MANIFEST["content_origin"]["kind"] == "original"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert "explicitly partial university-level survey" in MANIFEST["description"]
    assert MANIFEST["prerequisites"]["course_ids"] == ["general-chemistry-2", "calculus-2"]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == ["transport", "statistics", "lab-measurement"]
    assert MANIFEST["duration"]["instructional_weeks"] == 14
    assert len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["outcomes"]) == 14 and len(OBJECTIVES) == 42
    assert len(MANIFEST["modules"]) == 12 and len(LESSONS) == 14
    assert [len(m["lessons"]) for m in MANIFEST["modules"]] == [1, 1, 1, 1, 1, 3, 1, 1, 1, 1, 1, 1]
    assert len(BANK) == 102 and len(CARDS) == 54 and len(CASES) == 6
    assert sum(1 for q in BANK.values() if q["type"] == "symbolic") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "graph") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "structured") == 2
    assert sum(q["points"] for q in BANK.values()) == 128
    assert len([case for case in CASES if ":project-m" in case["id"]]) == 5
    assert all(case["mode"] == "self-assessment" for case in CASES)
    assert all(criterion["points"] == 0 for case in CASES for criterion in case["rubric"])
    assert len({criterion["id"] for case in CASES for criterion in case["rubric"]}) == sum(len(case["rubric"]) for case in CASES)
    scheduled = [lid for week in MANIFEST["duration"]["weeks"] for lid in week["lesson_ids"]]
    assert sorted(scheduled) == sorted(lesson["id"] for lesson in LESSONS)
    extra_questions = {2: 1, 5: 2, 7: 1, 12: 1, 14: 1}
    extra_points = {2: 1, 5: 4, 7: 4, 12: 3, 14: 4}
    for number, lesson in enumerate(LESSONS, start=1):
        assert lesson["id"] == (f"{CID}-project-guide" if number == 8 else f"{CID}-{number}")
        is_core = number not in {7, 8}
        assert len(lesson["objectives"]) == 3
        assert len(lesson["question_ids"]) == (7 if is_core else 6) + extra_questions.get(number, 0)
        assert len(lesson["card_ids"]) == (4 if is_core else 3)
        aid = f"{CID}-project-rehearsal-practice" if number == 8 else f"{CID}-{number}-practice"
        assessment = next(a for a in MANIFEST["assessments"] if a["id"] == aid)
        expected_points = (9 if number in {11, 14} else (8 if is_core else 7)) + extra_points.get(number, 0)
        assert assessment["mode"] == "practice" and assessment["points"] == expected_points
        assert assessment["points"] == sum(BANK[qid]["points"] for qid in assessment["question_ids"])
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


def test_all_numeric_keys_precision_and_misconceptions_are_executable():
    numeric = {qid for qid, item in BANK.items() if item["type"] == "numeric"}
    assert numeric == (
        {item_id(key) for key in NUMERIC_KEYS}
        | {item_id(key) for key in NUMERIC_FORMS_020}
        | {item_id(key) for key in NUMERIC_FORMS_030}
    )
    assert len(numeric) == 52
    for key, (expected, wrong) in NUMERIC_KEYS.items():
        item = BANK[item_id(key)]
        spec = item["solution_spec"]
        assert spec["answer"] == pytest.approx(expected, abs=spec["tolerance"] + 1e-12), key
        assert spec["tolerance"] > 0
        assert (spec["unit_required"], spec["significant_figures"], spec["dimensions"]) == (False, None, None)
        assert item["prompt"].endswith("Enter the number only.")
        if key in DISPLAY_FRAGMENTS:
            assert DISPLAY_FRAGMENTS[key] in item["feedback"]["solution"]
        assert "randomization" not in item
        assert grade(item, AttemptRequest(response=str(spec["answer"]))).correct, key
        assert not grade(item, AttemptRequest(response=str(wrong))).correct, key
        assert not grade(item, AttemptRequest(response=str(spec["answer"] + 2 * spec["tolerance"]))).correct, key

    for key, (base_ans, base_wrong, alt_ans, alt_wrong) in {**NUMERIC_FORMS_020, **NUMERIC_FORMS_030}.items():
        item = BANK[item_id(key)]
        assert item["randomization"]["seeded"] is True
        assert item["randomization"]["generator_id"] == "authored-variants-v1"
        assert len(item["randomization"]["variants"]) == 1
        for variant_id, expected, wrong in [("base", base_ans, base_wrong), ("alternate-1", alt_ans, alt_wrong)]:
            resolved = resolve_variant(item, variant_id)
            spec = resolved["solution_spec"]
            assert spec["answer"] == pytest.approx(expected, abs=spec["tolerance"] + 1e-12), (key, variant_id)
            assert spec["tolerance"] > 0
            assert (spec["unit_required"], spec["significant_figures"], spec["dimensions"]) == (False, None, None)
            assert resolved["prompt"].endswith("Enter the number only.")
            assert grade(resolved, AttemptRequest(response=str(spec["answer"]))).correct, (key, variant_id)
            assert not grade(resolved, AttemptRequest(response=str(wrong))).correct, (key, variant_id)
            assert not grade(resolved, AttemptRequest(response=str(spec["answer"] + 2 * spec["tolerance"]))).correct, (key, variant_id)
            assert not grade(resolved, AttemptRequest(response=str(spec["answer"] - 2 * spec["tolerance"]))).correct, (key, variant_id)


def test_data_interpretation_items_recompute_and_grade_partial_credit():
    di_items = {qid for qid, item in BANK.items() if item["type"] == "data_interpretation"}
    assert di_items == {item_id(key) for key in DATA_INTERPRETATION_020}
    for key, fields in DATA_INTERPRETATION_020.items():
        item = BANK[item_id(key)]
        specs = {fs["id"]: fs for fs in item["solution_spec"]["field_specs"]}
        correct_payload = {}
        wrong_payload = {}
        for fid, (expected, wrong) in fields.items():
            assert specs[fid]["answer"] == pytest.approx(expected, abs=specs[fid]["tolerance"] + 1e-12), (key, fid)
            correct_payload[fid] = str(specs[fid]["answer"])
            wrong_payload[fid] = str(wrong)
        full = grade(item, AttemptRequest(response=correct_payload))
        assert full.correct and full.score == pytest.approx(2.0), key
        first_field = next(iter(fields))
        partial_payload = {**wrong_payload, first_field: correct_payload[first_field]}
        partial = grade(item, AttemptRequest(response=partial_payload))
        assert not partial.correct and partial.score == pytest.approx(1.0), key
        zero = grade(item, AttemptRequest(response=wrong_payload))
        assert not zero.correct and zero.score == pytest.approx(0.0), key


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


def test_comparator_and_reused_source_mappings_preserve_old_links():
    expected = {
        "mit-ocw-10-302-fall-2004-syllabus": "https://ocw.mit.edu/courses/10-302-transport-processes-fall-2004/pages/syllabus/",
        "mit-ocw-10-40-fall-2003-syllabus": "https://ocw.mit.edu/courses/10-40-chemical-engineering-thermodynamics-fall-2003/pages/syllabus/",
        "mit-ocw-10-37-spring-2007-syllabus": "https://ocw.mit.edu/courses/10-37-chemical-and-biological-reaction-engineering-spring-2007/pages/syllabus/",
        "mit-ocw-10-32-spring-2005-syllabus": "https://ocw.mit.edu/courses/10-32-separation-processes-spring-2005/pages/syllabus/",
    }
    for sid, url in expected.items():
        source = REGISTRY[sid]
        assert source["url"] == url and source["reuse_mode"] == "link-only-comparator"
        assert source["permissions"] == {"linking": True, "quotation": False, "adaptation": False, "redistribution": False}
        expected_courses = [CID, "chemical-process-design-scale-up"] if sid == "mit-ocw-10-302-fall-2004-syllabus" else [CID]
        assert source["mapped_courses"] == expected_courses and source["imported_assets"] == []
        assert source["accessed_at"] == "2026-11-26"
    assert "Fall 2003" in REGISTRY["mit-ocw-10-40-fall-2003-syllabus"]["version"]
    assert "Spring 2005" in REGISTRY["mit-ocw-10-32-spring-2005-syllabus"]["version"]
    reused = {
        "chemistry": ("general-chemistry-1", f"{CID}-module-1"),
        "transport": ("transport", f"{CID}-module-4"),
        "statistics": ("statistics", f"{CID}-module-2"),
        "control": ("signals-control", f"{CID}-module-6"),
    }
    for sid, (old_course, new_module) in reused.items():
        source = REGISTRY[sid]
        assert old_course in source["mapped_courses"] and CID in source["mapped_courses"]
        assert new_module in source["mapped_modules"]
    for sid, url in NEW_020_SOURCES.items():
        if sid in REGISTRY:
            source = REGISTRY[sid]
            assert source["url"] == url and source["reuse_mode"] == "link-only-comparator"
            assert source["permissions"] == {"linking": True, "quotation": False, "adaptation": False, "redistribution": False}
            assert source["mapped_courses"] == [CID] and source["imported_assets"] == []
            assert source["accessed_at"] == "2026-12-14"
    mapping = json.loads((COURSE / "source-map.json").read_text())
    assert len(mapping["modules"]) == 12 and all(m["original_content"] for m in mapping["modules"])
    known_sources = set(REGISTRY) | set(NEW_020_SOURCES)
    for module in mapping["modules"]:
        assert (COURSE / module["reading"]).is_file()
        assert set(module["source_ids"]) <= known_sources
        assert "no source prose, figure, table, code, protocol, problem or dataset imported" in module["modifications"][0]
    crosswalk = (COURSE / "scope-crosswalk.md").read_text()
    for url in [*expected.values(), *NEW_020_SOURCES.values()]:
        assert url in crosswalk
    assert "Absent/deferred" in crosswalk and "Shallow" in crosswalk
    assert "Spring 2012" in crosswalk and "Fall 2005" in crosswalk and "HTTP 404" in crosswalk


def test_new_pathway_and_promoted_deep_nodes_authored():
    assert len(CURRICULUM["pathways"]) >= 10 and CURRICULUM["catalog_only"] == []
    for node_id in ("fluid-mechanics", "heat-mass-transfer"):
        manifest = json.loads((ROOT / f"content/courses/{node_id}/course.json").read_text())
        assert manifest["maturity"] == "partial"
    pathway = next(p for p in CURRICULUM["pathways"] if p["id"] == "chemical-process-engineering")
    assert pathway["course_ids"] == ["calculus-1", "calculus-2", "general-chemistry-1", "general-chemistry-2", "statistics", "transport", "lab-measurement", CID, "chemical-process-design-scale-up"]
    assert len(pathway["course_ids"]) >= 6
    assert not {"thermodynamics", "fluid-mechanics", "heat-mass-transfer"} & set(pathway["course_ids"])


def test_synthetic_reconciliation_csv_recomputes_every_conservation_relation():
    rows = load_csv("labs/process-reconciliation.csv")
    assert len(rows) == 9 and len({r["stream_id"] for r in rows}) == 9
    assert all(r["data_status"] == "synthetic-original" for r in rows)
    assert all(r["record_relation"] == "correlated-within-scenario-not-independent-replicate" for r in rows)
    for row in rows:
        total = float(row["reconciled_total_kg_h"])
        components = [float(row[f"reconciled_{species}_kg_h"]) for species in ("A", "B", "S")]
        assert sum(components) == pytest.approx(total, abs=1e-12)
        assert total >= 0 and all(value >= 0 for value in components)
        for species in ("total", "A", "B", "S"):
            measured = row[f"measured_{species}_kg_h"]
            if measured == "":
                assert "unknown" in row["evidence_status"]
    for scenario in ("LAB-01", "LAB-02", "LAB-03"):
        group = [r for r in rows if r["scenario_id"] == scenario]
        feeds = [r for r in group if r["stream_role"].startswith("feed")]
        product = next(r for r in group if r["stream_role"] == "product")
        assert len(feeds) == 2
        for species in ("total", "A", "B", "S"):
            key = f"reconciled_{species}_kg_h"
            assert sum(float(r[key]) for r in feeds) == pytest.approx(float(product[key]), abs=1e-12)
    lab01 = next(r for r in rows if r["stream_id"] == "LAB-01-product")
    assert float(lab01["reconciled_A_kg_h"]) == NUMERIC_KEYS["7:lab01-product-a"][0]
    assert float(lab01["measured_A_kg_h"]) == 41
    lab02 = next(r for r in rows if r["stream_id"] == "LAB-02-product")
    assert float(lab02["measured_total_kg_h"]) - float(lab02["reconciled_total_kg_h"]) == NUMERIC_KEYS["7:lab02-total-residual"][0]
    lab03 = next(r for r in rows if r["stream_id"] == "LAB-03-product")
    assert lab03["measured_B_kg_h"] == "" and float(lab03["reconciled_B_kg_h"]) == NUMERIC_KEYS["7:lab03-product-b"][0]


def test_synthetic_rehearsal_csv_recomputes_all_closure_recovery_and_unknowns():
    rows = load_csv("assignments/flowsheet-audit-rehearsal.csv")
    assert len(rows) == 4 and all(r["data_status"] == "synthetic-original" for r in rows)
    assert all("correlated-derived-columns-not-replicates" in r["record_relation"] for r in rows)
    derived = {}
    for row in rows:
        feed, converted, unreacted = (float(row[key]) for key in ("feed_A_kg_h", "converted_A_kg_h", "unreacted_A_kg_h"))
        b_formed, s_formed = float(row["B_formed_kg_h"]), float(row["S_formed_kg_h"])
        assert feed == pytest.approx(converted + unreacted, abs=1e-12)
        assert converted == pytest.approx(b_formed + s_formed, abs=1e-12)
        if row["B_recovery_fraction"]:
            recovery = float(row["B_recovery_fraction"])
            recovered = float(row["recovered_B_kg_h"])
            assert 0 <= recovery <= 1 and recovered == pytest.approx(b_formed * recovery, abs=1e-12)
            assert 0 <= float(row["separator_B_purity_pct"]) <= 100
            derived[row["scenario_id"]] = recovered
        else:
            assert row["recovered_B_kg_h"] == row["separator_B_purity_pct"] == ""
            assert "unknown" in row["model_boundary"]
    assert derived["R01"] == pytest.approx(NUMERIC_KEYS["8:r01-recovered-b"][0], abs=1e-12)
    r02 = next(r for r in rows if r["scenario_id"] == "R02")
    assert float(r02["B_formed_kg_h"]) / (float(r02["B_formed_kg_h"]) + float(r02["S_formed_kg_h"])) * 100 == NUMERIC_KEYS["8:r02-selectivity"][0]
    r03 = next(r for r in rows if r["scenario_id"] == "R03")
    assert derived["R03"] / float(r03["feed_A_kg_h"]) * 100 == NUMERIC_KEYS["8:r03-overall-yield"][0]


def test_model_domains_invalid_flash_and_unknown_cases_are_explicit():
    flash = BANK[f"{CID}-3:flash-domain"]
    assert flash["solution_spec"]["answer"] == 1
    assert not grade(flash, AttemptRequest(response="0")).correct
    # With both synthetic K values below one, every numerator is negative and
    # every denominator positive for 0 <= V <= 1: no interior root exists.
    for index in range(101):
        vapor = index / 100
        residual = sum(z * (k - 1) / (1 + vapor * (k - 1)) for z, k in ((0.6, 0.7), (0.4, 0.5)))
        assert residual < 0
    vapor = NUMERIC_KEYS["3:flash-vapor-fraction"][0]
    assert 0 < vapor < 1
    x_a = 0.6 / (1 + vapor * (2.5 - 1))
    x_b = 0.4 / (1 + vapor * (0.4 - 1))
    y_a, y_b = 2.5 * x_a, 0.4 * x_b
    assert x_a + x_b == pytest.approx(1) and y_a + y_b == pytest.approx(1)
    assert (1 - vapor) * x_a + vapor * y_a == pytest.approx(0.6)
    unknown = BANK[f"{CID}-8:r04-unknown-recovery"]
    assert unknown["solution_spec"]["answer"] == 2
    assert not grade(unknown, AttemptRequest(response="0")).correct
    correlation = BANK[f"{CID}-4:correlation-applicability"]
    assert 2 not in correlation["solution_spec"]["answer"]
    nonisothermal = BANK[f"{CID}-5:nonisothermal-boundary"]
    assert 2 not in nonisothermal["solution_spec"]["answer"]


def test_original_substantive_readings_resources_and_honest_boundaries():
    assert len(READINGS) == 14
    for lid, text in READINGS.items():
        assert len(text.split()) >= 700, lid
        assert "synthetic" in text.lower() and "fictional" in text.lower(), lid
        assert "unreviewed" in text and "formative-only" in text, lid
    assert MANIFEST["learner_resources"] == ["labs/process-reconciliation.csv", "assignments/flowsheet-audit-rehearsal.csv"]
    assert all((COURSE / reference).is_file() for reference in MANIFEST["learner_resources"])
    assert f"Version: {MANIFEST['version']}." in (COURSE / "syllabus.md").read_text(encoding="utf-8")
    assert "zero-point" in READINGS[f"{CID}-project-guide"]
    limitations = " ".join(MANIFEST["limitations"])
    assert "Of the 52 numeric answers (plus 4 data-interpretation numeric fields), 0 require units, 0 check significant figures and 0 check dimensions." in limitations
    assert "The 24 original 0.1.0 numeric questions have no authored variants; all 16 0.2.0 numeric questions and all 12 new 0.3.0 derivation numeric questions (28 total) use seeded authored-variants-v1 variants" in limitations
    assert "Arithmetic closure is not proof of safe or feasible operation" in limitations
    assert "thermodynamics, fluid-mechanics and heat-mass-transfer" in limitations
    combined = "\n".join(READINGS.values()).lower()
    assert "correlated records, not independent replicates" in combined
    assert "blank means unknown, never zero" in combined


def test_wave_9a1_katex_derivations_and_regime_tables():
    core_lesson_ids = [f"{CID}-{n}" for n in (*range(1, 7), *range(9, 15))]
    assert len(core_lesson_ids) == 12
    for lid in core_lesson_ids:
        text = READINGS[lid]
        words = len(text.split())
        assert 1300 <= words <= 1650, (lid, words)
        dd = text.count("$$")
        assert dd >= 8 and dd % 2 == 0, (lid, dd)
        no_dd = re.sub(r"\$\$[\s\S]*?\$\$", "", text)
        single_dollars = len(re.findall(r"(?<!\\)\$", no_dd))
        assert single_dollars % 2 == 0 and single_dollars >= 20, (lid, single_dollars)
        assert r"\right](" not in text, lid
        assert "## 2. First-Principles Derivation" in text, lid
        assert "## 3. Quantitative Scaling and Regime Comparison" in text, lid
        assert "| --- |" in text, lid
        assert "## 4. Worked Example" in text, lid
        assert "## 5." in text, lid


def test_no_real_species_operational_design_or_approval_instruction():
    combined = "\n".join(p.read_text(encoding="utf-8") for p in COURSE.rglob("*") if p.is_file()).lower()
    real_species = [r"\bwater\b", r"\bethanol\b", r"\bmethanol\b", r"\bbenzene\b", r"\bammonia\b", r"\bacetone\b"]
    forbidden = real_species + [
        r"\bset (?:the )?(?:temperature|pressure|flow|controller|valve)\b",
        r"\brelief (?:valve )?(?:set|size|sizing) (?:at|to)\b",
        r"\bpump (?:size|sizing|rating) (?:is|=)\b",
        r"\bapproved for (?:operation|production|release|service)\b",
        r"\bcertified (?:safe|compliant)\b",
        r"\bplant operating target (?:is|=)\b",
    ]
    assert not {pattern: re.findall(pattern, combined) for pattern in forbidden if re.search(pattern, combined)}
    assert "no real production recipe" in combined
    assert "arithmetic closure is not proof of safe or feasible operation" in combined
    assert "missing values remain unknown" in combined
    assert "no source prose" in combined


def test_chemical_engineering_foundations_structured_items_grade():
    assert_structured_rubric_items(
        BANK,
        (
            f"{CID}-7:process-reconciliation-evidence-audit-structured",
            f"{CID}-14:surge-dynamics-inherent-safety-audit-structured",
        ),
    )
