"""Tests for GET /api/v1/learning/summary and BREACH-safe proxy compression configs."""

import json
import re
from datetime import timedelta
from pathlib import Path

from fastapi.testclient import TestClient
from sqlalchemy import event

from courselab import enrollments as enrollments_module
from courselab import retrieval_routes as retrieval_module
from courselab.db import CardReview, Enrollment, Progress, now

ORIGIN = "http://localhost:8080"
REPO_ROOT = Path(__file__).resolve().parents[2]


def _add_second_lesson_and_cards(content_root: Path) -> None:
    """Extend fixture test-course to 3 lessons and 3 retrieval cards."""
    course_dir = content_root / "courses" / "test-course"
    (course_dir / "modules" / "two.md").write_text("# Replicates\n\nSeparate technical and biological replicates.")
    (course_dir / "modules" / "three.md").write_text("# Controls\n\nCheck positive standards.")

    manifest_path = course_dir / "course.json"
    manifest = json.loads(manifest_path.read_text())
    manifest["modules"][0]["lessons"].extend(
        [
            {
                "id": "lesson-two",
                "title": "Replicates",
                "reading": "modules/two.md",
                "objectives": ["objective"],
                "question_ids": [],
                "card_ids": ["replicate-card"],
                "worked_example": "Track independent cultures.",
            },
            {
                "id": "lesson-three",
                "title": "Standards",
                "reading": "modules/three.md",
                "objectives": ["objective"],
                "question_ids": [],
                "card_ids": ["standard-card"],
                "worked_example": "Verify assay dynamic range.",
            },
        ]
    )
    manifest_path.write_text(json.dumps(manifest))

    cards_path = course_dir / "question-banks" / "retrieval-cards.json"
    cards = json.loads(cards_path.read_text())
    cards["cards"].extend(
        [
            {
                "id": "replicate-card",
                "lesson_id": "lesson-two",
                "front": "What separates biological from technical replicates?",
                "back": "Independent samples versus repeated measurements of one sample.",
                "objective_ids": ["objective"],
                "license": "CC-BY-4.0",
            },
            {
                "id": "standard-card",
                "lesson_id": "lesson-three",
                "front": "Why include a positive control?",
                "back": "To verify the assay can detect an effect when one is present.",
                "objective_ids": ["objective"],
                "license": "CC-BY-4.0",
            },
        ]
    )
    cards_path.write_text(json.dumps(cards))


def test_learning_summary_requires_authentication(client):
    response = client.get("/api/v1/learning/summary")
    assert response.status_code == 401


def test_learning_summary_empty_enrollments(guest):
    response = guest.get("/api/v1/learning/summary")
    assert response.status_code == 200
    assert response.json() == {"courses": []}


def test_learning_summary_enrolled_zero_progress(enrolled):
    response = enrolled.get("/api/v1/learning/summary")
    assert response.status_code == 200
    assert response.json() == {
        "courses": [
            {
                "course_id": "test-course",
                "completed_lessons": 0,
                "total_lessons": 1,
                "due_cards": 1,
                "scheduled_cards": 0,
                "total_cards": 1,
            }
        ]
    }


def test_learning_summary_progress_and_review_queue_parity(enrolled, content_root, monkeypatch):
    _add_second_lesson_and_cards(content_root)

    # Mark 2 of 3 lessons completed and toggle the 3rd on then off.
    assert enrolled.patch("/api/v1/progress/test-course/lesson-one", json={"completed": True}).status_code == 200
    assert enrolled.patch("/api/v1/progress/test-course/lesson-two", json={"completed": True}).status_code == 200
    assert enrolled.patch("/api/v1/progress/test-course/lesson-three", json={"completed": True}).status_code == 200
    assert enrolled.patch("/api/v1/progress/test-course/lesson-three", json={"completed": False}).status_code == 200

    # Rate 2 cards "good" (scheduled 1 day later); leave 3rd unreviewed.
    assert (
        enrolled.post("/api/v1/courses/test-course/cards/control-card/reviews", json={"rating": "good"}).status_code
        == 201
    )
    assert (
        enrolled.post("/api/v1/courses/test-course/cards/replicate-card/reviews", json={"rating": "good"}).status_code
        == 201
    )

    queue = enrolled.get("/api/v1/reviews/test-course").json()
    summary = enrolled.get("/api/v1/learning/summary").json()
    assert len(summary["courses"]) == 1
    entry = summary["courses"][0]
    assert entry["course_id"] == "test-course"
    assert entry["completed_lessons"] == 2
    assert entry["total_lessons"] == 3
    assert entry["total_cards"] == 3
    assert entry["due_cards"] == queue["counts"]["due"] + queue["counts"]["new"] == 1
    assert entry["scheduled_cards"] == queue["counts"]["upcoming"] == 2
    assert entry["due_cards"] + entry["scheduled_cards"] == entry["total_cards"]

    # Advance clock past the 1-day interval and re-check exact parity with review queue.
    later = now() + timedelta(days=2)
    monkeypatch.setattr(enrollments_module, "now", lambda: later)
    monkeypatch.setattr(retrieval_module, "now", lambda: later)

    queue_later = enrolled.get("/api/v1/reviews/test-course").json()
    summary_later = enrolled.get("/api/v1/learning/summary").json()["courses"][0]
    assert summary_later["due_cards"] == queue_later["counts"]["due"] + queue_later["counts"]["new"] == 3
    assert summary_later["scheduled_cards"] == queue_later["counts"]["upcoming"] == 0


def test_learning_summary_stale_card_digest_counts_as_due(enrolled, content_root):
    assert (
        enrolled.post("/api/v1/courses/test-course/cards/control-card/reviews", json={"rating": "easy"}).status_code
        == 201
    )
    before = enrolled.get("/api/v1/learning/summary").json()["courses"][0]
    assert before["due_cards"] == 0
    assert before["scheduled_cards"] == 1

    # Edit card text so the persisted CardReview.card_sha256 becomes stale.
    cards_path = content_root / "courses" / "test-course" / "question-banks" / "retrieval-cards.json"
    package = json.loads(cards_path.read_text())
    package["cards"][0]["back"] = "Updated wording invalidating previous card digest."
    cards_path.write_text(json.dumps(package))

    queue = enrolled.get("/api/v1/reviews/test-course").json()
    after = enrolled.get("/api/v1/learning/summary").json()["courses"][0]
    assert after["due_cards"] == queue["counts"]["due"] + queue["counts"]["new"] == 1
    assert after["scheduled_cards"] == queue["counts"]["upcoming"] == 0


def test_learning_summary_ignores_deleted_lessons_and_missing_courses(app, enrolled):
    user_id = enrolled.get("/api/v1/auth/session").json()["user"]["id"]
    with app.state.sessions() as db:
        # Stale progress row for a removed/renamed lesson ID must not inflate completed_lessons.
        db.add(Progress(user_id=user_id, course_id="test-course", lesson_id="deleted-lesson", completed=True))
        # Enrollment for a removed course ID must be skipped cleanly without 500.
        db.add(Enrollment(user_id=user_id, course_id="removed-course", content_version="0.1.0"))
        # Stale review row with mismatched digest on test-course must not crash or hide due count.
        db.add(
            CardReview(
                user_id=user_id,
                course_id="test-course",
                lesson_id="lesson-one",
                card_id="control-card",
                content_version="0.1.0",
                card_sha256="0" * 64,
                policy_version="retrieval-schedule-v1",
                rating="easy",
                repetitions=1,
                ease=2.65,
                interval_days=4.0,
                due_at=now() + timedelta(days=4),
                reviewed_at=now(),
            )
        )
        db.commit()

    response = enrolled.get("/api/v1/learning/summary")
    assert response.status_code == 200
    assert response.json() == {
        "courses": [
            {
                "course_id": "test-course",
                "completed_lessons": 0,
                "total_lessons": 1,
                "due_cards": 1,
                "scheduled_cards": 0,
                "total_cards": 1,
            }
        ]
    }


def test_learning_summary_isolates_multiple_users(app, content_root):
    _add_second_lesson_and_cards(content_root)
    with (
        TestClient(app, headers={"Origin": ORIGIN}) as user_a,
        TestClient(app, headers={"Origin": ORIGIN}) as user_b,
    ):
        a_session = user_a.post("/api/v1/auth/guest", json={}).json()
        user_a.headers["X-CSRF-Token"] = a_session["csrf_token"]
        b_session = user_b.post("/api/v1/auth/guest", json={}).json()
        user_b.headers["X-CSRF-Token"] = b_session["csrf_token"]

        assert user_a.post("/api/v1/enrollments", json={"course_id": "test-course"}).status_code == 201
        assert user_b.post("/api/v1/enrollments", json={"course_id": "test-course"}).status_code == 201

        # User B marks 2 lessons completed and schedules 2 cards.
        assert user_b.patch("/api/v1/progress/test-course/lesson-one", json={"completed": True}).status_code == 200
        assert user_b.patch("/api/v1/progress/test-course/lesson-two", json={"completed": True}).status_code == 200
        assert (
            user_b.post("/api/v1/courses/test-course/cards/control-card/reviews", json={"rating": "good"}).status_code
            == 201
        )
        assert (
            user_b.post(
                "/api/v1/courses/test-course/cards/replicate-card/reviews", json={"rating": "easy"}
            ).status_code
            == 201
        )

        # User A's summary remains completely unaffected by User B.
        summary_a = user_a.get("/api/v1/learning/summary").json()["courses"][0]
        assert summary_a == {
            "course_id": "test-course",
            "completed_lessons": 0,
            "total_lessons": 3,
            "due_cards": 3,
            "scheduled_cards": 0,
            "total_cards": 3,
        }

        summary_b = user_b.get("/api/v1/learning/summary").json()["courses"][0]
        assert summary_b == {
            "course_id": "test-course",
            "completed_lessons": 2,
            "total_lessons": 3,
            "due_cards": 1,
            "scheduled_cards": 2,
            "total_cards": 3,
        }


def test_learning_summary_avoids_n_plus_one_queries(app, enrolled, content_root):
    # Add two more courses to ensure query count does not scale with enrolled courses.
    src_dir = content_root / "courses" / "test-course"
    for extra_id in ("extra-course-a", "extra-course-b"):
        dst = content_root / "courses" / extra_id
        (dst / "modules").mkdir(parents=True)
        (dst / "question-banks").mkdir()
        (dst / "modules" / "one.md").write_text("# Intro\n\nContent.")
        (dst / "syllabus.md").write_text("# Syllabus\n\nFixture.")
        manifest = json.loads((src_dir / "course.json").read_text())
        manifest["id"] = extra_id
        manifest["title"] = extra_id
        (dst / "course.json").write_text(json.dumps(manifest))
        cards = json.loads((src_dir / "question-banks" / "retrieval-cards.json").read_text())
        cards["course_id"] = extra_id
        (dst / "question-banks" / "retrieval-cards.json").write_text(json.dumps(cards))
        questions = json.loads((src_dir / "question-banks" / "practice.json").read_text())
        questions["course_id"] = extra_id
        (dst / "question-banks" / "practice.json").write_text(json.dumps(questions))
        assert enrolled.post("/api/v1/enrollments", json={"course_id": extra_id}).status_code == 201

    statements: list[str] = []

    def count_sql(_conn, _cursor, statement, *_args):
        statements.append(statement)

    event.listen(app.state.engine, "before_cursor_execute", count_sql)
    try:
        response = enrolled.get("/api/v1/learning/summary")
    finally:
        event.remove(app.state.engine, "before_cursor_execute", count_sql)

    assert response.status_code == 200
    assert len(response.json()["courses"]) == 3
    # 2 auth lookups (session + user) + 1 Enrollment + 1 Progress + 1 CardReview = 5 queries total.
    assert len(statements) <= 5


def _parse_nginx_locations(config_text: str) -> list[tuple[str, str]]:
    """Extract (location_spec, block_body) tuples from nginx.conf."""
    locations: list[tuple[str, str]] = []
    for match in re.finditer(r"location\s+([^{]+?)\s*\{([^}]*)\}", config_text, flags=re.DOTALL):
        locations.append((match.group(1).strip(), match.group(2)))
    return locations


def test_nginx_breach_safe_compression_and_header_inheritance():
    nginx_conf = (REPO_ROOT / "frontend" / "nginx.conf").read_text(encoding="utf-8")

    # Server-level gzip enabled for static assets, and security headers remain at server level.
    assert re.search(r"^\s*gzip\s+on;", nginx_conf, flags=re.MULTILINE)
    assert re.search(r"^\s*gzip_vary\s+on;", nginx_conf, flags=re.MULTILINE)

    locations = _parse_nginx_locations(nginx_conf)
    by_spec = dict(locations)

    # Fallback /api/ MUST disable gzip to prevent BREACH on CSRF/variant tokens & private data.
    assert "/api/" in by_spec
    assert re.search(r"\bgzip\s+off;", by_spec["/api/"])

    # No location block may define add_header (which silently drops all inherited server add_header rules).
    for spec, body in locations:
        assert "add_header" not in body, f"location {spec!r} must not shadow server-level add_header directives"

    # Exactly the 5 public, unauthenticated, read-only catalog JSON routes may enable gzip on.
    expected_public_api_specs = {
        "= /api/v1/courses",
        "= /api/v1/curriculum",
        "= /api/v1/sources",
        "= /api/v1/bench/protocols",
        "~ ^/api/v1/courses/[^/]+$",
    }
    api_gzip_on_specs = {
        spec
        for spec, body in locations
        if "/api/" in spec and re.search(r"\bgzip\s+on;", body)
    }
    assert api_gzip_on_specs == expected_public_api_specs

    # Confirm the regex route matches course detail ONLY and never lessons, auth, or learner endpoints.
    course_detail_re = re.compile(r"^/api/v1/courses/[^/]+$")
    assert course_detail_re.match("/api/v1/courses/cell-biology")
    for sensitive_path in (
        "/api/v1/auth/session",
        "/api/v1/auth/login",
        "/api/v1/auth/guest",
        "/api/v1/courses/cell-biology/lessons/cell-biology-1",
        "/api/v1/courses/cell-biology/versions/0.1.0/lessons/cell-biology-1",
        "/api/v1/courses/cell-biology/questions/q1/attempts",
        "/api/v1/learning/summary",
        "/api/v1/enrollments",
        "/api/v1/notes",
        "/api/v1/reviews/cell-biology",
    ):
        assert not course_detail_re.match(sensitive_path), f"must not compress {sensitive_path}"


def test_caddyfile_breach_safe_scoped_compression():
    caddyfile = (REPO_ROOT / "deploy" / "Caddyfile").read_text(encoding="utf-8")

    # Must NOT have an unscoped global `encode zstd gzip` line.
    assert not re.search(r"^\s*encode\s+(?:zstd|gzip)\b", caddyfile, flags=re.MULTILINE)

    # Must scope `encode` to a named matcher `@compressible_public`.
    assert re.search(r"^\s*encode\s+@compressible_public\s+zstd\s+gzip\s*$", caddyfile, flags=re.MULTILINE)
    matcher_match = re.search(
        r"@compressible_public\s*\{([^}]*)\}", caddyfile, flags=re.DOTALL
    )
    assert matcher_match is not None
    matcher_body = matcher_match.group(1)
    assert re.search(r"\bmethod\s+GET\s+HEAD\b", matcher_body)

    regex_match = re.search(r"\bpath_regexp\s+(\S+)", matcher_body)
    assert regex_match is not None
    pattern = re.compile(regex_match.group(1))

    # Static assets and the 5 public read-only catalog JSON routes match.
    for public_path in (
        "/",
        "/index.html",
        "/assets/index-abc123.js",
        "/assets/StudyTools-xyz789.js",
        "/assets/style-123.css",
        "/favicon.svg",
        "/api/v1/courses",
        "/api/v1/curriculum",
        "/api/v1/sources",
        "/api/v1/bench/protocols",
        "/api/v1/courses/cell-biology",
    ):
        assert pattern.search(public_path), f"expected {public_path} to be compressible"

    # Auth, lesson variant-token, and authenticated learner endpoints MUST NOT match.
    for sensitive_path in (
        "/api/v1/auth/session",
        "/api/v1/auth/login",
        "/api/v1/auth/register",
        "/api/v1/auth/guest",
        "/api/v1/courses/cell-biology/lessons/cell-biology-1",
        "/api/v1/courses/cell-biology/versions/0.1.0/lessons/cell-biology-1",
        "/api/v1/learning/summary",
        "/api/v1/enrollments",
        "/api/v1/notes",
        "/api/v1/progress/cell-biology",
        "/api/v1/reviews/cell-biology",
        "/api/v1/gradebook/cell-biology",
        "/api/v1/learner/export",
        "/api/v1/bench/protocols/micropipette-gravimetric-verification/replay",
    ):
        assert not pattern.search(sensitive_path), f"sensitive route {sensitive_path} must not be compressed"
