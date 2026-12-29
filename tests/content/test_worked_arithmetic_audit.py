from __future__ import annotations

import importlib.util
import json
import math
import sys
from concurrent.futures import BrokenExecutor
from pathlib import Path

import pytest

_SPEC = importlib.util.spec_from_file_location(
    "worked_arithmetic_audit",
    Path(__file__).resolve().parents[2] / "tools" / "worked_arithmetic_audit.py",
)
assert _SPEC and _SPEC.loader
waa = importlib.util.module_from_spec(_SPEC)
sys.modules["worked_arithmetic_audit"] = waa
_SPEC.loader.exec_module(waa)


def _write_mini_course(
    tmp_path: Path,
    questions: list[dict],
    module_text: str = "",
    course_id: str = "demo-course",
) -> Path:
    course_dir = tmp_path / course_id
    (course_dir / "question-banks").mkdir(parents=True, exist_ok=True)
    (course_dir / "modules").mkdir(parents=True, exist_ok=True)
    (course_dir / "course.json").write_text(
        json.dumps({"id": course_id, "lesson_objectives": []}),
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
    assert totals["courses"] == 1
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
    findings, totals = waa.audit(root)
    by_kind = {(f["kind"], f["location"]) for f in findings}
    assert totals["hints_checked"] == 5
    assert totals["tolerances_checked"] == 5
    assert ("key", "demo-1:bad-key solution") in by_kind
    assert ("tolerance", "demo-1:tight-tol") in by_kind
    assert ("tolerance", "demo-1:tight-tol-stated") not in by_kind
    assert ("hint", "demo-1:trunc-hint hint") in by_kind


def test_main_check_json_exceptions_and_deterministic_spec_findings(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
):
    courses_dir = tmp_path / "courses"
    exceptions_file = tmp_path / "exceptions.json"
    monkeypatch.setattr(waa, "COURSES", courses_dir)
    monkeypatch.setattr(waa, "EXCEPTIONS", exceptions_file)

    # 1. Clean course -> exit 0 in both text and JSON modes
    _write_mini_course(courses_dir, questions=[], module_text="Check: 2.0 / 3.0 = 0.67.\n")
    exceptions_file.write_text(json.dumps({"exceptions": []}), encoding="utf-8")
    assert waa.main(["--check"]) == 0
    out_clean = capsys.readouterr()
    assert "Checked 1 course(s)" in out_clean.out
    assert "0 stale exception(s)." in out_clean.out
    assert out_clean.err == ""

    assert waa.main(["--check", "--json"]) == 0
    payload_clean = json.loads(capsys.readouterr().out)
    assert payload_clean["findings"] == []
    assert payload_clean["recorded_exceptions"] == 0
    assert payload_clean["stale_exceptions"] == []
    assert payload_clean["totals"]["courses"] == 1
    assert payload_clean["totals"]["equations"] == 1

    # 2. Fresh equation finding -> exit 1
    _write_mini_course(courses_dir, questions=[], module_text="Bad: 2.0 / 3.0 = 0.76.\n")
    assert waa.main(["--check"]) == 1
    capsys.readouterr()

    # 3. Recorded prose exception suppresses equation finding -> exit 0
    findings, _ = waa.audit(courses_dir)
    assert len(findings) == 1
    exc = {
        "course": findings[0]["course"],
        "location": findings[0]["location"],
        "detail": findings[0]["detail"],
    }
    exceptions_file.write_text(json.dumps({"exceptions": [exc]}), encoding="utf-8")
    assert waa.main(["--check", "--json"]) == 0
    payload_exc = json.loads(capsys.readouterr().out)
    assert payload_exc["findings"] == []
    assert payload_exc["recorded_exceptions"] == 1
    assert payload_exc["stale_exceptions"] == []

    # 4. Stale exception fails --check and appears in JSON stale_exceptions without stderr noise
    stale_exc = {"course": "demo-course", "location": "modules/01-demo.md", "detail": "1 + 1 = 3"}
    exceptions_file.write_text(json.dumps({"exceptions": [exc, stale_exc]}), encoding="utf-8")
    assert waa.main(["--check"]) == 1
    text_run = capsys.readouterr()
    assert "1 stale exception(s)." in text_run.out
    assert "stale exception:" in text_run.err

    assert waa.main(["--check", "--json"]) == 1
    json_run = capsys.readouterr()
    assert json_run.err == ""
    payload_stale = json.loads(json_run.out)
    assert payload_stale["recorded_exceptions"] == 1
    assert payload_stale["stale_exceptions"] == [stale_exc]

    # 5. Deterministic hint and tolerance findings are NOT suppressed by exceptions
    spec_questions = [
        {
            "id": "demo-1:tight",
            "type": "numeric",
            "prompt": "Compute sqrt(2).",
            "solution_spec": {"answer": 1.41421356, "tolerance": 1e-6},
            "feedback": {"hint": "Take the root.", "solution": "sqrt(2) = 1.414214."},
        },
        {
            "id": "demo-1:trunc",
            "type": "numeric",
            "prompt": "Compute 2.5 * 4.",
            "solution_spec": {"answer": 10.0, "tolerance": 0.1},
            "feedback": {"hint": "Compute 2.", "solution": "Compute 2.5 * 4 = 10."},
        },
    ]
    _write_mini_course(courses_dir, questions=spec_questions, module_text="Good: 2 + 2 = 4.\n")
    spec_findings, _ = waa.audit(courses_dir)
    spec_exc = [
        {"course": f["course"], "location": f["location"], "detail": f["detail"]}
        for f in spec_findings
    ]
    assert {f["kind"] for f in spec_findings} == {"hint", "tolerance"}
    exceptions_file.write_text(json.dumps({"exceptions": spec_exc}), encoding="utf-8")
    assert waa.main(["--check", "--json"]) == 1
    payload_spec = json.loads(capsys.readouterr().out)
    assert {f["kind"] for f in payload_spec["findings"]} == {"hint", "tolerance"}
    assert payload_spec["recorded_exceptions"] == 0
    assert len(payload_spec["stale_exceptions"]) == 2


def test_course_flag_scopes_audit_and_rejects_invalid_course(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
):
    courses_dir = tmp_path / "courses"
    exceptions_file = tmp_path / "exceptions.json"
    monkeypatch.setattr(waa, "COURSES", courses_dir)
    monkeypatch.setattr(waa, "EXCEPTIONS", exceptions_file)

    _write_mini_course(courses_dir, questions=[], module_text="Clean: 3 * 4 = 12.\n", course_id="course-clean")
    _write_mini_course(courses_dir, questions=[], module_text="Broken: 3 * 4 = 15.\n", course_id="course-broken")
    exceptions_file.write_text(
        json.dumps(
            {
                "exceptions": [
                    {"course": "course-broken", "location": "modules/01-demo.md", "detail": "stale broken"},
                    {"course": "course-other", "location": "modules/01-demo.md", "detail": "stale other"},
                ]
            }
        ),
        encoding="utf-8",
    )

    assert waa.main(["--check", "--json", "--course", "course-clean"]) == 0
    clean_payload = json.loads(capsys.readouterr().out)
    assert clean_payload["totals"]["courses"] == 1
    assert clean_payload["totals"]["equations"] == 1
    assert clean_payload["findings"] == []
    assert clean_payload["stale_exceptions"] == []

    assert waa.main(["--check", "--json", "--course", "course-broken"]) == 1
    broken_payload = json.loads(capsys.readouterr().out)
    assert broken_payload["totals"]["courses"] == 1
    assert len(broken_payload["findings"]) == 1
    assert broken_payload["findings"][0]["course"] == "course-broken"
    assert broken_payload["stale_exceptions"] == [
        {"course": "course-broken", "location": "modules/01-demo.md", "detail": "stale broken"}
    ]

    assert waa.main(["--course", "does-not-exist"]) == 2
    bad = capsys.readouterr()
    assert "does-not-exist" in bad.err
    assert str(courses_dir) in bad.err

    for bad_id in (
        "course-clean/",
        "./course-clean",
        "/etc",
        "demo\x00course",
        "../course-clean",
        "../courses",
        "",
        ".",
        "..",
    ):
        assert waa.main(["--course", bad_id]) == 2
        rejected = capsys.readouterr()
        assert "unknown or invalid course id" in rejected.err
        assert str(courses_dir) in rejected.err
        assert "/etc/course.json" not in rejected.err

    # Direct Python callers passing traversal or non-canonical course_id return empty safely.
    for unsafe_id in ("../demo", "../course-clean", "/etc", "course-clean/", "demo\x00course"):
        direct_findings, direct_totals = waa.audit(courses_dir, course_id=unsafe_id)
        assert direct_findings == []
        assert direct_totals["courses"] == 0


def test_latex_display_and_inline_equations_catch_seeded_error(tmp_path: Path):
    module_text = (
        "Display OK:\n\n"
        "$$\n\\frac{12}{4} = 3\n$$\n\n"
        "Inline OK: $\\frac{1}{2} + \\frac{1}{4} = 0.75$.\n\n"
        "Display error:\n\n"
        "$$\n\\frac{15}{4} = 4.25\n$$\n\n"
        "Inline error: $\\sqrt{16} + \\frac{6}{2} = 9$.\n"
    )
    root = _write_mini_course(tmp_path, questions=[], module_text=module_text)
    findings, totals = waa.audit(root)
    assert totals["equations"] == 4
    assert len(findings) == 2
    assert all(f["kind"] == "equation" for f in findings)
    evaluated = sorted(f["evaluates_to"] for f in findings)
    assert evaluated == [3.75, 7.0]


def test_ambiguous_trig_and_log_report_matched_evaluates_to_and_relative_gap(tmp_path: Path):
    root = _write_mini_course(
        tmp_path,
        questions=[],
        module_text="Ambiguous trig: sin(30) = 0.6.\nAmbiguous log: log(10) = 2.5.\n",
    )
    findings, totals = waa.audit(root)
    assert totals["equations"] == 2
    assert len(findings) == 2

    trig = next(f for f in findings if "sin(30)" in f["detail"])
    assert trig["evaluates_to"] == pytest.approx(0.5, rel=1e-4)
    assert trig["relative_gap"] == pytest.approx(0.1 / 0.6, rel=1e-2)

    log_finding = next(f for f in findings if "log(10)" in f["detail"])
    assert log_finding["evaluates_to"] == pytest.approx(math.log(10), rel=1e-4)
    assert log_finding["relative_gap"] == pytest.approx(abs(math.log(10) - 2.5) / 2.5, rel=1e-2)

    # Confirm ambiguous flag is decoupled from literal rounding half-ULP
    sin_node, _, _ = waa._parse(waa.tokenise("sin(30)"), 0)
    assert sin_node.kind == "call"
    assert sin_node.ambiguous is True
    assert sin_node.half == 0.0

    sin_deg_node, _, _ = waa._parse(waa.tokenise("sin(30°)"), 0)
    assert sin_deg_node.kind == "call"
    assert sin_deg_node.ambiguous is False
    assert sin_deg_node.half == 0.0


def test_relative_tolerance_unit_conversion_and_bool_exclusion_in_key_reached(tmp_path: Path):
    questions = [
        {
            "id": "demo-1:rel-tol-pass",
            "type": "numeric",
            "prompt": "Estimate the load.",
            "solution_spec": {"answer": 100.0, "tolerance": 0.0, "relative_tolerance": 0.02},
            "feedback": {"hint": "Use the linear formula.", "solution": "The estimate gives 101.5."},
        },
        {
            "id": "demo-1:unit-convert-pass",
            "type": "numeric",
            "prompt": "Find the duration in hours.",
            "solution_spec": {"answer": 2.5, "tolerance": 0.01, "unit": "h"},
            "feedback": {"hint": "Convert seconds to hours.", "solution": "Total duration is 9000 s."},
        },
        {
            "id": "demo-1:unit-convert-fail",
            "type": "numeric",
            "prompt": "Find the duration in hours.",
            "solution_spec": {"answer": 1.5, "tolerance": 0.01, "unit": "h"},
            "feedback": {"hint": "Convert minutes to hours.", "solution": "Total duration is 120 min."},
        },
        {
            "id": "demo-1:bool-ignored",
            "type": "numeric",
            "prompt": "Malformed boolean answer.",
            "solution_spec": {"answer": True, "tolerance": 0.01},
            "feedback": {"hint": "Not numeric.", "solution": "No number here."},
        },
    ]
    root = _write_mini_course(tmp_path, questions=questions)
    findings, totals = waa.audit(root)
    assert totals["numeric_keys"] == 3
    assert totals["tolerances_checked"] == 3
    assert [(f["kind"], f["location"]) for f in findings] == [
        ("key", "demo-1:unit-convert-fail solution"),
    ]
    assert waa.key_reached("Total duration is 9000 s.", 2.5, 0.01, "") is False
    assert waa.key_reached("Total duration is 9000 s.", 2.5, 0.01, "h") is True


def test_data_interpretation_field_specs_and_variants_audit(tmp_path: Path):
    questions = [
        {
            "id": "demo-1:di",
            "type": "data_interpretation",
            "prompt": "Interpret the table.",
            "response_fields": [
                {"id": "f_tight", "prompt": "Enter slope."},
                {"id": "f_rel_ok", "prompt": "Enter intercept."},
                {"id": "f_stated", "prompt": "Enter ratio to six decimal places."},
            ],
            "solution_spec": {
                "field_specs": [
                    {"id": "f_tight", "type": "numeric", "answer": 1.41421356, "tolerance": 1e-6},
                    {"id": "f_rel_ok", "type": "numeric", "answer": 1.41421356, "tolerance": 0.0, "relative_tolerance": 0.001},
                    {"id": "f_stated", "type": "numeric", "answer": 1.41421356, "tolerance": 1e-6},
                ]
            },
            "feedback": {"hint": "Read the table rows.", "solution": "The slope is 1.414214."},
        },
        {
            "id": "demo-1:var",
            "type": "numeric",
            "prompt": "Compute the product.",
            "solution_spec": {"answer": 6.283185, "tolerance": 0.005},
            "feedback": {"hint": "Multiply by 2.", "solution": "2 * 3.1416 = 6.2832."},
            "randomization": {
                "variants": [
                    {
                        "id": "v1",
                        "prompt": "Compute 2 * pi.",
                        "solution_spec": {"answer": 6.283185, "tolerance": 1e-6},
                        "feedback": {"hint": "Compute 3.", "solution": "Compute 3.14159 * 2 = 6.28318."},
                    },
                    {
                        "id": "v2",
                        "prompt": "Compute 3 * 100.",
                        "solution_spec": {"answer": 300.0, "tolerance": 0.0, "relative_tolerance": 0.01},
                        "feedback": {"hint": "Multiply three by one hundred.", "solution": "The result is 302."},
                    },
                ]
            },
        },
    ]
    root = _write_mini_course(tmp_path, questions=questions)
    findings, totals = waa.audit(root)
    by_kind = {(f["kind"], f["location"]) for f in findings}
    assert totals["tolerances_checked"] == 6
    assert ("tolerance", "demo-1:di.f_tight") in by_kind
    assert ("tolerance", "demo-1:di.f_rel_ok") not in by_kind
    assert ("tolerance", "demo-1:di.f_stated") not in by_kind
    assert ("hint", "demo-1:var[v1] hint") in by_kind
    assert ("tolerance", "demo-1:var[v1]") in by_kind
    assert ("key", "demo-1:var[v2] solution") not in by_kind


def test_resolve_question_banks_custom_path_deduplication_and_traversal_rejection(tmp_path: Path):
    course_dir = tmp_path / "demo-course"
    (course_dir / "question-banks").mkdir(parents=True)
    (course_dir / "assessments").mkdir(parents=True)

    other_dir = tmp_path / "other-course"
    (other_dir / "question-banks").mkdir(parents=True)

    practice_bank = course_dir / "question-banks" / "practice.json"
    practice_bank.write_text(
        json.dumps(
            {
                "questions": [
                    {
                        "id": "demo-1:ok",
                        "type": "numeric",
                        "prompt": "Compute 2 + 2.",
                        "solution_spec": {"answer": 4.0, "tolerance": 0.01},
                        "feedback": {"hint": "Add two and two.", "solution": "2 + 2 = 4.0."},
                    }
                ]
            }
        ),
        encoding="utf-8",
    )

    custom_bank = course_dir / "assessments" / "custom-exam.json"
    custom_bank.write_text(
        json.dumps(
            {
                "questions": [
                    {
                        "id": "demo-1:custom-bad",
                        "type": "numeric",
                        "prompt": "Compute 3 * 5.",
                        "solution_spec": {"answer": 18.0, "tolerance": 0.01},
                        "feedback": {"hint": "Multiply 3 by 5.", "solution": "3 * 5 = 15.0."},
                    }
                ]
            }
        ),
        encoding="utf-8",
    )

    secret_bank = other_dir / "question-banks" / "secret.json"
    secret_bank.write_text(
        json.dumps(
            {
                "questions": [
                    {
                        "id": "other-1:secret-bad",
                        "type": "numeric",
                        "prompt": "Compute 1 + 1.",
                        "solution_spec": {"answer": 99.0, "tolerance": 0.01},
                        "feedback": {"hint": "Add.", "solution": "1 + 1 = 2.0."},
                    }
                ]
            }
        ),
        encoding="utf-8",
    )

    manifest = {
        "id": "demo-course",
        "practice_question_bank": "question-banks/practice.json",
        "assessments": [
            {
                "id": "exam-1",
                "path": "assessments/custom-exam.json",
                "question_ids": ["demo-1:custom-bad"],
            },
            {
                "id": "exam-1-dup",
                "path": "assessments/custom-exam.json",
                "question_ids": ["demo-1:custom-bad"],
            },
            {
                "id": "practice-dup",
                "path": "question-banks/practice.json",
                "question_ids": ["demo-1:ok"],
            },
            {
                "id": "escape",
                "path": "../other-course/question-banks/secret.json",
                "question_ids": ["other-1:secret-bad"],
            },
        ],
        "lesson_objectives": [],
    }
    (course_dir / "course.json").write_text(json.dumps(manifest), encoding="utf-8")

    resolved = waa._resolve_question_banks(course_dir, manifest)
    assert [p.resolve() for p in resolved] == [practice_bank.resolve(), custom_bank.resolve()]

    findings, totals = waa.audit(tmp_path, course_id="demo-course")
    assert totals["courses"] == 1
    assert totals["numeric_keys"] == 2
    assert [(f["kind"], f["location"]) for f in findings] == [
        ("key", "demo-1:custom-bad solution"),
    ]


def test_markdown_multiparagraph_display_math_approx_only_and_fenced_code(tmp_path: Path):
    module_text = (
        "Overview without equations.\n\n"
        "$$\n"
        "\\text{Step 1: } \\frac{8}{2} = 4\n\n"
        "\\text{Step 2: } \\frac{15}{4} = 4.25\n"
        "$$\n\n"
        "Approximation only without equals: $\\sqrt{25} \\approx 6.2$.\n\n"
        "```python\n"
        "# Fenced code block must be ignored\n"
        "1 + 1 = 3\n"
        "```\n"
    )
    root = _write_mini_course(tmp_path, questions=[], module_text=module_text)
    findings, totals = waa.audit(root)
    assert totals["equations"] == 3
    assert len(findings) == 2
    assert all(f["kind"] == "equation" for f in findings)
    assert sorted(f["evaluates_to"] for f in findings) == [3.75, 5.0]
    assert all("1 + 1" not in f["detail"] for f in findings)


def test_zero_rhs_and_large_relative_gap_json_and_text_output(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
):
    courses_dir = tmp_path / "courses"
    exceptions_file = tmp_path / "exceptions.json"
    monkeypatch.setattr(waa, "COURSES", courses_dir)
    monkeypatch.setattr(waa, "EXCEPTIONS", exceptions_file)
    exceptions_file.write_text(json.dumps({"exceptions": []}), encoding="utf-8")

    module_text = (
        "Zero RHS small: 2 + 2 = 0.\n"
        "Zero RHS large: 1e10 + 1 = 0.\n"
        "Ambiguous zero RHS: sin(30) = 0.0.\n"
        "Huge finite relative gap: 10000 + 1 = 1.\n"
    )
    _write_mini_course(courses_dir, questions=[], module_text=module_text)

    assert waa.main(["--check", "--json"]) == 1
    raw_json = capsys.readouterr().out
    assert "Infinity" not in raw_json
    assert "NaN" not in raw_json
    payload = json.loads(raw_json)
    assert len(payload["findings"]) == 4

    by_detail = {item["detail"]: item for item in payload["findings"]}
    zero_small = next(v for k, v in by_detail.items() if "2 + 2" in k)
    zero_large = next(v for k, v in by_detail.items() if "1e10 + 1" in k)
    zero_trig = next(v for k, v in by_detail.items() if "sin(30)" in k)
    huge_finite = next(v for k, v in by_detail.items() if "10000 + 1" in k)

    assert zero_small["relative_gap"] is None
    assert zero_small["evaluates_to"] == 4.0
    assert zero_large["relative_gap"] is None
    assert zero_large["evaluates_to"] == 1e10
    assert zero_trig["relative_gap"] is None
    assert zero_trig["evaluates_to"] == pytest.approx(0.5, rel=1e-4)
    assert huge_finite["relative_gap"] >= 1000

    assert waa.main(["--check"]) == 1
    text_out = capsys.readouterr().out
    assert "(left side is 4.0)\n" in text_out
    assert "(left side is 10000000000.0)\n" in text_out
    assert "off by 1.00e+04x)" in text_out
    assert "0000000000%" not in text_out
    assert "0 stale exception(s)." in text_out


def test_multiprocessing_and_fallback_equivalence_and_help_text(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
):
    for idx in range(5):
        questions = [
            {
                "id": f"c{idx}-1:q1",
                "type": "numeric",
                "prompt": "Compute 2 + 2.",
                "solution_spec": {"answer": 4.0 if idx % 2 == 0 else 5.0, "tolerance": 0.01},
                "feedback": {
                    "hint": "Add 2." if idx == 3 else "Add the numbers.",
                    "solution": "Add 2.0 + 2.0 = 4.0.",
                },
            }
        ]
        module_text = f"Check {idx}: 2.0 / 3.0 = {'0.67' if idx % 2 == 0 else '0.76'}.\n"
        _write_mini_course(tmp_path, questions=questions, module_text=module_text, course_id=f"course-{idx}")

    seq_result = waa.audit(tmp_path, workers=1)

    # Spy on ProcessPoolExecutor when multiprocessing is available to confirm parallel path yields all items cleanly
    if waa._can_use_process_pool():
        real_pool_cls = waa.ProcessPoolExecutor
        pool_calls = {"entered": 0, "mapped": 0, "yielded": 0, "clean_exits": 0}

        class _SpyPool:
            def __init__(self, *args, **kwargs):
                self._inner = real_pool_cls(*args, **kwargs)

            def __enter__(self):
                pool_calls["entered"] += 1
                self._ctx = self._inner.__enter__()
                return self

            def map(self, *args, **kwargs):
                pool_calls["mapped"] += 1

                def _iter():
                    for item in self._ctx.map(*args, **kwargs):
                        pool_calls["yielded"] += 1
                        yield item

                return _iter()

            def __exit__(self, exc_type, exc, tb):
                if exc_type is None:
                    pool_calls["clean_exits"] += 1
                return self._inner.__exit__(exc_type, exc, tb)

        with monkeypatch.context() as mp:
            mp.setattr(waa, "ProcessPoolExecutor", _SpyPool)
            par_result = waa.audit(tmp_path, workers=2)
        assert pool_calls == {"entered": 1, "mapped": 1, "yielded": 5, "clean_exits": 1}
    else:
        par_result = waa.audit(tmp_path, workers=2)
    assert par_result == seq_result
    assert par_result[1]["courses"] == 5

    # BrokenExecutor fallback produces identical results on every platform (force pool eligibility)
    broken_calls = {"entered": 0}

    class _BrokenPool:
        def __init__(self, *args, **kwargs):
            pass

        def __enter__(self):
            broken_calls["entered"] += 1
            raise BrokenExecutor("simulated pool crash")

        def __exit__(self, exc_type, exc, tb):
            return False

    with monkeypatch.context() as mp:
        mp.setattr(waa, "_can_use_process_pool", lambda: True)
        mp.setattr(waa, "ProcessPoolExecutor", _BrokenPool)
        assert waa.audit(tmp_path, workers=2) == seq_result
    assert broken_calls["entered"] == 1

    # Spawn start method with non-sys.path module safely runs sequentially without constructing a pool
    def _forbid_pool(*args, **kwargs):
        raise AssertionError("ProcessPoolExecutor should not be constructed for unimportable spawn module")

    with monkeypatch.context() as mp:
        mp.setattr(waa, "__name__", "_unimportable_worked_arithmetic_audit")
        mp.setattr(waa, "ProcessPoolExecutor", _forbid_pool)
        mp.setattr(waa.multiprocessing, "get_start_method", lambda allow_none=False: "spawn")
        assert waa._is_importable_in_worker(waa.__name__) is False
        assert waa.audit(tmp_path, workers=2) == seq_result

    # Default workers respects sched_getaffinity when present and caps at 16
    if hasattr(waa.os, "sched_getaffinity"):
        monkeypatch.setattr(waa.os, "sched_getaffinity", lambda pid: set(range(32)))
        assert waa._default_workers() == 16
        monkeypatch.setattr(waa.os, "sched_getaffinity", lambda pid: {0, 1, 2})
        assert waa._default_workers() == 3

    # CLI --help reflects updated --check and --json semantics
    with pytest.raises(SystemExit) as exc_info:
        waa.main(["--help"])
    assert exc_info.value.code == 0
    help_text = " ".join(capsys.readouterr().out.split())
    assert "exit 1 on unexplained findings, spec violations (hint/tolerance), or stale exceptions" in help_text
    assert "print totals, recorded/stale exceptions, and findings as JSON" in help_text
