"""Independent recalculations and grading checks for Materials Science 0.2.0 expansion (Weeks 7-11 & 14)."""

from __future__ import annotations

import json
import math
from pathlib import Path

import pytest

from courselab.grading import grade
from courselab.schemas import AttemptRequest
from courselab.variants import resolve_variant

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/materials-science"
MANIFEST = json.loads((COURSE / "course.json").read_text(encoding="utf-8"))
BANK = {
    q["id"]: q
    for q in json.loads((COURSE / "question-banks/practice.json").read_text(encoding="utf-8"))[
        "questions"
    ]
}

R_GAS = 8.314
Q_E = 1.602e-19
EPS_0 = 8.854e-12
MU_0 = 4.0 * math.pi * 1e-7
FARADAY = 96485.0

EXPANSION_NUMERIC: dict[str, tuple[float, float]] = {
    "materials-science-9:diffusion-length": (
        2.0 * math.sqrt(2.5e-11 * 3600.0) * 1e3,
        math.sqrt(2.5e-11 * 3600.0) * 1e3,
    ),
    "materials-science-9:erf-concentration": (
        0.20 + (1.20 - 0.20) * (1.0 - 0.5205),
        0.20 + (1.20 - 0.20) * 0.5205,
    ),
    "materials-science-9:isoconcentration-time": (
        1800.0 * (2.0**2),
        1800.0 * 2.0,
    ),
    "materials-science-10:regular-critical-temp": (
        16628.0 / (2.0 * R_GAS),
        16628.0 / R_GAS,
    ),
    "materials-science-10:spinodal-temperature": (
        2.0 * 16628.0 * 0.25 * 0.75 / R_GAS,
        16628.0 * 0.25 * 0.75 / R_GAS,
    ),
    "materials-science-10:mixing-free-energy": (
        R_GAS * 1000.0 * (0.50 * math.log(0.50) + 0.50 * math.log(0.50)),
        -R_GAS * 1000.0 * (0.50 * math.log(0.50) + 0.50 * math.log(0.50)),
    ),
    "materials-science-11:fermi-occupancy": (
        1.0 / (1.0 + math.exp(0.10 / 0.025)),
        math.exp(-0.10 / 0.025) - 0.005,
    ),
    "materials-science-11:minority-carrier": (
        (1.5e16**2) / 3.0e22,
        1.5e16 / 3.0e22,
    ),
    "materials-science-11:drift-conductivity": (
        Q_E * (2.0e22 * 0.12 + 5.0e9 * 0.04),
        Q_E * 2.0e22 / 0.12,
    ),
    "materials-science-12:dielectric-capacitance": (
        25.0 * EPS_0 * 2.0e-4 / 1.0e-3 * 1e12,
        EPS_0 * 2.0e-4 / 1.0e-3 * 1e12,
    ),
    "materials-science-12:beer-lambert-intensity": (
        100.0 * math.exp(-200.0 * 0.0050),
        100.0 * (1.0 - 200.0 * 0.0050),
    ),
    "materials-science-12:magnetic-flux-density": (
        MU_0 * (1000.0 + 499.0 * 1000.0),
        MU_0 * 499.0,
    ),
    "materials-science-13:nernst-potential": (
        -0.400 - (0.05916 / 2.0) * math.log10(1.0 / 0.010),
        -0.400 + (0.05916 / 2.0) * math.log10(1.0 / 0.010),
    ),
    "materials-science-13:faraday-mass-loss": (
        56.0 * 0.010 * 86400.0 / (2.0 * FARADAY),
        56.0 * 0.010 * 86400.0 / FARADAY,
    ),
    "materials-science-13:cathode-anode-area": (
        2.0e-3 / 4.0e-4,
        2.0e-3 / 0.040,
    ),
    "materials-science-14:lot-diffusion-depth": (
        2.0 * math.sqrt(1.6e-11 * 2500.0) * 1e3,
        math.sqrt(1.6e-11 * 2500.0) * 1e3,
    ),
    "materials-science-14:weibull-failure-prob": (
        (1.0 - math.exp(-((125.0 / 250.0) ** 4))) * 100.0,
        math.exp(-((125.0 / 250.0) ** 4)) * 100.0,
    ),
    "materials-science-14:lot-xrd-lattice": (
        (0.154 / (2.0 * math.sin(math.radians(50.0 / 2.0)))) * math.sqrt(2**2 + 0**2 + 0**2),
        0.154 / (2.0 * math.sin(math.radians(50.0 / 2.0))),
    ),
    "materials-science-15:tight-binding-bandwidth": (
        4.0 * 0.50,
        2.0 * 0.50,
    ),
    "materials-science-15:zone-boundary-wavevector": (
        math.pi / 0.40,
        2.0 * math.pi / 0.40,
    ),
    "materials-science-15:group-velocity": (
        2.0 * (0.50 * 1.602e-19) * 0.40e-9 / 1.0546e-34,
        (0.50 * 1.602e-19) * 0.40e-9 / 1.0546e-34,
    ),
    "materials-science-15:effective-mass-ratio": (
        1.0546e-34**2 / (2.0 * (0.50 * 1.602e-19) * (0.40e-9) ** 2) / 9.109e-31,
        1.0546e-34**2 / ((0.50 * 1.602e-19) * (0.40e-9) ** 2) / 9.109e-31,
    ),
    "materials-science-15:2d-corner-energy": (
        4.0 * 0.40,
        2.0 * 0.40,
    ),
    "materials-science-16:symmetric-depletion-width": (
        2.0 * math.sqrt(1.0e-10 * 0.80 / (1.602e-19 * 1.0e22)) * 1e9,
        math.sqrt(1.0e-10 * 0.80 / (1.602e-19 * 1.0e22)) * 1e9,
    ),
    "materials-science-16:built-in-potential": (
        0.025 * math.log(1.0e22 * 1.0e22 / 1.0e16**2),
        0.025 * math.log10(1.0e22 * 1.0e22 / 1.0e16**2),
    ),
    "materials-science-16:depletion-capacitance": (
        0.5 * math.sqrt(1.602e-19 * 1.0e-10 * 1.0e22 / 0.80),
        math.sqrt(1.602e-19 * 1.0e-10 * 1.0e22 / 0.80),
    ),
    "materials-science-16:ideal-diode-current": (
        2.0e-12 * (math.exp(0.50 / 0.025) - 1.0),
        2.0e-12 * (0.50 / 0.025),
    ),
    "materials-science-16:transistor-current-gain": (
        6.0e-3 / 50.0e-6,
        6.0 / 50.0,
    ),
}


@pytest.mark.parametrize("qid,pair", sorted(EXPANSION_NUMERIC.items()))
def test_expansion_numeric_items_recompute_and_grade(qid: str, pair: tuple[float, float]):
    expected, misconception = pair
    item = BANK[qid]
    resolved = resolve_variant(item, "base") if "randomization" in item else item
    spec = resolved["solution_spec"]
    assert spec["answer"] == pytest.approx(expected, abs=spec["tolerance"] + 1e-12)
    assert grade(resolved, AttemptRequest(response=str(expected))).correct
    assert not grade(resolved, AttemptRequest(response=str(misconception))).correct
    assert not grade(resolved, AttemptRequest(response=str(spec["answer"] + 2.0 * spec["tolerance"]))).correct


def test_expansion_week_ordering_choices_and_syllabus_alignment():
    weeks = MANIFEST["duration"]["weeks"]
    assert [w["week"] for w in weeks] == list(range(1, 15))
    assert [w["lesson_ids"] for w in weeks[6:]] == [
        ["materials-science-9"],
        ["materials-science-10"],
        ["materials-science-11", "materials-science-15", "materials-science-16"],
        ["materials-science-12"],
        ["materials-science-13"],
        ["materials-science-7"],
        ["materials-science-project-guide"],
        ["materials-science-14"],
    ]
    for qid, item in BANK.items():
        if not any(qid.startswith(f"materials-science-{n}:") for n in range(9, 15)):
            continue
        if item["type"] == "single_choice":
            ans = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=str(ans))).correct
            assert not grade(item, AttemptRequest(response=str((ans + 1) % len(item["options"])))).correct
        elif item["type"] == "multiple_select":
            ans = item["solution_spec"]["answer"]
            wrong = next(i for i in range(len(item["options"])) if i not in ans)
            assert grade(item, AttemptRequest(response=ans)).score == pytest.approx(item["points"])
            assert grade(item, AttemptRequest(response=[wrong])).score == 0
    syllabus = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    assert "Version: 0.6.0." in syllabus
    assert "48 objectives, sixteen outcomes, 126 items worth 162 practice points and 62 cards" in syllabus
