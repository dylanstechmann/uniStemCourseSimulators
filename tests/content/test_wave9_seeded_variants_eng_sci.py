"""Independent verification of Wave 9D-4 authored-variants-v1 seeded alternates across 9 courses."""

from __future__ import annotations

import json
import math
import re
import sys
from pathlib import Path

import jsonschema
import pytest
from referencing import Registry, Resource

ROOT = Path(__file__).resolve().parents[2]
BACKEND = ROOT / "backend"
if str(BACKEND) not in sys.path:
    sys.path.insert(0, str(BACKEND))

from courselab.check_content import format_numeric_answer  # noqa: E402
from courselab.grading import grade  # noqa: E402
from courselab.schemas import AttemptRequest  # noqa: E402
from courselab.variants import (  # noqa: E402
    GENERATOR_ID,
    assignment_form_ids,
    resolve_variant,
    variant_ids,
)

COURSES_DIR = ROOT / "content" / "courses"
RAW_EXPONENT = re.compile(r"(?<![\w.`])\d(?:\.\d+)?e[-+]?\d+\b")
LONG_DECIMAL = re.compile(r"\d+\.\d{9,}")

TARGET_COURSES = (
    "circuits",
    "robotics",
    "signals-control",
    "programming",
    "general-chemistry-1",
    "general-chemistry-2",
    "genetics",
    "physiology",
    "cell-culture-practice",
)


def _recomputed_alternates() -> dict[str, dict[str, float]]:
    """Independently compute every Wave 9D-4 alternate-1 answer from its mathematical equation."""
    return {
        "circuits": {
            "circuits-1:check": 15.0 / (2.0 + 3.0),
            "circuits-2:check": 1.0 + 60.0 / 12.0,
            "circuits-3:check": 1.0 / (2.0 * math.pi * 2000.0 * 2.5e-6),
            "circuits-4:check": (2.60 - 0.20) / 0.40,
            "circuits-1:thevenin-resistance": (6.0 * 12.0) / (6.0 + 12.0),
            "circuits-3:nyquist-rate": 2.0 * 225.0,
            "circuits-4:uncertainty-propagation": (3.00 * 12.0) * math.hypot(0.03 / 3.00, 0.24 / 12.0),
            "circuits-5:divider": 5.0 * 10.0 / (15.0 + 10.0),
            "circuits-5:thevenin-r": (12000.0 * 20000.0) / (12000.0 + 20000.0),
            "circuits-5:loading-error": 100.0 * 2.0 / (2.0 + 18.0),
            "circuits-5:lsb": (5.0 / (2**10)) * 1000.0,
            "circuits-6:cutoff": 1.0 / (2.0 * math.pi * 5000.0 * 40e-9),
        },
        "robotics": {
            "robotics-1:check": 2.5 * math.sin(math.radians(90.0)),
            "robotics-2:check": 0.65 + 0.45,
            "robotics-3:check": 1.5 * 4.0,
            "robotics-1:end-effector-position": 1.2 * math.sin(math.radians(90.0)) + 0.6 * math.sin(math.radians(90.0)),
            "robotics-3:gear-ratio-torque": 0.15 * 25.0 * 0.80,
            "robotics-4:combined-sensor-uncertainty": math.hypot(4.0, 4.0),
            "robotics-5:forward-x": 0.4 * math.cos(math.radians(30.0)) + 0.25 * math.cos(math.radians(60.0)),
            "robotics-5:forward-y": 0.4 * math.sin(math.radians(30.0)) + 0.25 * math.sin(math.radians(60.0)),
            "robotics-6:output-torque": 0.75 * 40.0 * 0.08,
            "robotics-6:output-speed": 3600.0 / 40.0,
            "robotics-6:gravity-torque": 0.5 * 9.81 * 0.4,
            "robotics-6:tool-resolution": 400.0 * (2.0 * math.pi) / (2048.0 * 40.0),
        },
        "signals-control": {
            "signals-control-2:check": 1.0 / (2.0 * math.pi * 0.02),
            "signals-control-1:dc-gain": 20.0 / 4.0,
            "signals-control-2:aliased-frequency": abs(140.0 - 200.0),
            "signals-control-3:gain-margin": 1.0 / 0.25,
            "signals-control-5:steady-power": 18.0 / 0.4,
            "signals-control-5:p-error": 24.0 / (1.0 + 0.5 * 30.0),
            "signals-control-5:closed-loop-tau": 480.0 / (1.0 + 15.0),
            "signals-control-6:conv-length": float(10 + 5 - 1),
            "signals-control-6:step-2tau": 100.0 * (1.0 - math.exp(-3.0 / 3.0)),
            "signals-control-6:ramp-error": 0.8 * 3.0,
            "signals-control-7:dc-gain": 40.0 / (4.0 * 5.0),
            "signals-control-7:slow-time-constant": 1.0 / 4.0,
        },
        "programming": {
            "programming-2:check": 1.5 + 0.5 * 4.0,
            "programming-2:euler-amplification": abs(1.0 - 5.0 * 0.5),
            "programming-3:residual-standard-error": math.sqrt(
                sum(r * r for r in (0.2, -0.2, 0.2, -0.2, 0.0, 0.0)) / (6 - 2)
            ),
            "programming-5:three-doublings": 28.0 * math.log(2.0) / math.log(1.6e6 / 1e5),
            "programming-5:culture-doubling-time": 30.0 * math.log(2.0) / math.log(1.25e6 / 2.5e5),
            "programming-6:pair-count": 6000 * 5999 / 2,
            "programming-6:pair-time": 36_000_000 / 4_000_000,
            "programming-6:scaling-factor": 2.0 * (60_000 / 15_000) ** 2,
            "programming-6:binary-steps": float(math.ceil(math.log2(4_000_000))),
            "programming-7:true-variance": ((-2.0) ** 2 + 0.0**2 + 2.0**2) / 3.0,
            "programming-8:concentration": 2.0 / (400.0 / 1000.0),
            "programming-8:calibrated": (4.5 - 0.5) / 2.0,
        },
        "general-chemistry-1": {
            "general-chemistry-1-2:check": (0.12 * 500.0) / 2.0,
            "general-chemistry-1-3:check": -780.0 - (-450.0),
            "general-chemistry-1-2:limiting-reagent": min(8.0 / 2.016, 2.0 * (48.0 / 32.00)) * 18.02,
            "general-chemistry-1-5:mass-needed": 0.200 * 0.250 * 58.44,
            "general-chemistry-1-5:purity-correction": 5.70 / 0.95,
            "general-chemistry-1-5:mgml-to-mm": (9.0 / 180.16) * 1000.0,
            "general-chemistry-1-5:stock-volume": (0.120 * 500.0) / 4.0,
            "general-chemistry-1-5:serial-dilution": 5.0 * 1000.0 / (10**4),
            "general-chemistry-1-6:fraction-water-equal": 1.0 / (1.0 + 49.0),
            "general-chemistry-1-6:fraction-water-unequal": 200.0 / (200.0 + 50.0 * 10.0),
            "general-chemistry-1-6:q-solution": (150.0 + 8.00) * 4.18 * (-2.5),
            "general-chemistry-1-7:isotope-average": 0.70 * 63.0 + 0.30 * 65.0,
        },
        "general-chemistry-2": {
            "general-chemistry-2-1:check": 4.8 + math.log10(10.0),
            "general-chemistry-2-2:check": math.log(2.0) / 0.20,
            "general-chemistry-2-3:check": -2.0 * 96485.0 * 0.50 / 1000.0,
            "general-chemistry-2-1:henderson-hasselbalch": 4.76 + math.log10(0.30 / 0.10),
            "general-chemistry-2-2:arrhenius-ratio": math.exp(
                (60000.0 / 8.314) * (1.0 / 300.0 - 1.0 / 310.0)
            ),
            "general-chemistry-2-3:cell-potential": 0.80 - (-0.76),
            "general-chemistry-2-5:ratio": 10.0 ** (7.16 - 6.86),
            "general-chemistry-2-5:base-concentration": 120.0 * 3.0 / (1.0 + 3.0),
            "general-chemistry-2-5:ph-after-acid": 6.86 + math.log10(60.0 / 40.0),
            "general-chemistry-2-6:first-order-remaining": 100.0 * math.exp(-0.0150 * 40.0),
            "general-chemistry-2-6:second-order-halflife": 1.0 / (0.4 * 0.05),
            "general-chemistry-2-7:nernst": -0.32 + (0.06155 / 2.0) * math.log10(100.0),
        },
        "genetics": {
            "genetics-2:check": 100.0 * 60.0 / 500.0,
            "genetics-1:genotype-vs-phenotype-frequency": 2.0 * (1.0 - math.sqrt(0.09)) * math.sqrt(0.09),
            "genetics-2:map-distance": 100.0 * 25.0 / 250.0,
            "genetics-5:allele-frequency": (2 * 250 + 200) / (2 * 500),
            "genetics-5:expected-heterozygotes": 2.0 * 0.70 * 0.30 * 800.0,
            "genetics-5:inbreeding-f": 1.0 - 0.30 / 0.50,
            "genetics-5:carrier-frequency": 2.0 * (1.0 - math.sqrt(1e-4)) * math.sqrt(1e-4),
            "genetics-6:falconer-h2": 2.0 * (0.65 - 0.35),
            "genetics-6:polygenic-score": 0.15 * 2 + (-0.05) * 2 + 0.20 * 1 + 0.05 * 0,
            "genetics-7:rf-ab": (120 + 16) / 800.0,
            "genetics-7:haldane": -0.5 * math.log(1.0 - 2.0 * 0.15) * 100.0,
            "genetics-8:ddct-expression": 2.0 ** (-((25.0 - 17.0) - (22.0 - 17.0))),
        },
        "physiology": {
            "physiology-1:check": 30.0 / (0.25 * 4.0),
            "physiology-2:check": 6.0 * (-40.0 - 60.0),
            "physiology-4:check": 36.0 * 2.0 / 4.0,
            "physiology-2:ionic-current": 15.0 * (-20.0 - (-80.0)) / 1000.0,
            "physiology-5:arterial-content": 1.34 * 12.0 * 0.95 + 0.003 * 90.0,
            "physiology-5:fick-output": 300.0 / ((19.00 - 14.00) * 10.0),
            "physiology-6:inulin-gfr": 45.0 * 1.2 / 0.50,
            "physiology-6:filtration-fraction": 125.0 / 500.0,
            "physiology-6:glucose-excretion": 110.0 * 4.5 - 350.0,
            "physiology-7:arterial-net": (32.0 - 2.0) - 0.8 * (26.0 - 6.0),
            "physiology-7:filtration-rate": 0.6 * 8.0,
            "physiology-8:time-constant": 21.0 / 6.0,
        },
        "cell-culture-practice": {
            "cell-culture-practice-4:dilution-factor": (20.0 + 60.0) / 20.0,
            "cell-culture-practice-4:two-chamber-concentration": ((74 + 78) / 2.0) * 10000.0 * 2.0 / 1e6,
            "cell-culture-practice-4:viability": (80 + 82) / (80 + 10 + 82 + 8) * 100.0,
            "cell-culture-practice-4:squares-for-precision": ((100.0 / 5.0) ** 2) / 40.0,
            "cell-culture-practice-2:serum-stock-volume": 0.10 * 500.0,
            "cell-culture-practice-2:glutamine-stock-volume": (2.0 * 600.0) / 200.0,
            "cell-culture-practice-2:basal-volume": 400.0 - 40.0 - 4.0,
            "cell-culture-practice-3:three-flask-total-inoculum": 4.0 * 6.00e5 / 2.00e6,
            "cell-culture-practice-3:split-denominator": 1.2e7 / 2.0e6,
            "cell-culture-practice-3:pdl-increment": math.log2(1.20e7 / 1.50e6),
            "cell-culture-practice-5:freeze-medium-dmso-volume": 6.00 * 0.100,
            "cell-culture-practice-7:clump-allocation": 144.0 / 6.0,
            "cell-culture-practice-9:seeding-volume": (0.60e6 * 30.0) / 2.40e6,
            "cell-culture-practice-9:pdl-increment": math.log2(20.0e6 / 5.00e6),
            "cell-culture-practice-10:poisson-manual": round(100.0 / math.sqrt(900.0), 2),
        },
    }


RECOMPUTED = _recomputed_alternates()


def _load_bank(course_id: str) -> dict:
    return json.loads((COURSES_DIR / course_id / "question-banks/practice.json").read_text(encoding="utf-8"))


def _question_bank_validator() -> jsonschema.Draft202012Validator:
    q_schema = json.loads((ROOT / "content/schemas/question.schema.json").read_text(encoding="utf-8"))
    qb_schema = json.loads((ROOT / "content/schemas/question-bank.schema.json").read_text(encoding="utf-8"))
    registry = Registry().with_resources(
        [
            (q_schema["$id"], Resource.from_contents(q_schema)),
            (qb_schema["$id"], Resource.from_contents(qb_schema)),
        ]
    )
    return jsonschema.Draft202012Validator(qb_schema, registry=registry)


def test_total_variant_coverage_exceeds_minimum_targets():
    assert set(RECOMPUTED) == set(TARGET_COURSES)
    total = 0
    for course_id in TARGET_COURSES:
        bank = _load_bank(course_id)
        with_variants = [q for q in bank["questions"] if "randomization" in q]
        assert len(with_variants) >= 10, course_id
        assert {q["id"] for q in with_variants} == set(RECOMPUTED[course_id]), course_id
        total += len(with_variants)
    assert total >= 90


@pytest.mark.parametrize("course_id", TARGET_COURSES)
def test_bank_schema_and_assessment_form_ids(course_id: str):
    bank = _load_bank(course_id)
    _question_bank_validator().validate(bank)

    by_id = {q["id"]: q for q in bank["questions"]}
    manifest = json.loads((COURSES_DIR / course_id / "course.json").read_text(encoding="utf-8"))
    for assessment in manifest["assessments"]:
        items = [by_id[qid] for qid in assessment["question_ids"] if qid in by_id]
        forms = assignment_form_ids(items)
        assert forms in ([], ["base", "alternate-1"]), f"{course_id}/{assessment['id']}: {forms}"


@pytest.mark.parametrize(
    ("course_id", "question_id", "expected_answer"),
    [
        (cid, qid, ans)
        for cid, mapping in RECOMPUTED.items()
        for qid, ans in mapping.items()
    ],
    ids=[f"{cid}/{qid}" for cid, mapping in RECOMPUTED.items() for qid in mapping],
)
def test_each_alternate_recomputes_validates_and_grades(
    course_id: str, question_id: str, expected_answer: float
):
    bank = _load_bank(course_id)
    question = next(q for q in bank["questions"] if q["id"] == question_id)
    assert question["type"] == "numeric"

    rand = question["randomization"]
    assert rand["seeded"] is True
    assert rand["generator_id"] == GENERATOR_ID
    assert variant_ids(question) == ["base", "alternate-1"]

    variant = rand["variants"][0]
    assert variant["id"] == "alternate-1"
    base_spec = question["solution_spec"]
    alt_spec = variant["solution_spec"]

    # Units, dimensions, and precision contract match base question
    for key in ("unit", "unit_required", "significant_figures", "dimensions"):
        assert alt_spec[key] == base_spec[key], f"{question_id} mismatched {key}"

    # Independent recalculation matches authored alternate answer within tolerance
    tol = max(float(alt_spec["tolerance"]), 1e-6)
    assert float(alt_spec["answer"]) == pytest.approx(expected_answer, abs=tol), (
        f"{question_id}: authored {alt_spec['answer']} vs recomputed {expected_answer}"
    )

    # Distinct from base answer
    min_gap = max(float(base_spec["tolerance"]), float(alt_spec["tolerance"]), 1e-6)
    assert abs(float(alt_spec["answer"]) - float(base_spec["answer"])) > min_gap

    # Feedback metadata preserved and learner-visible text clean
    assert variant["feedback"]["lesson_ids"] == question["feedback"]["lesson_ids"]
    assert variant["feedback"]["misconception_ids"] == question["feedback"]["misconception_ids"]
    for text in (variant["prompt"], variant["feedback"]["hint"], variant["feedback"]["solution"]):
        assert not LONG_DECIMAL.findall(text), f"float artifact in {question_id}: {text}"
        if course_id != "programming":
            assert not RAW_EXPONENT.findall(text), f"raw exponent in {question_id}: {text}"

    # Real deterministic grader accepts both resolved base and resolved alternate-1, and rejects wrong answers
    for vid in ("base", "alternate-1"):
        resolved = resolve_variant(question, vid)
        spec = resolved["solution_spec"]
        correct_str = format_numeric_answer(spec["answer"], spec["significant_figures"])
        if spec["unit_required"]:
            correct_str = f"{correct_str} {spec['unit']}"
        assert grade(resolved, AttemptRequest(response=correct_str)).correct, (question_id, vid, correct_str)

        wrong_val = float(spec["answer"]) + max(abs(float(spec["answer"])) * 0.5, float(spec["tolerance"]) * 10 + 1.0)
        wrong_str = format_numeric_answer(wrong_val, spec["significant_figures"])
        if spec["unit_required"]:
            wrong_str = f"{wrong_str} {spec['unit']}"
        assert not grade(resolved, AttemptRequest(response=wrong_str)).correct, (question_id, vid, wrong_str)
