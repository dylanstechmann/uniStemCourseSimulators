"""Independent recalculation, schema, formatting, and grading tests for Wave 9D-1
seeded authored-variants-v1 numeric alternates across the Regenerative Core courses
(biophysics, nanomedicine, and biomaterials).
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
from courselab.variants import issue_variant_token, resolve_variant, verify_variant_token

ROOT = Path(__file__).resolve().parents[2]
COURSES_DIR = ROOT / "content/courses"
SIGNING_SECRET = b"wave9-regenerative-seeded-variant-test-signing-key-32b"

RAW_EXPONENT = re.compile(r"(?<![\w.`])\d(?:\.\d+)?e[-+]?\d+\b")
LONG_DECIMAL = re.compile(r"\d+\.\d{9,}")

KBT_298 = 4.114  # pN*nm
KB_SI = 1.38065e-23  # J/K
RT_F_MV = 25.693  # mV
R_KJ = 8.31446e-3  # kJ/(mol*K)


def _load_bank(course_id: str) -> dict[str, dict]:
    bank = json.loads(
        (COURSES_DIR / course_id / "question-banks/practice.json").read_text(encoding="utf-8")
    )
    return {q["id"]: q for q in bank["questions"]}


def _load_manifest(course_id: str) -> dict:
    return json.loads((COURSES_DIR / course_id / "course.json").read_text(encoding="utf-8"))


def _renkin(lam: float) -> float:
    return ((1.0 - lam) ** 2) * (1.0 - 2.104 * lam + 2.09 * (lam**3) - 0.95 * (lam**5))


def _wall_shear_pa(k_pa_sn: float, n: float, r_mm: float, q_mm3_s: float) -> float:
    gamma_w = ((3.0 * n + 1.0) / (4.0 * n)) * (
        4.0 * (q_mm3_s * 1e-9) / (math.pi * (r_mm * 1e-3) ** 3)
    )
    return k_pa_sn * (gamma_w**n)


def _coupled_trough_stiffness(ks0: float, ke: float, kt_inf: float, kg: float) -> float:
    t_star = (1.0 / (ke - kg)) * math.log((ke * ks0) / (kg * kt_inf))
    return ks0 * math.exp(-ke * t_star) + kt_inf * (1.0 - math.exp(-kg * t_star))


def _exact_krogh_outer_conc(
    c0: float, qv: float, d_m2_s: float, r_m: float, rc_m: float
) -> float:
    return c0 - (qv / (4.0 * d_m2_s)) * (
        2.0 * (r_m**2) * math.log(r_m / rc_m) - (r_m**2 - rc_m**2)
    )


def _nozzle_pressure_mpa(
    k_pa_sn: float, n: float, r_mm: float, l_mm: float, q_mm3_s: float
) -> float:
    tau_w = _wall_shear_pa(k_pa_sn, n, r_mm, q_mm3_s)
    return (2.0 * (l_mm * 1e-3) * tau_w / (r_mm * 1e-3)) / 1e6


def _fmt_sig(val: float, sf: int) -> str:
    if val == 0:
        return "0." + "0" * (sf - 1) if sf > 1 else "0"
    decimals = sf - 1 - math.floor(math.log10(abs(val)))
    if decimals > 0:
        return f"{val:.{decimals}f}"
    return f"{val:.{sf}g}"


def _format_response(val: float, spec: dict) -> str:
    sf = spec.get("significant_figures")
    unit = spec.get("unit") or ""
    num = _fmt_sig(val, sf) if sf else f"{val:.12g}"
    return f"{num} {unit}".strip()


def expected_biophysics_variants() -> dict[str, float]:
    u_wlc = 200.0 / 250.0
    l_over_lp = 300.0 / 60.0
    i_mix = 0.5 * (0.120 * 1.0 + 0.120 * 1.0 + 0.030 * 4.0 + 0.060 * 1.0)
    u_donnan = 120.0 / (2.0 * 80.0)
    ghk_num = 1.0 * 5.0 + 0.08 * 145.0 + 0.30 * 10.0
    ghk_den = 1.0 * 140.0 + 0.08 * 15.0 + 0.30 * 110.0
    return {
        "biophysics-1:folded-fraction": 1.0 / (1.0 + math.exp(-3.50 / (R_KJ * 310.0))),
        "biophysics-1:melting-temp": 165.0 / 0.500,
        "biophysics-2:diff-time-3d": (15.0**2) / (6.0 * 25.0),
        "biophysics-2:stokes-einstein-d": (
            KB_SI * 298.0 / (6.0 * math.pi * 0.890e-3 * 5.00e-9)
        )
        * 1e12,
        "biophysics-3:wlc-force": (KBT_298 / 50.0)
        * (1.0 / (4.0 * (1.0 - u_wlc) ** 2) - 0.25 + u_wlc),
        "biophysics-3:kratky-porod-rms": math.sqrt(
            2.0 * 60.0 * 300.0 * (1.0 - (1.0 / l_over_lp) * (1.0 - math.exp(-l_over_lp)))
        ),
        "biophysics-4:debye-length-mix": 0.304 / math.sqrt(i_mix),
        "biophysics-4:donnan-ratio": u_donnan + math.sqrt(u_donnan**2 + 1.0),
        "biophysics-5:packing-parameter": 0.640 / (0.750 * 1.80),
        "biophysics-5:tether-radius": math.sqrt(128.0 / (2.0 * 0.040)),
        "biophysics-6:nernst-calcium": (RT_F_MV / 2.0) * math.log(2.50 / 5.00e-4),
        "biophysics-6:ghk-potential": RT_F_MV * math.log(ghk_num / ghk_den),
        "biophysics-7:mean-open-time": (1.0 / 160.0) * 1e3,
        "biophysics-7:binomial-std": 3.00 * math.sqrt(400.0 * 0.250 * 0.750),
        "biophysics-8:bell-koff": 0.080 * math.exp(12.0 * 0.50 / KBT_298),
        "biophysics-8:motor-stall": (KBT_298 / 10.0) * math.log(5.00e4),
        "biophysics-9:peclet-number": 1.20 * 180.0 / 30.0,
        "biophysics-9:morphogen-lambda": math.sqrt(49.0 / 0.040),
        "biophysics-10:abbe-limit": 630.0 / (2.0 * 1.40),
        "biophysics-10:fret-distance": 5.20 * ((1.0 - 0.650) / 0.650) ** (1.0 / 6.0),
        "biophysics-11:trap-equipartition": KBT_298 / 50.0,
        "biophysics-11:fcs-diffusivity": (0.240**2) / (4.0 * 0.360e-3),
        "biophysics-13:cycle-affinity": KBT_298 * math.log((60 * 120 * 50) / (6 * 4 * 2)),
        "biophysics-13:tur-cv-min": math.sqrt(2.0 / 250.0),
        "biophysics-14:trap-relax-ms": (9.420e-6 / 0.060) * 1e3,
        "biophysics-14:coupled-ftilde": 1.80 * 50.0 / KBT_298,
        "biophysics-15:discrim-radius": math.sqrt(72.0 / (2.0 * 0.090)),
        "biophysics-15:discrim-ratio": math.sqrt(360.0 / (2.0 * 0.010))
        / math.sqrt(40.0 / (2.0 * 0.090)),
    }


def expected_nanomedicine_variants() -> dict[str, float]:
    return {
        "nanomedicine-1:surface-area-mass": (3.0 / (1250.0 * 40e-9)) / 1000.0,
        "nanomedicine-1:laplace-pressure": (2.0 * 0.032 / 40e-9) / 1e6,
        "nanomedicine-2:debye-divalent": 0.5 * (15.0 * 4.0 + 30.0 * 1.0),
        "nanomedicine-2:debye-length-physio": 0.304 / math.sqrt(0.040),
        "nanomedicine-3:liposome-lipid-count": 4.0 * math.pi * (60.0**2 + 55.0**2) / 0.70,
        "nanomedicine-3:lnp-np-ratio": (3.3e-3 / 330.0) * 4.5 * 1e6,
        "nanomedicine-4:flory-peg5k": 0.35 * ((2000.0 / 44.0) ** 0.6),
        "nanomedicine-4:anchor-spacing": 0.25**-0.5,
        "nanomedicine-5:competitive-langmuir-b": 100.0 * 35.0 / (1.0 + 4.0 + 35.0),
        "nanomedicine-5:tau-relaxation": 1.0 / (4.0 + 1.0),
        "nanomedicine-6:stokes-einstein": (
            4.28e-21 / (6.0 * math.pi * 1.2e-3 * 25e-9)
        )
        * 1e12,
        "nanomedicine-6:competing-clearance": 100.0 * 0.050 / (0.030 + 0.220 + 0.050),
        "nanomedicine-7:steric-partition": (1.0 - 0.25) ** 2,
        "nanomedicine-7:darcy-velocity": (1.5e-12 / 1.0e-3) * 4000.0 * 1e6,
        "nanomedicine-8:avidity-n3": (3.0e-5 * ((3.0e-5 / 1.5e-3) ** 2)) * 1e9,
        "nanomedicine-8:avidity-n4": (8.0e-5 * ((8.0e-5 / 2.0e-3) ** 3)) * 1e9,
        "nanomedicine-9:escape-asymptotic": 100.0 * 0.12 / (0.12 + 0.68),
        "nanomedicine-9:henderson-74": 100.0 / (1.0 + 10.0 ** (7.4 - 6.5)),
        "nanomedicine-10:first-order-half": math.log(2.0) / 0.25,
        "nanomedicine-10:switching-ratio": 0.45 / 0.0060,
        "nanomedicine-11:biexp-auc": 36.0 / 1.20 + 18.0 / 0.15,
        "nanomedicine-11:targeting-efficiency": 100.0
        * (0.060 * 0.040 / (0.080 + 0.040))
        * (3.00 / 0.600),
        "nanomedicine-12:rayleigh-skew": 100.0
        * (240.0**6)
        / (999.0 * (60.0**6) + 240.0**6),
        "nanomedicine-12:pdi-variance": (16.0 / 80.0) ** 2,
        "nanomedicine-13:serial-yield-c1": 100.0 * 0.88 * 0.55 * 0.45 * 0.75 * 0.25,
        "nanomedicine-13:deep-deriv-calc": 100.0
        * 0.90
        * 0.60
        * _renkin(25.0 / 100.0)
        * 0.75
        * (0.20 / (0.20 + 0.80)),
        "nanomedicine-14:nominal-cascade": 100.0 * 0.92 * 0.55 * 0.40 * 0.80 * 0.20,
        "nanomedicine-14:deep-deriv-calc": 100.0
        * (0.30**2 + 0.35**2)
        / (0.10**2 + 0.20**2 + 0.25**2 + 0.30**2 + 0.35**2),
    }


def expected_biomaterials_variants() -> dict[str, float]:
    rel_sq_6 = 64.0 / 1600.0
    phi_6 = 1.0 - math.sqrt(rel_sq_6)
    return {
        "biomaterials-21:krogh-radius": math.sqrt(4.0 * 1.6e-9 * 0.22 / 0.045) * 1e6,
        "biomaterials-21:planar-vs-krogh": math.sqrt(1.0 / 8.0),
        "biomaterials-21:mmp-timp-steady-state": 1.26
        / (0.030 * (20.0 / (1.0 + 15.0 / 5.0))),
        "biomaterials-21:capsule-flux-fraction": 5.0e4 / (5.0e4 + (80e-6 / 8.0e-10)),
        "biomaterials-22:power-law-viscosity": 45.0 * (180.0 ** (0.35 - 1.0)),
        "biomaterials-22:wall-shear-stress": _wall_shear_pa(40.0, 0.45, 0.25, 10.0),
        "biomaterials-22:lyophilization-pore-size": 240.0 * ((0.50 / 1.50) ** 0.60),
        "biomaterials-22:printability-shape-factor": (2.80**2) / (16.0 * 0.45),
        "biomaterials-23:stress-shielding-ratio": 1.0
        / (1.0 + (105.0 * 40.0) / (16.0 * 240.0)),
        "biomaterials-23:goodman-safety-factor": 1.0 / (100.0 / 320.0 + 180.0 / 900.0),
        "biomaterials-23:archard-wear-volume": (1.2e-6 * 1500.0 * 4.0e4 / 1.6e9) * 1e9,
        "biomaterials-23:faraday-ion-release": (58.7 * 1.8e-6 / (2.0 * 96485.0))
        * 86400.0
        * 1e6,
        "biomaterials-1:deep-deriv-calc": math.degrees(
            math.acos(1.60 * math.cos(math.radians(66.0)))
        ),
        "biomaterials-2:deep-deriv-calc": _coupled_trough_stiffness(
            120.0, 0.080, 150.0, 0.025
        ),
        "biomaterials-5:deep-deriv-calc": 4.2e-6 * ((3.0e-3) ** 2) / 2.0e-11,
        "biomaterials-6:deep-deriv-calc": (phi_6**3) * (90.0**2) / (180.0 * rel_sq_6),
        "biomaterials-7:deep-deriv-calc": (8.0 * 2.00)
        / (1.0 + 0.30 * 30.0 + 8.0 * 2.00),
        "biomaterials-8:deep-deriv-calc": 150.0
        / (16000.0 / ((1.0 - 2.0 / 4.0) * 8.314 * 310.0)),
        "biomaterials-9:deep-deriv-calc": math.log(96.0 / 6.00) / 0.0350,
        "biomaterials-10:deep-deriv-calc": 14.0
        * (3.00**2 + 2.50**2)
        / (3.00**2 - 2.50**2),
        "biomaterials-15:deep-deriv-calc": (
            ((0.50 * 50.0 * 0.12) ** 2) / (2.0e-6 * (2.0 * 50.0 - 2.5) * 2.5)
        )
        / 3600.0,
        "biomaterials-21:deep-deriv-calc": _exact_krogh_outer_conc(
            0.250, 0.0300, 2.2e-9, 72.0e-6, 6.0e-6
        ),
        "biomaterials-22:deep-deriv-calc": _nozzle_pressure_mpa(
            35.0, 0.40, 0.250, 20.0, 8.00
        ),
        "biomaterials-23:deep-deriv-calc": (1.0 - 120.0 / 800.0) ** 8,
        "biomaterials-11:capsule-permeability": 360.0 / 80.0,
        "biomaterials-12:cells-needed": (3.0 * 6.0e7) / 1e8,
        "biomaterials-13:lumen-area-loss": 100.0 * (1.0 - (1.5 / 2.0) ** 2),
        "biomaterials-15:higuchi-amount": math.sqrt(
            1.8e-6 * (2.0 * 50.0 - 1.5) * 1.5 * 3.0 * 86400.0
        ),
    }


COURSE_EXPECTATIONS: dict[str, dict[str, float]] = {
    "biophysics": expected_biophysics_variants(),
    "nanomedicine": expected_nanomedicine_variants(),
    "biomaterials": expected_biomaterials_variants(),
}

ALL_CASES = [
    pytest.param(course_id, qid, expected, id=f"{course_id}::{qid}")
    for course_id, mapping in COURSE_EXPECTATIONS.items()
    for qid, expected in sorted(mapping.items())
]


@pytest.mark.parametrize("course_id", ["biophysics", "nanomedicine", "biomaterials"])
def test_regenerative_core_courses_have_at_least_24_seeded_variants_and_valid_schema(
    course_id: str,
) -> None:
    bank_doc = json.loads(
        (COURSES_DIR / course_id / "question-banks/practice.json").read_text(encoding="utf-8")
    )
    randomized = [q for q in bank_doc["questions"] if "randomization" in q]
    expected_ids = set(COURSE_EXPECTATIONS[course_id])
    actual_ids = {q["id"] for q in randomized}

    assert len(randomized) >= 24, (course_id, len(randomized))
    assert actual_ids == expected_ids

    q_schema = json.loads(
        (ROOT / "content/schemas/question.schema.json").read_text(encoding="utf-8")
    )
    reg = Registry().with_resource(
        "urn:uni-stem-course-simulators:schema:question:1.1",
        Resource.from_contents(q_schema),
    )
    bank_validator = jsonschema.Draft202012Validator(
        json.loads(
            (ROOT / "content/schemas/question-bank.schema.json").read_text(encoding="utf-8")
        ),
        registry=reg,
    )
    bank_validator.validate(bank_doc)

    q_validator = jsonschema.Draft202012Validator(q_schema, registry=reg)
    seen_prompts: set[str] = set()
    for q in bank_doc["questions"]:
        norm_base = " ".join(q["prompt"].casefold().split())
        assert norm_base not in seen_prompts, (course_id, q["id"])
        seen_prompts.add(norm_base)
        if "randomization" in q:
            rand = q["randomization"]
            assert rand["seeded"] is True
            assert rand["generator_id"] == "authored-variants-v1"
            assert [v["id"] for v in rand["variants"]] == ["alternate-1"]
            resolved = resolve_variant(q, "alternate-1")
            q_validator.validate(resolved)
            norm_alt = " ".join(resolved["prompt"].casefold().split())
            assert norm_alt not in seen_prompts, (course_id, q["id"])
            seen_prompts.add(norm_alt)


@pytest.mark.parametrize("course_id,qid,expected", ALL_CASES)
def test_regenerative_variant_recomputes_formats_cleanly_and_grades(
    course_id: str, qid: str, expected: float
) -> None:
    bank = _load_bank(course_id)
    manifest = _load_manifest(course_id)
    raw = bank[qid]
    base_spec = raw["solution_spec"]
    variant = raw["randomization"]["variants"][0]
    alt_spec = variant["solution_spec"]

    # Schema/unit/dimensions/sig-fig parity with base question
    assert variant["id"] == "alternate-1"
    assert alt_spec["unit"] == base_spec["unit"]
    assert alt_spec.get("unit_required") == base_spec.get("unit_required")
    assert alt_spec.get("significant_figures") == base_spec.get("significant_figures")
    assert alt_spec.get("dimensions") == base_spec.get("dimensions")
    assert alt_spec.get("relative_tolerance") == base_spec.get("relative_tolerance")
    assert variant["feedback"]["lesson_ids"] == raw["feedback"]["lesson_ids"]
    assert variant["feedback"]["misconception_ids"] == []

    # Independent recalculation check
    allowed = alt_spec["tolerance"] + (alt_spec.get("relative_tolerance") or 0.0) * abs(
        alt_spec["answer"]
    )
    assert abs(alt_spec["answer"] - expected) <= min(allowed, 1e-9 + 1e-9 * abs(expected)), (
        course_id,
        qid,
        alt_spec["answer"],
        expected,
    )
    assert abs(alt_spec["answer"] - base_spec["answer"]) > allowed * 3.0, (
        course_id,
        qid,
        base_spec["answer"],
        alt_spec["answer"],
    )

    # Learner-visible text hygiene: no raw exponents, no float artifacts, no raw asterisks
    for field_name, text in (
        ("prompt", variant["prompt"]),
        ("hint", variant["feedback"]["hint"]),
        ("solution", variant["feedback"]["solution"]),
    ):
        assert "*" not in text, (course_id, qid, field_name, text)
        assert not RAW_EXPONENT.search(text), (course_id, qid, field_name, text)
        assert not LONG_DECIMAL.search(text), (course_id, qid, field_name, text)

    # Signed token round-trip for alternate-1
    token, issued_id, issued_spec = issue_variant_token(
        raw,
        course_id,
        manifest["version"],
        SIGNING_SECRET,
        preferred_variant_id="alternate-1",
        now=1_700_000_000,
    )
    assert token and issued_id == "alternate-1"
    verified_spec, verified_id = verify_variant_token(
        raw,
        course_id,
        manifest["version"],
        token,
        SIGNING_SECRET,
        now=1_700_000_010,
    )
    assert verified_id == "alternate-1"
    assert verified_spec == issued_spec

    # Grader checks on resolved alternate-1
    correct_resp = _format_response(expected, alt_spec)
    assert grade(verified_spec, AttemptRequest(response=correct_resp)).correct, (
        course_id,
        qid,
        correct_resp,
    )

    # Base answer must NOT pass alternate-1
    base_resp = _format_response(float(base_spec["answer"]), alt_spec)
    assert not grade(verified_spec, AttemptRequest(response=base_resp)).correct, (
        course_id,
        qid,
        base_resp,
    )

    # Deliberately shifted wrong answer must NOT pass
    wrong_val = expected * 1.40 + allowed * 5.0
    wrong_resp = _format_response(wrong_val, alt_spec)
    assert not grade(verified_spec, AttemptRequest(response=wrong_resp)).correct, (
        course_id,
        qid,
        wrong_resp,
    )

    # Missing unit must fail when unit_required is True
    if alt_spec.get("unit_required") and alt_spec.get("unit"):
        bare = _format_response(expected, {**alt_spec, "unit": ""})
        assert not grade(verified_spec, AttemptRequest(response=bare)).correct, (
            course_id,
            qid,
            bare,
        )
