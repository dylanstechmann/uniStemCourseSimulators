import json
from pathlib import Path

import pytest

from courselab.check_content import format_numeric_answer
from courselab.grading import count_significant_figures, grade
from courselab.schemas import AttemptRequest

ROOT = Path(__file__).resolve().parents[2]
BANK = json.loads(
    (ROOT / "content/courses/physiology/question-banks/practice.json").read_text(encoding="utf-8")
)["questions"]
BY_ID = {question["id"]: question for question in BANK}


@pytest.mark.parametrize(("value", "figures", "expected"), [
    (0.48, 3, "0.480"),
    (-9.6, 3, "-9.60"),
    (-140, 3, "-1.40e+02"),
    (0, 3, "0.000"),
    (0, 1, "0.0"),
    (0.001, 3, "1.00e-03"),
    (9.99, 2, "1.0e+01"),
    (99.95, 3, "1.00e+02"),
    (0.48, None, "0.48"),
])
def test_format_numeric_answer_uses_exact_authored_precision(value, figures, expected):
    assert format_numeric_answer(value, figures) == expected


@pytest.mark.parametrize(("value", "figures"), [
    (9.99, 2),
    (99.95, 3),
    (0.48, 3),
    (-140, 3),
    (0, 3),
])
def test_formatted_answer_always_carries_the_requested_precision(value, figures):
    assert count_significant_figures(format_numeric_answer(value, figures)) == figures


def test_formatted_zero_answer_round_trips_three_significant_figures():
    item = {
        "type": "numeric",
        "points": 1,
        "solution_spec": {
            "answer": 0,
            "unit": "pA",
            "tolerance": 0,
            "unit_required": True,
            "significant_figures": 3,
        },
        "feedback": {},
    }
    response = f"{format_numeric_answer(0, 3)} pA"
    assert response == "0.000 pA"
    assert grade(item, AttemptRequest(response=response)).correct


def test_formatted_physiology_keys_still_grade_correctly():
    leak = BY_ID["physiology-26:seal-leak"]
    leak_spec = leak["solution_spec"]
    leak_answer = format_numeric_answer(leak_spec["answer"], leak_spec["significant_figures"])
    leak_answer += f" {leak_spec['unit']}"
    assert grade(leak, AttemptRequest(response=leak_answer, unit=leak_spec["unit"])).correct

    clamp = BY_ID["physiology-26:clamp-fidelity"]
    response = {}
    for field_spec in clamp["solution_spec"]["field_specs"]:
        value = format_numeric_answer(field_spec["answer"], field_spec["significant_figures"])
        response[field_spec["id"]] = f"{value} {field_spec['unit']}"
    assert grade(clamp, AttemptRequest(response=response)).correct
