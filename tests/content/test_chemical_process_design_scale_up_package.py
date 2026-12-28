"""Independent checks for Chemical Process Design & Scale-Up (0.5.0).

All 54 base numeric answers, 54 authored variants, and 3 data-interpretation
items (6 numeric fields) are recomputed from first principles, with
misconception, domain and tolerance-boundary checks, plus KaTeX display-math
and word-count checks across all 12 core modules. All three public CSVs are
recomputed row by row, including G0–G7 fail-closed evidence states. Agent-run
checks are not engineering, safety, inspection, statistical, quality,
regulatory, validation or release review.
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
COURSE = ROOT / "content/courses/chemical-process-design-scale-up"
CID = "chemical-process-design-scale-up"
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
    f"{CID}-ref-mit-10-32-readings": "https://ocw.mit.edu/courses/10-32-separation-processes-spring-2005/pages/readings/",
    f"{CID}-ref-mit-10-37-readings": "https://ocw.mit.edu/courses/10-37-chemical-and-biological-reaction-engineering-spring-2007/pages/readings/",
    f"{CID}-ref-mit-10-491-projects": "https://ocw.mit.edu/courses/10-491-integrated-chemical-engineering-ii-spring-2006/pages/projects/",
    f"{CID}-ref-libretexts-cheme": "https://eng.libretexts.org/Bookshelves/Chemical_Engineering",
    f"{CID}-ref-doe-process-heating": "https://www.energy.gov/eere/amo/process-heating",
    f"{CID}-ref-mit-10-490-projects": "https://ocw.mit.edu/courses/10-490-integrated-chemical-engineering-i-fall-2006/pages/projects/",
    f"{CID}-ref-nist-pri-handbook": "https://www.itl.nist.gov/div898/handbook/pri/pri.htm",
    f"{CID}-ref-epa-gwp": "https://www.epa.gov/ghgemissions/understanding-global-warming-potentials",
    f"{CID}-ref-epa-watersense": "https://www.epa.gov/watersense",
}


def load_csv(relative):
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def item_id(key):
    lesson, slug = key.split(":")
    return f"{CID}-{lesson}:{slug}"


def annuity(cash, rate, years):
    return cash * (1 - (1 + rate) ** (-years)) / rate


def crf(rate, years):
    return rate / (1.0 - (1.0 + rate) ** (-years))


def gilliland_stages(n_min, r_min, r):
    x = (r - r_min) / (r + 1.0)
    y = 1.0 - math.exp(((1.0 + 54.4 * x) / (11.0 + 117.2 * x)) * ((x - 1.0) / math.sqrt(x)))
    return (n_min + y) / (1.0 - y), y


def lag_one(values):
    mean = math.fsum(values) / len(values)
    centered = [value - mean for value in values]
    return math.fsum(a * b for a, b in zip(centered, centered[1:])) / math.fsum(v * v for v in centered)


def pinch_targets(hot_streams, cold_streams, dt_min):
    """Independent problem-table cascade solver on shifted temperature intervals."""
    shifted_hot = [(t_in - dt_min / 2, t_out - dt_min / 2, cp) for t_in, t_out, cp in hot_streams]
    shifted_cold = [(t_in + dt_min / 2, t_out + dt_min / 2, cp) for t_in, t_out, cp in cold_streams]
    temps = sorted(
        {t for pair in shifted_hot + shifted_cold for t in pair[:2]},
        reverse=True,
    )
    cascade = [0.0]
    for hi, lo in zip(temps, temps[1:]):
        cp_h = sum(cp for t_in, t_out, cp in shifted_hot if t_in >= hi and t_out <= lo)
        cp_c = sum(cp for t_in, t_out, cp in shifted_cold if t_out >= hi and t_in <= lo)
        cascade.append(cascade[-1] + (cp_h - cp_c) * (hi - lo))
    q_h_min = max(0.0, -min(cascade))
    adjusted = [val + q_h_min for val in cascade]
    q_c_min = adjusted[-1]
    return q_h_min, q_c_min


# (base expected, base misconception, variant expected, variant misconception).
# Formulas are independent of the authoring script and solution strings.
NUMERIC_FORMS = {
    "1:heat-recovery": (min(120 * 4, 90 * 5), max(120 * 4, 90 * 5), min(150 * 3, 80 * 6), max(150 * 3, 80 * 6)),
    "1:scenario-npv": (-1000 + annuity(300, 0.08, 4), -1000 + 300 * 4, -1200 + annuity(360, 0.10, 5), -1200 + 360 * 5),
    "1:lifecycle-emissions": (120 * 8 + 300 * 0.5 - 40, 120 * 8 + 300 * 0.5, 150 * 6 + 400 * 0.25 - 60, 150 * 6 + 400 * 0.25),
    "2:wetted-coverage": (9 / 12 * 100, 3 / 12 * 100, 14 / 16 * 100, 2 / 16 * 100),
    "2:fatigue-sum": (2000 / 10000 + 500 / 2500, 2000 / 10000 - 500 / 2500, 1200 / 8000 + 900 / 3000, 1200 / 8000 - 900 / 3000),
    "2:inspection-closure": (6 / 10 * 100, 4 / 10 * 100, 8 / 16 * 100, 8 / 8 * 100),
    "3:fopdt-gain": ((18 - 12) / (8 - 5), (18 - 12) * (8 - 5), (25 - 19) / (10 - 7), (25 - 19) * (10 - 7)),
    "3:lag-one-autocorrelation": (-3 / 4, 3 / 4, 0, 1),
    "3:saturated-command": (min(40, max(0, 20 + 3 * (9 - 4))), 20 + 3 * (9 - 4) + 10, min(50, max(0, 25 + 4 * 12 - 4 * 5)), 25 + 4 * (12 - 5)),
    "4:bowtie-at-least-one-fails": (1 - (1 - 0.10) * (1 - 0.20), 0.10 * 0.20, 1 - (1 - 0.10) * (1 - 0.25), 0.10 * 0.25),
    "4:lopa-product": (0.20 * 0.10 * 0.05, 0.20 + 0.10 + 0.05, 0.25 * 0.10 * 0.02, 0.25 + 0.10 + 0.02),
    "4:rpn": (6 * 4 * 3, 6 + 4 + 3, 8 * 3 * 5, 8 + 3 + 5),
    "5:scale-power-ratio": (3**2, 3**3, 2.5**2, 2.5**3),
    "5:area-volume-ratio": (1 / 4, 4, 1 / 2, 2),
    "5:damkohler": (0.3 * 8, 0.3 / 8, 0.25 * 12, 0.25 / 12),
    "6:gate-coverage": (6 / 8 * 100, 2 / 8 * 100, 7 / 8 * 100, 1 / 8 * 100),
    "6:residual-rms": (
        math.sqrt((0.2**2 + (-0.1)**2 + 0.1**2) / 3),
        math.sqrt((0.2**2 + (-0.1)**2 + 0.1**2) / 2),
        math.sqrt((0.3**2 + (-0.2)**2 + 0.1**2 + 0**2) / 4),
        math.sqrt((0.3**2 + (-0.2)**2 + 0.1**2 + 0**2) / 3),
    ),
    "6:verified-capa": (8 / 10 * 100, 2 / 10 * 100, 9 / 15 * 100, 6 / 15 * 100),
    "7:l02-npv": (-800 + annuity(250, 0.10, 4), -800 + 250 * 4, -900 + annuity(300, 0.08, 4), -900 + 300 * 4),
    "7:l04-autocorrelation": (1 / 4, -1 / 4, -3 / 4, 3 / 4),
    "7:l06-scale-power": (2**2, 2**3, 1.5**2, 1.5**3),
    "8:r02-npv": (-600 + annuity(200, 0.10, 3), -600 + 200 * 3, -750 + annuity(250, 0.08, 4), -750 + 250 * 4),
    "8:r05-lifecycle": (200 * 5 + 100 * 0.2 - 30, 200 * 5 + 100 * 0.2, 240 * 4 + 80 * 0.25 - 20, 240 * 4 + 80 * 0.25),
    "8:r06-verified-capa": (8 / 10 * 100, 2 / 10 * 100, 9 / 15 * 100, 6 / 15 * 100),
}

NUMERIC_FORMS_020 = {
    "9:fenske-nmin": (
        math.log((0.96 / 0.04) * (0.96 / 0.04)) / math.log(2.4),
        math.log(0.96 / 0.04) / math.log(2.4),
        math.log((0.95 / 0.05) * (0.95 / 0.05)) / math.log(1.9),
        math.log(0.95 / 0.05) / math.log(1.9),
    ),
    "9:underwood-rmin": (
        2.5 / 1.6,
        2.5 * 0.40 + 1.0 * 0.60,
        1.5,
        3.0 * 0.50 + 1.0 * 0.50,
    ),
    "9:sequence-vapor-load": (
        40 * (1.5 + 1) + 40 * (2.0 + 1),
        40 * 1.5 + 40 * 2.0,
        30 * (2.0 + 1) + 50 * (1.8 + 1),
        30 * 2.0 + 50 * 1.8,
    ),
    "10:fehe-preheat-temp": (
        300.0 + (0.80 / 0.20) * 120.0 * 0.75,
        300.0 + 0.80 * 120.0 * 0.75,
        310.0 + (0.75 / 0.25) * 100.0 * 0.60,
        310.0 + 0.75 * 100.0 * 0.60,
    ),
    "10:purge-accumulation": (
        4.0 / 0.10,
        4.0 * 0.10,
        6.0 / 0.12,
        6.0 * 0.12,
    ),
    "10:thermal-runaway-margin": (
        350.0**2 / 7000.0,
        7000.0 / 350.0,
        420.0**2 / 8400.0,
        8400.0 / 420.0,
    ),
    "11:crystallization-yield": (
        1000.0 * (0.45 - 0.15),
        1000.0 * 0.45,
        1200.0 * (0.50 - 0.20),
        1200.0 * 0.50,
    ),
    "11:filtration-cake-resistance": (
        2.0 * (0.5**2) * 1.0e5 * 4.0e5 / (0.002 * 25.0),
        (0.5**2) * 1.0e5 * 4.0e5 / (0.002 * 25.0),
        2.0 * (0.4**2) * 1.5e5 * 3.0e5 / (0.0015 * 20.0),
        (0.4**2) * 1.5e5 * 3.0e5 / (0.0015 * 20.0),
    ),
    "11:kozeny-carman-porosity": (
        ((1.0 - 0.40) / (0.40**3)) / ((1.0 - 0.50) / (0.50**3)),
        (0.50 / 0.40) ** 3,
        ((1.0 - 0.25) / (0.25**3)) / ((1.0 - 0.50) / (0.50**3)),
        (0.50 / 0.25) ** 3,
    ),
    "12:pinch-minimum-utilities": (
        pinch_targets([(440.0, 320.0, 4.0)], [(330.0, 410.0, 5.5)], 10.0)[0],
        max(0.0, 5.5 * (410.0 - 330.0) - 4.0 * (440.0 - 320.0)),
        pinch_targets([(450.0, 330.0, 5.0)], [(340.0, 420.0, 7.0)], 10.0)[0],
        max(0.0, 7.0 * (420.0 - 340.0) - 5.0 * (450.0 - 330.0)),
    ),
    "12:hen-pinch-exchange": (
        480.0 - pinch_targets([(440.0, 320.0, 4.0)], [(330.0, 410.0, 5.5)], 10.0)[1],
        min(480.0, 440.0),
        600.0 - pinch_targets([(450.0, 330.0, 5.0)], [(340.0, 420.0, 7.0)], 10.0)[1],
        min(600.0, 560.0),
    ),
    "12:cogen-shaft-work": (
        10.0 * (3200.0 - 2750.0) * 0.96,
        10.0 * (3200.0 - 2600.0) * 0.96,
        8.0 * (3300.0 - 2800.0) * 0.95,
        8.0 * (3300.0 - 2650.0) * 0.95,
    ),
    "13:surface-area-volume": (
        4.0 / 0.001,
        1.0 / 0.001,
        4.0 / 0.0008,
        1.0 / 0.0008,
    ),
    "13:bodenstein-number": (
        0.25 * 2.4 / 0.0012,
        0.0012 / (0.25 * 2.4),
        0.30 * 1.8 / 0.0009,
        0.0009 / (0.30 * 1.8),
    ),
    "13:microchannel-dp-scaling": (
        (1.0 / 8.0) * (4.0 / 2.0) ** 4,
        (4.0 / 2.0) ** 4,
        (1.0 / 27.0) * (6.0 / 2.0) ** 4,
        (6.0 / 2.0) ** 4,
    ),
    "14:lang-factor-capex": (
        250.0 * 4.2 * 1.25,
        250.0 * 4.2,
        300.0 * 3.8 * 1.30,
        300.0 * 3.8,
    ),
    "14:msp-breakeven": (
        (400.0 + 800.0) / 50.0,
        800.0 / 50.0,
        (450.0 + 950.0) / 70.0,
        950.0 / 70.0,
    ),
    "14:carbon-water-tradeoff": (
        (120.0 + 360.0) - (600.0 + 80.0),
        120.0 - 600.0,
        (100.0 + 390.0) - (550.0 + 90.0),
        100.0 - 550.0,
    ),
}

_GILLILAND_BASE_N, _GILLILAND_BASE_Y = gilliland_stages(8.0, 1.50, 2.00)
_GILLILAND_ALT_N, _GILLILAND_ALT_Y = gilliland_stages(10.0, 1.20, 1.80)

NUMERIC_FORMS_030 = {
    "1:capital-recovery-factor": (
        1000.0 * crf(0.08, 4),
        1000.0 / 4.0,
        1500.0 * crf(0.10, 5),
        1500.0 / 5.0,
    ),
    "2:thin-shell-stress-ratio": (
        (math.sqrt(3.0) / 2.0) * 20.0,
        20.0,
        (math.sqrt(3.0) / 2.0) * 32.0,
        32.0,
    ),
    "3:effective-sample-size": (
        60.0 * (1.0 - 0.60) / (1.0 + 0.60),
        60.0,
        80.0 * (1.0 - 0.75) / (1.0 + 0.75),
        80.0,
    ),
    "4:beta-factor-barrier-pfd": (
        0.10 * 0.05 + ((1.0 - 0.10) * 0.05) ** 2,
        0.05**2,
        0.15 * 0.04 + ((1.0 - 0.15) * 0.04) ** 2,
        0.04**2,
    ),
    "5:blend-time-scale-ratio": (
        8.0 ** (2.0 / 3.0),
        8.0,
        5.0 ** (2.0 / 3.0),
        5.0,
    ),
    "6:grid-convergence-order": (
        math.log(abs(0.7200 - 0.7520) / abs(0.7520 - 0.7600)) / math.log(2.0),
        abs(0.7200 - 0.7520) / abs(0.7520 - 0.7600),
        math.log(abs(0.6000 - 0.6480) / abs(0.6480 - 0.6640)) / math.log(2.0),
        abs(0.6000 - 0.6480) / abs(0.6480 - 0.6640),
    ),
    "9:gilliland-stage-estimate": (
        _GILLILAND_BASE_N,
        8.0 / (1.0 - _GILLILAND_BASE_Y),
        _GILLILAND_ALT_N,
        10.0 / (1.0 - _GILLILAND_ALT_Y),
    ),
    "10:recycle-conversion-yield": (
        0.40 / (0.40 + 0.10 * (1.0 - 0.40)),
        0.40 / (1.0 - 0.10),
        0.50 / (0.50 + 0.12 * (1.0 - 0.50)),
        0.50 / (1.0 - 0.12),
    ),
    "11:compressible-cake-resistance": (
        4.0 ** (1.0 - 0.65),
        4.0**0.65,
        3.0 ** (1.0 - 0.75),
        3.0**0.75,
    ),
    "12:exergy-carnot-work": (
        300.0 * 600.0 * (1.0 / 400.0 - 1.0 / 500.0),
        600.0 * (1.0 - 400.0 / 500.0),
        300.0 * 800.0 * (1.0 / 450.0 - 1.0 / 600.0),
        800.0 * (1.0 - 450.0 / 600.0),
    ),
    "13:taylor-aris-dispersion": (
        1.0 + ((0.048 * 0.0010 / 1.0e-6) ** 2) / 192.0,
        1.0 + ((0.048 * 0.0010 / 1.0e-6) ** 2) / 48.0,
        1.0 + ((0.072 * 0.0010 / 1.0e-6) ** 2) / 192.0,
        1.0 + ((0.072 * 0.0010 / 1.0e-6) ** 2) / 48.0,
    ),
    "14:correlated-cost-variance": (
        math.sqrt(3.0**2 + 5.0**2 + 2.0 * 0.50 * 3.0 * 5.0),
        math.hypot(3.0, 5.0),
        math.sqrt(5.0**2 + 8.0**2 + 2.0 * 0.40 * 5.0 * 8.0),
        math.hypot(5.0, 8.0),
    ),
}

DATA_INTERPRETATION_020 = {
    "11:filtration-ruth-data": {
        "ruth_slope": ((14000.0 - 6000.0) / (0.06 - 0.02), 14000.0 / 0.06),
        "medium_resistance": ((6000.0 - 200000.0 * 0.02) * 0.50 * 8.0e4 / 0.0020, 6000.0 * 0.50 * 8.0e4 / 0.0020),
    },
    "13:intensified-candidates-di": {
        "av_intensification_ratio": (2500.0 / 100.0, 2500.0 - 100.0),
        "drc03_bodenstein": (0.25 * 2.0 / 0.00125, 0.00125 / (0.25 * 2.0)),
    },
    "14:tea-candidates-di": {
        "drc01_npv": (-1000.0 + annuity(350.0, 0.10, 5), -1000.0 + 350.0 * 5),
        "drc04_carbon_water_index": (420.0 + 0.5 * 160.0, 420.0 + 160.0),
    },
}


def test_structure_assessment_links_and_generated_schemas():
    assert (MANIFEST["title"], MANIFEST["version"]) == ("Chemical Process Design & Scale-Up", "0.5.1")
    assert [entry["version"] for entry in MANIFEST["history"]] == ["0.1.0", "0.2.0", "0.3.0", "0.4.0", "0.5.0", "0.5.1"]
    assert (MANIFEST["maturity"], MANIFEST["review"]["status"]) == ("partial", "unreviewed")
    assert MANIFEST["license"] == "CC-BY-4.0" and MANIFEST["content_origin"]["kind"] == "original"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert "explicitly partial advanced university/industry survey" in MANIFEST["description"]
    assert MANIFEST["prerequisites"]["course_ids"] == ["chemical-engineering-foundations", "signals-control"]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == ["materials-engineering-fabrication", "statistics", "lab-biosafety"]
    assert MANIFEST["duration"]["instructional_weeks"] == 14
    assert len(MANIFEST["duration"]["weeks"]) == 14
    assert MANIFEST["duration"]["weeks"][-1]["lesson_ids"] == [f"{CID}-project-guide"]
    assert len(MANIFEST["outcomes"]) == 14 and len(OBJECTIVES) == 42
    assert len(MANIFEST["modules"]) == 12 and len(LESSONS) == 14
    assert [len(m["lessons"]) for m in MANIFEST["modules"]] == [1, 1, 1, 1, 1, 3, 1, 1, 1, 1, 1, 1]
    assert len(BANK) == 102 and len(CARDS) == 54 and len(CASES) == 6
    assert sum(1 for q in BANK.values() if q["type"] == "symbolic") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "graph") == 2
    assert sum(1 for q in BANK.values() if q["type"] == "structured") == 2
    assert sum(q["points"] for q in BANK.values()) == 129
    assert len([case for case in CASES if ":project-m" in case["id"]]) == 5
    assert all(case["mode"] == "self-assessment" for case in CASES)
    assert all(criterion["points"] == 0 for case in CASES for criterion in case["rubric"])
    assert len({criterion["id"] for case in CASES for criterion in case["rubric"]}) == sum(len(case["rubric"]) for case in CASES)
    scheduled = [lid for week in MANIFEST["duration"]["weeks"] for lid in week["lesson_ids"]]
    assert sorted(scheduled) == sorted(lesson["id"] for lesson in LESSONS)
    di_lessons = {f"{CID}-10", f"{CID}-12", f"{CID}-13"}
    core_lessons = {f"{CID}-{n}" for n in [*range(1, 7), *range(8, 14)]}
    extra_questions = {
        f"{CID}-1": 1,
        f"{CID}-7": 1,
        f"{CID}-project-guide": 1,
        f"{CID}-9": 2,
        f"{CID}-11": 1,
    }
    extra_points = {
        f"{CID}-1": 1,
        f"{CID}-7": 4,
        f"{CID}-project-guide": 4,
        f"{CID}-9": 4,
        f"{CID}-11": 3,
    }
    for lesson in LESSONS:
        is_core = lesson["id"] in core_lessons
        assert len(lesson["objectives"]) == 3
        assert len(lesson["question_ids"]) == (7 if is_core else 6) + extra_questions.get(lesson["id"], 0)
        assert len(lesson["card_ids"]) == (4 if is_core else 3)
        if lesson["id"] == f"{CID}-project-guide":
            aid = f"{CID}-project-rehearsal-practice"
            out_num = 8
        else:
            num = int(lesson["id"].split("-")[-1])
            aid = f"{CID}-{num}-practice"
            out_num = num if num <= 7 else num + 1
        assessment = next(a for a in MANIFEST["assessments"] if a["id"] == aid)
        base_points = 8 if lesson["id"] in di_lessons else 7
        expected_points = base_points + (1 if is_core else 0) + extra_points.get(lesson["id"], 0)
        assert assessment["mode"] == "practice" and assessment["points"] == expected_points
        assert set(assessment["question_ids"]) == set(lesson["question_ids"])
        assert set(assessment["objective_ids"]) == {*lesson["objectives"], f"{CID}-outcome-{out_num}"}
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
    all_forms = {**NUMERIC_FORMS, **NUMERIC_FORMS_020, **NUMERIC_FORMS_030}
    assert numeric == {item_id(key) for key in all_forms}
    assert len(numeric) == 54
    for key, (base_answer, base_wrong, variant_answer, variant_wrong) in all_forms.items():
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


def test_data_interpretation_items_recompute_and_grade_partial_credit():
    di_items = {qid for qid, item in BANK.items() if item["type"] == "data_interpretation"}
    assert di_items == {item_id(key) for key in DATA_INTERPRETATION_020}
    assert len(di_items) == 3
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
            for wrong in range(len(item["options"])):
                if wrong != item["solution_spec"]["answer"]:
                    assert not grade(item, AttemptRequest(response=str(wrong))).correct, (qid, wrong)
        elif item["type"] == "multiple_select":
            key = item["solution_spec"]["answer"]
            wrong = next(i for i in range(len(item["options"])) if i not in key)
            assert item["points"] == 2
            assert grade(item, AttemptRequest(response=key)).score == pytest.approx(2)
            assert grade(item, AttemptRequest(response=[*key, wrong])).score < 2
            assert grade(item, AttemptRequest(response=[wrong])).score == 0
    lopa = BANK[f"{CID}-4:lopa-limits"]
    assert lopa["options"][lopa["solution_spec"]["answer"]].startswith("Report only")
    saturated = resolve_variant(BANK[f"{CID}-3:saturated-command"], "alternate-1")
    assert saturated["solution_spec"]["answer"] == 50
    assert not grade(saturated, AttemptRequest(response="53")).correct


def test_verified_comparator_reused_owner_case_and_resource_links():
    expected = {
        "mit-ocw-10-490-fall-2006-syllabus": "https://ocw.mit.edu/courses/10-490-integrated-chemical-engineering-i-fall-2006/pages/syllabus/",
        "mit-ocw-10-491-spring-2006-syllabus": "https://ocw.mit.edu/courses/10-491-integrated-chemical-engineering-ii-spring-2006/pages/syllabus/",
        "osha-29cfr1910-119-public": "https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.119",
        "nist-sematech-process-monitoring-control": "https://www.itl.nist.gov/div898/handbook/pmc/pmc.htm",
        "asme-bpvc-viii-1-public-catalog": "https://www.asme.org/codes-standards/find-codes-standards/bpvc-viii-1-bpvc-section-viii-rules-construction-pressure-vessels-division-1",
        "fda-2011-process-validation": "https://www.fda.gov/regulatory-information/search-fda-guidance-documents/process-validation-general-principles-and-practices",
    }
    for sid, url in expected.items():
        source = REGISTRY[sid]
        assert source["url"] == url and source["reuse_mode"] in {"link-only-comparator", "link-only-reference"}
        assert source["permissions"] == {"linking": True, "quotation": False, "adaptation": False, "redistribution": False}
        assert CID in source["mapped_courses"] and source["imported_assets"] == []
        assert source["accessed_at"] == "2026-11-26"
    assert "Fall 2006" in REGISTRY["mit-ocw-10-490-fall-2006-syllabus"]["version"]
    assert "HTTP 404" in REGISTRY["mit-ocw-10-490-fall-2006-syllabus"]["version"]
    assert "Spring 2006" in REGISTRY["mit-ocw-10-491-spring-2006-syllabus"]["version"]
    assert "2025" in REGISTRY["asme-bpvc-viii-1-public-catalog"]["version"]
    assert "January 2011" in REGISTRY["fda-2011-process-validation"]["version"]
    reused = {
        "control": ("signals-control", f"{CID}-module-3"),
        "statistics": ("statistics", f"{CID}-module-5"),
        "mit-ocw-10-302-fall-2004-syllabus": ("chemical-engineering-foundations", f"{CID}-module-5"),
        "mit-ocw-3-032-fall-2007-syllabus": ("materials-engineering-fabrication", f"{CID}-module-2"),
        "mechanics": ("statics-materials", f"{CID}-module-2"),
        "osha-29cfr1910-1450-laboratory-standard": ("lab-biosafety", f"{CID}-module-4"),
    }
    for sid, (old_course, new_module) in reused.items():
        source = REGISTRY[sid]
        assert old_course in source["mapped_courses"] and CID in source["mapped_courses"]
        assert new_module in source["mapped_modules"]
    for sid, repo in [
        ("owner-habitat-resource-sandbox", "habitat-resource-sandbox"),
        ("owner-rural-florida-agriculture", "rural-florida-agriculture"),
    ]:
        source = REGISTRY[sid]
        assert source["url"] == f"https://github.com/dylanstechmann/{repo}"
        assert CID in source["mapped_courses"] and source["imported_assets"] == []
    for sid, url in NEW_020_SOURCES.items():
        if sid in REGISTRY:
            source = REGISTRY[sid]
            assert source["url"] == url and source["reuse_mode"] in {"link-only-comparator", "link-only-reference"}
            assert source["permissions"] == {"linking": True, "quotation": False, "adaptation": False, "redistribution": False}
            assert source["mapped_courses"] == [CID] and source["imported_assets"] == []
            assert source["accessed_at"] == "2026-12-14"
    mapping = json.loads((COURSE / "source-map.json").read_text())
    assert len(mapping["modules"]) == 12 and all(m["original_content"] for m in mapping["modules"])
    known_sources = set(REGISTRY) | set(NEW_020_SOURCES)
    for module in mapping["modules"]:
        assert (COURSE / module["reading"]).is_file()
        assert set(module["source_ids"]) <= known_sources
        assert "no source prose" in module["modifications"][0]
    crosswalk = (COURSE / "scope-crosswalk.md").read_text()
    for url in [*expected.values(), *NEW_020_SOURCES.values()]:
        assert url in crosswalk
    assert "Absent/deferred" in crosswalk and "Shallow" in crosswalk and "HTTP 404" in crosswalk
    assert MANIFEST["learner_resources"] == [
        "labs/process-design-evidence.csv",
        "assignments/industry-design-review-rehearsal.csv",
        "assessment-specs/design-review-candidates.csv",
    ]
    for reference in MANIFEST["learner_resources"]:
        assert (COURSE / reference).is_file()
        assert any(reference in text for text in READINGS.values())
    combined_readings = "\n".join(READINGS.values())
    for reference in MANIFEST["learner_resources"]:
        assert f"/api/v1/courses/chemical-process-design-scale-up/resources/{reference}" in combined_readings
    for case in CASES:
        assert "not a grade" in case["limitations"][0]
        assert case["rubric"]


def test_pathway_order_references_and_combined_graph_are_acyclic():
    assert len(CURRICULUM["pathways"]) >= 10
    pathway = next(p for p in CURRICULUM["pathways"] if p["id"] == "chemical-process-engineering")
    assert pathway["course_ids"][-2:] == ["chemical-engineering-foundations", CID]
    nodes = {path.parent.name: json.loads(path.read_text()) for path in (ROOT / "content/courses").glob("*/course.json")}
    nodes.update({node["id"]: node for node in CURRICULUM["catalog_only"]})
    for node in nodes.values():
        for field in ("course_ids", "recommended_course_ids", "concurrent_course_ids"):
            assert set(node["prerequisites"].get(field, [])) <= set(nodes), node["id"]
    visiting, visited = set(), set()

    def visit(node_id):
        assert node_id not in visiting, f"cycle at {node_id}"
        if node_id in visited:
            return
        visiting.add(node_id)
        for field in ("course_ids", "recommended_course_ids", "concurrent_course_ids"):
            for predecessor in nodes[node_id]["prerequisites"].get(field, []):
                visit(predecessor)
        visiting.remove(node_id)
        visited.add(node_id)

    for node_id in nodes:
        visit(node_id)
    fabrication = nodes["materials-engineering-fabrication"]["prerequisites"]
    assert CID not in fabrication["course_ids"] and CID not in fabrication["recommended_course_ids"]


def test_lab_csv_recomputes_every_numeric_row_and_fail_closed_evidence_state():
    rows = load_csv("labs/process-design-evidence.csv")
    assert len(rows) == 8 and {r["scenario_id"] for r in rows} == {f"L{i:02d}" for i in range(1, 9)}
    assert all(r["data_status"] == "synthetic-original" for r in rows)
    assert all("correlated-not-independent-replicate" in r["record_relation"] for r in rows)
    assert all("repeated-instrument-residuals-correlated-descriptive" in r["record_relation"] for r in rows)
    complete = {"complete-synthetic", "closed-verified-synthetic", "named-synthetic-roles"}
    evidence_fields = ["compatibility_all_wetted", "joint_traceability", "inspection_nde", "nonconformance", "safety_moc", "measurement_control", "acceptance_evidence", "responsible_reviewers"]
    derived = {}
    for row in rows:
        sid = row["scenario_id"]
        recovered = min(float(row["hot_capacity_kw"]) * float(row["hot_availability_factor"]), float(row["cold_demand_kw"]) * float(row["cold_demand_factor"]))
        npv = -float(row["initial_investment_cost_units"]) + annuity(float(row["annual_net_cash_cost_units"]), float(row["discount_rate"]), int(row["years"]))
        residuals = [float(row[f"residual_{i}"]) for i in range(1, 5)]
        autocorrelation = lag_one(residuals)
        diameter = float(row["diameter_ratio"])
        power_ratio, area_volume = diameter**2, 1 / diameter
        is_complete = all(row[field] in complete for field in evidence_fields)
        expected = "synthetic_review_complete" if is_complete else "evidence_gaps_remain"
        gate = "REVIEW_COMPLETE_SYNTHETIC_ONLY" if is_complete else "HOLD"
        assert (row["expected_disposition"], row["expected_gate_state"]) == (expected, gate), sid
        derived[sid] = (recovered, npv, autocorrelation, power_ratio, area_volume)
    assert derived["L01"][0] == NUMERIC_FORMS["1:heat-recovery"][0]
    assert derived["L02"][0] == NUMERIC_FORMS["1:heat-recovery"][2]
    assert derived["L02"][1] == pytest.approx(NUMERIC_FORMS["7:l02-npv"][0])
    assert derived["L05"][1] == pytest.approx(NUMERIC_FORMS["7:l02-npv"][2])
    assert derived["L04"][2] == pytest.approx(NUMERIC_FORMS["7:l04-autocorrelation"][0])
    assert derived["L07"][2] == pytest.approx(NUMERIC_FORMS["7:l04-autocorrelation"][2])
    assert derived["L06"][3] == NUMERIC_FORMS["7:l06-scale-power"][0]
    assert derived["L08"][3] == NUMERIC_FORMS["7:l06-scale-power"][2]
    assert all(row["expected_disposition"] == "evidence_gaps_remain" and row["expected_gate_state"] == "HOLD" for row in rows)
    by_id = {r["scenario_id"]: r for r in rows}
    assert by_id["L01"]["compatibility_all_wetted"] == "missing-seals-gaskets"
    assert by_id["L03"]["inspection_nde"] == "missing-coverage"
    assert by_id["L08"]["acceptance_evidence"] == "missing"


def test_rehearsal_csv_recomputes_closure_and_every_g0_g7_hold():
    rows = load_csv("assignments/industry-design-review-rehearsal.csv")
    assert len(rows) == 9 and all(r["data_status"] == "synthetic-original" for r in rows)
    assert all("correlated-descriptive-not-independent-replication" in r["record_relation"] for r in rows)
    gate_fields = ["g0_design_basis", "g1_model_verification", "g2_scale_evidence", "g3_equipment_evidence", "g4_safety_moc", "g5_measurement_control", "g6_pilot_readiness", "g7_transfer_continued_verification"]
    derived = {}
    for index, row in enumerate(rows):
        sid = row["scenario_id"]
        npv = -float(row["initial_investment_cost_units"]) + annuity(float(row["annual_net_cash_cost_units"]), float(row["discount_rate"]), int(row["years"]))
        lifecycle = float(row["upstream_inventory_units"]) * float(row["upstream_emission_factor"]) + float(row["use_inventory_units"]) * float(row["use_emission_factor"]) + float(row["end_of_life_credit_emission_units"])
        # The CSV credit is stored as a negative signed term, never silently zeroed.
        assert float(row["end_of_life_credit_emission_units"]) < 0
        capa = int(row["verified_capa_actions"]) / int(row["total_capa_actions"]) * 100
        complete = all(row[field] == "complete-synthetic" for field in gate_fields) and row["responsible_reviewers"] == "named-synthetic-roles"
        expected = "synthetic_review_complete" if complete else "evidence_gaps_remain"
        gate = "REVIEW_COMPLETE_SYNTHETIC_ONLY" if complete else "HOLD"
        assert (row["expected_disposition"], row["expected_gate_state"]) == (expected, gate), sid
        derived[sid] = (npv, lifecycle, capa)
        if index < 8:
            assert row[gate_fields[index]] in {"missing", "open"}, (sid, gate_fields[index])
            assert gate == "HOLD"
        else:
            assert sid == "R09" and complete
    assert derived["R02"][0] == pytest.approx(NUMERIC_FORMS["8:r02-npv"][0])
    assert derived["R04"][0] == pytest.approx(NUMERIC_FORMS["8:r02-npv"][2])
    assert derived["R05"][1] == NUMERIC_FORMS["8:r05-lifecycle"][0]
    assert derived["R07"][1] == NUMERIC_FORMS["8:r05-lifecycle"][2]
    assert derived["R06"][2] == NUMERIC_FORMS["8:r06-verified-capa"][0]
    assert derived["R08"][2] == NUMERIC_FORMS["8:r06-verified-capa"][2]
    assert [r["scenario_id"] for r in rows if r["expected_gate_state"] == "HOLD"] == [f"R{i:02d}" for i in range(1, 9)]
    assert [r["scenario_id"] for r in rows if r["expected_disposition"] == "synthetic_review_complete"] == ["R09"]
    assert "production_approved" not in {r["expected_disposition"] for r in rows}


def test_design_review_candidates_csv_recomputes_metrics_and_gates():
    rows = load_csv("assessment-specs/design-review-candidates.csv")
    assert len(rows) == 4 and {r["candidate_id"] for r in rows} == {f"DRC-0{i}" for i in range(1, 5)}
    assert all(r["data_status"] == "synthetic-original" for r in rows)
    assert all("correlated-design-candidate-not-independent-replicate" in r["record_relation"] for r in rows)
    by_id = {r["candidate_id"]: r for r in rows}
    for cid_row, row in by_id.items():
        expected_gate = "REVIEW_COMPLETE_SYNTHETIC_ONLY" if row["evidence_status"] == "complete-synthetic-roles-named" else "HOLD"
        assert row["expected_gate_state"] == expected_gate, cid_row
        assert float(row["micro_av_m2_m3"]) > 0 and float(row["baseline_av_m2_m3"]) > 0
        assert float(row["axial_dispersion_m2_s"]) > 0
    assert float(by_id["DRC-02"]["micro_av_m2_m3"]) / float(by_id["DRC-02"]["baseline_av_m2_m3"]) == pytest.approx(
        DATA_INTERPRETATION_020["13:intensified-candidates-di"]["av_intensification_ratio"][0]
    )
    drc03 = by_id["DRC-03"]
    assert float(drc03["velocity_m_s"]) * float(drc03["channel_length_m"]) / float(drc03["axial_dispersion_m2_s"]) == pytest.approx(
        DATA_INTERPRETATION_020["13:intensified-candidates-di"]["drc03_bodenstein"][0]
    )
    drc01 = by_id["DRC-01"]
    assert -float(drc01["capex_cost_units"]) + annuity(
        float(drc01["annual_cash_cost_units"]), float(drc01["discount_rate"]), int(drc01["horizon_years"])
    ) == pytest.approx(DATA_INTERPRETATION_020["14:tea-candidates-di"]["drc01_npv"][0])
    drc04 = by_id["DRC-04"]
    assert float(drc04["scope12_carbon_units"]) + 0.5 * float(drc04["water_intensity_units"]) == pytest.approx(
        DATA_INTERPRETATION_020["14:tea-candidates-di"]["drc04_carbon_water_index"][0]
    )


def test_original_substantive_readings_cases_and_correlation_disclosures():
    assert len(READINGS) == 14
    assert len([p for p in COURSE.rglob("*") if p.is_file()]) == 24
    for lid, text in READINGS.items():
        assert len(text.split()) >= 700, lid
        assert "synthetic" in text.lower() and "fictional" in text.lower(), lid
        assert "unreviewed" in text and "formative-only" in text, lid
    for number in [*range(1, 7), *range(8, 14)]:
        text = READINGS[f"{CID}-{number}"]
        words = len(text.split())
        assert 1300 <= words <= 1650, (number, words)
        dd_count = text.count("$$")
        assert dd_count >= 10 and dd_count % 2 == 0, (number, dd_count)
        no_dd = re.sub(r"\$\$.*?\$\$", "", text, flags=re.S)
        inline_dollars = no_dd.replace(r"\$", "").count("$")
        assert inline_dollars >= 20 and inline_dollars % 2 == 0, (number, inline_dollars)
        prose = re.sub(r"\$[^\$]+\$", "", no_dd)
        assert "$" not in prose, number
        assert "| --- |" in text, number
    assert "zero-point" in READINGS[f"{CID}-project-guide"]
    limitations = " ".join(MANIFEST["limitations"])
    assert "Readiness is the review objective, never an achieved claim" in limitations
    assert "54 base numerical answers and 54 authored variant numerical answers" in limitations
    assert "correlated and descriptive, not independent replication" in limitations
    assert "MIT 10.490 Fall 2005" in limitations and "Fall 2006" in limitations
    combined = "\n".join(READINGS.values()).lower()
    assert "correlated and descriptive, not independent replicates" in combined
    assert "missing evidence is unresolved, never zero or pass" in combined
    assert "g0" in combined and "g7" in combined and "hold" in combined


def test_no_real_species_operational_design_or_release_instruction():
    combined = "\n".join(p.read_text(encoding="utf-8") for p in COURSE.rglob("*") if p.is_file()).lower()
    assert not any(ord(ch) < 32 and ch not in "\n\r\t" for ch in combined)
    real_species = [r"\bethanol\b", r"\bmethanol\b", r"\bbenzene\b", r"\bammonia\b", r"\bacetone\b"]
    forbidden = real_species + [
        r"\bset (?:the )?(?:temperature|pressure|flow|controller|valve)\b",
        r"\brelief (?:valve )?(?:set|size|sizing) (?:at|to)\b",
        r"\bwall thickness\s*(?:=|of)\s*\d",
        r"\bweld (?:at|with) \d+\s*(?:a|amps|v)\b",
        r"\bpressure[- ]test (?:at|to)\d",
        r"\bapproved for (?:operation|production|release|service)\b",
        r"\bcertified (?:safe|compliant|production-ready)\b",
        r"\bplant operating target (?:is|=)\b",
        r"\bproduction setpoint (?:is|=)\b",
        r"\bdownload (?:this|the) controller\b",
        r"\b(?:fda|ema)\s+(?:drug\s+)?approval\s+pathway\b",
        r"\b(?:mg/kg|dose\s+escalation|phase\s+(?:i|ii|iii)\s+trial|ind\s+submission|nda\s+submission|patient\s+dosing|prescribe\s+dose)\b",
        r"\bclinical\s+trial\s+execution\b",
    ]
    assert not {pattern: re.findall(pattern, combined) for pattern in forbidden if re.search(pattern, combined)}
    assert "no real chemical identifier" in combined
    assert "lopa arithmetic cannot assign sil" in combined
    assert "missing compatibility, inspection, safety or acceptance evidence" in combined
    assert "current authoritative standards" in combined
    assert "no source prose" in combined
    for row in load_csv("assignments/industry-design-review-rehearsal.csv") + load_csv("labs/process-design-evidence.csv"):
        assert row["expected_disposition"] in {"synthetic_review_complete", "evidence_gaps_remain"}
        assert row["expected_gate_state"] in {"REVIEW_COMPLETE_SYNTHETIC_ONLY", "HOLD"}


def test_chemical_process_design_scale_up_symbolic_and_graph_items_grade():
    symbolic_cases = [
        (
            f"{CID}-1:symbolic-sensible-exchanger-duty",
            "m_dot * Cp * T_out - m_dot * Cp * T_in",
            "m_dot * Cp * (T_in - T_out)",
        ),
        (
            f"{CID}-10:symbolic-purge-inert-balance",
            "(x_in * F_in) * x_p**(-1)",
            "F_in * x_p / x_in",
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
        f"{CID}-12:graph-countercurrent-hx-temperature-profile",
        f"{CID}-10:graph-purge-flow-vs-inert-ceiling",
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


def test_chemical_process_design_scale_up_structured_items_grade():
    assert_structured_rubric_items(
        BANK,
        (
            f"{CID}-7:evidence-lab-scale-hold-audit-structured",
            f"{CID}-8:g0-g7-capstone-governance-audit-structured",
        ),
    )
