"""Wave 21D backend medium/low hardening regression tests."""

from __future__ import annotations

import copy
import json
import logging
import shutil
from fractions import Fraction
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator
from pydantic import ValidationError
from sqlalchemy import select, text
from sqlalchemy.exc import IntegrityError, OperationalError

from courselab.content import ContentRepository
from courselab.db import AssessmentPlan, Enrollment, database
from courselab.grading import grade
from courselab.schemas import AttemptRequest
from courselab.units import parse_unit
from tests._helpers import bump_mtime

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
    assert "endpoint=notebook_notes course_id=retired-course" in log_text
    assert "endpoint=notebook_notes course_id=corrupt-course" in log_text
    assert "secret body" not in log_text

    # Single-course explicit filter still works for valid courses and fails closed for retired ones.
    assert enrolled.get("/api/v1/notes?course_id=test-course").status_code == 200
    assert enrolled.get("/api/v1/notes?course_id=retired-course").status_code == 404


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
        "See [Read this!](02-lesson.md) and [Dataset!](../labs/data.csv)."
    )
    rewritten = repository._linked_markdown("test-course", "modules/one.md", source)

    assert "[Read this!](#/course/test-course/lesson/lesson-two)" in rewritten
    assert "[Dataset!](/api/v1/courses/test-course/resources/labs/data.csv)" in rewritten
    assert "![alt](foo.md)" in rewritten
    assert "![alt2](02-lesson.md)" in rewritten
    assert "Interval [0, 1)" in rewritten


# ---------------------------------------------------------------------------
# 6. ensure_assessment_plan savepoint recovery on concurrent IntegrityError
# ---------------------------------------------------------------------------


def test_ensure_assessment_plan_recovers_from_concurrent_integrity_error(app, guest, monkeypatch):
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
        recovered = app.state.assessment_plans.ensure_assessment_plan(db, enrollment, manifest)
        assert recovered.id == winning_plan.id
        assert calls >= 2
        # Outer session remains clean and usable after savepoint rollback.
        assert db.execute(select(1)).scalar_one() == 1


def test_ensure_assessment_plan_reraises_unrelated_integrity_error(app, guest, monkeypatch):
    assert guest.post("/api/v1/enrollments", json={"course_id": "test-course"}).status_code == 201

    with app.state.sessions() as db:
        enrollment = db.scalar(select(Enrollment).where(Enrollment.course_id == "test-course"))
        assert enrollment is not None
        manifest = app.state.content.manifest("test-course")

        # Simulate both lookup returning None AND flush raising IntegrityError (no winning row).
        monkeypatch.setattr(db, "scalar", lambda *args, **kwargs: None)
        with pytest.raises(IntegrityError):
            app.state.assessment_plans.ensure_assessment_plan(db, enrollment, manifest)


# ---------------------------------------------------------------------------
# 7. DB pooling & SQLite WAL / busy_timeout configuration
# ---------------------------------------------------------------------------


def test_database_configures_sqlite_wal_and_postgres_pooling(tmp_path):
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

    # Non-SQLite engines configure QueuePool sizing, pre-ping, and recycle.
    pg_engine, _ = database("postgresql+psycopg://localhost/courselab")
    try:
        assert pg_engine.pool._pre_ping is True
        assert pg_engine.pool._recycle == 1800
        assert pg_engine.pool.size() == 10
        assert pg_engine.pool._max_overflow == 20
    finally:
        pg_engine.dispose()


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
    summary = repository.course_summary_metadata("test-course")
    assert summary.title == "Fixture"
    rewritten = repository._linked_markdown("test-course", "modules/one.md", "Plain text")
    assert rewritten == "Plain text"
    assert deepcopy_calls == 0

    # Public manifest() still returns an isolated deep copy.
    public_manifest = repository.manifest("test-course")
    assert deepcopy_calls == 1
    public_manifest["title"] = "Mutated"
    assert repository._manifest_readonly("test-course")["title"] == "Fixture"


# ---------------------------------------------------------------------------
# 9. /api/v1/health returns 503 on DB outage or missing content_root
# ---------------------------------------------------------------------------


def test_health_endpoint_returns_503_on_database_outage_and_missing_content_root(
    app, client, tmp_path, monkeypatch
):
    ok = client.get("/api/v1/health")
    assert ok.status_code == 200
    assert ok.json()["status"] == "ok"

    # Simulate a database connectivity failure cleanly returning 503.
    class _BrokenSession:
        def __enter__(self):
            return self

        def __exit__(self, exc_type, exc, tb):
            return False

        def execute(self, *_args, **_kwargs):
            raise OperationalError("SELECT 1", {}, RuntimeError("connection refused"))

    monkeypatch.setattr(app.state, "sessions", lambda: _BrokenSession())
    db_down = client.get("/api/v1/health")
    assert db_down.status_code == 503
    assert db_down.json() == {"status": "unavailable"}
    assert db_down.headers["cache-control"] == "no-store"
    assert "connection refused" not in db_down.text

    # Restore working sessions and simulate a missing content_root directory.
    monkeypatch.undo()
    monkeypatch.setattr(app.state.content, "root", tmp_path / "does-not-exist")
    missing_content = client.get("/api/v1/health")
    assert missing_content.status_code == 503
    assert missing_content.json() == {"status": "unavailable"}


# ---------------------------------------------------------------------------
# 10. Schema maxLength parity & dead-code / production compose checks
# ---------------------------------------------------------------------------


def test_question_and_course_schemas_enforce_varchar_max_lengths():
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

    # Verify tools/validate_content.py enforces 120-char max_length on card/case IDs.
    import sys

    tools_dir = str(REPO_ROOT / "tools")
    if tools_dir not in sys.path:
        sys.path.insert(0, tools_dir)
    import validate_content

    report = validate_content.Report()
    validate_content.unique_ids(
        [{"id": "c" * 120}, {"id": "d" * 121}],
        "card",
        Path("retrieval-cards.json"),
        report,
        max_length=120,
    )
    assert len(report.errors) == 1
    assert report.errors[0]["code"] == "id-length"
    assert "exceeds 120 characters" in report.errors[0]["message"]


def test_dead_files_removed_and_production_proxy_has_healthcheck():
    assert not (REPO_ROOT / "backend" / "courselab" / "capabilities.py").exists()
    assert not (
        REPO_ROOT / "tools" / "author_biochemistry_homework_03_08_candidates.py"
    ).exists()
    readme = (REPO_ROOT / "backend" / "README.md").read_text(encoding="utf-8")
    assert "capabilities.py" not in readme

    compose_prod = (REPO_ROOT / "compose.production.yaml").read_text(encoding="utf-8")
    proxy_section = compose_prod.split("\n  proxy:", maxsplit=1)[1].split("\nnetworks:", maxsplit=1)[0]
    assert "healthcheck:" in proxy_section
    assert "127.0.0.1:2019/config/" in proxy_section
    assert "--spider" not in proxy_section
