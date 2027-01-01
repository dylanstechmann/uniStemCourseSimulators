"""Materials Science: independent numeric/CSV keys, variants, KaTeX, sources and honest boundaries.

All 64 base numeric answers (24 original, 18 semester-expansion, 12 v0.3.0
derivation-level items, and 10 v0.6.0 band/junction items) plus all 34 seeded
alternate-1 variants are recomputed from displayed synthetic inputs, with
independent misconception and precision-boundary checks. Every public CSV derived relationship is recomputed row by row.
These are agent-run checks, not scientific, engineering, standards or
material-approval review.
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
from tests.content._symbolic_graph_helpers import assert_structured_rubric_items

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/materials-science"
CID = "materials-science"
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

R_GAS = 8.314
Q_E = 1.602e-19
EPS_0 = 8.854e-12
FARADAY = 96485.0
N_A = 6.022e23


def load_csv(relative):
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def item_id(key):
    lesson, slug = key.split(":")
    return f"{CID}-{lesson}:{slug}"


# Independent correct arithmetic and one independently derived misconception each (24 original base items).
NUMERIC_KEYS = {
    "1:fictional-density": (54 / 20, 20 / 54),
    "1:thermal-resistance": (0.020 / (200 * 0.005), 200 * 0.005 / 0.020),
    "1:resistivity-change": ((8 - 2) / 2 * 100, 8 / 2 * 100),
    "2:cubic-d100": (0.400 / math.sqrt(1**2 + 0**2 + 0**2), 0.400 / math.sqrt(2)),
    "2:cubic-d210": (0.400 / math.sqrt(2**2 + 1**2 + 0**2), 0.400 / math.sqrt(2 + 1 + 0)),
    "2:bragg-two-theta": (2 * math.degrees(math.asin(0.154 / (2 * 0.200))), math.degrees(math.asin(0.154 / (2 * 0.200)))),
    "3:arrhenius-diffusivity": (1e-5 * math.exp(-80000 / (8.314 * 1000)), 1e-5 * math.exp(80000 / (8.314 * 1000))),
    "3:steady-diffusion-flux": (1e-10 * 0.80 / 0.0020, 1e-10 * 0.80 * 0.0020),
    "3:hall-petch": (100 + 0.50 / math.sqrt(4e-6), 100 + 0.50 * math.sqrt(4e-6)),
    "4:lever-liquid": ((40 - 20) / (60 - 20) * 100, 40 / 60 * 100),
    "4:lever-alpha": ((60 - 30) / (60 - 20) * 100, 30 / 60 * 100),
    "4:avrami-fraction": ((1 - math.exp(-0.020 * 10**2)) * 100, math.exp(-0.020 * 10**2) * 100),
    "5:toughness-area": (0.5 * 200 * 0.010 + 200 * (0.030 - 0.010), 200 * (0.030 - 0.010)),
    "5:miner-fatigue": (20000 / 100000 + 300000 / 1000000, (20000 + 300000) / 1000000),
    "5:stress-intensity": (1.12 * 150 * math.sqrt(math.pi * 0.0020), 1.12 * 150 * math.pi * 0.0020),
    "6:polymer-mn": ((10 * 20 + 20 * 40 + 10 * 80) / (10 + 20 + 10), 10 * 20 + 20 * 40 + 10 * 80),
    "6:polymer-mw": ((10 * 20**2 + 20 * 40**2 + 10 * 80**2) / (10 * 20 + 20 * 40 + 10 * 80), 44),
    "6:polymer-pdi": (
        ((10 * 20**2 + 20 * 40**2 + 10 * 80**2) / (10 * 20 + 20 * 40 + 10 * 80)) / 45,
        45 / ((10 * 20**2 + 20 * 40**2 + 10 * 80**2) / (10 * 20 + 20 * 40 + 10 * 80)),
    ),
    "7:c02-bragg-spacing": (0.154 / (2 * math.sin(math.radians(40.0 / 2))), 0.154 / (2 * math.sin(math.radians(40.0)))),
    "7:c03-mass-loss": ((100.0 - 96.5) / 100.0 * 100, (100.0 - 96.5) / 96.5 * 100),
    "7:c04-cubic-lattice": (0.154 / (2 * math.sin(math.radians(44.0 / 2))) * math.sqrt(1**2 + 1**2 + 1**2), 0.154 / (2 * math.sin(math.radians(44.0 / 2)))),
    "8:r02-specific-stiffness": (120 * 10**9 / 2700, 120 / 2700),
    "8:r03-mass": (7800 * 0.0015, 7800 / 0.0015),
    "8:r04-embodied-energy": ((1450 * 0.0020) * 20, (1450 * 0.0020) / 20),
}

# 12 new v0.3.0 derivation-level numeric items: (base_expected, base_wrong, alt_expected, alt_wrong).
DERIVATION_NUMERIC_FORMS = {
    "1:fcc-theoretical-density": (
        (4.0 * 60.0) / (((2.0 * math.sqrt(2.0) * 1.40e-8) ** 3) * N_A),
        (2.0 * 60.0) / (((2.0 * math.sqrt(2.0) * 1.40e-8) ** 3) * N_A),
        (2.0 * 52.0) / (((4.0 * 1.25e-8 / math.sqrt(3.0)) ** 3) * N_A),
        (4.0 * 52.0) / (((4.0 * 1.25e-8 / math.sqrt(3.0)) ** 3) * N_A),
    ),
    "2:fcc-bragg-ratio": (
        2.0 * math.degrees(math.asin(math.sin(math.radians(20.0)) * math.sqrt(8.0 / 3.0))),
        math.degrees(math.asin(math.sin(math.radians(20.0)) * math.sqrt(8.0 / 3.0))),
        2.0 * math.degrees(math.asin(math.sin(math.radians(22.0)) * math.sqrt(4.0 / 2.0))),
        44.0 * math.sqrt(2.0),
    ),
    "3:schmid-yield-stress": (
        18.0 / (math.cos(math.radians(45.0)) * math.cos(math.radians(60.0))),
        18.0 * math.cos(math.radians(45.0)) * math.cos(math.radians(60.0)),
        24.0 / (math.cos(math.radians(30.0)) * math.cos(math.radians(60.0))),
        24.0 * math.cos(math.radians(30.0)) * math.cos(math.radians(60.0)),
    ),
    "4:nucleation-critical-radius": (
        2.0 * 0.180 / 3.0e8 * 1e9,
        0.180 / 3.0e8 * 1e9,
        2.0 * 0.240 / 2.0e8 * 1e9,
        0.240 / 2.0e8 * 1e9,
    ),
    "5:griffith-fracture-stress": (
        math.sqrt(2.0 * 70.0e9 * 1.00 / (math.pi * 50.0e-6)) / 1e6,
        math.sqrt(70.0e9 * 1.00 / (math.pi * 50.0e-6)) / 1e6,
        math.sqrt(2.0 * 100.0e9 * 1.50 / (math.pi * 40.0e-6)) / 1e6,
        math.sqrt(100.0e9 * 1.50 / (math.pi * 40.0e-6)) / 1e6,
    ),
    "6:composite-reuss-modulus": (
        1.0 / (0.60 / 200.0 + 0.40 / 20.0),
        0.60 * 200.0 + 0.40 * 20.0,
        1.0 / (0.50 / 250.0 + 0.50 / 10.0),
        0.50 * 250.0 + 0.50 * 10.0,
    ),
    "9:surface-diffused-mass": (
        2.0 * (120.0 - 20.0) * math.sqrt(2.5e-11 * 3600.0 / math.pi),
        2.0 * (120.0 - 20.0) * math.sqrt(2.5e-11 * 3600.0),
        2.0 * (150.0 - 30.0) * math.sqrt(1.6e-11 * 2500.0 / math.pi),
        2.0 * (150.0 - 30.0) * math.sqrt(1.6e-11 * 2500.0),
    ),
    "10:regular-activity-coeff": (
        math.exp(16628.0 * ((1.0 - 0.25) ** 2) / (R_GAS * 1000.0)),
        math.exp(16628.0 * (0.25**2) / (R_GAS * 1000.0)),
        math.exp(12471.0 * ((1.0 - 0.20) ** 2) / (R_GAS * 1000.0)),
        12471.0 * ((1.0 - 0.20) ** 2) / (R_GAS * 1000.0),
    ),
    "11:extrinsic-fermi-shift": (
        0.025 * math.log(1.0e22 / 1.0e16),
        0.025 * math.log10(1.0e22 / 1.0e16),
        0.026 * math.log(2.0e20 / 2.0e15),
        0.026 * math.log10(2.0e20 / 2.0e15),
    ),
    "12:fresnel-normal-reflectance": (
        ((2.00 - 1.00) / (2.00 + 1.00)) ** 2 * 100.0,
        ((2.00 - 1.00) / (2.00 + 1.00)) * 100.0,
        ((1.50 - 1.00) / (1.50 + 1.00)) ** 2 * 100.0,
        ((1.50 - 1.00) / (1.50 + 1.00)) * 100.0,
    ),
    "13:stern-geary-icorr": (
        (0.060 * 0.120) / (math.log(10.0) * (0.060 + 0.120) * 0.50),
        (0.060 * 0.120) / ((0.060 + 0.120) * 0.50),
        (0.080 * 0.080) / (math.log(10.0) * (0.080 + 0.080) * 0.40),
        (0.080 * 0.080) / ((0.080 + 0.080) * 0.40),
    ),
    "14:ashby-beam-index": (
        math.sqrt(144.0) / 2.40,
        144.0 / 2.40,
        math.sqrt(81.0) / 1.50,
        81.0 / 1.50,
    ),
}

# 12 existing numeric items that gained seeded alternate-1 variants in v0.3.0: (alt_expected, alt_wrong).
EXISTING_ALTERNATE_VARIANTS = {
    "1:thermal-resistance": (0.030 / (150.0 * 0.0040), 150.0 * 0.0040 / 0.030),
    "2:bragg-two-theta": (
        2.0 * math.degrees(math.asin(0.154 / (2.0 * 0.250))),
        math.degrees(math.asin(0.154 / (2.0 * 0.250))),
    ),
    "3:hall-petch": (120.0 + 0.60 / math.sqrt(9.0e-6), 120.0 + 0.60 * math.sqrt(9.0e-6)),
    "4:avrami-fraction": (
        (1.0 - math.exp(-0.010 * (5.0**3))) * 100.0,
        math.exp(-0.010 * (5.0**3)) * 100.0,
    ),
    "5:stress-intensity": (
        1.00 * 180.0 * math.sqrt(math.pi * 0.0025),
        1.00 * 180.0 * math.pi * 0.0025,
    ),
    "6:polymer-mn": (
        (15.0 * 20.0 + 15.0 * 60.0 + 20.0 * 100.0) / (15.0 + 15.0 + 20.0),
        (20.0 + 60.0 + 100.0) / 3.0,
    ),
    "9:diffusion-length": (
        2.0 * math.sqrt(4.0e-11 * 1000.0) * 1e3,
        math.sqrt(4.0e-11 * 1000.0) * 1e3,
    ),
    "10:spinodal-temperature": (
        2.0 * 16628.0 * 0.20 * 0.80 / R_GAS,
        16628.0 * 0.20 * 0.80 / R_GAS,
    ),
    "11:drift-conductivity": (
        Q_E * (4.0e22 * 0.090 + 2.5e9 * 0.030),
        Q_E * 4.0e22 / 0.090,
    ),
    "12:dielectric-capacitance": (
        40.0 * EPS_0 * 3.0e-4 / 1.5e-3 * 1e12,
        EPS_0 * 3.0e-4 / 1.5e-3 * 1e12,
    ),
    "13:faraday-mass-loss": (
        63.5 * 0.020 * 43200.0 / (2.0 * FARADAY),
        63.5 * 0.020 * 43200.0 / FARADAY,
    ),
    "14:weibull-failure-prob": (
        (1.0 - math.exp(-((150.0 / 300.0) ** 5))) * 100.0,
        math.exp(-((150.0 / 300.0) ** 5)) * 100.0,
    ),
}

DISPLAY_FRAGMENTS = {
    "2:bragg-two-theta": "45.28748",
    "3:arrhenius-diffusivity": "6.62335",
    "5:stress-intensity": "13.317",
    "7:c02-bragg-spacing": "0.225133",
    "7:c04-cubic-lattice": "0.356021",
}

# 10 new v0.6.0 band/tight-binding and junction/diode numeric items:
# (base_expected, base_wrong, alt_expected, alt_wrong).
H_BAR = 1.0546e-34
M_ELECTRON = 9.109e-31
EV_J = 1.602e-19
Q_CHARGE = 1.602e-19

NEW_NUMERIC_FORMS = {
    "15:tight-binding-bandwidth": (
        4.0 * 0.50,
        2.0 * 0.50,
        4.0 * 0.35,
        2.0 * 0.35,
    ),
    "15:zone-boundary-wavevector": (
        math.pi / 0.40,
        2.0 * math.pi / 0.40,
        math.pi / 0.50,
        2.0 * math.pi / 0.50,
    ),
    "15:group-velocity": (
        2.0 * (0.50 * EV_J) * 0.40e-9 / H_BAR,
        (0.50 * EV_J) * 0.40e-9 / H_BAR,
        2.0 * (0.40 * EV_J) * 0.35e-9 / H_BAR,
        (0.40 * EV_J) * 0.35e-9 / H_BAR,
    ),
    "15:effective-mass-ratio": (
        H_BAR**2 / (2.0 * (0.50 * EV_J) * (0.40e-9) ** 2) / M_ELECTRON,
        H_BAR**2 / ((0.50 * EV_J) * (0.40e-9) ** 2) / M_ELECTRON,
        H_BAR**2 / (2.0 * (0.35 * EV_J) * (0.45e-9) ** 2) / M_ELECTRON,
        H_BAR**2 / ((0.35 * EV_J) * (0.45e-9) ** 2) / M_ELECTRON,
    ),
    "15:2d-corner-energy": (
        4.0 * 0.40,
        2.0 * 0.40,
        4.0 * 0.30,
        2.0 * 0.30,
    ),
    "16:symmetric-depletion-width": (
        2.0 * math.sqrt(1.0e-10 * 0.80 / (Q_CHARGE * 1.0e22)) * 1e9,
        math.sqrt(1.0e-10 * 0.80 / (Q_CHARGE * 1.0e22)) * 1e9,
        2.0 * math.sqrt(1.2e-10 * 0.60 / (Q_CHARGE * 1.5e22)) * 1e9,
        math.sqrt(1.2e-10 * 0.60 / (Q_CHARGE * 1.5e22)) * 1e9,
    ),
    "16:built-in-potential": (
        0.025 * math.log(1.0e22 * 1.0e22 / 1.0e16**2),
        0.025 * math.log10(1.0e22 * 1.0e22 / 1.0e16**2),
        0.026 * math.log((2.0e22 * 5.0e21) / (2.0e16) ** 2),
        0.026 * math.log10((2.0e22 * 5.0e21) / (2.0e16) ** 2),
    ),
    "16:depletion-capacitance": (
        0.5 * math.sqrt(Q_CHARGE * 1.0e-10 * 1.0e22 / 0.80),
        math.sqrt(Q_CHARGE * 1.0e-10 * 1.0e22 / 0.80),
        0.5 * math.sqrt(Q_CHARGE * 1.2e-10 * 1.5e22 / 0.60),
        math.sqrt(Q_CHARGE * 1.2e-10 * 1.5e22 / 0.60),
    ),
    "16:ideal-diode-current": (
        2.0e-12 * (math.exp(0.50 / 0.025) - 1.0),
        2.0e-12 * (0.50 / 0.025),
        5.0e-12 * (math.exp(0.52 / 0.026) - 1.0),
        5.0e-12 * (0.52 / 0.026),
    ),
    "16:transistor-current-gain": (
        6.0e-3 / 50.0e-6,
        6.0 / 50.0,
        9.0e-3 / 60.0e-6,
        9.0 / 60.0,
    ),
}


def test_structure_assessment_links_and_generated_schemas():
    assert (MANIFEST["title"], MANIFEST["version"]) == ("Materials Science", "0.6.0")
    assert (MANIFEST["maturity"], MANIFEST["review"]["status"]) == ("partial", "unreviewed")
    assert MANIFEST["license"] == "CC-BY-4.0" and MANIFEST["content_origin"]["kind"] == "original"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert [entry["version"] for entry in MANIFEST["history"]] == ["0.1.0", "0.2.0", "0.3.0", "0.4.0", "0.5.0", "0.5.1", "0.6.0"]
    assert "partial foundational university survey" in MANIFEST["description"]
    assert MANIFEST["prerequisites"]["course_ids"] == ["general-chemistry-1"]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == ["physics-mechanics", "calculus-1"]
    assert len(MANIFEST["outcomes"]) == 16 and len(OBJECTIVES) == 48
    assert len(MANIFEST["modules"]) == 12 and len(LESSONS) == 16
    assert [len(m["lessons"]) for m in MANIFEST["modules"]] == [1, 1, 1, 1, 1, 3, 1, 1, 3, 1, 1, 1]
    assert len(BANK) == 126 and len(CARDS) == 62 and len(CASES) == 6
    assert sum(1 for q in BANK.values() if q["type"] == "symbolic") == 4
    assert sum(1 for q in BANK.values() if q["type"] == "graph") == 4
    assert sum(1 for q in BANK.values() if q["type"] == "structured") == 4
    assert sum(q["points"] for q in BANK.values()) == 162
    assert sum(1 for q in BANK.values() if "randomization" in q) == 34
    assert len([case for case in CASES if ":project-m" in case["id"]]) == 5
    assert all(case["mode"] == "self-assessment" for case in CASES)
    assert all(criterion["points"] == 0 for case in CASES for criterion in case["rubric"])
    assert len({criterion["id"] for case in CASES for criterion in case["rubric"]}) == sum(len(case["rubric"]) for case in CASES)
    scheduled = [lid for week in MANIFEST["duration"]["weeks"] for lid in week["lesson_ids"]]
    assert sorted(scheduled) == sorted(lesson["id"] for lesson in LESSONS)
    extra_questions = {5: 2, 6: 2, 7: 1, 14: 1}
    extra_points = {5: 4, 6: 4, 7: 4, 14: 4}
    expected_order = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 15, 16, 12, 13, 14]
    for number, lesson in zip(expected_order, LESSONS, strict=True):
        expected_id = f"{CID}-project-guide" if number == 8 else f"{CID}-{number}"
        assert lesson["id"] == expected_id
        if number in (15, 16):
            expected_q_count, expected_c_count, expected_pts = 12, 4, 18
        else:
            expected_q_count = (6 if number in (7, 8) else 7) + extra_questions.get(number, 0)
            expected_c_count = 3 if number in (7, 8) else 4
            expected_pts = (7 if number in (7, 8) else 8) + extra_points.get(number, 0)
        assert len(lesson["objectives"]) == 3
        assert len(lesson["question_ids"]) == expected_q_count
        assert len(lesson["card_ids"]) == expected_c_count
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
    for schema, value in [
        ("course.schema.json", MANIFEST),
        ("question-bank.schema.json", {"schema_version": "1.0", "course_id": CID, "license": "CC-BY-4.0", "questions": list(BANK.values())}),
        ("curriculum-map.schema.json", CURRICULUM),
        ("source.schema.json", {"schema_version": "1.0", "sources": list(REGISTRY.values())}),
    ]:
        question_schema = json.loads((ROOT / "content/schemas/question.schema.json").read_text())
        registry = Registry().with_resource("urn:uni-stem-course-simulators:schema:question:1.1", Resource.from_contents(question_schema))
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
    all_numeric = {qid for qid, item in BANK.items() if item["type"] == "numeric"}
    assert len(all_numeric) == 64
    derivation_ids = {item_id(key) for key in DERIVATION_NUMERIC_FORMS}
    base_numeric = {
        qid for qid in all_numeric
        if qid not in derivation_ids and not any(qid.startswith(f"{CID}-{n}:") for n in range(9, 17))
    }
    assert base_numeric == {item_id(key) for key in NUMERIC_KEYS}
    assert len(base_numeric) == 24
    for key, (expected, wrong) in NUMERIC_KEYS.items():
        item = BANK[item_id(key)]
        resolved = resolve_variant(item, "base") if "randomization" in item else item
        spec = resolved["solution_spec"]
        assert spec["answer"] == pytest.approx(expected, abs=spec["tolerance"] + 1e-12), key
        assert spec["tolerance"] > 0
        assert (spec["unit_required"], spec["significant_figures"], spec["dimensions"]) == (False, None, None)
        assert resolved["prompt"].endswith("Enter the number only.")
        if key in DISPLAY_FRAGMENTS:
            assert DISPLAY_FRAGMENTS[key] in resolved["feedback"]["solution"]
        assert grade(resolved, AttemptRequest(response=str(spec["answer"]))).correct, key
        assert not grade(resolved, AttemptRequest(response=str(wrong))).correct, key
        assert not grade(resolved, AttemptRequest(response=str(spec["answer"] + 2 * spec["tolerance"]))).correct, key


def test_all_derivation_items_and_seeded_variants_recompute_and_grade():
    variant_qids = {qid for qid, item in BANK.items() if "randomization" in item}
    expected_variant_qids = (
        {item_id(k) for k in DERIVATION_NUMERIC_FORMS}
        | {item_id(k) for k in EXISTING_ALTERNATE_VARIANTS}
        | {item_id(k) for k in NEW_NUMERIC_FORMS}
    )
    assert variant_qids == expected_variant_qids
    assert len(variant_qids) == 34

    for key, (base_expected, base_wrong, alt_expected, alt_wrong) in DERIVATION_NUMERIC_FORMS.items():
        item = BANK[item_id(key)]
        assert item["randomization"]["seeded"] is True
        assert item["randomization"]["generator_id"] == "authored-variants-v1"
        assert [v["id"] for v in item["randomization"]["variants"]] == ["alternate-1"]
        for vid, expected, wrong in [("base", base_expected, base_wrong), ("alternate-1", alt_expected, alt_wrong)]:
            resolved = resolve_variant(item, vid)
            spec = resolved["solution_spec"]
            assert spec["answer"] == pytest.approx(expected, abs=spec["tolerance"] + 1e-12), (key, vid)
            assert spec["tolerance"] > 0
            assert (spec["unit_required"], spec["significant_figures"], spec["dimensions"]) == (False, None, None)
            assert resolved["prompt"].endswith("Enter the number only.")
            assert grade(resolved, AttemptRequest(response=str(expected))).correct, (key, vid)
            assert not grade(resolved, AttemptRequest(response=str(wrong))).correct, (key, vid)
            assert not grade(resolved, AttemptRequest(response=str(spec["answer"] + 2 * spec["tolerance"]))).correct
            assert not grade(resolved, AttemptRequest(response=str(spec["answer"] - 2 * spec["tolerance"]))).correct

    for key, (alt_expected, alt_wrong) in EXISTING_ALTERNATE_VARIANTS.items():
        item = BANK[item_id(key)]
        assert item["randomization"]["seeded"] is True
        assert item["randomization"]["generator_id"] == "authored-variants-v1"
        assert [v["id"] for v in item["randomization"]["variants"]] == ["alternate-1"]
        resolved = resolve_variant(item, "alternate-1")
        spec = resolved["solution_spec"]
        assert spec["answer"] == pytest.approx(alt_expected, abs=spec["tolerance"] + 1e-12), key
        assert spec["tolerance"] > 0
        assert (spec["unit_required"], spec["significant_figures"], spec["dimensions"]) == (False, None, None)
        assert resolved["prompt"].endswith("Enter the number only.")
        assert grade(resolved, AttemptRequest(response=str(alt_expected))).correct, key
        assert not grade(resolved, AttemptRequest(response=str(alt_wrong))).correct, key
        assert not grade(resolved, AttemptRequest(response=str(spec["answer"] + 2 * spec["tolerance"]))).correct
        assert not grade(resolved, AttemptRequest(response=str(spec["answer"] - 2 * spec["tolerance"]))).correct

    for key, (base_expected, base_wrong, alt_expected, alt_wrong) in NEW_NUMERIC_FORMS.items():
        item = BANK[item_id(key)]
        assert item["randomization"]["seeded"] is True
        assert item["randomization"]["generator_id"] == "authored-variants-v1"
        assert [v["id"] for v in item["randomization"]["variants"]] == ["alternate-1"]
        for vid, expected, wrong in [("base", base_expected, base_wrong), ("alternate-1", alt_expected, alt_wrong)]:
            resolved = resolve_variant(item, vid)
            spec = resolved["solution_spec"]
            assert spec["answer"] == pytest.approx(expected, abs=spec["tolerance"] + 1e-12), (key, vid)
            assert spec["tolerance"] > 0
            assert (spec["unit_required"], spec["significant_figures"], spec["dimensions"]) == (False, None, None)
            assert resolved["prompt"].endswith("Enter the number only.")
            assert grade(resolved, AttemptRequest(response=str(expected))).correct, (key, vid)
            assert not grade(resolved, AttemptRequest(response=str(wrong))).correct, (key, vid)
            assert not grade(resolved, AttemptRequest(response=str(spec["answer"] + 2 * spec["tolerance"]))).correct
            assert not grade(resolved, AttemptRequest(response=str(spec["answer"] - 2 * spec["tolerance"]))).correct


def test_choice_keys_and_partial_credit_are_executable():
    for qid, item in BANK.items():
        if item["type"] == "single_choice":
            accepted = [i for i in range(len(item["options"])) if grade(item, AttemptRequest(response=str(i))).correct]
            assert accepted == [item["solution_spec"]["answer"]], qid
        elif item["type"] == "multiple_select":
            key = item["solution_spec"]["answer"]
            wrong = next(i for i in range(len(item["options"])) if i not in key)
            assert item["points"] == 2
            assert grade(item, AttemptRequest(response=key)).score == pytest.approx(2)
            assert grade(item, AttemptRequest(response=[*key, wrong])).score < 2
            assert grade(item, AttemptRequest(response=[wrong])).score == 0


def test_comparator_and_reused_source_mappings_preserve_old_links():
    expected = {
        "mit-ocw-3-091sc-fall-2010-syllabus": "https://ocw.mit.edu/courses/3-091sc-introduction-to-solid-state-chemistry-fall-2010/pages/syllabus/",
        "mit-ocw-3-012-fall-2005-calendar": "https://ocw.mit.edu/courses/3-012-fundamentals-of-materials-science-fall-2005/pages/calendar/",
    }
    for sid, url in expected.items():
        source = REGISTRY[sid]
        assert source["url"] == url and source["reuse_mode"] == "link-only-comparator"
        assert source["permissions"] == {"linking": True, "quotation": False, "adaptation": False, "redistribution": False}
        assert source["mapped_courses"] == [CID, "materials-engineering-fabrication"] and source["imported_assets"] == []
        assert source["accessed_at"] == "2026-11-26"
    reused = {
        "chemistry": ("general-chemistry-1", f"{CID}-module-1"),
        "mechanics": ("physics-mechanics", f"{CID}-module-5"),
        "biomaterials-materials-3-051j": ("biomaterials", f"{CID}-module-6"),
    }
    for sid, (old_course, new_module) in reused.items():
        source = REGISTRY[sid]
        assert old_course in source["mapped_courses"] and CID in source["mapped_courses"]
        assert new_module in source["mapped_modules"]
    mapping = json.loads((COURSE / "source-map.json").read_text())
    assert len(mapping["modules"]) == 12 and all(m["original_content"] for m in mapping["modules"])
    assert REGISTRY["mit-ocw-3-024-spring-2013-syllabus"]["reuse_mode"] == "link-only-comparator"
    assert REGISTRY["mit-ocw-3-024-spring-2013-syllabus"]["mapped_courses"] == [CID]
    assert REGISTRY["mit-ocw-3-024-spring-2013-syllabus"]["imported_assets"] == []
    for module in mapping["modules"]:
        assert (COURSE / module["reading"]).is_file()
        assert set(module["source_ids"]) <= set(REGISTRY)
        assert "no source prose" in module["modifications"][0]
    crosswalk = (COURSE / "scope-crosswalk.md").read_text()
    for url in expected.values():
        assert url in crosswalk
    assert "Absent/deferred" in crosswalk and "Shallow" in crosswalk


def test_catalog_promotion_and_existing_pathways_without_pathway_growth():
    assert len(CURRICULUM["pathways"]) >= 10
    assert CURRICULUM["catalog_only"] == []
    assert "materials-science" not in {node["id"] for node in CURRICULUM["catalog_only"]}
    assert sum(node["id"] == CID for node in CURRICULUM["catalog_only"]) == 0
    by_path = {p["id"]: p["course_ids"] for p in CURRICULUM["pathways"]}
    for pathway in ("science-mathematics-foundation", "mechanical-engineering-robotics", "biomedical-engineering"):
        assert CID in by_path[pathway]


def test_synthetic_characterization_csv_recomputes_every_row():
    rows = load_csv("labs/materials-characterization.csv")
    assert len(rows) == 6 and len({r["record_id"] for r in rows}) == 6
    assert all(r["data_status"] == "synthetic-original" for r in rows)
    assert all(r["fictional_material"] for r in rows)
    derived = {}
    for row in rows:
        h, k, l_index = (int(row[key]) for key in ("h", "k", "l"))
        theta = math.radians(float(row["two_theta_deg"]) / 2)
        d = float(row["wavelength_nm"]) / (2 * math.sin(theta))
        a = d * math.sqrt(h**2 + k**2 + l_index**2)
        loss = (float(row["mass_start_mg"]) - float(row["mass_end_mg"])) / float(row["mass_start_mg"]) * 100
        assert d > 0 and a >= d and loss >= 0
        derived[row["record_id"]] = (d, a, loss)
    assert derived["C02"][0] == pytest.approx(NUMERIC_KEYS["7:c02-bragg-spacing"][0], abs=1e-12)
    assert derived["C03"][2] == pytest.approx(3.5, abs=1e-12)
    assert derived["C04"][1] == pytest.approx(NUMERIC_KEYS["7:c04-cubic-lattice"][0], abs=1e-12)
    c05 = next(r for r in rows if r["record_id"] == "C05")
    assert c05["thermal_event_c"] == "" and c05["evidence_status"] == "thermal-event-unknown"
    for row in rows:
        if row["record_id"] != "C05":
            assert row["thermal_event_c"]


def test_synthetic_selection_csv_recomputes_all_relationships_and_constraints():
    rows = load_csv("assignments/material-selection-rehearsal.csv")
    assert len(rows) == 4 and all(r["data_status"] == "synthetic-original" for r in rows)
    derived = {}
    eligible = []
    for row in rows:
        rho, modulus = float(row["density_kg_m3"]), float(row["modulus_gpa"])
        volume = float(row["volume_m3"])
        mass = rho * volume
        specific = modulus * 10**9 / rho
        energy = mass * float(row["embodied_energy_mj_kg"])
        derived[row["candidate_id"]] = (specific, mass, energy)
        passes = (
            modulus >= 50 and float(row["yield_mpa"]) >= 150
            and float(row["max_temperature_c"]) >= 120
            and int(row["corrosion_evidence_score"]) >= 3
            and int(row["cost_index"]) <= 8
        )
        if passes:
            eligible.append(row["candidate_id"])
    assert eligible == ["R02", "R04"]
    assert derived["R02"][0] == pytest.approx(NUMERIC_KEYS["8:r02-specific-stiffness"][0], abs=1e-6)
    assert derived["R03"][1] == pytest.approx(11.7, abs=1e-12)
    assert derived["R04"][2] == pytest.approx(58, abs=1e-12)
    assert derived["R02"][0] > derived["R04"][0]
    assert derived["R04"][1] < derived["R02"][1] and derived["R04"][2] < derived["R02"][2]


def test_original_substantive_readings_katex_resources_and_honest_boundaries():
    assert len(READINGS) == 16
    for lid, text in READINGS.items():
        assert len(text.split()) >= 600, lid
        assert "synthetic" in text.lower() and "fictional" in text.lower(), lid
        assert "unreviewed" in text and "formative-only" in text, lid

    core_module_paths = sorted((COURSE / "modules").glob("*.md"))
    assert len(core_module_paths) == 13
    unspaced_mul = re.compile(r"[0-9A-Za-z]\*[0-9A-Za-z]")
    for path in core_module_paths:
        text = path.read_text(encoding="utf-8")
        words = len(text.split())
        assert 1300 <= words <= 1650, (path.name, words)
        display_delims = text.count("$$")
        assert display_delims >= 12 and display_delims % 2 == 0, (path.name, display_delims)
        stripped = re.sub(r"\$\$[\s\S]*?\$\$", "", text)
        inline_delims = stripped.count("$")
        assert inline_delims >= 20 and inline_delims % 2 == 0, (path.name, inline_delims)
        assert not unspaced_mul.search(text), path.name
        assert "| --- |" in text, path.name

    assert MANIFEST["learner_resources"] == ["labs/materials-characterization.csv", "assignments/material-selection-rehearsal.csv"]
    assert all((COURSE / reference).is_file() for reference in MANIFEST["learner_resources"])
    assert "do not" in READINGS[f"{CID}-7"].lower() or "no instrument" in READINGS[f"{CID}-7"].lower()
    assert "zero-point" in READINGS[f"{CID}-project-guide"]
    limitations = " ".join(MANIFEST["limitations"])
    assert "Of the 64 numerical answers, 0 require units, 0 check significant figures and 0 check dimensions." in limitations
    assert "Thirty-four numeric items" in limitations and "authored-variants-v1" in limitations
    assert "Statics & Mechanics of Materials" in limitations


def test_no_operational_recipe_fabrication_compliance_or_approval_instruction():
    combined = "\n".join(p.read_text(encoding="utf-8") for p in COURSE.rglob("*") if p.is_file()).lower()
    forbidden = [
        r"\bASTM\s*[A-Z]", r"\bISO\s*\d{3,}", r"\bset (?:the )?(?:voltage|current|scan rate)\b",
        r"\bheat (?:at|to) \d+\s*°?c\b", r"\bquench (?:at|in) \d+", r"\bhold (?:at|for) \d+\s*(?:h|min)",
        r"\bapproved for (?:service|flight|implant|construction)\b", r"\bcertified (?:safe|compliant)\b",
        r"\bfatigue life (?:is|equals) \d+\s+cycles\b",
    ]
    assert not {pattern: re.findall(pattern, combined) for pattern in forbidden if re.search(pattern, combined)}
    assert "no instrument operating procedure" in combined
    assert "no heat-treatment recipe" in combined
    assert "standard-specific compliance" in combined
    assert "missing evidence remains unknown" in combined


def test_materials_science_symbolic_and_graph_items_grade():
    symbolic_cases = [
        (
            f"{CID}-5:symbolic-engineering-stress",
            "F * A0**(-1)",
            "A0 / F",
        ),
        (
            f"{CID}-6:symbolic-voigt-composite-modulus",
            "Em + f * (Ef - Em)",
            "f * Em + (1 - f) * Ef",
        ),
        (
            f"{CID}-15:symbolic-band-edge-effective-mass",
            "hbar**2 / (2 * a**2 * t)",
            "hbar**2 / (t * a**2)",
        ),
        (
            f"{CID}-16:symbolic-common-emitter-gain",
            "1 / (1 - alpha) - 1",
            "alpha / (1 + alpha)",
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
        f"{CID}-5:graph-elastic-plastic-stress-strain",
        f"{CID}-6:graph-voigt-modulus-volume-fraction",
        f"{CID}-15:graph-tight-binding-dispersion",
        f"{CID}-16:graph-ideal-diode-log-current",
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


def test_materials_science_structured_items_grade():
    assert_structured_rubric_items(
        BANK,
        (
            f"{CID}-7:multi-technique-characterization-audit-structured",
            f"{CID}-14:lot-screening-weibull-synthesis-audit-structured",
            f"{CID}-15:tight-binding-bloch-audit-structured",
            f"{CID}-16:pn-junction-device-audit-structured",
        ),
    )


def test_band_theory_and_junction_arithmetic_match_reading_worked_tables():
    t_ev, a_nm = 0.50, 0.40
    assert 4.0 * t_ev == pytest.approx(NEW_NUMERIC_FORMS["15:tight-binding-bandwidth"][0])
    assert math.pi / a_nm == pytest.approx(NEW_NUMERIC_FORMS["15:zone-boundary-wavevector"][0])
    v_g = 2.0 * (t_ev * EV_J) * (a_nm * 1e-9) / H_BAR
    mass_ratio = H_BAR**2 / (2.0 * (t_ev * EV_J) * (a_nm * 1e-9) ** 2) / M_ELECTRON
    assert v_g == pytest.approx(NEW_NUMERIC_FORMS["15:group-velocity"][0], abs=1e-6)
    assert mass_ratio == pytest.approx(NEW_NUMERIC_FORMS["15:effective-mass-ratio"][0], abs=1e-12)

    graph15 = BANK[f"{CID}-15:graph-tight-binding-dispersion"]
    obs15 = {o["id"]: o for o in graph15["graph_spec"]["observations"]}
    for point in graph15["solution_spec"]["points"]:
        ka = point["x"] * math.pi
        assert point["y"] == pytest.approx(-2.0 * t_ev * math.cos(ka), abs=1e-12)
        mean_y = sum(obs15[point["id"]]["values"]) / len(obs15[point["id"]]["values"])
        assert mean_y == pytest.approx(point["y"], abs=point["y_tolerance"])
    assert 4.0 * 0.40 == pytest.approx(NEW_NUMERIC_FORMS["15:2d-corner-energy"][0])

    eps_s, v_bi, doping = 1.0e-10, 0.80, 1.0e22
    width_m = 2.0 * math.sqrt(eps_s * v_bi / (Q_CHARGE * doping))
    width_nm = width_m * 1e9
    peak_field = 2.0 * v_bi / width_m
    cap_area = eps_s / width_m
    assert width_nm == pytest.approx(446.9343488, abs=1e-4)
    assert width_nm == pytest.approx(NEW_NUMERIC_FORMS["16:symmetric-depletion-width"][0], abs=1e-6)
    assert peak_field == pytest.approx(3.58e6, rel=2e-3)
    assert cap_area == pytest.approx(2.2375e-4, rel=1e-4)
    assert cap_area == pytest.approx(NEW_NUMERIC_FORMS["16:depletion-capacitance"][0], abs=1e-12)
    assert 0.80 / width_m == pytest.approx(1.79e6, rel=2e-3)

    assert 0.025 * math.log(1.0e12) == pytest.approx(0.6907755, abs=1e-6)
    assert 0.025 * math.log(1.0e12) == pytest.approx(NEW_NUMERIC_FORMS["16:built-in-potential"][0], abs=1e-12)
    forward_current = 2.0e-12 * (math.exp(0.50 / 0.025) - 1.0)
    reverse_current = 2.0e-12 * (math.exp(-0.20 / 0.025) - 1.0)
    assert forward_current == pytest.approx(9.7033e-4, rel=1e-5)
    assert forward_current == pytest.approx(NEW_NUMERIC_FORMS["16:ideal-diode-current"][0], abs=1e-12)
    assert reverse_current < 0 and abs(reverse_current) == pytest.approx(2.0e-12, rel=1e-3)
    assert 6.0e-3 / 50.0e-6 == pytest.approx(120.0)
    assert 120.0 / 121.0 == pytest.approx(0.9917355, abs=1e-6)
    assert 6.0 + 0.050 == pytest.approx(6.05)

    graph16 = BANK[f"{CID}-16:graph-ideal-diode-log-current"]
    obs16 = {o["id"]: o for o in graph16["graph_spec"]["observations"]}
    for point in graph16["solution_spec"]["points"]:
        assert point["y"] == pytest.approx(point["x"] / 0.025, abs=1e-12)
        mean_y = sum(obs16[point["id"]]["values"]) / len(obs16[point["id"]]["values"])
        assert mean_y == pytest.approx(point["y"], abs=point["y_tolerance"])
