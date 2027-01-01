"""Stream 9D-2 verification: seeded authored-variants-v1 numeric alternates across 5 bio/wet-lab courses.

Independently recomputes every added alternate-1 answer from its physical/mathematical equation,
checks randomization schema compliance, unique variant IDs, distinctness from base answers,
learner-visible number formatting hygiene, and live server grading (accepting correct responses
and rejecting cross-variant, sig-fig, and missing-unit errors).
"""

from __future__ import annotations

import json
import math
import re
from pathlib import Path

import jsonschema
import pytest
from referencing import Registry, Resource

from courselab.grading import grade
from courselab.schemas import AttemptRequest
from courselab.variants import resolve_variant, variant_ids

ROOT = Path(__file__).resolve().parents[2]
COURSES = ROOT / "content" / "courses"

RAW_EXPONENT = re.compile(r"(?<![\w.`])\d(?:\.\d+)?e[-+]?\d+\b")
LONG_DECIMAL = re.compile(r"\d+\.\d{9,}")
SKIP_KEYS = {"solution_spec", "graph_spec", "id", "question_ids", "history"}

TARGET_COUNTS = {
    "lab-measurement": (24, 20),
    "lab-biosafety": (24, 20),
    "bioreactors": (24, 20),
    "cellular-biomechanics": (24, 20),
    "biochemistry": (24, 20),
}


def _shown(value: float, sig: int | None) -> str:
    if not sig:
        if float(value).is_integer() and abs(value) < 1e9:
            return str(int(round(value)))
        return f"{value:.12g}"
    decimals = max(0, sig - 1 - math.floor(math.log10(abs(value))))
    return f"{value:.{decimals}f}"


def _format_response(spec: dict, value: float) -> str:
    num = _shown(value, spec.get("significant_figures"))
    unit = spec.get("unit") or ""
    if spec.get("unit_required") and unit:
        return f"{num} {unit}"
    return num


def _load_bank(course_id: str) -> dict[str, dict]:
    path = COURSES / course_id / "question-banks" / "practice.json"
    return {
        q["id"]: q
        for q in json.loads(path.read_text(encoding="utf-8"))["questions"]
    }


def _expected_alternates() -> dict[str, dict[str, float]]:
    z_alt = (1 / (0.99820 - 0.00105)) * (1 - 0.00105 / 8.00)
    u_vs = 10 ** (7.00 - 7.40)
    rt, lt, kd = 40.0, 60.0, 20.0
    wt = 1.0 * 2.0

    return {
        "lab-measurement": {
            "lab-measurement-1:nacl-mass": 0.150 * 0.400 * 58.44,
            "lab-measurement-1:hydrate-mass": 0.0800 * 0.250 * 249.69,
            "lab-measurement-1:hydrate-error": 3.19 / 249.69 / 0.250,
            "lab-measurement-1:purity": 0.0400 * 0.400 * 238.30 / 0.985,
            "lab-measurement-1:conc-acid": 1000 * 1.41 * 0.680 / 63.01,
            "lab-measurement-1:percent-to-molar": 25.0 / 180.16 * 1000,
            "lab-measurement-1:small-mass": 40.0e-6 * 0.0150 * 420 * 1000,
            "lab-measurement-1:molality-conversion": 1.20 / (1.158 - 1.20 * 342.30 / 1000),
            "lab-measurement-2:c1v1": 25.0e-3 * 40.0 / 2.00 * 1000,
            "lab-measurement-2:serial-total": 5**4,
            "lab-measurement-2:fivefold": 3.00 / (4**3),
            "lab-measurement-2:back-calc": 64 / (0.100 * 1e-6) / 1e8,
            "lab-measurement-2:systematic-compound": (1.020**5 - 1) * 100,
            "lab-measurement-2:quadrature-transfer-diluent": math.sqrt(4 * (1.50**2 + 0.800**2)),
            "lab-measurement-3:mean-volume": 198.4 * 1.0031,
            "lab-measurement-3:systematic": (198.6 - 200.0) / 200.0 * 100,
            "lab-measurement-3:z-factor-custom-air": (495.4 * z_alt - 500.0) / 500.0 * 100,
            "lab-measurement-4:min-weight": 2 * 0.080 / 0.0020,
            "lab-measurement-4:by-difference": (18.4126 - 18.0262) * 1000,
            "lab-measurement-4:tare-difference-min-weight": 2 * math.sqrt(2) * 0.0500 / 0.00100,
            "lab-measurement-5:slope-percent": (171.2 - (-1.5)) / (7.00 - 4.01) / 59.16 * 100,
            "lab-measurement-5:van-slyke-buffer-capacity": math.log(10) * 120.0 * u_vs / (1 + u_vs) ** 2,
            "lab-measurement-6:beer-lambert": 0.342 / 6220 * 1e6,
            "lab-measurement-6:stray-light-apparent-absorbance": -math.log10((10 ** (-2.30) + 0.0100) / 1.0100),
        },
        "lab-biosafety": {
            "lab-biosafety-1:risk-score": 5 * 4,
            "lab-biosafety-1:residual-score": 2 * 4,
            "lab-biosafety-1:aerosol-release": 4e8 * 3.0 * 1e-6,
            "lab-biosafety-1:layered-barrier-ccf": (0.00200 + (1 - 0.00200) * 0.15 * 0.080 * 0.050) * 100,
            "lab-biosafety-2:room-ach-clearance": math.log(1000) / 15.0 * 60.0,
            "lab-biosafety-3:inflow-volume": 100 * 4.5 * 8.0 / 12,
            "lab-biosafety-3:raised-sash": 350 / (5.0 * 12.0 / 12),
            "lab-biosafety-3:a1-exhaust": 0.30 * 800,
            "lab-biosafety-3:hepa-two-stage-lrv": -math.log10((1 - 0.9996) * (1 - 0.9998)),
            "lab-biosafety-4:bleach-volume": 1500 * 1500 / 52500,
            "lab-biosafety-4:bleach-ppm": 60000 / 25,
            "lab-biosafety-4:sal-time": 12 * 2.2,
            "lab-biosafety-4:survivors": 1e6 * 10 ** (-8.0 / 2.0),
            "lab-biosafety-4:lag": 18 + 12 * 2.0,
            "lab-biosafety-4:bigelow-z-cold-spot": 12 * 1.50 * 10 ** ((121.0 - 116.0) / 10.0),
            "lab-biosafety-5:medical-records": 12 + 30,
            "lab-biosafety-5:cumulative-exposure-prob": (1 - (1 - 0.00400) ** 80) * 100,
            "lab-biosafety-6:vapor-box-steady-state": (240.0 / (15.0 * 0.400)) * 24.45 / 92.1,
            "lab-biosafety-project:rehearsal-inflow": 100 * 4.0 * 10.0 / 12,
            "lab-biosafety-project:rehearsal-bleach": 750 * 5000 / 60000,
            "lab-biosafety-7:twa-two-segments": (8.0 * 1.5 + 2.0 * 5.0) / 8.0,
            "lab-biosafety-7:sample-air-concentration": 1.20 / 0.150,
            "lab-biosafety-7:percent-of-limit": 3.00 / 12.0 * 100.0,
            "lab-biosafety-8:total-large-scale-volume": 5 * 2.5,
        },
        "bioreactors": {
            "bioreactors-1:check": math.log(2) / 20.0,
            "bioreactors-1:doubling-time": 36.0 / math.log2(1.20e6 / 1.5e5),
            "bioreactors-2:check": 3.0e9 * 1.5e-16 * 3600 * 1000,
            "bioreactors-2:oxygen-supply-vs-demand": 12.0 * (0.20 - 0.08) - 1.0e10 * 1.2e-10,
            "bioreactors-3:reynolds-number": 1000.0 * 1.00 * (0.12**2) / 0.001,
            "bioreactors-4:modeled-survivors": 2.5e7 * 1e-5,
            "bioreactors-5:max-otr": 8.0 * (0.22 - 0.04),
            "bioreactors-5:max-cell-density": 1.20 / 1.5e-10 / 1000.0,
            "bioreactors-6:glucose-used": 2.5e-10 * 4.0e5 * (math.exp(0.025 * 40.0) - 1.0) / 0.025 * 1000.0,
            "bioreactors-6:min-perfusion": 2.5e-10 * 6.0e6 * 1000.0 / 30.0,
            "bioreactors-7:growth-rate": 0.050 * 3.2 / (0.80 + 3.2),
            "bioreactors-7:nutrient-for-90": 0.80 * 0.60 / (1.0 - 0.80),
            "bioreactors-7:max-cell-density": (3.0e5 + 2.0e5 * (25.0 - 2.0)) / 1e6,
            "bioreactors-8:washout-rate": 0.050 * 15.0 / (1.0 + 15.0),
            "bioreactors-8:steady-nutrient": 0.030 * 0.80 / (0.050 - 0.030),
            "bioreactors-8:perfusion-rate": 0.05 * 24.0 / 4.0e6 * 1e9,
            "bioreactors-9:power-input": 2.0 * 1000.0 * ((180.0 / 60.0) ** 3) * (0.08**5),
            "bioreactors-9:speed-at-constant-pv": 240.0 * (8.0 ** (-2.0 / 3.0)),
            "bioreactors-10:kolmogorov-scale": (((0.80e-6) ** 3) / 0.050) ** 0.25 * 1e6,
            "bioreactors-11:kla-required": 0.40 / (0.22 - 0.06),
            "bioreactors-11:time-to-limit": math.log(8.0 / 2.0) / 0.025,
            "bioreactors-lab1:kla-200": -math.log(1.0 - 0.750) / (20.0 / 60.0),
            "bioreactors-13:time-to-critical": (0.15 - 0.03) / (2.4 / 3600.0),
            "bioreactors-15:initial-feed": 2.0e-10 * 1.5e9 / (500.0 - 5.0) * 1000.0,
        },
        "cellular-biomechanics": {
            "cellular-biomechanics-5:hertz-modulus": (
                3 * 0.6e-9 * (1 - 0.5**2) / (4 * math.sqrt(4.0e-6) * (0.5e-6) ** 1.5)
            ),
            "cellular-biomechanics-5:hertz-scaling": 0.25 * (1.6 / 0.4) ** 1.5,
            "cellular-biomechanics-5:maxwell-tau": 6000.0 / 1500.0,
            "cellular-biomechanics-5:maxwell-stress": 200.0 * math.exp(-6.0 / 4.0),
            "cellular-biomechanics-5:sls-instantaneous": 500.0 + 1100.0,
            "cellular-biomechanics-6:stiffness-effect": ((1500.0 + 2700.0) - (800.0 + 1200.0)) / 2.0,
            "cellular-biomechanics-6:traction-force": 450.0 * 1200.0 * 1e-12 * 1e9,
            "cellular-biomechanics-7:storage-modulus": 1500.0 * (wt**2) / (1.0 + wt**2),
            "cellular-biomechanics-7:crossover-frequency": 1.0 / 4.0,
            "cellular-biomechanics-7:young-from-shear": 2.0 * (1.0 + 0.5) * 1400.0,
            "cellular-biomechanics-8:pillar-stiffness": (
                3 * math.pi * 1.5e6 * ((2.0e-6) ** 4) / (64 * ((5.0e-6) ** 3)) * 1000.0
            ),
            "cellular-biomechanics-8:force-from-deflection": 18.0 * 0.35,
            "cellular-biomechanics-9:lifetime-factor": math.exp(-15.0 * 0.40 / 4.28),
            "cellular-biomechanics-9:loading-time-stiff": 12.0 / (0.50 * 80.0),
            "cellular-biomechanics-10:cortical-tension": 120.0 / (2.0 * (1.0 / 5.0e-6 - 1.0 / 10.0e-6)) * 1000.0,
            "cellular-biomechanics-10:stress-scale": 0.60e-3 / 0.25e-6,
            "cellular-biomechanics-11:response-at-5kpa": 90.0 * (6.0**2) / (12.0**2 + 6.0**2),
            "cellular-biomechanics-11:slope-at-midpoint": 3.0 * 80.0 / (4.0 * 12.0),
            "cellular-biomechanics-12:engineering-strain": 4.0 / 25.0,
            "cellular-biomechanics-12:true-strain": math.log(1.20),
            "cellular-biomechanics-13:variance-inflation": 1.0 / (1.0 - 0.90**2),
            "cellular-biomechanics-13:frap-diffusion": 0.224 * (4.0**2) / 8.0,
            "cellular-biomechanics-14:effective-diffusivity": (2.0**2) / 50.0,
            "cellular-biomechanics-15:filament-buckling": (math.pi**2) * 2.0e-23 / ((5.0e-6) ** 2) * 1e12,
        },
        "biochemistry": {
            "biochemistry-1:check": 20.0 / (5.0 + 20.0),
            "biochemistry-2:catalytic-efficiency": 600.0 / 40.0e-6,
            "biochemistry-3:check": 8.0 * 2.0,
            "biochemistry-5:rate-at-20": 120.0 * 30.0 / (10.0 + 30.0),
            "biochemistry-5:kcat": 150.0 / 0.02 / 60.0,
            "biochemistry-5:competitive-km": 6.0 * (1.0 + 9.0 / 3.0),
            "biochemistry-6:atp-actual-dg": -30.5 + 2.577 * math.log((0.5e-3 * 4.0e-3) / 4.0e-3),
            "biochemistry-6:coupled-dg0": 16.4 - 30.5,
            "biochemistry-6:nadh-oxygen": -2.0 * 96.485 * (0.045 - (-0.219)),
            "biochemistry-7:depletion": ((rt + lt + kd) - math.sqrt((rt + lt + kd) ** 2 - 4 * rt * lt)) / 2.0,
            "biochemistry-7:hill-40": 100.0 * (50.0**2.5) / (25.0**2.5 + 50.0**2.5),
            "biochemistry-8:his-protonated": 1.0 / (1.0 + 10 ** (7.1 - 6.5)),
            "biochemistry-8:pi-glutamate": (2.09 + 3.86) / 2.0,
            "biochemistry-9:k-unfold": math.exp(-7.5 / 2.479),
            "biochemistry-9:midpoint": 28.0 / 8.0,
            "biochemistry-10:amp-from-ak": (0.6**2) / 4.0,
            "biochemistry-10:energy-charge": (2.4 + 0.5 * 0.8) / (2.4 + 0.8 + 0.2),
            "biochemistry-11:pmf": 140.0 + 61.5 * 0.60,
            "biochemistry-11:leak-yield": 4.0 + 28.0 * 0.60,
            "biochemistry-12:pool-k1-doubled": 3.6 / 0.60,
            "biochemistry-12:turnover-time": math.log(10.0) / (math.log(2.0) / 3.0),
            "biochemistry-13:baseline-glucose": 0.80 * 8.0 / 32.0 + 0.20 * 8.0 / 2.0,
            "biochemistry-protein-purification:ion-exchange-specific-activity": (25.0 * 180.0) / (25.0 * 0.50),
            "biochemistry-midterm:active-enzyme-vmax": 0.72 * 50.0e-3 * 30.0 * 60.0,
        },
    }


EXPECTED = _expected_alternates()
VARIANT_CASES = [
    pytest.param(cid, qid, expected, id=f"{cid}/{qid}")
    for cid, mapping in EXPECTED.items()
    for qid, expected in sorted(mapping.items())
]


def _walk_defects(value: object, where: str, out: list[tuple[str, str]]) -> None:
    if isinstance(value, str):
        for rx in (RAW_EXPONENT, LONG_DECIMAL):
            for match in rx.finditer(value):
                out.append((where, match.group(0)))
    elif isinstance(value, list):
        for idx, item in enumerate(value):
            _walk_defects(item, f"{where}[{idx}]", out)
    elif isinstance(value, dict):
        for key, item in value.items():
            if key not in SKIP_KEYS:
                _walk_defects(item, f"{where}.{key}", out)


@pytest.mark.parametrize("course_id", sorted(TARGET_COUNTS))
def test_exact_variant_counts_schema_and_prompt_uniqueness(course_id: str) -> None:
    exact_count, floor_count = TARGET_COUNTS[course_id]
    bank = _load_bank(course_id)
    variant_questions = [q for q in bank.values() if "randomization" in q]

    assert len(variant_questions) == exact_count
    assert len(variant_questions) >= floor_count
    assert {q["id"] for q in variant_questions} == set(EXPECTED[course_id])

    q_schema = json.loads((ROOT / "content/schemas/question.schema.json").read_text(encoding="utf-8"))
    bank_schema = json.loads((ROOT / "content/schemas/question-bank.schema.json").read_text(encoding="utf-8"))
    registry = Registry().with_resource(
        "urn:uni-stem-course-simulators:schema:question:1.1",
        Resource.from_contents(q_schema),
    )
    jsonschema.Draft202012Validator(bank_schema, registry=registry).validate(
        json.loads((COURSES / course_id / "question-banks" / "practice.json").read_text(encoding="utf-8"))
    )
    q_validator = jsonschema.Draft202012Validator(q_schema, registry=registry)

    seen_prompts: set[str] = set()
    for q in bank.values():
        norm = re.sub(r"\s+", " ", q["prompt"]).strip().casefold()
        assert norm not in seen_prompts, f"Duplicate base prompt: {q['id']}"
        seen_prompts.add(norm)

    for q in variant_questions:
        rand = q["randomization"]
        assert rand["seeded"] is True
        assert rand["generator_id"] == "authored-variants-v1"
        assert variant_ids(q) == ["base", "alternate-1"]
        for vid in ("base", "alternate-1"):
            q_validator.validate(resolve_variant(q, vid))
        alt_norm = re.sub(r"\s+", " ", rand["variants"][0]["prompt"]).strip().casefold()
        assert alt_norm not in seen_prompts, f"Duplicate variant prompt: {q['id']}"
        seen_prompts.add(alt_norm)


@pytest.mark.parametrize("course_id,qid,expected", VARIANT_CASES)
def test_alternate_variant_recalculates_and_grades_cleanly(
    course_id: str, qid: str, expected: float
) -> None:
    bank = _load_bank(course_id)
    raw = bank[qid]
    base_item = resolve_variant(raw, "base")
    alt_item = resolve_variant(raw, "alternate-1")

    base_spec = base_item["solution_spec"]
    alt_spec = alt_item["solution_spec"]

    # Policy parity with base item
    for key in ("unit", "unit_required", "significant_figures", "dimensions"):
        assert alt_spec.get(key) == base_spec.get(key), (qid, key)
    assert alt_item["feedback"]["lesson_ids"] == base_item["feedback"]["lesson_ids"]
    assert alt_item["feedback"]["misconception_ids"] == base_item["feedback"]["misconception_ids"]

    # Independent recalculation check
    sig = alt_spec.get("significant_figures")
    if sig:
        assert float(_shown(expected, sig)) == pytest.approx(alt_spec["answer"], rel=1e-9), (
            qid,
            expected,
            alt_spec["answer"],
        )
    else:
        allowed = float(alt_spec.get("tolerance", 0)) + float(
            alt_spec.get("relative_tolerance") or 0
        ) * abs(float(alt_spec["answer"]))
        assert abs(float(alt_spec["answer"]) - expected) <= max(allowed, 1e-9), (
            qid,
            expected,
            alt_spec["answer"],
        )

    # Distinct from base answer
    assert float(alt_spec["answer"]) != float(base_spec["answer"]), qid

    # Live grader checks: accept own key, reject cross-variant key
    base_resp = _format_response(base_spec, float(base_spec["answer"]))
    alt_resp = _format_response(alt_spec, float(alt_spec["answer"]))

    assert grade(base_item, AttemptRequest(response=base_resp)).correct, (qid, base_resp)
    assert grade(alt_item, AttemptRequest(response=alt_resp)).correct, (qid, alt_resp)
    assert not grade(alt_item, AttemptRequest(response=base_resp)).correct, (qid, base_resp)
    assert not grade(base_item, AttemptRequest(response=alt_resp)).correct, (qid, alt_resp)

    if sig:
        extra_digit = _shown(float(alt_spec["answer"]), sig) + "0"
        if alt_spec.get("unit_required") and alt_spec.get("unit"):
            extra_digit = f"{extra_digit} {alt_spec['unit']}"
        assert not grade(alt_item, AttemptRequest(response=extra_digit)).correct, (qid, extra_digit)

    if alt_spec.get("unit_required") and alt_spec.get("unit"):
        bare = _shown(float(alt_spec["answer"]), sig)
        assert not grade(alt_item, AttemptRequest(response=bare)).correct, (qid, bare)


@pytest.mark.parametrize("course_id", sorted(TARGET_COUNTS))
def test_target_course_json_has_no_formatting_defects(course_id: str) -> None:
    found: list[tuple[str, str]] = []
    for rel in ("course.json", "question-banks/practice.json"):
        path = COURSES / course_id / rel
        _walk_defects(json.loads(path.read_text(encoding="utf-8")), f"{course_id}/{rel}", found)
    assert not found, found[:10]
