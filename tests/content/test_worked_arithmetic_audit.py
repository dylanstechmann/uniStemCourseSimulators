from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

_SPEC = importlib.util.spec_from_file_location(
    "worked_arithmetic_audit",
    Path(__file__).resolve().parents[2] / "tools" / "worked_arithmetic_audit.py",
)
waa = importlib.util.module_from_spec(_SPEC)
assert _SPEC and _SPEC.loader
sys.modules["worked_arithmetic_audit"] = waa
_SPEC.loader.exec_module(waa)


def _write_mini_course(tmp_path: Path, questions: list[dict], module_text: str = "") -> Path:
    course_dir = tmp_path / "demo-course"
    (course_dir / "question-banks").mkdir(parents=True)
    (course_dir / "modules").mkdir(parents=True)
    (course_dir / "course.json").write_text(
        json.dumps({"id": "demo-course", "lesson_objectives": []}),
        encoding="utf-8",
    )
    (course_dir / "question-banks" / "practice.json").write_text(
        json.dumps({"questions": questions}),
        encoding="utf-8",
    )
    if module_text:
        (course_dir / "modules" / "01-demo.md").write_text(module_text, encoding="utf-8")
    return tmp_path


def test_equation_audit_catches_arithmetic_error_and_accepts_truncated_ellipsis(tmp_path: Path):
    root = _write_mini_course(
        tmp_path,
        questions=[],
        module_text=(
            "Good rounding: 2.0 / 3.0 = 0.67.\n"
            "Good truncation: 1 / 3 = 0.333…\n"
            "Bad arithmetic: 2.0 / 3.0 = 0.76.\n"
        ),
    )
    findings, totals = waa.audit(root)
    assert totals["equations"] == 3
    assert len(findings) == 1
    assert findings[0]["kind"] == "equation"
    assert "0.76" in findings[0]["detail"]


def test_key_and_tolerance_and_hint_checks_catch_seeded_defects(tmp_path: Path):
    questions = [
        {
            "id": "demo-1:good",
            "type": "numeric",
            "prompt": "Compute 1/3.",
            "solution_spec": {"answer": 0.333333, "tolerance": 0.0005},
            "feedback": {"hint": "Divide one by three.", "solution": "1 / 3 = 0.3333."},
        },
        {
            "id": "demo-1:bad-key",
            "type": "numeric",
            "prompt": "Compute 2 + 2.",
            "solution_spec": {"answer": 5.0, "tolerance": 0.01},
            "feedback": {"hint": "Add the two numbers.", "solution": "2 + 2 = 4.0."},
        },
        {
            "id": "demo-1:tight-tol",
            "type": "numeric",
            "prompt": "Compute sqrt(2).",
            "solution_spec": {"answer": 1.41421356, "tolerance": 1e-6},
            "feedback": {"hint": "Take the square root of 2.", "solution": "sqrt(2) = 1.414214."},
        },
        {
            "id": "demo-1:tight-tol-stated",
            "type": "numeric",
            "prompt": "Compute sqrt(2) to at least six significant figures.",
            "solution_spec": {"answer": 1.41421356, "tolerance": 1e-6},
            "feedback": {"hint": "Take the square root of 2.", "solution": "sqrt(2) = 1.414214."},
        },
        {
            "id": "demo-1:trunc-hint",
            "type": "numeric",
            "prompt": "Compute 2.5 * 3600.",
            "solution_spec": {"answer": 9000.0, "tolerance": 1.0},
            "feedback": {"hint": "Multiply by 3600: 2.", "solution": "Multiply by 3600: 2.5 * 3600 = 9000."},
        },
    ]
    root = _write_mini_course(tmp_path, questions=questions)
    findings, _ = waa.audit(root)
    by_kind = {(f["kind"], f["location"]) for f in findings}
    assert ("key", "demo-1:bad-key solution") in by_kind
    assert ("tolerance", "demo-1:tight-tol") in by_kind
    assert ("tolerance", "demo-1:tight-tol-stated") not in by_kind
    assert ("hint", "demo-1:trunc-hint hint") in by_kind
