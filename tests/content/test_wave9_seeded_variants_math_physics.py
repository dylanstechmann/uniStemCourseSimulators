"""Independent verification of Wave 9D-3 seeded numeric variants across 8 Math & Physics courses."""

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
sys.path.insert(0, str(ROOT / "backend"))

from courselab.grading import grade  # noqa: E402
from courselab.schemas import AttemptRequest  # noqa: E402
from courselab.variants import GENERATOR_ID, resolve_variant, variant_ids  # noqa: E402

COURSES_DIR = ROOT / "content" / "courses"
SCHEMAS_DIR = ROOT / "content" / "schemas"
RAW_EXPONENT = re.compile(r"(?<![\w.`])\d(?:\.\d+)?e[-+]?\d+\b")
LONG_DECIMAL = re.compile(r"\d+\.\d{9,}")

TARGET_COURSES = (
    "calculus-1",
    "calculus-2",
    "calculus-3",
    "differential-equations",
    "linear-algebra",
    "statistics",
    "physics-mechanics",
    "physics-em",
)


def _stats_12_slope() -> float:
    xs = (0.0, 2.0, 4.0, 6.0, 8.0, 10.0)
    ys = (5.5, 19.5, 35.0, 50.0, 64.5, 80.5)
    xm = sum(xs) / len(xs)
    ym = sum(ys) / len(ys)
    sxx = sum((x - xm) ** 2 for x in xs)
    sxy = sum((x - xm) * (y - ym) for x, y in zip(xs, ys, strict=True))
    return sxy / sxx


def expected_alternate_answers() -> dict[str, dict[str, float]]:
    """Independently compute every authored alternate-1 numeric answer from its analytical formula."""
    return {
        "calculus-1": {
            "calculus-1-1:check": 3 * (2**2),
            "calculus-1-1:linearization": math.sqrt(16) + (1 / (2 * math.sqrt(16))) * (16.8 - 16),
            "calculus-1-2:check": 4 * ((2 * 1 + 1) ** 3) * 2,
            "calculus-1-2:rate-with-units": -0.25 * 8 * math.exp(-0.25 * 2),
            "calculus-1-3:constrained-optimization": (60 / 4) ** 2,
            "calculus-1-4:state-from-rate": 5.0 + 0.5 * 4 * (3**2),
            "calculus-1-5:rate-from-doubling": math.log(2) / 16,
            "calculus-1-6:initial-slope": 120 / 4,
            "calculus-1-7:continuous-hole": 3 + 3,
            "calculus-1-8:sensor-time-rate": (90 * 2 / (2 + (2 + 0.5 * 2)) ** 2) * 0.5,
            "calculus-1-9:maximum-value": max(x**3 - 9 * x**2 + 24 * x + 2 for x in (0, 2, 4)),
            "calculus-1-10:accumulation": 4 * (6**2) - (6**3) / 3,
            "calculus-1-12:log-error-bound": 0.5 * 1.0 * ((1.2 - 1.0) ** 2),
            "calculus-1-13:half-life": math.log(2) / 0.25,
            "calculus-1-15:arcsine-slope": 1 / math.sqrt(1 - 0.6**2),
        },
        "calculus-2": {
            "calculus-2-1:check": 12 / 4,
            "calculus-2-3:variable-force-work": 0.5 * 6 * (4**2),
            "calculus-2-4:alternating-series-error": 1 / (4**2),
            "calculus-2-5:exact-total": (0.4 / 0.04) * (math.exp(0.04 * 30) - 1),
            "calculus-2-6:p2-value": 1 - 0.4 + (0.4**2) / 2,
            "calculus-2-6:remainder-bound": (0.3**3) / math.factorial(3),
            "calculus-2-7:substitution": math.log(1 + 3**2),
            "calculus-2-7:parts-product": (2 - 1) * math.exp(2) - (0 - 1) * math.exp(0),
            "calculus-2-8:power-tail-total": 1 / 2,
            "calculus-2-9:geometric-sum": 1 / (1 - 0.6),
            "calculus-2-10:log-partial": 0.2 - 0.2**2 / 2 + 0.2**3 / 3 - 0.2**4 / 4,
            "calculus-2-11:radius": 5.0,
            "calculus-2-13:disk-volume": math.pi * (2**5) / 5,
            "calculus-2-14:lhopital-exp": 4 / 5,
            "calculus-2-15:tangent-integral": -math.log(math.cos(math.pi / 4)),
        },
        "calculus-3": {
            "calculus-3-1:check": 8 * (-2),
            "calculus-3-1:directional-derivative": (2 * 2 * 1 * 3 + (2**2) * 4) / math.hypot(3, 4),
            "calculus-3-2:lagrange-multiplier": (14 / 2) ** 2,
            "calculus-3-3:jacobian-polar-area": math.pi * (4**2),
            "calculus-3-5:partial-x": -(2 * 20 / 4000) * 80 * math.exp(-(20**2 + 40**2) / 4000),
            "calculus-3-6:critical-value": 4**2 + 4 * (-2) + (-2) ** 2 - 6 * 4,
            "calculus-3-6:vessel-radius": (250 / (2 * math.pi)) ** (1 / 3),
            "calculus-3-7:vector-length": math.sqrt(2**2 + 3**2 + 6**2),
            "calculus-3-7:cross-z": 3 * 4 - 0 * 0,
            "calculus-3-8:partial-y": 3**2 + math.cos(0),
            "calculus-3-9:hessian-determinant": 4 * 6 - 2**2,
            "calculus-3-10:ellipse-area": math.pi * 3 * 4,
            "calculus-3-11:potential-work": (3**2) * 2 - 0,
            "calculus-3-12:graph-area": math.sqrt(1 + 2**2 + 2**2),
            "calculus-3-13:stokes-circle": math.pi * (2**2),
        },
        "differential-equations": {
            "differential-equations-1:check": 12 * math.exp(-0.5 * 2),
            "differential-equations-2:check": math.sqrt(108 / 3),
            "differential-equations-4:check": 5 + 4 * 0.2,
            "differential-equations-1:characteristic-time": 1 / 0.25,
            "differential-equations-5:steady-state": 0.06 * 15 / (0.06 + 0.04),
            "differential-equations-5:time-to-90": math.log(10) / 0.10,
            "differential-equations-6:recovery-tau": 1 / (0.06 - 0.02),
            "differential-equations-7:chamber-tau": 30 / 0.6,
            "differential-equations-8:natural-frequency": math.sqrt(112.5 / 0.5),
            "differential-equations-8:damping-ratio": 3.0 / (2 * math.sqrt(112.5 * 0.5)),
            "differential-equations-9:determinant": (-3) * (-3) - 1 * 1,
            "differential-equations-10:half-capacity-time": math.log((10 - 0.5) / 0.5) / 0.08,
            "differential-equations-12:stability-limit": 2 / 25,
            "differential-equations-14:first-order-step": (12 / 3) * (1 - math.exp(-3 * math.log(2))),
            "differential-equations-15:velocity-jump": 6 / 5,
        },
        "linear-algebra": {
            "linear-algebra-1:check": (11 + 3) / 2,
            "linear-algebra-2:check": 5.0,
            "linear-algebra-4:check": (15 - 3) / (4 - 1),
            "linear-algebra-2:vector-vs-coordinates": 3 * 2 + 2 * 1,
            "linear-algebra-3:mode-by-mode-decay": 0.6**3,
            "linear-algebra-5:r-squared": 1 - 0.240 / 40.0,
            "linear-algebra-5:read-unknown": (6.2 - 0.200) / 2.400,
            "linear-algebra-6:two-steps": 0.7 * 0.7 + 0.3 * 0.2,
            "linear-algebra-6:second-eigenvalue": (0.7 + 0.8) - 1,
            "linear-algebra-8:projection-coefficient": (3 * 5 + 4 * 5 + 0 * 2) / (3**2 + 4**2),
            "linear-algebra-9:determinant": 5 * 4 - 2 * 2,
            "linear-algebra-9:largest-eigenvalue": ((6 + 3) + math.sqrt((6 - 3) ** 2 + 4 * 2**2)) / 2,
            "linear-algebra-10:first-singular-value": math.sqrt(25 + 9),
            "linear-algebra-11:condition-number": (1 + 0.95) / (1 - 0.95),
            "linear-algebra-14:parallelogram-area": abs(4 * 3 - 1 * 2),
        },
        "statistics": {
            "statistics-1:check": 15 / math.sqrt(25),
            "statistics-1:standard-error": 20 / math.sqrt(16),
            "statistics-3:bonferroni": 0.05 / 25,
            "statistics-6:rate-ratio": (18 / 600) / (15 / 300),
            "statistics-7:fwer": 1 - (1 - 0.05) ** 10,
            "statistics-7:expected-fp": 800 * 0.05,
            "statistics-8:standard-error": 4.5 * math.sqrt(2 / 18),
            "statistics-9:technical-sd": 4.24 / math.sqrt(2),
            "statistics-10:se-difference": math.sqrt(3.0**2 / 8 + 4.0**2 / 8),
            "statistics-11:n-80": 2 * (1.96 + 0.8416) ** 2 * (3.0**2) / (2.5**2),
            "statistics-12:slope": _stats_12_slope(),
            "statistics-13:n-arrangements": float(math.comb(10, 5)),
            "statistics-14:lr-positive": 0.80 / (1 - 0.96),
            "statistics-14:ppv-test": (0.05 * 0.80) / (0.05 * 0.80 + 0.95 * 0.05),
            "statistics-16:likelihood": 0.7**2,
        },
        "physics-mechanics": {
            "physics-mechanics-1:check": 28 / 4,
            "physics-mechanics-2:check": 0.5 * 4 * (5**2),
            "physics-mechanics-3:check": (0.20 * 6) / (0.20 + 0.40),
            "physics-mechanics-4:check": 0.25 * 40,
            "physics-mechanics-1:incline-acceleration": 9.81 * math.sin(math.radians(45)),
            "physics-mechanics-2:dissipated-energy": 3.0 * 9.81 * 4.0 - 0.5 * 3.0 * (6.0**2),
            "physics-mechanics-3:impulse-area": 0.5 * 300 * 0.040,
            "physics-mechanics-4:strain-from-stress": 6.0e6 / 1.5e9,
            "physics-mechanics-5:impact-speed": math.sqrt(2 * 9.81 * 0.80),
            "physics-mechanics-6:rcf": ((2 * math.pi * 2400 / 60) ** 2) * 0.12 / 9.81,
            "physics-mechanics-9:collision-velocity": (0.40 * 4 + 0.60 * (-1)) / (0.40 + 0.60),
            "physics-mechanics-10:disk-inertia": 0.5 * 4 * (0.15**2),
            "physics-mechanics-11:natural-frequency": math.sqrt(36 / 0.25),
            "physics-mechanics-12:stress": (24 / 0.000003) / 1e6,
            "physics-mechanics-14:rocket-delta-v": 900 * math.log(800 / 500),
        },
        "physics-em": {
            "physics-em-1:check": 0.5 * 8 * (5**2),
            "physics-em-2:check": 4 * 6,
            "physics-em-3:check": 40 * 0.006 / 0.03,
            "physics-em-4:check": 8 / (2 + 8),
            "physics-em-1:capacitor-energy": 0.5 * 4.0e-6 * (15**2),
            "physics-em-2:rc-charging": 8.0 * (1 - math.exp(-2.0e-3 / (2.0e3 * 1.0e-6))),
            "physics-em-3:faraday-emf": 60 * 3.0e-3 / 0.090,
            "physics-em-6:flow-emf": 0.4 * 0.015 * 0.2 * 1000,
            "physics-em-7:midpoint-field": 2 * 9.00e9 * 3e-9 / (0.15**2),
            "physics-em-8:vacuum-capacitance": (8.854e-12 * 0.0030 / 0.0020) * 1e12,
            "physics-em-9:loaded-voltage": 6.0 * (1.0e6 / (250e3 + 1.0e6)),
            "physics-em-11:magnetic-force": -(3e-9 * 4 * 0.50) * 1e9,
            "physics-em-12:turn-flux": 0.0040 * (0.15 + 0.030 * (2**2)) * 1e6,
            "physics-em-15:fringe-spacing": (560e-9 * 2.5 / 0.40e-3) * 1000,
            "physics-em-16:toroid-field": (4 * math.pi * 1e-7 * 600 * 0.30 / (2 * math.pi * 0.060)) * 1e6,
        },
    }


def _load_bank(course_id: str) -> dict:
    path = COURSES_DIR / course_id / "question-banks" / "practice.json"
    return json.loads(path.read_text(encoding="utf-8"))


def _format_attempt(value: float, spec: dict) -> str:
    unit = spec.get("unit", "")
    if spec.get("unit_required") and unit:
        return f"{value} {unit}"
    return str(value)


def _schema_validators() -> tuple[jsonschema.Draft202012Validator, jsonschema.Draft202012Validator]:
    question_schema = json.loads((SCHEMAS_DIR / "question.schema.json").read_text(encoding="utf-8"))
    bank_schema = json.loads((SCHEMAS_DIR / "question-bank.schema.json").read_text(encoding="utf-8"))
    registry = Registry().with_resource(
        "urn:uni-stem-course-simulators:schema:question:1.1",
        Resource.from_contents(question_schema),
    )
    return (
        jsonschema.Draft202012Validator(bank_schema, registry=registry),
        jsonschema.Draft202012Validator(question_schema, registry=registry),
    )


def test_total_seeded_variant_coverage_across_math_and_physics_courses():
    expected = expected_alternate_answers()
    assert set(expected) == set(TARGET_COURSES)
    total = 0
    for cid in TARGET_COURSES:
        bank = _load_bank(cid)
        variant_qs = [q for q in bank["questions"] if "randomization" in q]
        assert len(variant_qs) >= 12, f"{cid} has only {len(variant_qs)} variants"
        assert {q["id"] for q in variant_qs} == set(expected[cid])
        total += len(variant_qs)
    assert total >= 96
    assert total == 120


@pytest.mark.parametrize("course_id", TARGET_COURSES)
def test_course_question_bank_and_resolved_variants_validate_against_schema(course_id: str):
    bank_validator, question_validator = _schema_validators()
    bank = _load_bank(course_id)
    bank_validator.validate(bank)

    seen_prompts: set[str] = set()
    for question in bank["questions"]:
        norm_base = " ".join(re.findall(r"\w+", question["prompt"].casefold()))
        assert norm_base not in seen_prompts, f"Duplicate base prompt in {course_id}: {question['id']}"
        seen_prompts.add(norm_base)
        if "randomization" not in question:
            continue
        rand = question["randomization"]
        assert rand["seeded"] is True
        assert rand["generator_id"] == GENERATOR_ID
        ids = variant_ids(question)
        assert ids == ["base", "alternate-1"]
        assert len(ids) == len(set(ids))
        for vid in ids:
            resolved = resolve_variant(question, vid)
            question_validator.validate(resolved)
        alt = rand["variants"][0]
        norm_alt = " ".join(re.findall(r"\w+", alt["prompt"].casefold()))
        assert norm_alt not in seen_prompts, f"Duplicate variant prompt in {course_id}: {question['id']}"
        seen_prompts.add(norm_alt)


_ALL_VARIANT_CASES = [
    pytest.param(cid, qid, expected_val, id=f"{cid}/{qid}")
    for cid, items in expected_alternate_answers().items()
    for qid, expected_val in items.items()
]


@pytest.mark.parametrize("course_id,question_id,expected_answer", _ALL_VARIANT_CASES)
def test_alternate_variant_recomputes_grades_and_formats_cleanly(
    course_id: str, question_id: str, expected_answer: float
):
    bank = {q["id"]: q for q in _load_bank(course_id)["questions"]}
    question = bank[question_id]
    assert question["type"] == "numeric"

    base_spec = question["solution_spec"]
    alt = question["randomization"]["variants"][0]
    alt_spec = alt["solution_spec"]
    alt_fb = alt["feedback"]

    # Matching metadata between base and alternate-1
    assert alt["id"] == "alternate-1"
    assert alt_spec["unit"] == base_spec["unit"]
    assert alt_spec["unit_required"] == base_spec["unit_required"]
    assert alt_spec["significant_figures"] == base_spec["significant_figures"]
    assert alt_spec["dimensions"] == base_spec["dimensions"]
    assert alt_fb["lesson_ids"] == question["feedback"]["lesson_ids"]
    assert alt["prompt"] != question["prompt"]
    assert alt_spec["answer"] != base_spec["answer"]

    # Independent analytical recalculation match
    abs_tol = alt_spec["tolerance"]
    rel_tol = alt_spec.get("relative_tolerance", 0.0)
    allowed = max(abs_tol, abs(expected_answer) * rel_tol, 1e-6)
    assert alt_spec["answer"] == pytest.approx(expected_answer, abs=allowed)

    # Clean learner-visible number formatting
    for label, text in (
        ("prompt", alt["prompt"]),
        ("hint", alt_fb["hint"]),
        ("solution", alt_fb["solution"]),
    ):
        bad = [m.group(0) for rx in (RAW_EXPONENT, LONG_DECIMAL) for m in rx.finditer(text)]
        assert not bad, f"Number formatting defect in {question_id}/{label}: {bad}"

    # Deterministic grading checks for base & alternate-1
    resolved_base = resolve_variant(question, "base")
    resolved_alt = resolve_variant(question, "alternate-1")

    base_resp = _format_attempt(base_spec["answer"], base_spec)
    alt_resp = _format_attempt(expected_answer, alt_spec)
    wrong_val = expected_answer + 10.0 * (abs_tol + abs(expected_answer) * rel_tol + 0.1 * (abs(expected_answer) or 1.0))
    wrong_resp = _format_attempt(wrong_val, alt_spec)

    assert grade(resolved_base, AttemptRequest(response=base_resp)).correct
    assert grade(resolved_alt, AttemptRequest(response=alt_resp)).correct
    assert not grade(resolved_alt, AttemptRequest(response=base_resp)).correct
    assert not grade(resolved_base, AttemptRequest(response=alt_resp)).correct
    assert not grade(resolved_alt, AttemptRequest(response=wrong_resp)).correct
