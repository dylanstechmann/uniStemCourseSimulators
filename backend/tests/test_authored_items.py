"""Grade every public practice item and authored variant in the repository against its own key.

For each item (and every authored variant of randomized items, including ``base`` and all
``randomization["variants"]`` overrides merged via ``courselab.variants.resolve_variant``),
the correct response must earn full credit and a deliberately wrong response must earn none.
This guards the authoring itself (a key that does not grade, an option order that was changed
without its answer index, a numeric key outside its own tolerance) across every course package.
"""

from __future__ import annotations

import base64
import json
import math
from pathlib import Path

import pytest

from courselab.grading import grade
from courselab.schemas import AttemptRequest
from courselab.variants import resolve_variant, variant_ids

COURSES = Path(__file__).resolve().parents[2] / "content" / "courses"


def course_bank_paths():
    return [
        pytest.param(path, id=path.parents[1].name)
        for path in sorted(COURSES.glob("*/question-banks/practice.json"))
    ]


def expand_question_variants(question: dict) -> list[tuple[str, dict]]:
    """Expand a question into its standalone gradable spec(s), including all authored variants."""
    if "randomization" not in question:
        return [(question["id"], question)]
    return [
        (f"{question['id']}[{vid}]", resolve_variant(question, vid))
        for vid in variant_ids(question)
    ]


def load_course_items(path: Path) -> list[tuple[str, dict]]:
    items: list[tuple[str, dict]] = []
    for question in json.loads(path.read_text(encoding="utf-8"))["questions"]:
        items.extend(expand_question_variants(question))
    return items


def as_written(field):
    """Write a numeric key the way a learner would: to the required significant figures when one is set."""
    figures, answer = field.get("significant_figures"), field["answer"]
    if not figures or answer == 0:
        value = f"{answer}"
    else:
        decimals = figures - 1 - math.floor(math.log10(abs(answer)))
        # Whole-number trailing zeros need scientific notation to carry explicit precision.
        value = f"{answer:.{decimals}f}" if decimals > 0 else f"{answer:.{figures - 1}e}"
    return f"{value} {field.get('unit', '')}".strip()


def correct_response(question):
    kind, spec = question["type"], question["solution_spec"]
    if kind == "multiple_select":
        return list(spec["answer"])
    if kind == "single_choice":
        return spec["answer"]
    if kind == "numeric":
        return as_written(spec)
    if kind == "symbolic":
        return spec["expression"]
    if kind in ("data_interpretation", "structured"):
        return {
            f["id"]: str(f["answer"]) if f["type"] == "single_choice" else as_written(f)
            for f in spec["field_specs"]
        }
    if kind == "graph":
        return {
            **{f"{p['id']}_x": str(p["x"]) for p in spec["points"]},
            **{f"{p['id']}_y": str(p["y"]) for p in spec["points"]},
        }
    if kind == "file_upload":
        validation, rows = spec["validation_spec"], {}
        for check in validation["checks"]:
            rows.setdefault(check["row_id"], {})[check["column"]] = check["answer"]
        lines = [",".join(validation["columns"])]
        lines += [
            ",".join([row] + [str(rows[row][c]) for c in validation["columns"] if c != validation["key_column"]])
            for row in rows
        ]
        return {"content_base64": base64.b64encode(("\n".join(lines) + "\n").encode()).decode()}
    return None


def wrong_response(question):
    kind, spec = question["type"], question["solution_spec"]
    if kind == "single_choice":
        return (spec["answer"] + 1) % len(question["options"])
    if kind == "multiple_select":
        options = len(question["options"])
        return [i for i in range(options) if i not in spec["answer"]][: max(1, len(spec["answer"]))]
    if kind == "numeric":
        scale = abs(spec["answer"]) or 1.0
        shifted = spec["answer"] + 10 * (
            spec.get("tolerance", 0) + scale * (spec.get("relative_tolerance") or 0) + 0.1 * scale
        )
        return f"{shifted} {spec.get('unit', '')}".strip()
    if kind == "symbolic":
        return f"({spec['expression']}) + 1"
    if kind in ("data_interpretation", "structured"):
        fields = {f["id"]: f for f in question["response_fields"]}
        out = {}
        for f in spec["field_specs"]:
            if f["type"] == "single_choice":
                out[f["id"]] = str((f["answer"] + 1) % len(fields[f["id"]]["options"]))
            else:
                scale = abs(f["answer"]) or 1.0
                out[f["id"]] = f"{f['answer'] + 10 * (f.get('tolerance', 0) + 0.1 * scale)} {f['unit']}".strip()
        return out
    if kind == "graph":
        return {
            **{f"{p['id']}_x": str(p["x"] + 1000) for p in spec["points"]},
            **{f"{p['id']}_y": str(p["y"] + 1000) for p in spec["points"]},
        }
    if kind == "file_upload":
        validation, rows = spec["validation_spec"], {}
        for check in validation["checks"]:
            rows.setdefault(check["row_id"], {})[check["column"]] = check["answer"] + 1000
        lines = [",".join(validation["columns"])]
        lines += [
            ",".join([row] + [str(rows[row][c]) for c in validation["columns"] if c != validation["key_column"]])
            for row in rows
        ]
        return {"content_base64": base64.b64encode(("\n".join(lines) + "\n").encode()).decode()}
    return None


def assert_authored_key_earns_full_credit(label: str, question: dict) -> None:
    response = correct_response(question)
    if response is None:
        pytest.fail(f"{label}: no response builder for unsupported question type {question['type']!r}")
    result = grade(question, AttemptRequest(response=response))
    assert result.score == pytest.approx(question["points"]), f"{label}: {result.feedback.diagnosis}"


def assert_deliberately_wrong_answer_earns_no_credit(label: str, question: dict) -> None:
    response = wrong_response(question)
    if response is None:
        pytest.fail(f"{label}: no wrong-response builder for unsupported question type {question['type']!r}")
    result = grade(question, AttemptRequest(response=response))
    assert result.score == 0, f"{label}: wrong response unexpectedly scored {result.score}"


@pytest.mark.parametrize("course_path", course_bank_paths())
def test_authored_key_earns_full_credit(course_path: Path):
    items = load_course_items(course_path)
    assert items, f"{course_path} contained no practice items"
    for label, question in items:
        assert_authored_key_earns_full_credit(label, question)


@pytest.mark.parametrize("course_path", course_bank_paths())
def test_deliberately_wrong_answer_earns_no_credit(course_path: Path):
    items = load_course_items(course_path)
    assert items, f"{course_path} contained no practice items"
    for label, question in items:
        assert_deliberately_wrong_answer_earns_no_credit(label, question)


def test_authored_items_expand_all_randomized_variants():
    paths = sorted(COURSES.glob("*/question-banks/practice.json"))
    total_questions = 0
    randomized_questions = 0
    expanded_variants = 0
    total_graded_items = 0
    for path in paths:
        for question in json.loads(path.read_text(encoding="utf-8"))["questions"]:
            total_questions += 1
            expanded = expand_question_variants(question)
            total_graded_items += len(expanded)
            if "randomization" in question:
                randomized_questions += 1
                expanded_variants += len(expanded)
                assert len(expanded) == 1 + len(question["randomization"]["variants"])
    assert len(paths) >= 106
    assert total_questions >= 13_342
    assert randomized_questions >= 2_063
    assert expanded_variants >= 4_168
    assert total_graded_items == (total_questions - randomized_questions) + expanded_variants


def test_unknown_question_type_fails_loudly():
    unsupported = {"id": "synthetic:unsupported", "type": "essay_unknown", "points": 1, "solution_spec": {}}
    with pytest.raises(pytest.fail.Exception, match="unsupported question type"):
        assert_authored_key_earns_full_credit(unsupported["id"], unsupported)
    with pytest.raises(pytest.fail.Exception, match="unsupported question type"):
        assert_deliberately_wrong_answer_earns_no_credit(unsupported["id"], unsupported)
