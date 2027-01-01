"""Wave 21D backend medium/low hardening regression tests."""

from __future__ import annotations

import copy
import importlib
import json
import logging
import shutil
import time
from fractions import Fraction
from pathlib import Path
from types import SimpleNamespace

import pytest
from fastapi.testclient import TestClient
from jsonschema import Draft202012Validator
from pydantic import ValidationError
from sqlalchemy import event, func, select, text
from sqlalchemy.exc import DisconnectionError, IntegrityError, OperationalError

import courselab.db as db_module
from courselab.assessment import utc_datetime
from courselab.bench import BenchLibrary
from courselab.bench.engine import ActionRejected, check_parameters
from courselab.config import Settings
from courselab.content import ContentInvalid, ContentRepository
from courselab.db import (
    AssessmentInstance,
    AssessmentPlan,
    Base,
    Enrollment,
    GradedAssessmentAssignment,
    database,
    database_from_settings,
)
from courselab.grading import NUMBER, grade
from courselab.main import create_app
from courselab.schemas import AttemptRequest, ReviewedAttemptResponse
from courselab.units import parse_unit
from tests._helpers import bump_mtime
from tests.test_assessment_api import _configure_graded_homework
from tests.test_assessment_protection import (
    _close_app,
    guest_client,
    make_app,
    registered_client,
    set_course_protection,
)

REPO_ROOT = Path(__file__).resolve().parents[2]


# ---------------------------------------------------------------------------
# 1. GET /api/v1/notes resilience across retired / invalid enrolled courses
# ---------------------------------------------------------------------------


def test_notes_endpoint_skips_missing_and_invalid_enrolled_courses(
    enrolled, app, content_root, caplog
):
    courses_dir = content_root / "courses"
    for clone_id in ("retired-course", "corrupt-course"):
        dst = courses_dir / clone_id
        shutil.copytree(courses_dir / "test-course", dst)
        manifest_path = dst / "course.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        manifest["id"] = clone_id
        manifest["title"] = f"Course {clone_id}"
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
        for bank_name in ("practice.json", "retrieval-cards.json"):
            bank_path = dst / "question-banks" / bank_name
            bank = json.loads(bank_path.read_text(encoding="utf-8"))
            bank["course_id"] = clone_id
            bank_path.write_text(json.dumps(bank), encoding="utf-8")
        assert enrolled.post("/api/v1/enrollments", json={"course_id": clone_id}).status_code == 201

    assert (
        enrolled.put(
            "/api/v1/notes/test-course/lesson-one",
            json={"body": "Active course private note sentinel"},
        ).status_code
        == 200
    )
    assert (
        enrolled.put(
            "/api/v1/notes/retired-course/lesson-one",
            json={"body": "Retired course secret body"},
        ).status_code
        == 200
    )
    assert (
        enrolled.put(
            "/api/v1/notes/corrupt-course/lesson-one",
            json={"body": "Corrupt course secret body"},
        ).status_code
        == 200
    )

    shutil.rmtree(courses_dir / "retired-course")
    corrupt_manifest = courses_dir / "corrupt-course" / "course.json"
    corrupt_manifest.write_text("{not valid json", encoding="utf-8")
    bump_mtime(corrupt_manifest)

    with caplog.at_level(logging.WARNING, logger="courselab.learner_state"):
        response = enrolled.get("/api/v1/notes")

    assert response.status_code == 200
    payload = response.json()
    assert payload["total"] == 1
    assert [item["course_id"] for item in payload["items"]] == ["test-course"]
    assert payload["items"][0]["course_title"] == "Fixture"
    assert payload["items"][0]["lesson_title"] == "Experiment"
    assert payload["items"][0]["body"] == "Active course private note sentinel"

    log_text = "\n".join(record.getMessage() for record in caplog.records)
    assert 'endpoint=notebook_notes course_id="retired-course"' in log_text
    assert (
        'endpoint=notebook_notes course_id="corrupt-course" detail="Course manifest is invalid JSON"'
        in log_text
    )
    assert "secret body" not in log_text

    # Single-course explicit filter still works for valid courses and fails closed for retired/corrupt ones.
    assert enrolled.get("/api/v1/notes?course_id=test-course").status_code == 200
    caplog.clear()
    with caplog.at_level(logging.WARNING, logger="courselab.learner_state"):
        retired_filtered = enrolled.get("/api/v1/notes?course_id=retired-course")
    assert retired_filtered.status_code == 404
    filtered_log_text = "\n".join(record.getMessage() for record in caplog.records)
    assert (
        'Enrolled course has missing content package: endpoint=notebook_notes course_id="retired-course"'
        in filtered_log_text
    )

    caplog.clear()
    with caplog.at_level(logging.ERROR, logger="courselab.learner_state"):
        corrupt_filtered = enrolled.get("/api/v1/notes?course_id=corrupt-course")
    assert corrupt_filtered.status_code == 503
    corrupt_log_text = "\n".join(record.getMessage() for record in caplog.records)
    assert (
        'Enrolled course has invalid content package: endpoint=notebook_notes course_id="corrupt-course" detail="Course manifest is invalid JSON"'
        in corrupt_log_text
    )
    assert "secret body" not in corrupt_log_text

    # Unenrolled course filter returns 403 before touching content files or logging content errors.
    caplog.clear()
    with caplog.at_level(logging.WARNING, logger="courselab.learner_state"):
        unenrolled_filtered = enrolled.get("/api/v1/notes?course_id=not-enrolled-course")
    assert unenrolled_filtered.status_code == 403
    assert caplog.records == []


def test_notes_endpoint_uses_manifest_only_metadata_and_handles_stale_course_filter(
    enrolled, app, content_root, monkeypatch
):
    assert (
        enrolled.put(
            "/api/v1/notes/test-course/lesson-one",
            json={"body": "Manifest-only metadata resilience note"},
        ).status_code
        == 200
    )

    # Corrupt practice.json while keeping course.json valid: GET /api/v1/notes must still work
    # without reading practice.json or retrieval-cards.json or touching _question_cache.
    practice_path = content_root / "courses" / "test-course" / "question-banks" / "practice.json"
    practice_path.write_text("{corrupt practice bank", encoding="utf-8")
    bump_mtime(practice_path)

    content = app.state.content
    content._question_cache.clear()
    read_files: list[str] = []
    real_read = content._read

    def tracking_read(course_id, relative):
        read_files.append(relative)
        return real_read(course_id, relative)

    monkeypatch.setattr(content, "_read", tracking_read)

    unfiltered = enrolled.get("/api/v1/notes")
    assert unfiltered.status_code == 200
    assert unfiltered.json()["total"] == 1
    assert unfiltered.json()["items"][0]["body"] == "Manifest-only metadata resilience note"
    assert unfiltered.json()["items"][0]["course_title"] == "Fixture"
    assert unfiltered.json()["items"][0]["lesson_title"] == "Experiment"
    assert not any("practice.json" in name or "retrieval-cards.json" in name for name in read_files)
    assert len(content._question_cache) == 0

    # Filtered request also succeeds without touching practice.json/retrieval-cards.json.
    read_files.clear()
    filtered = enrolled.get("/api/v1/notes?course_id=test-course")
    assert filtered.status_code == 200
    assert filtered.json()["total"] == 1
    assert not any("practice.json" in name or "retrieval-cards.json" in name for name in read_files)

    # Bumping course.json version makes the enrollment stale -> explicit ?course_id= returns 409.
    manifest_path = content_root / "courses" / "test-course" / "course.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["version"] = "0.2.0"
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    bump_mtime(manifest_path)

    stale_filtered = enrolled.get("/api/v1/notes?course_id=test-course")
    assert stale_filtered.status_code == 409
    # Unfiltered notes omits stale-version enrollments cleanly.
    stale_unfiltered = enrolled.get("/api/v1/notes")
    assert stale_unfiltered.status_code == 200
    assert stale_unfiltered.json()["total"] == 0


# ---------------------------------------------------------------------------
# 2. AttemptRequest int vs float preservation & significant figures
# ---------------------------------------------------------------------------


def test_attempt_request_preserves_int_vs_float_for_significant_figures(enrolled, content_root):
    req_int = AttemptRequest(response=80, unit="μmol/min")
    req_float = AttemptRequest(response=80.0, unit="μmol/min")
    assert type(req_int.response) is int
    assert type(req_float.response) is float

    for invalid_bool in (True, False):
        with pytest.raises(ValidationError):
            AttemptRequest(response=invalid_bool)

    one_sig_item = {
        "type": "numeric",
        "points": 1,
        "solution_spec": {
            "answer": 80,
            "unit": "μmol/min",
            "tolerance": 1.0,
            "unit_required": True,
            "significant_figures": 1,
        },
        "feedback": {"hint": "Use one significant figure."},
    }
    three_sig_item = {
        **one_sig_item,
        "solution_spec": {**one_sig_item["solution_spec"], "significant_figures": 3},
    }

    assert grade(one_sig_item, req_int).correct is True
    assert grade(one_sig_item, req_float).feedback.diagnosis == "significant_figures_mistake"
    assert grade(three_sig_item, req_float).correct is True
    assert grade(three_sig_item, req_int).feedback.diagnosis == "significant_figures_mistake"

    # End-to-end JSON payload over FastAPI preserves int (1 sig fig) vs float (3 sig figs).
    bank_path = content_root / "courses" / "test-course" / "question-banks" / "practice.json"
    bank = json.loads(bank_path.read_text(encoding="utf-8"))
    numeric_q = next(q for q in bank["questions"] if q["id"] == "numeric")
    numeric_q["solution_spec"]["significant_figures"] = 1
    bank_path.write_text(json.dumps(bank), encoding="utf-8")
    bump_mtime(bank_path)

    int_resp = enrolled.post(
        "/api/v1/courses/test-course/questions/numeric/attempts",
        content=b'{"response": 80, "unit": "\\u03bcmol/min"}',
        headers={"Content-Type": "application/json"},
    )
    assert int_resp.status_code == 201
    assert int_resp.json()["result"]["correct"] is True

    float_resp = enrolled.post(
        "/api/v1/courses/test-course/questions/numeric/attempts",
        content=b'{"response": 80.0, "unit": "\\u03bcmol/min"}',
        headers={"Content-Type": "application/json"},
    )
    assert float_resp.status_code == 201
    assert float_resp.json()["result"]["correct"] is False
    assert float_resp.json()["result"]["feedback"]["diagnosis"] == "significant_figures_mistake"


def test_strict_int_and_oversized_400_digit_integers_return_422_never_overflow_500(
    enrolled, tmp_path
):
    huge_digits = "9" * 400
    huge_int = int(huge_digits)
    edge_overflow_int = (1 << 1024) - 1

    # ReviewedAttemptResponse preserves StrictInt vs float and rejects booleans and huge ints.
    rev_int = ReviewedAttemptResponse.model_validate_json('{"response": 80}')
    rev_float = ReviewedAttemptResponse.model_validate_json('{"response": 80.0}')
    assert type(rev_int.response) is int
    assert type(rev_float.response) is float
    for bad in (True, False, huge_int, -huge_int, edge_overflow_int):
        with pytest.raises(ValidationError):
            ReviewedAttemptResponse(response=bad)
    with pytest.raises(ValidationError, match="finite"):
        ReviewedAttemptResponse.model_validate_json(f'{{"response": {huge_digits}}}')

    # AttemptRequest rejects 400-digit and 1024-bit IEEE-754 overflow integers with ValidationError (422).
    for bad in (huge_int, -huge_int, edge_overflow_int):
        with pytest.raises(ValidationError, match="finite"):
            AttemptRequest(response=bad)
    attempt_422 = enrolled.post(
        "/api/v1/courses/test-course/questions/numeric/attempts",
        content=f'{{"response": {huge_digits}, "unit": "\\u03bcmol/min"}}'.encode(),
        headers={"Content-Type": "application/json"},
    )
    assert attempt_422.status_code == 422

    # Bench check_parameters and /api/v1/bench/protocols/.../replay reject 400-digit integers with 422.
    bench_content = REPO_ROOT / "content"
    bench_lib = BenchLibrary(bench_content)
    pipette = bench_lib.get("micropipette-gravimetric-verification")
    assert pipette is not None
    spec = pipette.action_specs["set_volume"]
    for bad in (huge_int, -huge_int, edge_overflow_int):
        with pytest.raises(ActionRejected, match="finite"):
            check_parameters(spec, {"volume_ul": bad})

    bench_app = create_app(
        Settings(
            database_url=f"sqlite:///{tmp_path}/bench-overflow.db",
            content_root=bench_content,
            cookie_secure=False,
            rate_limit=1000,
            auth_rate_limit=1000,
        )
    )
    Base.metadata.create_all(bench_app.state.engine)
    try:
        with TestClient(bench_app, headers={"Origin": "http://localhost:8080"}) as bench_client:
            replay_resp = bench_client.post(
                "/api/v1/bench/protocols/micropipette-gravimetric-verification/replay",
                content=(
                    '{"seed": 1, "mode": "practice", "actions": ['
                    f'{{"name": "set_volume", "params": {{"volume_ul": {huge_digits}}}}}'
                    "]}"
                ).encode(),
                headers={"Content-Type": "application/json"},
            )
            assert replay_resp.status_code == 422
            assert replay_resp.json()["rejected_index"] == 0
    finally:
        bench_app.state.engine.dispose()


# ---------------------------------------------------------------------------
# 3. PublicResponseField.unit_required population
# ---------------------------------------------------------------------------


def test_public_response_field_exposes_unit_required_for_numeric_fields_with_units(
    enrolled, content_root
):
    repository = ContentRepository(content_root)
    question = {
        "id": "data-mixed-units",
        "type": "data_interpretation",
        "prompt": "Compute all three summaries and select the evidence-bounded claim.",
        "points": 4,
        "visibility": "public-practice-authoring",
        "objective_ids": ["data-objective"],
        "response_fields": [
            {
                "id": "req_unit",
                "type": "numeric",
                "prompt": "Compute concentration with mandatory unit.",
                "unit": "μM",
                "points": 1,
                "significant_figures": 2,
            },
            {
                "id": "opt_unit",
                "type": "numeric",
                "prompt": "Compute concentration with optional unit.",
                "unit": "μM",
                "points": 1,
            },
            {
                "id": "unitless",
                "type": "numeric",
                "prompt": "Compute dimensionless ratio without unit.",
                "unit": "",
                "points": 1,
            },
            {
                "id": "claim",
                "type": "single_choice",
                "prompt": "Choose the supported interpretation.",
                "options": ["Supported claim", "Unsupported claim"],
                "points": 1,
            },
        ],
        "solution_spec": {
            "field_specs": [
                {
                    "id": "req_unit",
                    "type": "numeric",
                    "answer": 4.0,
                    "unit": "μM",
                    "tolerance": 0.1,
                    "unit_required": True,
                    "significant_figures": 2,
                    "dimensions": {"length": -3, "amount": 1},
                },
                {
                    "id": "opt_unit",
                    "type": "numeric",
                    "answer": 2.0,
                    "unit": "μM",
                    "tolerance": 0.1,
                    "unit_required": False,
                    "significant_figures": None,
                    "dimensions": {"length": -3, "amount": 1},
                },
                {
                    "id": "unitless",
                    "type": "numeric",
                    "answer": 1.5,
                    "unit": "",
                    "tolerance": 0.05,
                    "unit_required": False,
                    "significant_figures": None,
                    "dimensions": None,
                },
                {"id": "claim", "type": "single_choice", "answer": 0},
            ]
        },
        "feedback": {"hint": "Check units.", "solution": "PRIVATE_SENTINEL"},
    }

    public = repository.public_question(question)
    by_id = {field.id: field for field in public.response_fields}
    assert by_id["req_unit"].unit_required is True
    assert by_id["opt_unit"].unit_required is False
    assert by_id["unitless"].unit_required is None
    assert by_id["claim"].unit_required is None
    assert "PRIVATE_SENTINEL" not in public.model_dump_json()

    # Also verify over the lesson API using conftest's fixture `data` question.
    lesson = enrolled.get("/api/v1/courses/test-course/lessons/lesson-one").json()
    data_q = next(q for q in lesson["questions"] if q["id"] == "data")
    fields_by_id = {field["id"]: field for field in data_q["response_fields"]}
    assert fields_by_id["difference"]["unit_required"] is True
    assert fields_by_id["interpretation"]["unit_required"] is None


# ---------------------------------------------------------------------------
# 4. units.py "uT" alias & grading.py inline superscripts / dot / 1/μs
# ---------------------------------------------------------------------------


def test_units_accepts_ascii_uT_alias_for_microtesla():
    assert parse_unit("uT") == parse_unit("μT")
    assert parse_unit("uT").scale == Fraction(1, 1_000_000)

    item = {
        "type": "numeric",
        "points": 1,
        "solution_spec": {
            "answer": 0.4,
            "unit": "μT",
            "tolerance": 0.01,
            "unit_required": True,
        },
        "feedback": {"hint": "Use B0 = E0 / c."},
    }
    assert grade(item, AttemptRequest(response="0.4 uT")).correct is True
    assert grade(item, AttemptRequest(response="0.4", unit="uT")).correct is True
    assert grade(item, AttemptRequest(response="400 nT")).correct is True


@pytest.mark.parametrize(
    ("authored_unit", "answer", "response"),
    [
        ("m^4", 5, "5 m⁴"),
        ("m^5", 5, "5 m⁵"),
        ("s^-6", 5, "5 s⁻⁶"),
        ("m^7", 5, "5 m⁷"),
        ("m^8", 5, "5 m⁸"),
        ("m^9", 5, "5 m⁹"),
        ("1", 5, "5 m⁰"),
        ("s^2", 5, "5 s⁺²"),
        ("N", 2, "2 kg⋅m/s²"),
        ("kHz", 2000, "2 1/μs"),
        ("kHz", 2000, "2 1/µs"),
        ("A/V", 0.5, "0.5 1/Ω"),
    ],
)
def test_inline_unit_regex_supports_superscripts_dot_operator_and_reciprocal_greek(
    authored_unit, answer, response
):
    item = {
        "type": "numeric",
        "points": 1,
        "solution_spec": {
            "answer": answer,
            "unit": authored_unit,
            "tolerance": 0,
            "unit_required": True,
        },
        "feedback": {"hint": "Check unit formatting."},
    }
    result = grade(item, AttemptRequest(response=response))
    assert result.correct is True, f"Failed for {response!r} -> {result.feedback.diagnosis}"


def test_inline_unit_regex_still_rejects_division_by_zero():
    item = {
        "type": "numeric",
        "points": 1,
        "solution_spec": {"answer": 1, "unit": "1/s", "tolerance": 0, "unit_required": True},
        "feedback": {"hint": "Check units."},
    }
    result = grade(item, AttemptRequest(response="1/0"))
    assert result.correct is False
    assert result.feedback.diagnosis == "malformed_response"


def test_number_regex_stays_linear_on_long_non_matching_digits():
    for length in (256, 2000):
        non_matching = "1" * length + "!"
        started = time.perf_counter()
        match = NUMBER.match(non_matching)
        elapsed_ms = (time.perf_counter() - started) * 1000.0
        assert match is None
        assert elapsed_ms < 50.0, f"NUMBER regex took {elapsed_ms:.2f}ms for {length} digits"


# ---------------------------------------------------------------------------
# 5. _linked_markdown exclamation link labels & image preservation
# ---------------------------------------------------------------------------


def test_linked_markdown_rewrites_exclamation_links_and_preserves_images(content_root):
    course_dir = content_root / "courses" / "test-course"
    (course_dir / "modules" / "02-lesson.md").write_text("# Lesson Two\n\nContent.", encoding="utf-8")
    (course_dir / "labs").mkdir(exist_ok=True)
    (course_dir / "labs" / "data.csv").write_text("x,y\n1,2\n", encoding="utf-8")

    manifest_path = course_dir / "course.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["modules"][0]["lessons"].append(
        {
            "id": "lesson-two",
            "title": "Lesson Two",
            "reading": "modules/02-lesson.md",
            "objectives": ["objective"],
            "question_ids": [],
            "card_ids": [],
            "worked_example": "Example text for lesson two.",
        }
    )
    manifest["learner_resources"] = ["labs/data.csv"]
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    bump_mtime(manifest_path)

    repository = ContentRepository(content_root)
    source = (
        "Interval [0, 1) precedes ![alt](foo.md) and ![alt2](02-lesson.md).\n"
        "See [Read this!](02-lesson.md) and [Dataset!](../labs/data.csv).\n"
        "Malformed [cross-line](02-lesson.md\nnext line) and [nested](foo(02-lesson.md))."
    )
    rewritten = repository._linked_markdown("test-course", "modules/one.md", source)

    assert "[Read this!](#/course/test-course/lesson/lesson-two)" in rewritten
    assert "[Dataset!](/api/v1/courses/test-course/resources/labs/data.csv)" in rewritten
    assert "![alt](foo.md)" in rewritten
    assert "![alt2](02-lesson.md)" in rewritten
    assert "Interval [0, 1)" in rewritten
    assert "[cross-line](02-lesson.md\nnext line)" in rewritten
    assert "[nested](foo(02-lesson.md))" in rewritten


# ---------------------------------------------------------------------------
# 6. ensure_assessment_plan savepoint recovery on concurrent IntegrityError
# ---------------------------------------------------------------------------


def test_ensure_assessment_plan_recovers_from_concurrent_integrity_error(
    app, guest, monkeypatch, caplog
):
    assert guest.post("/api/v1/enrollments", json={"course_id": "test-course"}).status_code == 201

    with app.state.sessions() as db:
        enrollment = db.scalar(select(Enrollment).where(Enrollment.course_id == "test-course"))
        assert enrollment is not None
        manifest = app.state.content.manifest("test-course")
        winning_plan = db.scalar(
            select(AssessmentPlan).where(
                AssessmentPlan.enrollment_id == enrollment.id,
                AssessmentPlan.content_version == enrollment.content_version,
            )
        )
        assert winning_plan is not None

        # Simulate a concurrent race: the initial pre-insert check sees None,
        # so ensure_assessment_plan attempts to insert a duplicate AssessmentPlan
        # inside its savepoint, hits IntegrityError, rolls back the savepoint,
        # and returns the already-committed winning row.
        real_scalar = db.scalar
        calls = 0

        def racing_scalar(statement, *args, **kwargs):
            nonlocal calls
            calls += 1
            if calls == 1:
                return None
            return real_scalar(statement, *args, **kwargs)

        monkeypatch.setattr(db, "scalar", racing_scalar)
        with caplog.at_level(logging.INFO, logger="courselab.assessment_plans"):
            recovered = app.state.assessment_plans.ensure_assessment_plan(db, enrollment, manifest)
        assert recovered.id == winning_plan.id
        assert calls >= 2
        # Outer session remains clean and usable after savepoint rollback.
        assert db.execute(select(1)).scalar_one() == 1
        messages = "\n".join(record.getMessage() for record in caplog.records)
        assert (
            'assessment_plan_conflict_recovered course_id="test-course" content_version="0.1.0"'
            in messages
        )
        assert enrollment.id not in messages
        assert enrollment.user_id not in messages


def test_ensure_assessment_plan_reraises_unrelated_integrity_error(
    app, guest, monkeypatch, caplog
):
    assert guest.post("/api/v1/enrollments", json={"course_id": "test-course"}).status_code == 201

    with app.state.sessions() as db:
        enrollment = db.scalar(select(Enrollment).where(Enrollment.course_id == "test-course"))
        assert enrollment is not None
        manifest = app.state.content.manifest("test-course")

        # Simulate both lookup returning None AND flush raising IntegrityError (no winning row).
        monkeypatch.setattr(db, "scalar", lambda *args, **kwargs: None)
        with (
            caplog.at_level(logging.WARNING, logger="courselab.assessment_plans"),
            pytest.raises(IntegrityError),
        ):
            app.state.assessment_plans.ensure_assessment_plan(db, enrollment, manifest)
        messages = "\n".join(record.getMessage() for record in caplog.records)
        assert (
            'assessment_plan_integrity_error course_id="test-course" content_version="0.1.0"'
            in messages
        )
        assert enrollment.id not in messages
        assert enrollment.user_id not in messages


# ---------------------------------------------------------------------------
# 7. DB pooling & SQLite WAL / busy_timeout configuration
# ---------------------------------------------------------------------------


def test_database_configures_sqlite_wal_and_postgres_pooling(tmp_path, monkeypatch):
    # File-backed SQLite enables foreign_keys, WAL mode, and busy_timeout=5000.
    file_engine, _ = database(f"sqlite:///{tmp_path}/wal-check.db")
    try:
        with file_engine.connect() as conn:
            assert conn.execute(text("PRAGMA foreign_keys")).scalar() == 1
            assert conn.execute(text("PRAGMA journal_mode")).scalar().lower() == "wal"
            assert conn.execute(text("PRAGMA busy_timeout")).scalar() == 5000
    finally:
        file_engine.dispose()

    # In-memory SQLite enables foreign_keys without attempting disk WAL mode.
    mem_engine, _ = database("sqlite:///:memory:")
    try:
        with mem_engine.connect() as conn:
            assert conn.execute(text("PRAGMA foreign_keys")).scalar() == 1
            assert conn.execute(text("PRAGMA journal_mode")).scalar().lower() == "memory"
    finally:
        mem_engine.dispose()

    # Non-SQLite engines configure QueuePool sizing, pre-ping, recycle, pool_timeout, and libpq connect_args.
    captured: list[tuple[str, dict]] = []
    real_create_engine = db_module.create_engine

    class _StubEngine:
        def dispose(self):
            return None

    def recording_create_engine(url, *args, **kwargs):
        captured.append((url, dict(kwargs)))
        if "+pg8000://" in str(url):
            return _StubEngine()
        return real_create_engine(url, *args, **kwargs)

    monkeypatch.setattr(db_module, "create_engine", recording_create_engine)

    sqlite_engine, _ = database(f"sqlite:///{tmp_path}/sqlite-args.db", connect_timeout=7)
    try:
        assert captured[-1][1]["connect_args"] == {"check_same_thread": False}
        assert "pool_timeout" not in captured[-1][1]
        assert not event.contains(sqlite_engine, "checkout", db_module._postgres_checkout_ping)
    finally:
        sqlite_engine.dispose()

    pg_engine, _ = database(
        "postgresql+psycopg://localhost/courselab",
        pool_size=12,
        max_overflow=24,
        pool_recycle=900,
        pool_timeout=4,
        connect_timeout=3,
    )
    try:
        assert captured[-1][1]["pool_pre_ping"] is False
        assert pg_engine.pool._pre_ping is False
        assert event.contains(pg_engine, "checkout", db_module._postgres_checkout_ping)
        assert pg_engine.pool._recycle == 900
        assert pg_engine.pool.size() == 12
        assert pg_engine.pool._max_overflow == 24
        assert pg_engine.pool._timeout == 4
        assert captured[-1][1]["pool_timeout"] == 4
        assert captured[-1][1]["connect_args"] == {
            "connect_timeout": 3,
            "tcp_user_timeout": 3000,
            "keepalives": 1,
            "keepalives_idle": 30,
            "keepalives_interval": 10,
            "keepalives_count": 3,
            "options": "-c statement_timeout=30000",
        }
    finally:
        pg_engine.dispose()

    # URL ?connect_timeout=15 takes precedence without clobbering other libpq defaults.
    pg_url_timeout, _ = database(
        "postgresql+psycopg://localhost/courselab?connect_timeout=15",
        connect_timeout=3,
    )
    try:
        connect_args = captured[-1][1]["connect_args"]
        assert "connect_timeout" not in connect_args
        assert connect_args["tcp_user_timeout"] == 3000
        assert connect_args["keepalives"] == 1
        assert connect_args["options"] == "-c statement_timeout=30000"
    finally:
        pg_url_timeout.dispose()

    # URL ?options=-c search_path=public is preserved alongside baseline statement_timeout.
    pg_url_opts, _ = database(
        "postgresql+psycopg://localhost/courselab?options=-c%20search_path=public",
        connect_timeout=5,
    )
    try:
        assert (
            captured[-1][1]["connect_args"]["options"]
            == "-c search_path=public -c statement_timeout=30000"
        )
    finally:
        pg_url_opts.dispose()

    # Repeated ?options=... query parameters are joined and preserved.
    pg_url_multi_opts, _ = database(
        "postgresql+psycopg://localhost/courselab?options=-c%20search_path=public&options=-c%20work_mem=4MB",
        connect_timeout=5,
    )
    try:
        assert (
            captured[-1][1]["connect_args"]["options"]
            == "-c search_path=public -c work_mem=4MB -c statement_timeout=30000"
        )
    finally:
        pg_url_multi_opts.dispose()

    # Repeated ?options=... containing statement_timeout still flattens the tuple to a single string.
    pg_url_multi_opts_stmt_timeout, _ = database(
        "postgresql+psycopg://localhost/courselab?options=-c%20search_path=public&options=-c%20statement_timeout=9000",
        connect_timeout=5,
    )
    try:
        assert (
            captured[-1][1]["connect_args"]["options"]
            == "-c search_path=public -c statement_timeout=9000"
        )
    finally:
        pg_url_multi_opts_stmt_timeout.dispose()

    # Explicit empty ?options= acts as a PgBouncer opt-out without injecting statement_timeout.
    pg_url_empty_opt, _ = database(
        "postgresql+psycopg://localhost/courselab?options=",
        connect_timeout=5,
    )
    try:
        assert "options" not in captured[-1][1]["connect_args"]
        assert captured[-1][1]["connect_args"]["connect_timeout"] == 5
    finally:
        pg_url_empty_opt.dispose()

    # Repeated empty ?options=&options= (and whitespace-only tuple) flattens to "" without injecting statement_timeout.
    for empty_tuple_url in (
        "postgresql+psycopg://localhost/courselab?options=&options=",
        "postgresql+psycopg://localhost/courselab?options=%20&options=%20",
    ):
        pg_url_empty_tuple, _ = database(empty_tuple_url, connect_timeout=5)
        try:
            assert captured[-1][1]["connect_args"]["options"] == ""
        finally:
            pg_url_empty_tuple.dispose()

    # Explicit statement_timeout in URL ?options=... is left untouched.
    pg_url_stmt_timeout, _ = database(
        "postgresql+psycopg://localhost/courselab?options=-c%20statement_timeout=9000",
        connect_timeout=5,
    )
    try:
        assert "options" not in captured[-1][1]["connect_args"]
        assert captured[-1][1]["connect_args"]["connect_timeout"] == 5
    finally:
        pg_url_stmt_timeout.dispose()

    # When every libpq option is already specified in URL query, connect_args is omitted entirely.
    pg_all_in_url, _ = database(
        "postgresql+psycopg://localhost/courselab"
        "?connect_timeout=15&tcp_user_timeout=15000&keepalives=0"
        "&keepalives_idle=10&keepalives_interval=5&keepalives_count=2"
        "&options=-c%20statement_timeout=9000",
        connect_timeout=5,
    )
    try:
        assert "connect_args" not in captured[-1][1]
    finally:
        pg_all_in_url.dispose()

    # Non-libpq PostgreSQL drivers (e.g., pg8000) keep pool_pre_ping=True and omit libpq connect_args.
    pg8000_engine, _ = database(
        "postgresql+pg8000://localhost/courselab",
        pool_size=6,
        max_overflow=10,
        pool_recycle=600,
        pool_timeout=4,
        connect_timeout=3,
    )
    try:
        assert "connect_args" not in captured[-1][1]
        assert captured[-1][1]["pool_pre_ping"] is True
        assert captured[-1][1]["pool_size"] == 6
        assert captured[-1][1]["max_overflow"] == 10
        assert captured[-1][1]["pool_recycle"] == 600
        assert captured[-1][1]["pool_timeout"] == 4
    finally:
        pg8000_engine.dispose()


def test_postgres_checkout_ping_sets_local_timeout_and_wraps_errors():
    class _FakeCursor:
        def __init__(self, events: list[str], *, fail_on: str | None = None):
            self._events = events
            self._fail_on = fail_on

        def execute(self, sql: str):
            self._events.append(f"exec:{sql}")
            if self._fail_on is not None and sql == self._fail_on:
                raise RuntimeError("socket timeout during pre-ping")

        def close(self):
            self._events.append("cursor.close")

    class _FakeDbapiConnection:
        def __init__(
            self,
            *,
            autocommit: bool = False,
            fail_on: str | None = None,
            rollback_fails: bool = False,
        ):
            self.autocommit = autocommit
            self.events: list[str] = []
            self._fail_on = fail_on
            self._rollback_fails = rollback_fails

        def cursor(self):
            return _FakeCursor(self.events, fail_on=self._fail_on)

        def rollback(self):
            self.events.append("conn.rollback")
            if self._rollback_fails:
                raise RuntimeError("rollback failed on dead socket")

    # Standard transactional connection (autocommit=False): SET LOCAL + SELECT 1 + conn.rollback().
    conn_tx = _FakeDbapiConnection(autocommit=False)
    db_module._postgres_checkout_ping(conn_tx, None, None)
    assert conn_tx.events == [
        "exec:SET LOCAL statement_timeout = '1500ms'",
        "exec:SELECT 1",
        "conn.rollback",
        "cursor.close",
    ]

    # Autocommit connection (autocommit=True): explicit BEGIN / SET LOCAL / SELECT 1 / ROLLBACK.
    conn_auto = _FakeDbapiConnection(autocommit=True)
    db_module._postgres_checkout_ping(conn_auto, None, None)
    assert conn_auto.events == [
        "exec:BEGIN",
        "exec:SET LOCAL statement_timeout = '1500ms'",
        "exec:SELECT 1",
        "exec:ROLLBACK",
        "cursor.close",
    ]

    # Cursor error raises DisconnectionError so SQLAlchemy invalidates the stale connection,
    # attempts rollback (even if rollback also fails), and always closes the cursor.
    for autocommit in (False, True):
        broken_conn = _FakeDbapiConnection(
            autocommit=autocommit, fail_on="SELECT 1", rollback_fails=True
        )
        with pytest.raises(DisconnectionError, match="PostgreSQL checkout pre-ping failed"):
            db_module._postgres_checkout_ping(broken_conn, None, None)
        assert "conn.rollback" in broken_conn.events
        assert broken_conn.events[-1] == "cursor.close"


def test_settings_db_pool_environment_overrides_and_bounds(monkeypatch, content_root):
    monkeypatch.setenv("DATABASE_URL", "sqlite:///:memory:")
    for key in (
        "DB_POOL_SIZE",
        "DB_MAX_OVERFLOW",
        "DB_POOL_RECYCLE",
        "DB_POOL_TIMEOUT",
        "DB_CONNECT_TIMEOUT",
    ):
        monkeypatch.delenv(key, raising=False)
    defaults = Settings.from_environment()
    assert (
        defaults.db_pool_size,
        defaults.db_max_overflow,
        defaults.db_pool_recycle,
        defaults.db_pool_timeout,
        defaults.db_connect_timeout,
    ) == (10, 20, 1800, 5, 5)

    monkeypatch.setenv("DB_POOL_SIZE", "8")
    monkeypatch.setenv("DB_MAX_OVERFLOW", "0")
    monkeypatch.setenv("DB_POOL_RECYCLE", "600")
    monkeypatch.setenv("DB_POOL_TIMEOUT", "3")
    monkeypatch.setenv("DB_CONNECT_TIMEOUT", "4")
    configured = Settings.from_environment()
    assert (
        configured.db_pool_size,
        configured.db_max_overflow,
        configured.db_pool_recycle,
        configured.db_pool_timeout,
        configured.db_connect_timeout,
    ) == (8, 0, 600, 3, 4)

    # Verify create_app(app_settings) and database_from_settings(app_settings) both forward
    # all 5 pool/timeout kwargs via a single db_module.database spy.
    forwarded_calls: list[tuple[str, dict]] = []
    real_db_database = db_module.database

    def spy_db_database(url, **kwargs):
        forwarded_calls.append((url, dict(kwargs)))
        return real_db_database(url, **kwargs)

    monkeypatch.setattr(db_module, "database", spy_db_database)
    app_settings = Settings(
        database_url="sqlite:///:memory:",
        content_root=content_root,
        db_pool_size=8,
        db_max_overflow=0,
        db_pool_recycle=600,
        db_pool_timeout=3,
        db_connect_timeout=4,
    )
    expected_call = (
        "sqlite:///:memory:",
        {
            "pool_size": 8,
            "max_overflow": 0,
            "pool_recycle": 600,
            "pool_timeout": 3,
            "connect_timeout": 4,
        },
    )
    created_app = create_app(app_settings)
    try:
        assert forwarded_calls == [expected_call]
    finally:
        created_app.state.engine.dispose()

    forwarded_calls.clear()
    helper_engine, _ = database_from_settings(app_settings)
    try:
        assert forwarded_calls == [expected_call]
    finally:
        helper_engine.dispose()

    for env_name, bad_val in (
        ("DB_POOL_SIZE", "0"),
        ("DB_POOL_SIZE", "-5"),
        ("DB_POOL_SIZE", "201"),
        ("DB_MAX_OVERFLOW", "-1"),
        ("DB_MAX_OVERFLOW", "201"),
        ("DB_POOL_RECYCLE", "0"),
        ("DB_POOL_RECYCLE", "86401"),
        ("DB_POOL_TIMEOUT", "0"),
        ("DB_POOL_TIMEOUT", "301"),
        ("DB_CONNECT_TIMEOUT", "0"),
        ("DB_CONNECT_TIMEOUT", "301"),
        ("DB_CONNECT_TIMEOUT", "abc"),
    ):
        monkeypatch.setenv("DB_POOL_SIZE", "10")
        monkeypatch.setenv("DB_MAX_OVERFLOW", "20")
        monkeypatch.setenv("DB_POOL_RECYCLE", "1800")
        monkeypatch.setenv("DB_POOL_TIMEOUT", "5")
        monkeypatch.setenv("DB_CONNECT_TIMEOUT", "5")
        monkeypatch.setenv(env_name, bad_val)
        with pytest.raises(ValueError, match=env_name):
            Settings.from_environment()

    # Direct Settings(...) construction also enforces type (rejecting bool) and bounds.
    for field_name, bad_direct in (
        ("db_pool_size", True),
        ("db_pool_size", False),
        ("db_pool_size", 0),
        ("db_pool_size", 201),
        ("db_pool_size", "10"),
        ("db_max_overflow", True),
        ("db_max_overflow", -1),
        ("db_max_overflow", 201),
        ("db_pool_recycle", False),
        ("db_pool_recycle", 0),
        ("db_pool_recycle", 86401),
        ("db_pool_timeout", True),
        ("db_pool_timeout", 0),
        ("db_pool_timeout", 301),
        ("db_connect_timeout", False),
        ("db_connect_timeout", 0),
        ("db_connect_timeout", 301),
    ):
        with pytest.raises(ValueError, match=field_name):
            Settings(
                database_url="sqlite:///:memory:",
                content_root=content_root,
                **{field_name: bad_direct},
            )


# ---------------------------------------------------------------------------
# 8. ContentRepository cache ceiling & _manifest_readonly zero-deepcopy
# ---------------------------------------------------------------------------


def test_content_repository_cache_limit_and_readonly_manifest_skip_deepcopy(
    content_root, monkeypatch
):
    repository = ContentRepository(content_root)
    assert repository._MAX_QUESTION_CACHE_ENTRIES == 256

    # Warm manifest cache once.
    assert repository._manifest_readonly("test-course")["id"] == "test-course"

    deepcopy_calls = 0
    real_deepcopy = copy.deepcopy

    def counting_deepcopy(obj, memo=None):
        nonlocal deepcopy_calls
        deepcopy_calls += 1
        return real_deepcopy(obj, memo)

    monkeypatch.setattr("courselab.content.copy.deepcopy", counting_deepcopy)

    # Read-only internal helpers avoid deepcopy completely.
    assert repository._manifest_readonly("test-course")["title"] == "Fixture"
    manifest_meta = repository.course_manifest_metadata("test-course")
    assert manifest_meta.title == "Fixture"
    assert manifest_meta.lessons == (("lesson-one", "Experiment"),)
    summary = repository.course_summary_metadata("test-course")
    assert summary.title == "Fixture"
    rewritten = repository._linked_markdown("test-course", "modules/one.md", "Plain text")
    assert rewritten == "Plain text"
    assert deepcopy_calls == 0
    assert not hasattr(repository, "content_root")

    # Public manifest() still returns an isolated deep copy.
    public_manifest = repository.manifest("test-course")
    assert deepcopy_calls == 1
    public_manifest["title"] = "Mutated"
    assert repository._manifest_readonly("test-course")["title"] == "Fixture"


def test_course_manifest_metadata_caching_invalidation_snapshot_and_validation(content_root):
    repository = ContentRepository(content_root)

    first = repository.course_manifest_metadata("test-course")
    second = repository.course_manifest_metadata("test-course")
    assert first is second
    assert first.version == "0.1.0"
    assert first.title == "Fixture"
    assert first.lessons == (("lesson-one", "Experiment"),)

    # Editing course.json title and lesson title invalidates the stat-keyed cache.
    manifest_path = content_root / "courses" / "test-course" / "course.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["title"] = "Updated Fixture Title"
    manifest["modules"][0]["lessons"][0]["title"] = "Updated Experiment Title"
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    bump_mtime(manifest_path)

    updated = repository.course_manifest_metadata("test-course")
    assert updated is not first
    assert updated.title == "Updated Fixture Title"
    assert updated.lessons == (("lesson-one", "Updated Experiment Title"),)
    assert repository.course_manifest_metadata("test-course") is updated

    # package_snapshot mode bypasses _manifest_metadata_cache completely.
    snapshot_files = repository.package_files("test-course")
    snapshot_repo = ContentRepository(
        content_root, package_snapshot=("test-course", snapshot_files)
    )
    snap_meta = snapshot_repo.course_manifest_metadata("test-course")
    assert snap_meta == updated
    assert snapshot_repo._manifest_metadata_cache == {}

    # Malformed modules or lesson metadata raises ContentInvalid.
    for mutation in (
        lambda m: m.update({"modules": "not-a-list"}),
        lambda m: m["modules"][0]["lessons"][0].update({"title": 123}),
        lambda m: m["modules"][0]["lessons"][0].pop("id"),
        lambda m: m.update({"version": ""}),
    ):
        broken = copy.deepcopy(manifest)
        mutation(broken)
        manifest_path.write_text(json.dumps(broken), encoding="utf-8")
        bump_mtime(manifest_path)
        with pytest.raises(ContentInvalid):
            repository.course_manifest_metadata("test-course")


# ---------------------------------------------------------------------------
# 9. /api/v1/health returns 503 on DB outage or missing content_root
# ---------------------------------------------------------------------------


def test_health_endpoint_returns_503_on_database_outage_and_missing_content_root(
    app, client, tmp_path, monkeypatch, caplog
):
    ok = client.get("/api/v1/health")
    assert ok.status_code == 200
    assert ok.json()["status"] == "ok"

    # Simulate PostgreSQL dialect: health executes SET LOCAL statement_timeout inside a transaction.
    pg_statements: list[str] = []
    pg_tx_events: list[str] = []

    class _FakePgTx:
        def __enter__(self):
            pg_tx_events.append("begin")
            return self

        def __exit__(self, exc_type, exc, tb):
            pg_tx_events.append("end")
            return False

    class _FakePgSession:
        bind = SimpleNamespace(dialect=SimpleNamespace(name="postgresql"))

        def __enter__(self):
            return self

        def __exit__(self, exc_type, exc, tb):
            return False

        def in_transaction(self):
            return False

        def begin(self):
            return _FakePgTx()

        def begin_nested(self):
            raise AssertionError("begin_nested() must not be called when not in_transaction()")

        def execute(self, statement, *_args, **_kwargs):
            pg_statements.append(str(statement))
            return None

    monkeypatch.setattr(app.state, "sessions", lambda: _FakePgSession())
    pg_ok = client.get("/api/v1/health")
    assert pg_ok.status_code == 200
    assert pg_tx_events == ["begin", "end"]
    assert pg_statements[0] == "SET LOCAL statement_timeout = '1500ms'"
    assert "SELECT 1" in pg_statements[1]

    # Simulate PostgreSQL session already inside a transaction: health uses begin_nested()
    # and rolls back the savepoint so SET LOCAL does not leak into the outer transaction.
    nested_statements: list[str] = []
    nested_tx_events: list[str] = []

    class _FakePgNestedTx:
        def __enter__(self):
            nested_tx_events.append("begin_nested")
            return self

        def rollback(self):
            nested_tx_events.append("rollback_nested")

        def __exit__(self, exc_type, exc, tb):
            nested_tx_events.append("end_nested")
            return False

    class _FakePgActiveTxSession:
        bind = SimpleNamespace(dialect=SimpleNamespace(name="postgresql"))

        def __enter__(self):
            return self

        def __exit__(self, exc_type, exc, tb):
            return False

        def in_transaction(self):
            return True

        def begin(self):
            raise AssertionError("begin() must not be called when already in_transaction()")

        def begin_nested(self):
            return _FakePgNestedTx()

        def execute(self, statement, *_args, **_kwargs):
            nested_statements.append(str(statement))
            return None

    monkeypatch.setattr(app.state, "sessions", lambda: _FakePgActiveTxSession())
    pg_nested_ok = client.get("/api/v1/health")
    assert pg_nested_ok.status_code == 200
    assert nested_tx_events == ["begin_nested", "rollback_nested", "end_nested"]
    assert nested_statements[0] == "SET LOCAL statement_timeout = '1500ms'"
    assert "SELECT 1" in nested_statements[1]

    # Simulate a database connectivity failure cleanly returning 503.
    class _BrokenSession:
        def __enter__(self):
            return self

        def __exit__(self, exc_type, exc, tb):
            return False

        def execute(self, *_args, **_kwargs):
            raise OperationalError("SELECT 1", {}, RuntimeError("connection refused"))

    caplog.clear()
    monkeypatch.setattr(app.state, "sessions", lambda: _BrokenSession())
    with caplog.at_level(logging.ERROR, logger="courselab.main"):
        db_down = client.get("/api/v1/health")
    assert db_down.status_code == 503
    assert db_down.json() == {"status": "unavailable"}
    assert db_down.headers["cache-control"] == "no-store"
    assert "connection refused" not in db_down.text
    assert any(
        "health_check_failed reason=database_unavailable status=503 error_type=OperationalError"
        in record.getMessage()
        for record in caplog.records
    )

    # Restore working sessions and simulate a missing content root directory.
    monkeypatch.undo()
    caplog.clear()
    monkeypatch.setattr(app.state.content, "root", tmp_path / "does-not-exist")
    with caplog.at_level(logging.ERROR, logger="courselab.main"):
        missing_content = client.get("/api/v1/health")
    assert missing_content.status_code == 503
    assert missing_content.json() == {"status": "unavailable"}
    assert missing_content.headers["cache-control"] == "no-store"
    assert any(
        "health_check_failed reason=content_root_unavailable status=503" in record.getMessage()
        for record in caplog.records
    )

    # Simulate PermissionError / OSError on content.root.is_dir() returning 503 (never 500).
    class _UnreadableRoot:
        def is_dir(self) -> bool:
            raise PermissionError("mount permission denied")

    caplog.clear()
    monkeypatch.setattr(app.state.content, "root", _UnreadableRoot())
    with caplog.at_level(logging.ERROR, logger="courselab.main"):
        perm_denied = client.get("/api/v1/health")
    assert perm_denied.status_code == 503
    assert perm_denied.json() == {"status": "unavailable"}
    assert perm_denied.headers["cache-control"] == "no-store"
    assert "mount permission denied" not in perm_denied.text
    assert any(
        "health_check_failed reason=content_root_unavailable status=503 error_type=PermissionError"
        in record.getMessage()
        for record in caplog.records
    )


# ---------------------------------------------------------------------------
# 9b. Closed protected graded assessments withhold questions at zero attempts
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("with_variants", [False, True])
def test_closed_protected_graded_assignment_hides_questions_with_zero_attempts_and_keeps_review_after_attempt(
    tmp_path, content_root, with_variants
):
    zero_dir = tmp_path / "closed-zero"
    zero_dir.mkdir()
    private_root = zero_dir / "private-assessments"
    _configure_graded_homework(
        content_root,
        release_at="2020-01-01T00:00:00Z",
        due_at="2020-01-02T00:00:00Z",
        private_root=private_root,
    )
    set_course_protection(content_root, "protected")
    private_bank_path = private_root / "courses/test-course/assignments/homework-1.json"
    bank = json.loads(private_bank_path.read_text(encoding="utf-8"))
    bank["questions"][0]["prompt"] = "PRIVATE_CLOSED_EXAM_PROMPT_SENTINEL"
    if with_variants:
        bank["questions"][0]["randomization"] = {
            "seeded": True,
            "generator_id": "authored-variants-v1",
            "variants": [
                {
                    "id": "alternate",
                    "prompt": "PRIVATE_CLOSED_VARIANT_SENTINEL",
                    "solution_spec": {"answer": 1},
                }
            ],
        }
    private_bank_path.write_text(json.dumps(bank), encoding="utf-8")

    # 1. Closed protected assessment with 0 attempts returns questions=[] without leaking prompts.
    closed_app = make_app(zero_dir, content_root, "course")
    try:
        with registered_client(closed_app, "zero-attempt@example.org") as client:
            assert client.post("/api/v1/enrollments", json={"course_id": "test-course"}).status_code == 201
            resp = client.get("/api/v1/assessments/test-course/homework-1/questions")
            assert resp.status_code == 200
            payload = resp.json()
            assert payload["schedule_status"] == "closed"
            assert payload["attempts_used"] == 0
            assert payload["questions"] == []
            assert payload["assignment_token"] is None
            assert "PRIVATE_CLOSED_EXAM_PROMPT_SENTINEL" not in resp.text
            assert "PRIVATE_CLOSED_VARIANT_SENTINEL" not in resp.text
            assert "Vehicle" not in resp.text
            assert "Active drug" not in resp.text
    finally:
        _close_app(closed_app)

    # 2. If the learner submitted while open, closing the deadline still allows reviewing submitted questions.
    review_dir = tmp_path / "closed-after-attempt"
    review_dir.mkdir()
    review_private_root = review_dir / "private-assessments"
    _configure_graded_homework(
        content_root,
        release_at="2020-01-01T00:00:00Z",
        due_at="2099-01-02T00:00:00Z",
        private_root=review_private_root,
    )
    set_course_protection(content_root, "protected")
    review_bank_path = review_private_root / "courses/test-course/assignments/homework-1.json"
    review_bank_path.write_text(json.dumps(bank), encoding="utf-8")

    review_app = make_app(review_dir, content_root, "course")
    try:
        with registered_client(review_app, "submitted-learner@example.org") as client:
            assert client.post("/api/v1/enrollments", json={"course_id": "test-course"}).status_code == 201
            open_q = client.get("/api/v1/assessments/test-course/homework-1/questions")
            assert open_q.status_code == 200
            open_payload = open_q.json()
            assert len(open_payload["questions"]) == 1
            submission_body = {"responses": {"choice": {"response": 0}}}
            if open_payload["assignment_token"]:
                submission_body["assignment_token"] = open_payload["assignment_token"]
            submitted = client.post(
                "/api/v1/assessments/test-course/homework-1/submissions",
                json=submission_body,
            )
            assert submitted.status_code == 201

            # Close the pinned AssessmentInstance deadline after submission.
            with review_app.state.sessions() as db:
                instance = db.scalar(
                    select(AssessmentInstance).where(
                        AssessmentInstance.assessment_id == "homework-1"
                    )
                )
                assert instance is not None
                instance.due_at = utc_datetime("2020-01-02T00:00:00Z")
                db.commit()

            closed_review = client.get("/api/v1/assessments/test-course/homework-1/questions")
            assert closed_review.status_code == 200
            review_payload = closed_review.json()
            assert review_payload["schedule_status"] == "closed"
            assert review_payload["attempts_used"] == 1
            assert len(review_payload["questions"]) == 1
            assert review_payload["questions"][0]["prompt"] == open_payload["questions"][0]["prompt"]
            assert "solution_spec" not in closed_review.text
    finally:
        _close_app(review_app)


def test_closed_open_graded_assignment_shows_questions_and_assignment_form_enforces_protection(
    tmp_path, content_root
):
    # 1. Closed open-mode graded assessment with 0 attempts still returns questions (>= 1).
    open_dir = tmp_path / "closed-open"
    open_dir.mkdir()
    _configure_graded_homework(
        content_root,
        release_at="2020-01-01T00:00:00Z",
        due_at="2020-01-02T00:00:00Z",
        private_root=None,
    )
    set_course_protection(content_root, "open")
    open_app = make_app(open_dir, content_root, "open")
    try:
        with guest_client(open_app) as client:
            assert client.post("/api/v1/enrollments", json={"course_id": "test-course"}).status_code == 201
            resp = client.get("/api/v1/assessments/test-course/homework-1/questions")
            assert resp.status_code == 200
            payload = resp.json()
            assert payload["schedule_status"] == "closed"
            assert payload["attempts_used"] == 0
            assert len(payload["questions"]) >= 1
            assert payload["assignment_token"] is None
    finally:
        _close_app(open_app)

    # 2. Direct assignment_form() requires explicit protection kwarg and short-circuits before
    #    inspecting variant forms or writing a GradedAssessmentAssignment row when protected+closed+0.
    direct_dir = tmp_path / "direct-assignment-form"
    direct_dir.mkdir()
    private_root = direct_dir / "private-assessments"
    _configure_graded_homework(
        content_root,
        release_at="2020-01-01T00:00:00Z",
        due_at="2020-01-02T00:00:00Z",
        private_root=private_root,
    )
    set_course_protection(content_root, "protected")
    direct_app = make_app(direct_dir, content_root, "course")
    try:
        with registered_client(direct_app, "direct-form@example.org") as client:
            assert client.post("/api/v1/enrollments", json={"course_id": "test-course"}).status_code == 201
        with direct_app.state.sessions() as db:
            enrollment = db.scalar(select(Enrollment).where(Enrollment.course_id == "test-course"))
            assert enrollment is not None
            instance = db.scalar(
                select(AssessmentInstance).where(AssessmentInstance.assessment_id == "homework-1")
            )
            assert instance is not None
            service = direct_app.state.graded_assessments
            variant_questions = [
                {
                    "id": "choice",
                    "prompt": "Direct check",
                    "randomization": {
                        "seeded": True,
                        "generator_id": "authored-variants-v1",
                        "variants": [{"id": "alt", "prompt": "Alt", "solution_spec": {"answer": 1}}],
                    },
                }
            ]
            # Omitting the required keyword-only protection argument fails with TypeError.
            with pytest.raises(TypeError, match="protection"):
                service.assignment_form(db, enrollment, instance, variant_questions, 0, "closed")

            # Passing an unresolved/invalid protection value fails fast with ValueError instead of failing open.
            for invalid_protection in ("course", "", "private"):
                with pytest.raises(ValueError, match="Unsupported effective protection mode"):
                    service.assignment_form(
                        db,
                        enrollment,
                        instance,
                        variant_questions,
                        0,
                        "closed",
                        protection=invalid_protection,
                    )
            assert (
                db.scalar(select(func.count()).select_from(GradedAssessmentAssignment)) == 0
            )

            # Protected + closed + 0 attempts returns ([], None) without inserting any assignment row,
            # even before inspecting question variant specs.
            result_questions, result_token = service.assignment_form(
                db,
                enrollment,
                instance,
                [{"id": "choice", "randomization": None}],
                0,
                "closed",
                protection="protected",
            )
            assert (result_questions, result_token) == ([], None)
            assert (
                db.scalar(select(func.count()).select_from(GradedAssessmentAssignment)) == 0
            )
    finally:
        _close_app(direct_app)


# ---------------------------------------------------------------------------
# 10. Schema maxLength parity & dead-code / production compose checks
# ---------------------------------------------------------------------------


def test_question_and_course_schemas_enforce_varchar_max_lengths(tmp_path, monkeypatch):
    q_schema = json.loads(
        (REPO_ROOT / "content" / "schemas" / "question.schema.json").read_text(encoding="utf-8")
    )
    Draft202012Validator.check_schema(q_schema)
    assert q_schema["$defs"]["id"]["maxLength"] == 100
    q_validator = Draft202012Validator(q_schema)

    base_question = {
        "id": "a" * 100,
        "type": "single_choice",
        "prompt": "Select the best negative control for this assay.",
        "options": ["Vehicle control", "Untreated wells"],
        "points": 1,
        "objective_ids": ["obj-1"],
        "solution_spec": {"answer": 0},
        "feedback": {"hint": "Match delivery conditions.", "solution": "Vehicle matches delivery."},
        "visibility": "public-practice-authoring",
    }
    assert list(q_validator.iter_errors(base_question)) == []

    too_long_question = {**base_question, "id": "a" * 101}
    errors = list(q_validator.iter_errors(too_long_question))
    assert errors and any("is too long" in err.message for err in errors)

    c_schema = json.loads(
        (REPO_ROOT / "content" / "schemas" / "course.schema.json").read_text(encoding="utf-8")
    )
    Draft202012Validator.check_schema(c_schema)
    assert c_schema["$defs"]["id"]["maxLength"] == 100
    assert c_schema["$defs"]["extended_id"]["maxLength"] == 120
    assert c_schema["$defs"]["assessment"]["properties"]["title"]["maxLength"] == 240
    c_validator = Draft202012Validator(c_schema)

    # Validate an actual shipped course manifest and its boundary maxLength enforcement.
    real_course = json.loads(
        (REPO_ROOT / "content" / "courses" / "bioethics" / "course.json").read_text(
            encoding="utf-8"
        )
    )
    assert list(c_validator.iter_errors(real_course)) == []

    valid_boundary_course = copy.deepcopy(real_course)
    valid_boundary_course["id"] = "c" * 100
    valid_boundary_course["assessments"][0]["id"] = "a" * 120
    valid_boundary_course["assessments"][0]["title"] = "T" * 240
    assert list(c_validator.iter_errors(valid_boundary_course)) == []

    too_long_course_id = copy.deepcopy(real_course)
    too_long_course_id["id"] = "c" * 101
    assert any("is too long" in err.message for err in c_validator.iter_errors(too_long_course_id))

    too_long_assessment_id = copy.deepcopy(real_course)
    too_long_assessment_id["assessments"][0]["id"] = "a" * 121
    assert any(
        "is too long" in err.message for err in c_validator.iter_errors(too_long_assessment_id)
    )

    too_long_assessment_title = copy.deepcopy(real_course)
    too_long_assessment_title["assessments"][0]["title"] = "T" * 241
    assert any(
        "is too long" in err.message for err in c_validator.iter_errors(too_long_assessment_title)
    )

    # Verify tools/validate_content.py enforces 120-char max_length end-to-end via validate_repository.
    monkeypatch.syspath_prepend(str(REPO_ROOT / "tools"))
    validate_content = importlib.import_module("validate_content")

    mini_repo = tmp_path / "mini-repo"
    shutil.copytree(REPO_ROOT / "content" / "schemas", mini_repo / "content" / "schemas")
    shutil.copytree(
        REPO_ROOT / "content" / "courses" / "bioethics",
        mini_repo / "content" / "courses" / "bioethics",
    )
    (mini_repo / "content" / "curriculum-map.json").write_text(
        json.dumps(
            {
                "schema_version": "1.0",
                "description": "Minimal fixture curriculum map for id-length validation.",
                "catalog_only": [],
                "pathways": [],
                "alignment_maps": [],
                "degree_tracks": [],
            }
        ),
        encoding="utf-8",
    )
    cards_path = (
        mini_repo / "content" / "courses" / "bioethics" / "question-banks" / "retrieval-cards.json"
    )
    cards_doc = json.loads(cards_path.read_text(encoding="utf-8"))
    cards_doc["cards"][0]["id"] = "c" * 121
    cards_path.write_text(json.dumps(cards_doc), encoding="utf-8")

    repo_report = validate_content.validate_repository(
        mini_repo,
        source_registry=REPO_ROOT / "content" / "sources" / "registry.json",
    )
    id_length_errors = [err for err in repo_report.errors if err["code"] == "id-length"]
    assert len(id_length_errors) >= 1
    assert any("exceeds 120 characters" in err["message"] for err in id_length_errors)


def test_dead_files_removed_and_production_proxy_has_healthcheck():
    assert not (REPO_ROOT / "backend" / "courselab" / "capabilities.py").exists()
    assert not (
        REPO_ROOT / "tools" / "author_biochemistry_homework_03_08_candidates.py"
    ).exists()
    readme = (REPO_ROOT / "backend" / "README.md").read_text(encoding="utf-8")
    assert "capabilities.py" not in readme

    compose_dev = (REPO_ROOT / "compose.yaml").read_text(encoding="utf-8")
    compose_prod = (REPO_ROOT / "compose.production.yaml").read_text(encoding="utf-8")
    dockerfile = (REPO_ROOT / "backend" / "Dockerfile").read_text(encoding="utf-8")
    for env_key in (
        "DB_POOL_SIZE: ${DB_POOL_SIZE:-10}",
        "DB_MAX_OVERFLOW: ${DB_MAX_OVERFLOW:-20}",
        "DB_POOL_RECYCLE: ${DB_POOL_RECYCLE:-1800}",
        "DB_POOL_TIMEOUT: ${DB_POOL_TIMEOUT:-5}",
        "DB_CONNECT_TIMEOUT: ${DB_CONNECT_TIMEOUT:-5}",
    ):
        assert env_key in compose_dev
        assert env_key in compose_prod
    assert "--timeout=18s" in dockerfile
    assert "timeout=16" in dockerfile
    assert "timeout=16" in compose_dev
    assert "timeout: 18s" in compose_dev

    env_example_lines = (REPO_ROOT / ".env.example").read_text(encoding="utf-8").splitlines()
    for db_key in (
        "DB_POOL_SIZE",
        "DB_MAX_OVERFLOW",
        "DB_POOL_RECYCLE",
        "DB_POOL_TIMEOUT",
        "DB_CONNECT_TIMEOUT",
    ):
        matching = [line for line in env_example_lines if line.startswith(f"# {db_key}=")]
        assert len(matching) == 1
        assert "#" not in matching[0].removeprefix("# ")

    proxy_section = compose_prod.split("\n  proxy:", maxsplit=1)[1].split("\nnetworks:", maxsplit=1)[0]
    assert "image: caddy:2.8-alpine" in proxy_section
    assert "healthcheck:" in proxy_section
    assert "http://127.0.0.1:2020/healthz" in proxy_section
    assert "2019" not in proxy_section
    assert "--spider" not in proxy_section

    caddyfile = (REPO_ROOT / "deploy" / "Caddyfile").read_text(encoding="utf-8")
    assert "admin off" in caddyfile
    assert "http://127.0.0.1:2020" in caddyfile
    assert "bind 127.0.0.1" in caddyfile
    assert "log_skip" in caddyfile
    assert 'respond /healthz "ok" 200' in caddyfile
