"""Hardening regressions for graded appeals, CSV reviews, precision, protection, archives, and indexes."""

import base64
import hashlib
import json
import logging
import os
import shutil
import subprocess
import sys
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace

import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError
from sqlalchemy import event, inspect, select

from alembic import command
from alembic.config import Config
from courselab import grading as grading_module
from courselab.assessment import (
    assessment_spec_digest,
    calculate_weighted_grade,
    digests_equal,
    load_verified_question_bank,
    verify_assignment_binding,
)
from courselab.audit_graded_archives import audit_graded_archives
from courselab.content import ContentRepository
from courselab.course_archives import CourseContentArchiveService
from courselab.db import CourseContentArchive, database
from courselab.grading import grade
from courselab.schemas import AttemptRequest, ReviewedAttemptResponse
from tests.conftest import _clear_database
from tests.test_assessment_api import _configure_graded_homework, _provision_reviewer
from tests.test_assessment_protection import (
    ORIGIN,
    guest_client,
    make_app,
    registered_client,
    set_course_protection,
)
from tests.test_migrations_config import _preserve_logging_state_ctx


@contextmanager
def _capture_sql(engine):
    statements: list[str] = []

    def before_cursor_execute(_conn, _cursor, statement, _parameters, _context, _executemany):
        statements.append(statement)

    event.listen(engine, "before_cursor_execute", before_cursor_execute)
    try:
        yield statements
    finally:
        event.remove(engine, "before_cursor_execute", before_cursor_execute)


def _configure_csv_graded_homework(content_root: Path):
    directory = content_root / "courses" / "test-course"
    manifest_path = directory / "course.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    csv_question = {
        "id": "csv-task",
        "type": "file_upload",
        "prompt": "Upload a summary CSV table.",
        "points": 2,
        "objective_ids": ["objective"],
        "solution_spec": {
            "accepted_media_types": ["text/csv"],
            "max_bytes": 32768,
            "validation_spec": {
                "format": "csv-numeric-table-v1",
                "delimiter": ",",
                "columns": ["condition", "rate", "notes"],
                "key_column": "condition",
                "checks": [
                    {
                        "id": "ctrl_rate",
                        "row_id": "control",
                        "column": "rate",
                        "type": "numeric",
                        "answer": 10.0,
                        "unit": "uM/min",
                        "tolerance": 0.1,
                        "unit_required": False,
                    },
                    {
                        "id": "treat_rate",
                        "row_id": "treated",
                        "column": "rate",
                        "type": "numeric",
                        "answer": 20.0,
                        "unit": "uM/min",
                        "tolerance": 0.1,
                        "unit_required": False,
                    },
                ],
            },
            "rubric": [
                {
                    "id": "ctrl_rate",
                    "criterion": "Control group rate matches expected value",
                    "points": 1,
                    "evidence": ["control row rate equals 10.0"],
                },
                {
                    "id": "treat_rate",
                    "criterion": "Treated group rate matches expected value",
                    "points": 1,
                    "evidence": ["treated row rate equals 20.0"],
                },
            ],
        },
        "feedback": {"hint": "Check CSV columns and rates.", "lesson_ids": ["lesson-one"]},
    }
    source_path = "question-banks/csv-homework.json"
    (directory / source_path).write_text(
        json.dumps({"course_id": "test-course", "questions": [csv_question]}),
        encoding="utf-8",
    )
    manifest["grading_policy"] = {
        "mode": "graded-course",
        "categories": [{"id": "homework", "title": "Homework", "weight": 1.0}],
        "category_aggregation": "points",
        "attempt_policy": "Three attempts; highest score counts.",
        "solution_release": "After grading.",
        "late_policy": "No late work.",
        "appeals": "Request a manual review.",
    }
    manifest["assessments"] = [
        {
            "id": "csv-hw",
            "type": "homework",
            "mode": "graded",
            "title": "CSV upload analysis",
            "path": source_path,
            "objective_ids": ["objective"],
            "question_ids": ["csv-task"],
            "points": 2,
            "category_id": "homework",
            "week": 1,
            "release_at": "2020-01-01T00:00:00Z",
            "due_at": None,
            "attempt_limit": 4,
            "attempt_scoring": "highest",
        }
    ]
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")


# ---------------------------------------------------------------------------
# [H4] Version-upgrade preservation for graded appeal review & archive audit
# ---------------------------------------------------------------------------


def test_h4_upgraded_enrollment_keeps_graded_appeal_and_archive_audit_verified(
    guest, app, content_root
):
    _configure_graded_homework(content_root)
    assert guest.post("/api/v1/enrollments", json={"course_id": "test-course"}).status_code == 201
    submission = guest.post(
        "/api/v1/assessments/test-course/homework-1/submissions",
        json={"responses": {"choice": {"response": 1}}},
    )
    assert submission.status_code == 201
    appeal = guest.post(
        f"/api/v1/graded-submissions/{submission.json()['id']}/appeals",
        json={"reason": "Submitting appeal on v0.1.0 before upgrading enrollment to v0.2.0."},
    )
    assert appeal.status_code == 201
    appeal_id = appeal.json()["id"]

    # Author publishes v0.2.0 with a modified prompt and learner upgrades their enrollment.
    bank_path = content_root / "courses" / "test-course" / "question-banks" / "private-homework.json"
    bank = json.loads(bank_path.read_text(encoding="utf-8"))
    bank["questions"][0]["prompt"] = "Version 0.2.0 rewritten prompt."
    bank_path.write_text(json.dumps(bank), encoding="utf-8")
    manifest_path = content_root / "courses" / "test-course" / "course.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["version"] = "0.2.0"
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")

    upgraded = guest.put("/api/v1/enrollments/test-course/version", json={})
    assert upgraded.status_code == 200
    assert upgraded.json()["content_version"] == "0.2.0"

    # Archive audit must still classify the v0.1.0 submission as source_archive_verified.
    audit_report = audit_graded_archives(app.state.sessions)
    assert audit_report["counts"] == {"source_archive_verified": 1}
    assert audit_report["groups"][0]["content_version"] == "0.1.0"

    # Instructor queue and review decision must still verify the archived v0.1.0 snapshot.
    with TestClient(app, headers={"Origin": ORIGIN}) as reviewer:
        _provision_reviewer(app, reviewer, email="h4-reviewer@example.org")
        queue = reviewer.get("/api/v1/instructor/graded-appeals")
        assert queue.status_code == 200
        records = queue.json()
        assert len(records) == 1
        assert records[0]["id"] == appeal_id
        assert records[0]["specification_verified"] is True
        assert records[0]["questions"][0]["prompt"] == "Select a negative control."

        reviewed = reviewer.post(
            f"/api/v1/instructor/graded-appeals/{appeal_id}/review",
            json={
                "decision": "adjusted",
                "override_score": 1.5,
                "review_note": "Verified archived v0.1.0 specification after enrollment upgrade.",
            },
        )
        assert reviewed.status_code == 200
        assert reviewed.json()["status"] == "adjusted"
        assert reviewed.json()["effective_score"] == 1.5


# ---------------------------------------------------------------------------
# [H5] Graded file_upload appeal review (>1,000 chars and malformed uploads)
# ---------------------------------------------------------------------------


def test_h5_graded_csv_appeal_supports_large_csv_and_malformed_uploads(
    guest, app, content_root
):
    _configure_csv_graded_homework(content_root)
    assert guest.post("/api/v1/enrollments", json={"course_id": "test-course"}).status_code == 201

    # 1) Valid UTF-8 CSV > 1,000 chars (notes column pads past 1,000 chars total).
    note_a = "A" * 700
    note_b = "B" * 700
    large_csv = f"condition,rate,notes\ncontrol,9.0,{note_a}\ntreated,20.0,{note_b}\n"
    assert len(large_csv) > 1400
    large_b64 = base64.b64encode(large_csv.encode("utf-8")).decode("ascii")
    sub_large = guest.post(
        "/api/v1/assessments/test-course/csv-hw/submissions",
        json={"responses": {"csv-task": {"response": {"content_base64": large_b64}}}},
    )
    assert sub_large.status_code == 201
    assert sub_large.json()["score"] == 1.0
    app_large = guest.post(
        f"/api/v1/graded-submissions/{sub_large.json()['id']}/appeals",
        json={"reason": "Please review my large CSV submission exceeding one thousand characters."},
    )
    assert app_large.status_code == 201

    # 2) Undecodable non-UTF-8 binary upload (graded as malformed_upload).
    bad_utf8_b64 = base64.b64encode(b"\xff\xfe\x80\x81invalid-utf8").decode("ascii")
    sub_bad_utf8 = guest.post(
        "/api/v1/assessments/test-course/csv-hw/submissions",
        json={"responses": {"csv-task": {"response": {"content_base64": bad_utf8_b64}}}},
    )
    assert sub_bad_utf8.status_code == 201
    assert sub_bad_utf8.json()["results"][0]["feedback"]["diagnosis"] == "malformed_upload"
    app_bad_utf8 = guest.post(
        f"/api/v1/graded-submissions/{sub_bad_utf8.json()['id']}/appeals",
        json={"reason": "My browser uploaded a non-UTF-8 file; please review what was received."},
    )
    assert app_bad_utf8.status_code == 201

    # 3) Invalid base64 string (accepted by AttemptRequest, graded as malformed_upload).
    sub_bad_b64 = guest.post(
        "/api/v1/assessments/test-course/csv-hw/submissions",
        json={"responses": {"csv-task": {"response": {"content_base64": "not-valid-base64!!!"}}}},
    )
    assert sub_bad_b64.status_code == 201
    assert sub_bad_b64.json()["results"][0]["feedback"]["diagnosis"] == "malformed_upload"
    app_bad_b64 = guest.post(
        f"/api/v1/graded-submissions/{sub_bad_b64.json()['id']}/appeals",
        json={"reason": "Checking instructor review handling for invalid base64 payload."},
    )
    assert app_bad_b64.status_code == 201

    with TestClient(app, headers={"Origin": ORIGIN}) as reviewer:
        _provision_reviewer(app, reviewer, email="h5-reviewer@example.org")
        queue = reviewer.get("/api/v1/instructor/graded-appeals")
        assert queue.status_code == 200
        by_id = {item["id"]: item for item in queue.json()}

        large_record = by_id[app_large.json()["id"]]
        assert large_record["specification_verified"] is True
        assert large_record["responses"]["csv-task"]["response"]["content_text"] == large_csv

        utf8_record = by_id[app_bad_utf8.json()["id"]]
        assert utf8_record["specification_verified"] is True
        assert (
            utf8_record["responses"]["csv-task"]["response"]["content_text"]
            == "[Malformed or non-UTF-8 upload; raw bytes omitted]"
        )

        b64_record = by_id[app_bad_b64.json()["id"]]
        assert b64_record["specification_verified"] is True
        assert (
            b64_record["responses"]["csv-task"]["response"]["content_text"]
            == "[Malformed or non-UTF-8 upload; raw bytes omitted]"
        )

        # Instructor can record upheld/adjusted decisions on verified appeals.
        reviewed = reviewer.post(
            f"/api/v1/instructor/graded-appeals/{app_large.json()['id']}/review",
            json={
                "decision": "adjusted",
                "override_score": 2.0,
                "review_note": "Full CSV reviewed and verified above 1,000 characters.",
            },
        )
        assert reviewed.status_code == 200
        assert reviewed.json()["responses"]["csv-task"]["response"]["content_text"] == large_csv


def test_h5_inbound_attempt_request_still_enforces_1000_char_structured_limit():
    with pytest.raises(ValidationError):
        AttemptRequest(response={"content_text": "x" * 1001})
    with pytest.raises(ValidationError):
        AttemptRequest(response={"content_text": ""})
    reviewed = ReviewedAttemptResponse(response={"content_text": "x" * 32768})
    assert len(reviewed.response["content_text"]) == 32768
    assert ReviewedAttemptResponse(response={"content_text": ""}).response == {"content_text": ""}
    with pytest.raises(ValidationError):
        ReviewedAttemptResponse(response={"content_text": "x" * 32769})


# ---------------------------------------------------------------------------
# [H6] PublicResponseField surfaces solution_spec.field_specs.significant_figures
# ---------------------------------------------------------------------------


def test_h6_public_question_surfaces_field_spec_significant_figures(content_root):
    repo = ContentRepository(content_root)
    question = {
        "id": "di-sf",
        "type": "data_interpretation",
        "prompt": "Compute values with required significant figures.",
        "points": 3,
        "response_fields": [
            {"id": "from_spec", "type": "numeric", "prompt": "Value A", "unit": "mM", "points": 1},
            {
                "id": "explicit_override",
                "type": "numeric",
                "prompt": "Value B",
                "unit": "mM",
                "points": 1,
                "significant_figures": 4,
            },
            {
                "id": "choice_field",
                "type": "single_choice",
                "prompt": "Choice C",
                "options": ["Yes", "No"],
                "points": 1,
            },
        ],
        "solution_spec": {
            "field_specs": [
                {
                    "id": "from_spec",
                    "type": "numeric",
                    "answer": 1.23,
                    "unit": "mM",
                    "tolerance": 0.01,
                    "significant_figures": 3,
                },
                {
                    "id": "explicit_override",
                    "type": "numeric",
                    "answer": 1.234,
                    "unit": "mM",
                    "tolerance": 0.001,
                    "significant_figures": 2,
                },
                {"id": "choice_field", "type": "single_choice", "answer": 0},
            ]
        },
    }
    public = repo.public_question(question)
    by_id = {field.id: field.significant_figures for field in public.response_fields}
    assert by_id == {"from_spec": 3, "explicit_override": 4, "choice_field": None}

    # Verify across the live repository corpus if present.
    live_root = Path(__file__).resolve().parents[2] / "content"
    if (live_root / "courses").is_dir():
        live_repo = ContentRepository(live_root)
        checked = 0
        for bank_path in sorted((live_root / "courses").glob("*/question-banks/*.json")):
            bank = json.loads(bank_path.read_text(encoding="utf-8"))
            for item in bank.get("questions", []):
                spec_sfs = {
                    fs["id"]: fs.get("significant_figures")
                    for fs in (item.get("solution_spec") or {}).get("field_specs", [])
                    if isinstance(fs, dict)
                    and fs.get("type") == "numeric"
                    and fs.get("significant_figures") is not None
                }
                if not spec_sfs:
                    continue
                pub = live_repo.public_question(item)
                pub_sfs = {field.id: field.significant_figures for field in pub.response_fields}
                for field_id, expected_sf in spec_sfs.items():
                    assert pub_sfs[field_id] == expected_sf
                    checked += 1
        assert checked >= 1362


# ---------------------------------------------------------------------------
# [H8] Fractional score summation never overshoots max_score
# ---------------------------------------------------------------------------


def test_h8_fractional_fielded_and_csv_scores_never_overshoot():
    fielded = {
        "id": "frac-di",
        "type": "data_interpretation",
        "prompt": "Two fractional fields summing to 0.3.",
        "points": 0.3,
        "response_fields": [
            {"id": "a", "type": "single_choice", "prompt": "A", "options": ["x", "y"], "points": 0.1},
            {"id": "b", "type": "single_choice", "prompt": "B", "options": ["x", "y"], "points": 0.2},
        ],
        "solution_spec": {
            "field_specs": [
                {"id": "a", "type": "single_choice", "answer": 0},
                {"id": "b", "type": "single_choice", "answer": 1},
            ]
        },
        "feedback": {},
    }
    res = grade(fielded, AttemptRequest(response={"a": "0", "b": "1"}))
    assert res.correct is True
    assert res.score == 0.3
    assert res.score <= res.max_score

    csv_q = {
        "id": "frac-csv",
        "type": "file_upload",
        "prompt": "Fractional CSV rubric.",
        "points": 0.3,
        "solution_spec": {
            "accepted_media_types": ["text/csv"],
            "max_bytes": 1024,
            "validation_spec": {
                "format": "csv-numeric-table-v1",
                "delimiter": ",",
                "columns": ["cond", "val"],
                "key_column": "cond",
                "checks": [
                    {"id": "c1", "row_id": "r1", "column": "val", "type": "numeric", "answer": 1, "unit": "", "tolerance": 0},
                    {"id": "c2", "row_id": "r2", "column": "val", "type": "numeric", "answer": 2, "unit": "", "tolerance": 0},
                ],
            },
            "rubric": [
                {"id": "c1", "criterion": "First fractional criterion", "points": 0.1, "evidence": ["val=1"]},
                {"id": "c2", "criterion": "Second fractional criterion", "points": 0.2, "evidence": ["val=2"]},
            ],
        },
        "feedback": {},
    }
    csv_b64 = base64.b64encode(b"cond,val\nr1,1\nr2,2\n").decode("ascii")
    csv_res = grade(csv_q, AttemptRequest(response={"content_base64": csv_b64}))
    assert csv_res.correct is True
    assert csv_res.score == 0.3
    assert csv_res.score <= csv_res.max_score


def test_h8_fractional_graded_submission_0_1_plus_0_2_succeeds_and_grades(guest, content_root):
    directory = content_root / "courses" / "test-course"
    manifest_path = directory / "course.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    source_path = "question-banks/frac-homework.json"
    (directory / source_path).write_text(
        json.dumps(
            {
                "course_id": "test-course",
                "questions": [
                    {
                        "id": "q1",
                        "type": "single_choice",
                        "prompt": "Pick 0.",
                        "options": ["Right", "Wrong"],
                        "points": 0.1,
                        "objective_ids": ["objective"],
                        "solution_spec": {"answer": 0},
                        "feedback": {"lesson_ids": ["lesson-one"]},
                    },
                    {
                        "id": "q2",
                        "type": "single_choice",
                        "prompt": "Pick 1.",
                        "options": ["Wrong", "Right"],
                        "points": 0.2,
                        "objective_ids": ["objective"],
                        "solution_spec": {"answer": 1},
                        "feedback": {"lesson_ids": ["lesson-one"]},
                    },
                ],
            }
        ),
        encoding="utf-8",
    )
    manifest["grading_policy"] = {
        "mode": "graded-course",
        "categories": [{"id": "homework", "title": "Homework", "weight": 1.0}],
        "category_aggregation": "points",
        "attempt_policy": "One attempt.",
        "solution_release": "After submission.",
        "late_policy": "No late work.",
        "appeals": "Request review.",
    }
    manifest["assessments"] = [
        {
            "id": "frac-hw",
            "type": "homework",
            "mode": "graded",
            "title": "Fractional points",
            "path": source_path,
            "objective_ids": ["objective"],
            "question_ids": ["q1", "q2"],
            "points": 0.3,
            "category_id": "homework",
            "week": 1,
            "release_at": "2020-01-01T00:00:00Z",
            "due_at": None,
            "attempt_limit": 2,
            "attempt_scoring": "highest",
        }
    ]
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")

    assert guest.post("/api/v1/enrollments", json={"course_id": "test-course"}).status_code == 201
    submitted = guest.post(
        "/api/v1/assessments/test-course/frac-hw/submissions",
        json={"responses": {"q1": {"response": 0}, "q2": {"response": 1}}},
    )
    assert submitted.status_code == 201
    payload = submitted.json()
    assert payload["score"] == 0.3
    assert payload["max_score"] == 0.3
    assert payload["score_percent"] == 100.0

    gb = guest.get("/api/v1/gradebook/test-course")
    assert gb.status_code == 200
    assert gb.json()["course_grade"]["score_percent"] == 100.0


# ---------------------------------------------------------------------------
# [H14] Structured warning & audit logs (without PII / learner input)
# ---------------------------------------------------------------------------


def test_h14_unexpected_sympy_error_logs_warning_and_fails_closed(monkeypatch, caplog):
    def boom(*_args, **_kwargs):
        raise RuntimeError("unexpected sympy internal failure")

    monkeypatch.setattr(grading_module, "matches_expected", boom)
    question = {
        "id": "sym-err",
        "type": "symbolic",
        "prompt": "Simplify.",
        "points": 1,
        "solution_spec": {
            "expression": "x + 1",
            "variables": ["x"],
            "assumptions": {"x": {"real": True}},
        },
        "feedback": {},
    }
    with caplog.at_level(logging.WARNING, logger="courselab.grading"):
        result = grade(question, AttemptRequest(response="secret-learner-input-42"))
    assert result.correct is False
    assert result.feedback.diagnosis == "malformed_response"
    assert any(
        "sym-err" in rec.message and "RuntimeError" in rec.message for rec in caplog.records
    )
    assert all("secret-learner-input-42" not in rec.message for rec in caplog.records)


def test_h14_appeal_review_audit_logs_omit_emails(guest, app, content_root, caplog):
    _configure_graded_homework(content_root)
    with registered_client(app, "learner-pii@example.org") as learner:
        assert learner.post("/api/v1/enrollments", json={"course_id": "test-course"}).status_code == 201
        practice_attempt = learner.post(
            "/api/v1/courses/test-course/questions/choice/attempts",
            json={"response": 1},
        ).json()
        formative_appeal = learner.post(
            f"/api/v1/attempts/{practice_attempt['id']}/appeals",
            json={"reason": "Formative appeal audit log verification request."},
        ).json()
        graded_sub = learner.post(
            "/api/v1/assessments/test-course/homework-1/submissions",
            json={"responses": {"choice": {"response": 1}}},
        ).json()
        graded_appeal = learner.post(
            f"/api/v1/graded-submissions/{graded_sub['id']}/appeals",
            json={"reason": "Graded appeal audit log verification request."},
        ).json()

    with TestClient(app, headers={"Origin": ORIGIN}) as reviewer:
        _provision_reviewer(app, reviewer, email="reviewer-pii@example.org")
        with caplog.at_level(logging.INFO):
            assert (
                reviewer.post(
                    f"/api/v1/instructor/appeals/{formative_appeal['id']}/review",
                    json={"decision": "upheld", "review_note": "Confirmed automatic practice grading."},
                ).status_code
                == 200
            )
            assert (
                reviewer.post(
                    f"/api/v1/instructor/graded-appeals/{graded_appeal['id']}/review",
                    json={"decision": "upheld", "review_note": "Confirmed automatic graded scoring."},
                ).status_code
                == 200
            )

    appeal_logs = [
        rec.getMessage()
        for rec in caplog.records
        if rec.name in {"courselab.instructor_appeals", "courselab.graded_appeals"}
    ]
    assert len(appeal_logs) == 2
    assert any(formative_appeal["id"] in msg and "decision=upheld" in msg for msg in appeal_logs)
    assert any(graded_appeal["id"] in msg and "decision=upheld" in msg for msg in appeal_logs)
    for msg in appeal_logs:
        assert "learner-pii@example.org" not in msg
        assert "reviewer-pii@example.org" not in msg


# ---------------------------------------------------------------------------
# [H12] Protected graded assessments: guest block, feedback redaction, gradebook override
# ---------------------------------------------------------------------------


def test_h12_protected_graded_blocks_guests_redacts_open_feedback_and_strips_variant_id(
    tmp_path, content_root
):
    private_root = tmp_path / "private-assessments"
    future_due = (datetime.now(timezone.utc) + timedelta(days=2)).strftime("%Y-%m-%dT%H:%M:%SZ")
    _configure_graded_homework(content_root, due_at=future_due, private_root=private_root)
    set_course_protection(content_root, "protected")

    source = private_root / "courses" / "test-course" / "assignments" / "homework-1.json"
    practice_bank = json.loads(
        (content_root / "courses" / "test-course" / "question-banks" / "practice.json").read_text(
            encoding="utf-8"
        )
    )
    data_q = next(item for item in practice_bank["questions"] if item["id"] == "data")
    data_q["feedback"]["misconception"] = "Descriptive mean differences do not prove causation."
    bank = json.loads(source.read_text(encoding="utf-8"))
    bank["questions"][0]["randomization"] = {
        "seeded": True,
        "generator_id": "authored-variants-v1",
        "variants": [
            {
                "id": "alternate",
                "prompt": "Select the vehicle control.",
                "solution_spec": {"answer": 0},
            }
        ],
    }
    bank["questions"].append(data_q)
    source.write_text(json.dumps(bank), encoding="utf-8")
    manifest_path = content_root / "courses" / "test-course" / "course.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["assessments"][0]["question_ids"] = ["choice", "data"]
    manifest["assessments"][0]["points"] = 4
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")

    application = make_app(tmp_path, content_root, "course")
    try:
        with guest_client(application) as guest:
            assert guest.post("/api/v1/enrollments", json={"course_id": "test-course"}).status_code == 201
            q_resp = guest.get("/api/v1/assessments/test-course/homework-1/questions")
            assert q_resp.status_code == 403
            assert "registered account" in q_resp.json()["detail"].lower()
            s_resp = guest.post(
                "/api/v1/assessments/test-course/homework-1/submissions",
                json={
                    "responses": {
                        "choice": {"response": 1},
                        "data": {"response": {"difference": "0 μM", "interpretation": "1"}},
                    }
                },
            )
            assert s_resp.status_code == 403
            assert "registered account" in s_resp.json()["detail"].lower()

        with registered_client(application, "protected-reg@example.org") as learner:
            assert learner.post("/api/v1/enrollments", json={"course_id": "test-course"}).status_code == 201
            served = learner.get("/api/v1/assessments/test-course/homework-1/questions")
            assert served.status_code == 200
            payload = served.json()
            assert payload["questions"][0]["variant_id"] is None
            token = payload["assignment_token"]
            assert token

            # Submit wrong answers while open: hint, misconception, and variant_id must be suppressed.
            submitted = learner.post(
                "/api/v1/assessments/test-course/homework-1/submissions",
                json={
                    "responses": {
                        "choice": {"response": 1},
                        "data": {"response": {"difference": "0 μM", "interpretation": "1"}},
                    },
                    "assignment_token": token,
                },
            )
            assert submitted.status_code == 201
            sub_data = submitted.json()
            assert sub_data["score"] == 0
            for item_result in sub_data["results"]:
                assert item_result["feedback"]["hint"] is None
                assert item_result["feedback"]["misconception"] is None
                assert item_result["variant_id"] is None

            # History and learner export must also keep hint/misconception/variant_id suppressed while open.
            history = learner.get("/api/v1/assessments/test-course/submissions").json()
            for item_result in history[0]["results"]:
                assert item_result["feedback"]["hint"] is None
                assert item_result["feedback"]["misconception"] is None
                assert item_result["variant_id"] is None
            exported = learner.get("/api/v1/learner/export").json()
            for item_result in exported["graded_submissions"][0]["results"]:
                assert item_result["feedback"]["hint"] is None
                assert item_result["feedback"]["misconception"] is None
                assert item_result["variant_id"] is None

            # Instructor appeal view still sees full stored feedback.
            appeal = learner.post(
                f"/api/v1/graded-submissions/{sub_data['id']}/appeals",
                json={"reason": "Requesting instructor review of protected open attempt."},
            )
            assert appeal.status_code == 201
            with TestClient(application, headers={"Origin": ORIGIN}) as reviewer:
                _provision_reviewer(application, reviewer, email="h12-reviewer@example.org")
                queue = reviewer.get("/api/v1/instructor/graded-appeals").json()
                results_by_qid = {r["question_id"]: r for r in queue[0]["automatic_results"]}
                assert results_by_qid["choice"]["feedback"]["hint"] == "Match all other conditions."
                assert (
                    results_by_qid["data"]["feedback"]["misconception"]
                    == "Descriptive mean differences do not prove causation."
                )

            # Once the deadline passes, learner history reveals hint, misconception, and variant_id.
            with application.state.sessions() as db:
                from courselab.db import AssessmentInstance

                for inst in db.scalars(
                    select(AssessmentInstance).where(
                        AssessmentInstance.assessment_id == "homework-1"
                    )
                ):
                    inst.due_at = datetime(2020, 1, 2, 0, 0, 0)
                db.commit()
            closed_history = learner.get("/api/v1/assessments/test-course/submissions").json()
            closed_by_qid = {r["question_id"]: r for r in closed_history[0]["results"]}
            assert closed_by_qid["choice"]["feedback"]["hint"] == "Match all other conditions."
            assert closed_by_qid["choice"]["variant_id"] in {"base", "alternate"}
            assert (
                closed_by_qid["data"]["feedback"]["misconception"]
                == "Descriptive mean differences do not prove causation."
            )
    finally:
        if os.getenv("TEST_DATABASE_URL"):
            _clear_database(application.state.engine)
        application.state.engine.dispose()


def test_h12_operator_protected_override_redacts_submissions_and_learner_export(
    tmp_path, content_root
):
    private_root = tmp_path / "private-assessments"
    future_due = (datetime.now(timezone.utc) + timedelta(days=2)).strftime("%Y-%m-%dT%H:%M:%SZ")
    _configure_graded_homework(content_root, due_at=future_due, private_root=private_root)
    set_course_protection(content_root, "open")

    source = private_root / "courses" / "test-course" / "assignments" / "homework-1.json"
    practice_bank = json.loads(
        (content_root / "courses" / "test-course" / "question-banks" / "practice.json").read_text(
            encoding="utf-8"
        )
    )
    data_q = next(item for item in practice_bank["questions"] if item["id"] == "data")
    data_q["feedback"]["misconception"] = "Descriptive mean differences do not prove causation."
    bank = json.loads(source.read_text(encoding="utf-8"))
    bank["questions"][0]["randomization"] = {
        "seeded": True,
        "generator_id": "authored-variants-v1",
        "variants": [
            {
                "id": "alternate",
                "prompt": "Select the vehicle control.",
                "solution_spec": {"answer": 0},
            }
        ],
    }
    bank["questions"].append(data_q)
    source.write_text(json.dumps(bank), encoding="utf-8")
    manifest_path = content_root / "courses" / "test-course" / "course.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["assessments"][0]["question_ids"] = ["choice", "data"]
    manifest["assessments"][0]["points"] = 4
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")

    # Course declares "open", but operator forces ASSESSMENT_PROTECTION=protected.
    application = make_app(tmp_path, content_root, "protected")
    try:
        with registered_client(application, "override-export@example.org") as learner:
            assert learner.post("/api/v1/enrollments", json={"course_id": "test-course"}).status_code == 201
            served = learner.get("/api/v1/assessments/test-course/homework-1/questions")
            assert served.status_code == 200
            payload = served.json()
            assert payload["questions"][0]["variant_id"] is None
            token = payload["assignment_token"]
            assert token

            submitted = learner.post(
                "/api/v1/assessments/test-course/homework-1/submissions",
                json={
                    "responses": {
                        "choice": {"response": 1},
                        "data": {"response": {"difference": "0 μM", "interpretation": "1"}},
                    },
                    "assignment_token": token,
                },
            )
            assert submitted.status_code == 201
            for item_result in submitted.json()["results"]:
                assert item_result["feedback"]["hint"] is None
                assert item_result["feedback"]["misconception"] is None
                assert item_result["variant_id"] is None

            history = learner.get("/api/v1/assessments/test-course/submissions")
            assert history.status_code == 200
            for item_result in history.json()[0]["results"]:
                assert item_result["feedback"]["hint"] is None
                assert item_result["feedback"]["misconception"] is None
                assert item_result["variant_id"] is None

            exported = learner.get("/api/v1/learner/export")
            assert exported.status_code == 200
            for item_result in exported.json()["graded_submissions"][0]["results"]:
                assert item_result["feedback"]["hint"] is None
                assert item_result["feedback"]["misconception"] is None
                assert item_result["variant_id"] is None

            # Once the deadline passes, both history and export reveal full stored feedback and variant_id.
            with application.state.sessions() as db:
                from courselab.db import AssessmentInstance

                for inst in db.scalars(
                    select(AssessmentInstance).where(
                        AssessmentInstance.assessment_id == "homework-1"
                    )
                ):
                    inst.due_at = datetime(2020, 1, 2, 0, 0, 0)
                db.commit()

            for endpoint, extractor in (
                ("/api/v1/assessments/test-course/submissions", lambda data: data[0]["results"]),
                ("/api/v1/learner/export", lambda data: data["graded_submissions"][0]["results"]),
            ):
                resp = learner.get(endpoint)
                assert resp.status_code == 200
                by_qid = {r["question_id"]: r for r in extractor(resp.json())}
                assert by_qid["choice"]["feedback"]["hint"] == "Match all other conditions."
                assert by_qid["choice"]["variant_id"] in {"base", "alternate"}
                assert (
                    by_qid["data"]["feedback"]["misconception"]
                    == "Descriptive mean differences do not prove causation."
                )
    finally:
        if os.getenv("TEST_DATABASE_URL"):
            _clear_database(application.state.engine)
        application.state.engine.dispose()


def test_h12_gradebook_honors_operator_assessment_protection_override(tmp_path, content_root):
    _configure_graded_homework(content_root)
    policy = {
        "mode": "graded-course",
        "categories": [{"id": "homework", "weight": 1}],
        "assessment_protection": "open",
    }
    assessments = [
        {
            "id": "homework-1",
            "mode": "graded",
            "path": "question-banks/private-homework.json",
            "category_id": "homework",
            "points": 2,
        }
    ]
    assert (
        calculate_weighted_grade(assessments, policy, {}, "2026-01-01T00:00:00Z")["score_percent"]
        is None
    )
    with pytest.raises(ValueError, match="public source"):
        calculate_weighted_grade(
            assessments,
            policy,
            {},
            "2026-01-01T00:00:00Z",
            protection_override="protected",
        )

    first = make_app(tmp_path, content_root, "course")
    try:
        with registered_client(first, "override-gb@example.org") as client:
            assert client.post("/api/v1/enrollments", json={"course_id": "test-course"}).status_code == 201
            cookies, csrf = dict(client.cookies), client.headers["X-CSRF-Token"]
            assert client.get("/api/v1/gradebook/test-course").status_code == 200
    finally:
        first.state.engine.dispose()

    second = make_app(tmp_path, content_root, "protected", clear=False)
    try:
        with TestClient(
            second, headers={"Origin": ORIGIN, "X-CSRF-Token": csrf}, cookies=cookies
        ) as client:
            gradebook_resp = client.get("/api/v1/gradebook/test-course")
            assert gradebook_resp.status_code == 409
    finally:
        if os.getenv("TEST_DATABASE_URL"):
            _clear_database(second.state.engine)
        second.state.engine.dispose()


# ---------------------------------------------------------------------------
# [H16] CourseContentArchiveService caching (ensure_archive & read_archived_course)
# ---------------------------------------------------------------------------


def test_h16_archive_cache_avoids_rezip_and_blob_read_but_detects_disk_edits(
    app, content_root, monkeypatch
):
    service: CourseContentArchiveService = app.state.course_archives

    with app.state.sessions() as db:
        first_sha = service.ensure_archive(db, "test-course", "0.1.0")
        db.commit()

    # Spy on build_archive and package_files to ensure repeat ensure_archive skips them.
    build_calls = 0
    original_build = CourseContentArchiveService.build_archive

    def counting_build(files):
        nonlocal build_calls
        build_calls += 1
        return original_build(files)

    monkeypatch.setattr(CourseContentArchiveService, "build_archive", staticmethod(counting_build))

    with app.state.sessions() as db:
        with _capture_sql(app.state.engine) as sql_hit:
            second_sha = service.ensure_archive(db, "test-course", "0.1.0")
        assert second_sha == first_sha
        assert build_calls == 0
        archive_selects = [s for s in sql_hit if "course_content_archives" in s]
        assert len(archive_selects) == 1
        assert "archive_bytes" not in archive_selects[0]

    # Disk edit invalidates stat signature -> rebuilds and rejects unversioned change with 409.
    module_path = content_root / "courses" / "test-course" / "modules" / "one.md"
    original_text = module_path.read_text(encoding="utf-8")
    module_path.write_text("# Modified content on disk without version bump!", encoding="utf-8")
    with app.state.sessions() as db:
        from fastapi import HTTPException

        with pytest.raises(HTTPException) as exc:
            service.ensure_archive(db, "test-course", "0.1.0")
        assert exc.value.status_code == 409
        assert build_calls == 1

    # Restore original disk file and verify read_archived_course LRU caching.
    module_path.write_text(original_text, encoding="utf-8")
    with app.state.sessions() as db:
        with _capture_sql(app.state.engine) as sql_read_1:
            files_1 = service.read_archived_course(db, "test-course", "0.1.0")
        assert any("archive_bytes" in s for s in sql_read_1)
        # Mutating returned dict must not poison the cache.
        files_1["injected.txt"] = b"mutated"

        with _capture_sql(app.state.engine) as sql_read_2:
            files_2 = service.read_archived_course(db, "test-course", "0.1.0")
        assert "injected.txt" not in files_2
        assert files_2["modules/one.md"] == original_text.encode("utf-8")
        assert all("archive_bytes" not in s for s in sql_read_2)

        # Verify bounded LRU eviction (8 entries max).
        for idx in range(10):
            version = f"9.0.{idx}"
            raw_files = {"course.json": json.dumps({"id": "test-course", "version": version}).encode()}
            raw_bytes, raw_hashes = original_build(raw_files)
            raw_sha = hashlib.sha256(raw_bytes).hexdigest()
            db.add(
                CourseContentArchive(
                    course_id="test-course",
                    content_version=version,
                    archive_sha256=raw_sha,
                    archive_bytes=raw_bytes,
                    files_sha256_json=raw_hashes,
                )
            )
            db.flush()
            service.read_archived_course(db, "test-course", version)
        db.commit()
        assert len(service._read_cache) == service._MAX_READ_CACHE_ENTRIES == 8


# ---------------------------------------------------------------------------
# [H17] Alembic migration 0013 composite indexes
# ---------------------------------------------------------------------------


def test_h17_migration_0013_creates_and_drops_composite_indexes(tmp_path, monkeypatch):
    url = f"sqlite:///{tmp_path}/idx-migration.db"
    monkeypatch.setenv("DATABASE_URL", url)
    backend = Path(__file__).resolve().parents[1]
    config = Config(str(backend / "alembic.ini"))
    config.set_main_option("script_location", str(backend / "alembic"))

    with _preserve_logging_state_ctx():
        command.upgrade(config, "head")
    engine, _ = database(url)
    try:
        inspector = inspect(engine)
        attempt_indexes = {idx["name"]: idx["column_names"] for idx in inspector.get_indexes("attempts")}
        appeal_indexes = {idx["name"]: idx["column_names"] for idx in inspector.get_indexes("appeals")}
        graded_appeal_indexes = {
            idx["name"]: idx["column_names"]
            for idx in inspector.get_indexes("graded_submission_appeals")
        }
        assert attempt_indexes["ix_attempts_user_course_ver_q_created"] == [
            "user_id",
            "course_id",
            "content_version",
            "question_id",
            "created_at",
            "id",
        ]
        assert appeal_indexes["ix_appeals_created_at_id"] == ["created_at", "id"]
        assert graded_appeal_indexes["ix_graded_submission_appeals_created_at_id"] == [
            "created_at",
            "id",
        ]
        with _preserve_logging_state_ctx():
            command.check(config)
            command.downgrade(config, "0012")
        inspector_after = inspect(engine)
        assert "ix_attempts_user_course_ver_q_created" not in {
            idx["name"] for idx in inspector_after.get_indexes("attempts")
        }
        assert "ix_appeals_created_at_id" not in {
            idx["name"] for idx in inspector_after.get_indexes("appeals")
        }
        assert "ix_graded_submission_appeals_created_at_id" not in {
            idx["name"] for idx in inspector_after.get_indexes("graded_submission_appeals")
        }
    finally:
        engine.dispose()


# ---------------------------------------------------------------------------
# [H19] Shared pinned-source and assignment verification helpers
# ---------------------------------------------------------------------------


def test_h19_shared_verification_helpers_and_constant_time_digests():
    assert digests_equal("abc", "abc") is True
    assert digests_equal("abc", "abd") is False
    assert digests_equal(None, "abc") is False

    question = {
        "id": "q1",
        "type": "single_choice",
        "prompt": "Pick 0.",
        "visibility": "public-practice-authoring",
        "options": ["A", "B"],
        "points": 2,
        "solution_spec": {"answer": 0},
    }
    raw = json.dumps({"course_id": "test-course", "questions": [question]}).encode("utf-8")
    sha = hashlib.sha256(raw).hexdigest()

    loaded = load_verified_question_bank(
        raw,
        course_id="test-course",
        expected_sha256=sha,
        question_ids=["q1"],
        expected_points=2,
        require_public_practice=True,
    )
    assert loaded == [question]

    with pytest.raises(ValueError, match="changed after"):
        load_verified_question_bank(
            raw,
            course_id="test-course",
            expected_sha256="0" * 64,
            question_ids=["q1"],
            expected_points=2,
        )

    digest = assessment_spec_digest(loaded, {"q1": None}, sha)
    assignment = SimpleNamespace(
        enrollment_id="e1",
        assessment_instance_id="inst1",
        attempt_number=1,
        content_version="0.1.0",
        source_sha256=sha,
        variant_ids_json={"q1": None},
        question_spec_sha256=digest,
    )
    resolved, verified_digest = verify_assignment_binding(
        assignment,
        enrollment_id="e1",
        assessment_instance_id="inst1",
        content_version="0.1.0",
        source_sha256=sha,
        questions=loaded,
        expected_attempt_number=1,
    )
    assert resolved == loaded
    assert digests_equal(verified_digest, digest)

    tampered = SimpleNamespace(**{**assignment.__dict__, "question_spec_sha256": "0" * 64})
    with pytest.raises(ValueError, match="failed verification"):
        verify_assignment_binding(
            tampered,
            enrollment_id="e1",
            assessment_instance_id="inst1",
            content_version="0.1.0",
            source_sha256=sha,
            questions=loaded,
            expected_attempt_number=1,
        )


def test_assessment_module_imports_stdlib_only_like_dockerfile_stage_1(tmp_path):
    courselab_dir = Path(__file__).resolve().parents[1] / "courselab"
    isolated_pkg = tmp_path / "courselab"
    isolated_pkg.mkdir()
    shutil.copy2(courselab_dir / "__init__.py", isolated_pkg / "__init__.py")
    shutil.copy2(courselab_dir / "assessment.py", isolated_pkg / "assessment.py")

    script = (
        "import sys; "
        "sys.path.insert(0, sys.argv[1]); "
        "import courselab.assessment as mod; "
        "assert mod.effective_protection({'assessment_protection': 'protected'}) == 'protected'"
    )
    proc = subprocess.run(
        [sys.executable, "-I", "-S", "-c", script, str(tmp_path)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, (
        f"Dockerfile stage-1 isolated import of courselab.assessment failed:\n"
        f"stdout={proc.stdout}\nstderr={proc.stderr}"
    )
