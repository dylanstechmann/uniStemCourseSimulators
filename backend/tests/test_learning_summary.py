"""Tests for GET /api/v1/learning/summary and course summary metadata caching."""

import json
import logging
import threading
from datetime import timedelta
from pathlib import Path

from fastapi.testclient import TestClient
from sqlalchemy import select

from courselab import content as content_module
from courselab import enrollments as enrollments_module
from courselab import retrieval_routes as retrieval_module
from courselab.content import ContentRepository
from courselab.db import Appeal, AppealReview, Attempt, CardReview, Enrollment, Progress, now
from courselab.evidence import BestQuestionAttempt
from courselab.evidence_queries import best_attempts_by_course_and_question
from courselab.retrieval import current_card_reviews
from tests._helpers import bump_mtime, count_sql

ORIGIN = "http://localhost:8080"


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
    bump_mtime(manifest_path)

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
    bump_mtime(cards_path)


def _clone_fixture_course(content_root: Path, extra_id: str) -> None:
    src_dir = content_root / "courses" / "test-course"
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


def _assert_queue_parity(client: TestClient, course_id: str) -> dict:
    queue = client.get(f"/api/v1/reviews/{course_id}").json()
    summary_courses = client.get("/api/v1/learning/summary").json()["courses"]
    entry = next(item for item in summary_courses if item["course_id"] == course_id)
    assert entry["due_cards"] == queue["counts"]["due"]
    assert entry["new_cards"] == queue["counts"]["new"]
    assert entry["scheduled_cards"] == queue["counts"]["upcoming"]
    assert entry["due_cards"] + entry["new_cards"] + entry["scheduled_cards"] == entry["total_cards"]
    return entry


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
                "due_cards": 0,
                "new_cards": 1,
                "scheduled_cards": 0,
                "total_cards": 1,
                "attempted_questions": 0,
                "total_questions": 7,
                "provisional_mastered_objectives": 0,
                "total_objectives": 4,
                "next_lesson_id": "lesson-one",
                "next_lesson_title": "Experiment",
            }
        ]
    }
    _assert_queue_parity(enrolled, "test-course")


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

    entry = _assert_queue_parity(enrolled, "test-course")
    assert entry["completed_lessons"] == 2
    assert entry["total_lessons"] == 3
    assert entry["total_cards"] == 3
    assert entry["due_cards"] == 0
    assert entry["new_cards"] == 1
    assert entry["scheduled_cards"] == 2

    # Advance clock past the 1-day interval and re-check exact 1:1 parity with review queue.
    later = now() + timedelta(days=2)
    monkeypatch.setattr(enrollments_module, "now", lambda: later)
    monkeypatch.setattr(retrieval_module, "now", lambda: later)

    entry_later = _assert_queue_parity(enrolled, "test-course")
    assert entry_later["due_cards"] == 2
    assert entry_later["new_cards"] == 1
    assert entry_later["scheduled_cards"] == 0


def test_learning_summary_multi_review_sequences_parity(app, enrolled, content_root, monkeypatch):
    """Multi-review sequences ('good' -> 'again' and 'again' -> 'good') on the same card
    must track the latest review by (reviewed_at DESC, id DESC), not MIN/MAX(due_at).
    """
    _add_second_lesson_and_cards(content_root)

    clock = [now()]
    monkeypatch.setattr(enrollments_module, "now", lambda: clock[0])
    monkeypatch.setattr(retrieval_module, "now", lambda: clock[0])

    # Sequence 1 on control-card: "good" (due +1d) -> "again" (due +10m).
    assert (
        enrolled.post("/api/v1/courses/test-course/cards/control-card/reviews", json={"rating": "good"}).status_code
        == 201
    )
    entry = _assert_queue_parity(enrolled, "test-course")
    assert (entry["due_cards"], entry["new_cards"], entry["scheduled_cards"]) == (0, 2, 1)

    clock[0] = clock[0] + timedelta(minutes=1)
    assert (
        enrolled.post("/api/v1/courses/test-course/cards/control-card/reviews", json={"rating": "again"}).status_code
        == 201
    )
    entry = _assert_queue_parity(enrolled, "test-course")
    assert (entry["due_cards"], entry["new_cards"], entry["scheduled_cards"]) == (0, 2, 1)

    # After 15 min: past the "again" 10m relearn delay, still well before the earlier "good" +1d due_at.
    clock[0] = clock[0] + timedelta(minutes=15)
    entry = _assert_queue_parity(enrolled, "test-course")
    assert (entry["due_cards"], entry["new_cards"], entry["scheduled_cards"]) == (1, 2, 0)

    # Sequence 2 on replicate-card: "again" (due +10m) -> wait 15m (due) -> "good" (due +1d).
    assert (
        enrolled.post("/api/v1/courses/test-course/cards/replicate-card/reviews", json={"rating": "again"}).status_code
        == 201
    )
    clock[0] = clock[0] + timedelta(minutes=15)
    entry = _assert_queue_parity(enrolled, "test-course")
    assert (entry["due_cards"], entry["new_cards"], entry["scheduled_cards"]) == (2, 1, 0)

    assert (
        enrolled.post("/api/v1/courses/test-course/cards/replicate-card/reviews", json={"rating": "good"}).status_code
        == 201
    )
    entry = _assert_queue_parity(enrolled, "test-course")
    assert (entry["due_cards"], entry["new_cards"], entry["scheduled_cards"]) == (1, 1, 1)

    # Advance 2 days: both reviewed cards are due, standard-card remains new.
    clock[0] = clock[0] + timedelta(days=2)
    entry = _assert_queue_parity(enrolled, "test-course")
    assert (entry["due_cards"], entry["new_cards"], entry["scheduled_cards"]) == (2, 1, 0)

    # Equal-timestamp tie-break on standard-card: larger id wins in both endpoints.
    user_id = enrolled.get("/api/v1/auth/session").json()["user"]["id"]
    standard_card = next(
        card
        for card in app.state.content.course_retrieval_cards_cached("test-course")
        if card.id == "standard-card"
    )
    digest = standard_card.digest
    tied_time = clock[0]
    with app.state.sessions() as db:
        db.add_all(
            [
                CardReview(
                    id="00000000-0000-0000-0000-000000000001",
                    user_id=user_id,
                    course_id="test-course",
                    lesson_id="lesson-three",
                    card_id="standard-card",
                    content_version="0.1.0",
                    card_sha256=digest,
                    policy_version="retrieval-schedule-v1",
                    rating="again",
                    repetitions=0,
                    ease=2.3,
                    interval_days=0.0,
                    due_at=tied_time - timedelta(minutes=5),
                    reviewed_at=tied_time,
                ),
                CardReview(
                    id="ffffffff-ffff-ffff-ffff-ffffffffffff",
                    user_id=user_id,
                    course_id="test-course",
                    lesson_id="lesson-three",
                    card_id="standard-card",
                    content_version="0.1.0",
                    card_sha256=digest,
                    policy_version="retrieval-schedule-v1",
                    rating="good",
                    repetitions=1,
                    ease=2.5,
                    interval_days=1.0,
                    due_at=tied_time + timedelta(days=1),
                    reviewed_at=tied_time,
                ),
            ]
        )
        db.commit()

    entry = _assert_queue_parity(enrolled, "test-course")
    assert (entry["due_cards"], entry["new_cards"], entry["scheduled_cards"]) == (2, 0, 1)


def test_learning_summary_stale_card_digest_counts_as_new(enrolled, content_root):
    assert (
        enrolled.post("/api/v1/courses/test-course/cards/control-card/reviews", json={"rating": "easy"}).status_code
        == 201
    )
    before = _assert_queue_parity(enrolled, "test-course")
    assert before["due_cards"] == 0
    assert before["new_cards"] == 0
    assert before["scheduled_cards"] == 1

    # Edit card text so the persisted CardReview.card_sha256 becomes stale.
    cards_path = content_root / "courses" / "test-course" / "question-banks" / "retrieval-cards.json"
    package = json.loads(cards_path.read_text())
    package["cards"][0]["back"] = "Updated wording invalidating previous card digest."
    cards_path.write_text(json.dumps(package))
    bump_mtime(cards_path)

    after = _assert_queue_parity(enrolled, "test-course")
    assert after["due_cards"] == 0
    assert after["new_cards"] == 1
    assert after["scheduled_cards"] == 0


def test_learning_summary_ignores_deleted_lessons_and_missing_courses(app, enrolled):
    user_id = enrolled.get("/api/v1/auth/session").json()["user"]["id"]
    with app.state.sessions() as db:
        # Stale progress row for a removed/renamed lesson ID must not inflate completed_lessons.
        db.add(Progress(user_id=user_id, course_id="test-course", lesson_id="deleted-lesson", completed=True))
        # Enrollment for a removed course ID must be skipped cleanly without 500.
        db.add(Enrollment(user_id=user_id, course_id="removed-course", content_version="0.1.0"))
        # Stale review row with mismatched digest on test-course must not crash or hide new count.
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
                "due_cards": 0,
                "new_cards": 1,
                "scheduled_cards": 0,
                "total_cards": 1,
                "attempted_questions": 0,
                "total_questions": 7,
                "provisional_mastered_objectives": 0,
                "total_objectives": 4,
                "next_lesson_id": "lesson-one",
                "next_lesson_title": "Experiment",
            }
        ]
    }


def test_learning_summary_skips_outdated_content_version_until_upgraded(app, enrolled, content_root):
    # Clone and enroll a second current course alongside test-course, with progress and a scheduled card.
    _clone_fixture_course(content_root, "current-course")
    assert enrolled.post("/api/v1/enrollments", json={"course_id": "current-course"}).status_code == 201
    assert enrolled.patch("/api/v1/progress/current-course/lesson-one", json={"completed": True}).status_code == 200
    assert (
        enrolled.post("/api/v1/courses/current-course/cards/control-card/reviews", json={"rating": "good"}).status_code
        == 201
    )

    initial = enrolled.get("/api/v1/learning/summary")
    assert initial.status_code == 200
    assert {item["course_id"] for item in initial.json()["courses"]} == {"test-course", "current-course"}

    # Bump authored version of test-course on disk so its enrollment is pinned to an older version.
    manifest_path = content_root / "courses" / "test-course" / "course.json"
    manifest = json.loads(manifest_path.read_text())
    manifest["version"] = "0.2.0"
    manifest_path.write_text(json.dumps(manifest))
    bump_mtime(manifest_path)

    # Current course still appears with accurate counts; only outdated test-course is omitted.
    outdated_response = enrolled.get("/api/v1/learning/summary")
    assert outdated_response.status_code == 200
    assert outdated_response.json() == {
        "courses": [
            {
                "course_id": "current-course",
                "completed_lessons": 1,
                "total_lessons": 1,
                "due_cards": 0,
                "new_cards": 0,
                "scheduled_cards": 1,
                "total_cards": 1,
                "attempted_questions": 0,
                "total_questions": 7,
                "provisional_mastered_objectives": 0,
                "total_objectives": 4,
                "next_lesson_id": None,
                "next_lesson_title": None,
            }
        ]
    }
    _assert_queue_parity(enrolled, "current-course")

    # Explicitly upgrading the test-course enrollment version restores it alongside current-course.
    upgrade = enrolled.put("/api/v1/enrollments/test-course/version")
    assert upgrade.status_code == 200
    assert upgrade.json()["content_version"] == "0.2.0"

    restored = enrolled.get("/api/v1/learning/summary")
    assert restored.status_code == 200
    by_id = {item["course_id"]: item for item in restored.json()["courses"]}
    assert set(by_id) == {"test-course", "current-course"}
    assert by_id["current-course"] == {
        "course_id": "current-course",
        "completed_lessons": 1,
        "total_lessons": 1,
        "due_cards": 0,
        "new_cards": 0,
        "scheduled_cards": 1,
        "total_cards": 1,
        "attempted_questions": 0,
        "total_questions": 7,
        "provisional_mastered_objectives": 0,
        "total_objectives": 4,
        "next_lesson_id": None,
        "next_lesson_title": None,
    }
    assert by_id["test-course"] == {
        "course_id": "test-course",
        "completed_lessons": 0,
        "total_lessons": 1,
        "due_cards": 0,
        "new_cards": 1,
        "scheduled_cards": 0,
        "total_cards": 1,
        "attempted_questions": 0,
        "total_questions": 7,
        "provisional_mastered_objectives": 0,
        "total_objectives": 4,
        "next_lesson_id": "lesson-one",
        "next_lesson_title": "Experiment",
    }


def test_learning_summary_all_outdated_skips_progress_and_review_queries(app, enrolled, content_root):
    manifest_path = content_root / "courses" / "test-course" / "course.json"
    manifest = json.loads(manifest_path.read_text())
    manifest["version"] = "0.2.0"
    manifest_path.write_text(json.dumps(manifest))
    bump_mtime(manifest_path)

    with count_sql(app.state.engine) as statements:
        outdated_response = enrolled.get("/api/v1/learning/summary")

    assert outdated_response.status_code == 200
    assert outdated_response.json() == {"courses": []}
    assert all(
        "card_reviews" not in stmt and "progress" not in stmt and "attempts" not in stmt
        for stmt in statements
    )


def test_enrollments_and_learning_summary_ordering(app, enrolled, content_root):
    for extra_id in ("course-b", "course-a", "course-c"):
        _clone_fixture_course(content_root, extra_id)
        assert enrolled.post("/api/v1/enrollments", json={"course_id": extra_id}).status_code == 201

    base_time = now()
    timestamps = {
        "course-c": base_time + timedelta(seconds=20),
        "course-b": base_time + timedelta(seconds=10),
        "course-a": base_time + timedelta(seconds=10),
        "test-course": base_time,
    }
    user_id = enrolled.get("/api/v1/auth/session").json()["user"]["id"]
    with app.state.sessions() as db:
        for item in db.scalars(select(Enrollment).where(Enrollment.user_id == user_id)):
            item.created_at = timestamps[item.course_id]
        db.commit()

    expected_order = ["course-c", "course-a", "course-b", "test-course"]

    enrollments_order = [item["course_id"] for item in enrolled.get("/api/v1/enrollments").json()]
    summary_order = [item["course_id"] for item in enrolled.get("/api/v1/learning/summary").json()["courses"]]
    assert enrollments_order == expected_order
    assert summary_order == expected_order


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

        # User B marks 2 lessons completed, schedules 2 cards, and completes an objective
        # via attempts + an adjusted instructor appeal override.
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
        assert (
            user_b.post(
                "/api/v1/courses/test-course/questions/numeric/attempts",
                json={"response": "80 μmol/min"},
            ).status_code
            == 201
        )
        assert (
            user_b.post(
                "/api/v1/courses/test-course/questions/multi/attempts",
                json={"response": [0, 1, 2]},
            ).status_code
            == 201
        )
        b_choice_wrong = user_b.post(
            "/api/v1/courses/test-course/questions/choice/attempts",
            json={"response": 1},
        )
        assert b_choice_wrong.status_code == 201
        b_user_id = b_session["user"]["id"]
        with app.state.sessions() as db:
            appeal = Appeal(
                attempt_id=b_choice_wrong.json()["id"],
                user_id=b_user_id,
                reason="Equivalent rationale verified by instructor.",
            )
            db.add(appeal)
            db.flush()
            db.add(
                AppealReview(
                    appeal_id=appeal.id,
                    reviewer_user_id=None,
                    reviewer_email="instructor@example.com",
                    decision="adjusted",
                    review_note="Awarding full practice points after review.",
                    override_score=2.0,
                )
            )
            db.commit()

        # User A's summary remains completely unaffected by User B's attempts and appeal override.
        summary_a = user_a.get("/api/v1/learning/summary").json()["courses"][0]
        assert summary_a == {
            "course_id": "test-course",
            "completed_lessons": 0,
            "total_lessons": 3,
            "due_cards": 0,
            "new_cards": 3,
            "scheduled_cards": 0,
            "total_cards": 3,
            "attempted_questions": 0,
            "total_questions": 7,
            "provisional_mastered_objectives": 0,
            "total_objectives": 4,
            "next_lesson_id": "lesson-one",
            "next_lesson_title": "Experiment",
        }

        summary_b = user_b.get("/api/v1/learning/summary").json()["courses"][0]
        assert summary_b == {
            "course_id": "test-course",
            "completed_lessons": 2,
            "total_lessons": 3,
            "due_cards": 0,
            "new_cards": 1,
            "scheduled_cards": 2,
            "total_cards": 3,
            "attempted_questions": 3,
            "total_questions": 7,
            "provisional_mastered_objectives": 1,
            "total_objectives": 4,
            "next_lesson_id": "lesson-three",
            "next_lesson_title": "Standards",
        }
        _assert_gradebook_objective_parity(user_b, "test-course")


def test_learning_summary_attempted_questions_next_lesson_and_version_isolation(
    enrolled, content_root
):
    _add_second_lesson_and_cards(content_root)

    # Complete lesson-one and lesson-three -> next unread lesson is lesson-two ("Replicates").
    assert enrolled.patch("/api/v1/progress/test-course/lesson-one", json={"completed": True}).status_code == 200
    assert enrolled.patch("/api/v1/progress/test-course/lesson-three", json={"completed": True}).status_code == 200

    # Submit repeated attempts on "choice" plus one attempt on "numeric": distinct attempted_questions == 2.
    assert (
        enrolled.post("/api/v1/courses/test-course/questions/choice/attempts", json={"response": 1}).status_code
        == 201
    )
    assert (
        enrolled.post("/api/v1/courses/test-course/questions/choice/attempts", json={"response": 0}).status_code
        == 201
    )
    assert (
        enrolled.post(
            "/api/v1/courses/test-course/questions/numeric/attempts", json={"response": "80 μmol/min"}
        ).status_code
        == 201
    )

    entry = enrolled.get("/api/v1/learning/summary").json()["courses"][0]
    assert entry["attempted_questions"] == 2
    assert entry["total_questions"] == 7
    assert entry["next_lesson_id"] == "lesson-two"
    assert entry["next_lesson_title"] == "Replicates"

    # Completing the remaining lesson clears next_lesson_id and next_lesson_title.
    assert enrolled.patch("/api/v1/progress/test-course/lesson-two", json={"completed": True}).status_code == 200
    completed_entry = enrolled.get("/api/v1/learning/summary").json()["courses"][0]
    assert completed_entry["completed_lessons"] == 3
    assert completed_entry["next_lesson_id"] is None
    assert completed_entry["next_lesson_title"] is None

    # Removing an attempted question from practice.json never lets attempted_questions exceed total_questions.
    bank_path = content_root / "courses" / "test-course" / "question-banks" / "practice.json"
    bank = json.loads(bank_path.read_text(encoding="utf-8"))
    bank["questions"] = [q for q in bank["questions"] if q["id"] != "numeric"]
    bank_path.write_text(json.dumps(bank), encoding="utf-8")
    bump_mtime(bank_path)

    trimmed = enrolled.get("/api/v1/learning/summary").json()["courses"][0]
    assert trimmed["total_questions"] == 6
    assert trimmed["attempted_questions"] == 1
    assert trimmed["attempted_questions"] <= trimmed["total_questions"]

    # Upgrading course version isolates stale 0.1.0 attempts from 0.2.0 attempted_questions.
    manifest_path = content_root / "courses" / "test-course" / "course.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["version"] = "0.2.0"
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    bump_mtime(manifest_path)

    assert enrolled.put("/api/v1/enrollments/test-course/version").status_code == 200
    upgraded = enrolled.get("/api/v1/learning/summary").json()["courses"][0]
    assert upgraded["attempted_questions"] == 0
    assert upgraded["total_questions"] == 6

    # Submitting a new attempt on 0.2.0 increments attempted_questions cleanly.
    assert (
        enrolled.post("/api/v1/courses/test-course/questions/choice/attempts", json={"response": 0}).status_code
        == 201
    )
    after_new_attempt = enrolled.get("/api/v1/learning/summary").json()["courses"][0]
    assert after_new_attempt["attempted_questions"] == 1
    assert after_new_attempt["total_questions"] == 6


def test_learning_summary_avoids_n_plus_one_queries(app, enrolled, content_root):
    def count_summary_queries() -> tuple[int, list[dict]]:
        with count_sql(app.state.engine) as statements:
            response = enrolled.get("/api/v1/learning/summary")
        assert response.status_code == 200
        return len(statements), response.json()["courses"]

    # 1 enrolled course with attempt + card review + progress
    assert enrolled.post("/api/v1/courses/test-course/questions/choice/attempts", json={"response": 0}).status_code == 201
    assert enrolled.post("/api/v1/courses/test-course/cards/control-card/reviews", json={"rating": "good"}).status_code == 201
    count_one, courses_one = count_summary_queries()
    assert len(courses_one) == 1

    # Expand to 3 enrolled courses, each with attempts, progress, and card reviews
    for extra_id in ("extra-course-a", "extra-course-b"):
        _clone_fixture_course(content_root, extra_id)
        assert enrolled.post("/api/v1/enrollments", json={"course_id": extra_id}).status_code == 201
        assert enrolled.post(f"/api/v1/courses/{extra_id}/questions/choice/attempts", json={"response": 0}).status_code == 201
        assert enrolled.post(f"/api/v1/courses/{extra_id}/cards/control-card/reviews", json={"rating": "easy"}).status_code == 201

    count_three, courses_three = count_summary_queries()
    assert len(courses_three) == 3
    # 2 auth lookups (session + user) + 1 Enrollment + 1 Progress + 1 CardReview window + 1 Attempt distinct = 6.
    assert count_one == count_three == 6


def test_learning_summary_logs_missing_and_invalid_content_without_pii(
    app, client, content_root, caplog, monkeypatch
):
    secret_email = "pii-sentinel-learner@example.com"
    reg = client.post(
        "/api/v1/auth/register",
        json={"email": secret_email, "password": "correct-horse-battery-staple"},
    )
    assert reg.status_code == 201
    csrf_token = reg.json()["csrf_token"]
    user_id = reg.json()["user"]["id"]
    session_cookie = client.cookies.get("courselab_session", "")
    client.headers["X-CSRF-Token"] = csrf_token
    assert client.post("/api/v1/enrollments", json={"course_id": "test-course"}).status_code == 201

    # Create a broken course directory with invalid JSON to trigger ContentInvalid.
    broken_dir = content_root / "courses" / "broken-course"
    broken_dir.mkdir(parents=True)
    (broken_dir / "course.json").write_text("{not valid json", encoding="utf-8")

    with app.state.sessions() as db:
        db.add(Enrollment(user_id=user_id, course_id="missing-course", content_version="0.1.0"))
        db.add(Enrollment(user_id=user_id, course_id="broken-course", content_version="0.1.0"))
        db.commit()

    # Guard against alembic/env.py fileConfig(disable_existing_loggers=True) in earlier tests.
    summary_logger = logging.getLogger("courselab.enrollments")
    monkeypatch.setattr(summary_logger, "disabled", False)
    monkeypatch.setattr(summary_logger, "propagate", True)
    with caplog.at_level(logging.WARNING, logger="courselab.enrollments"):
        response = client.get("/api/v1/learning/summary")

    assert response.status_code == 200
    assert [item["course_id"] for item in response.json()["courses"]] == ["test-course"]

    warning_messages = [
        record.getMessage() for record in caplog.records if record.levelno == logging.WARNING
    ]
    error_messages = [
        record.getMessage() for record in caplog.records if record.levelno == logging.ERROR
    ]
    assert any("missing-course" in message and "endpoint=learning_summary" in message for message in warning_messages)
    assert any("broken-course" in message and "endpoint=learning_summary" in message for message in error_messages)

    all_logs = "\n".join(record.getMessage() for record in caplog.records)
    for pii_value in (user_id, secret_email, csrf_token, session_cookie):
        if pii_value:
            assert pii_value not in all_logs


def test_course_summary_metadata_cache_hit_invalidation_and_lock_free_manifest(content_root, monkeypatch):
    repository = ContentRepository(content_root)

    # Verify manifest() never holds _cache_lock during copy.deepcopy (both store and hit paths).
    real_deepcopy = content_module.copy.deepcopy
    lock_free_observations: list[bool] = []

    def check_lock_free_deepcopy(obj):
        acquired_by_other_thread: list[bool] = []

        def probe():
            got_lock = repository._cache_lock.acquire(blocking=False)
            acquired_by_other_thread.append(got_lock)
            if got_lock:
                repository._cache_lock.release()

        thread = threading.Thread(target=probe)
        thread.start()
        thread.join()
        lock_free_observations.append(acquired_by_other_thread[0])
        return real_deepcopy(obj)

    monkeypatch.setattr(content_module.copy, "deepcopy", check_lock_free_deepcopy)
    m1 = repository.manifest("test-course")
    m2 = repository.manifest("test-course")
    assert m1 == m2 and m1 is not m2
    assert lock_free_observations == [True, True]
    monkeypatch.setattr(content_module.copy, "deepcopy", real_deepcopy)

    # Track file reads and SHA-256 digest calls for course_summary_metadata().
    fresh_repo = ContentRepository(content_root)
    reads: list[str] = []
    digest_calls: list[str] = []
    original_read = fresh_repo._read
    original_digest = content_module.card_digest

    def counting_read(course_id, relative):
        reads.append(relative)
        return original_read(course_id, relative)

    def counting_digest(course_id, card):
        digest_calls.append(card["id"])
        return original_digest(course_id, card)

    monkeypatch.setattr(fresh_repo, "_read", counting_read)
    monkeypatch.setattr(content_module, "card_digest", counting_digest)

    meta1 = fresh_repo.course_summary_metadata("test-course")
    assert meta1.version == "0.1.0"
    assert meta1.title == "Fixture"
    assert meta1.lessons == (("lesson-one", "Experiment"),)
    assert meta1.authored_lesson_ids == frozenset({"lesson-one"})
    assert len(meta1.card_digests) == 1
    assert meta1.published_question_ids == frozenset(
        {"choice", "numeric", "multi", "symbolic", "data", "structured", "graph"}
    )
    assert meta1.authored_objective_ids == (
        "objective",
        "symbolic-objective",
        "data-objective",
        "structured-objective",
    )
    assert len(meta1.question_objective_specs) == 7
    assert reads == [
        "course.json",
        "question-banks/retrieval-cards.json",
        "question-banks/practice.json",
    ]
    assert digest_calls == ["control-card"]

    # Cache hit returns the exact same immutable object with zero reads and zero SHA-256 work.
    meta2 = fresh_repo.course_summary_metadata("test-course")
    assert meta2 is meta1
    assert reads == [
        "course.json",
        "question-banks/retrieval-cards.json",
        "question-banks/practice.json",
    ]
    assert digest_calls == ["control-card"]

    # Editing retrieval-cards.json invalidates the cache immediately.
    cards_path = content_root / "courses" / "test-course" / "question-banks" / "retrieval-cards.json"
    cards = json.loads(cards_path.read_text(encoding="utf-8"))
    cards["cards"][0]["back"] = "Edited card back text."
    cards_path.write_text(json.dumps(cards), encoding="utf-8")
    bump_mtime(cards_path)

    meta3 = fresh_repo.course_summary_metadata("test-course")
    assert meta3 is not meta1
    assert meta3.card_digests != meta1.card_digests
    assert len(digest_calls) == 2

    # Subsequent call hits cache again without re-reading or re-hashing.
    meta4 = fresh_repo.course_summary_metadata("test-course")
    assert meta4 is meta3
    assert len(digest_calls) == 2

    # Editing practice.json invalidates _summary_cache immediately without re-hashing cards.
    practice_path = content_root / "courses" / "test-course" / "question-banks" / "practice.json"
    practice = json.loads(practice_path.read_text(encoding="utf-8"))
    practice["questions"][0]["visibility"] = "restricted"
    practice_path.write_text(json.dumps(practice), encoding="utf-8")
    bump_mtime(practice_path)

    meta_practice = fresh_repo.course_summary_metadata("test-course")
    assert meta_practice is not meta4
    assert "choice" not in meta_practice.published_question_ids
    assert len(meta_practice.published_question_ids) == 6
    assert len(digest_calls) == 2

    # Editing course.json invalidates the cache immediately.
    manifest_path = content_root / "courses" / "test-course" / "course.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["version"] = "0.2.0"
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    bump_mtime(manifest_path)

    meta5 = fresh_repo.course_summary_metadata("test-course")
    assert meta5.version == "0.2.0"
    assert meta5 is not meta_practice

    # package_snapshot mode computes directly without touching _summary_cache.
    archived_repo = ContentRepository(
        content_root,
        package_snapshot=("test-course", fresh_repo.package_files("test-course")),
        archived_version="0.2.0",
    )
    archived_meta = archived_repo.course_summary_metadata("test-course")
    assert archived_meta == meta5
    assert archived_repo._summary_cache == {}


def test_current_card_reviews_lives_in_retrieval_domain_module():
    class _StubReview:
        def __init__(self, card_sha256: str):
            self.card_sha256 = card_sha256

    reviews = [_StubReview("aaa"), _StubReview("bbb"), _StubReview("aaa")]
    assert len(current_card_reviews(reviews, "aaa")) == 2
    assert not hasattr(enrollments_module, "current_card_reviews")


def _assert_gradebook_objective_parity(client: TestClient, course_id: str) -> dict:
    gradebook = client.get(f"/api/v1/gradebook/{course_id}").json()
    summary_courses = client.get("/api/v1/learning/summary").json()["courses"]
    entry = next(item for item in summary_courses if item["course_id"] == course_id)
    expected_total = len(gradebook["objective_evidence"])
    expected_mastered = sum(
        1
        for evidence in gradebook["objective_evidence"].values()
        if evidence["status"] == "provisional_practice_mastery"
    )
    assert entry["total_objectives"] == expected_total
    assert entry["provisional_mastered_objectives"] == expected_mastered
    return entry


def test_learning_summary_provisional_objectives_match_gradebook_with_overrides_and_version_isolation(
    app, enrolled, content_root
):
    # Enroll a second course to confirm per-course isolation alongside SQL ROW_NUMBER() collapse.
    _clone_fixture_course(content_root, "second-course")
    assert enrolled.post("/api/v1/enrollments", json={"course_id": "second-course"}).status_code == 201

    # Baseline: 0 mastered of 4 authored objectives on both courses.
    entry0 = _assert_gradebook_objective_parity(enrolled, "test-course")
    assert entry0["provisional_mastered_objectives"] == 0
    assert entry0["total_objectives"] == 4
    second0 = _assert_gradebook_objective_parity(enrolled, "second-course")
    assert second0["attempted_questions"] == 0
    assert second0["provisional_mastered_objectives"] == 0

    # Multiple retries on "numeric" (wrong 0 -> right 1 -> wrong 0) must collapse in SQL to best score 1.
    assert (
        enrolled.post(
            "/api/v1/courses/test-course/questions/numeric/attempts",
            json={"response": "10 μmol/min"},
        ).status_code
        == 201
    )
    assert (
        enrolled.post(
            "/api/v1/courses/test-course/questions/numeric/attempts",
            json={"response": "80 μmol/min"},
        ).status_code
        == 201
    )
    assert (
        enrolled.post(
            "/api/v1/courses/test-course/questions/numeric/attempts",
            json={"response": "20 μmol/min"},
        ).status_code
        == 201
    )
    entry1 = _assert_gradebook_objective_parity(enrolled, "test-course")
    assert entry1["attempted_questions"] == 1
    assert entry1["provisional_mastered_objectives"] == 0

    # Complete all 3 items for "objective" with < 80% performance (choice wrong twice 0/2, numeric 1/1, multi 3/3 -> 4/6 = 66.7%).
    choice_wrong = enrolled.post(
        "/api/v1/courses/test-course/questions/choice/attempts",
        json={"response": 1},
    )
    assert choice_wrong.status_code == 201
    choice_attempt_id = choice_wrong.json()["id"]
    assert (
        enrolled.post(
            "/api/v1/courses/test-course/questions/choice/attempts",
            json={"response": 1},
        ).status_code
        == 201
    )
    assert (
        enrolled.post(
            "/api/v1/courses/test-course/questions/multi/attempts",
            json={"response": [0, 1, 2]},
        ).status_code
        == 201
    )
    entry2 = _assert_gradebook_objective_parity(enrolled, "test-course")
    assert entry2["attempted_questions"] == 3
    assert entry2["provisional_mastered_objectives"] == 0

    # Upheld appeal review (no override_score) leaves provisional_mastered_objectives at 0.
    user_id = enrolled.get("/api/v1/auth/session").json()["user"]["id"]
    with app.state.sessions() as db:
        appeal = Appeal(
            attempt_id=choice_attempt_id,
            user_id=user_id,
            reason="Instructor verified equivalent vehicle-control rationale.",
        )
        db.add(appeal)
        db.flush()
        review = AppealReview(
            appeal_id=appeal.id,
            reviewer_user_id=None,
            reviewer_email="instructor@example.com",
            decision="upheld",
            review_note="Automatic scoring confirmed on first check.",
            override_score=None,
        )
        db.add(review)
        db.commit()
        review_id = review.id

    entry_upheld = _assert_gradebook_objective_parity(enrolled, "test-course")
    assert entry_upheld["provisional_mastered_objectives"] == 0

    # Adjusted instructor appeal review lifts the first choice attempt from 0 -> 2 (beating the unadjusted 0 retry)
    # so SQL ROW_NUMBER() selects the adjusted 2.0 row (6/6 = 100%) -> provisional_practice_mastery!
    with app.state.sessions() as db:
        stored_review = db.get(AppealReview, review_id)
        stored_review.decision = "adjusted"
        stored_review.override_score = 2.0
        stored_review.review_note = "Awarding full practice points after review."
        db.commit()

    # Submit failing attempts on "numeric", "choice", and "multi" for second-course alongside
    # test-course's passing/overridden attempts to verify per-course SQL partition isolation.
    assert (
        enrolled.post(
            "/api/v1/courses/second-course/questions/numeric/attempts",
            json={"response": "10 μmol/min"},
        ).status_code
        == 201
    )
    assert (
        enrolled.post(
            "/api/v1/courses/second-course/questions/choice/attempts",
            json={"response": 1},
        ).status_code
        == 201
    )
    assert (
        enrolled.post(
            "/api/v1/courses/second-course/questions/multi/attempts",
            json={"response": [3]},
        ).status_code
        == 201
    )

    # Still strictly 6 SQL queries across 2 enrolled courses with retries and adjusted appeal joins!
    with count_sql(app.state.engine) as statements:
        summary_after_override = enrolled.get("/api/v1/learning/summary")
    assert summary_after_override.status_code == 200
    assert len(statements) == 6

    entry3 = _assert_gradebook_objective_parity(enrolled, "test-course")
    assert entry3["attempted_questions"] == 3
    assert entry3["provisional_mastered_objectives"] == 1
    assert entry3["total_objectives"] == 4
    second3 = _assert_gradebook_objective_parity(enrolled, "second-course")
    assert second3["attempted_questions"] == 3
    assert second3["provisional_mastered_objectives"] == 0

    # Adding an authored objective with no tagged questions increases total_objectives to 5 ("no_items").
    manifest_path = content_root / "courses" / "test-course" / "course.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["lesson_objectives"].append(
        {"id": "uncovered-objective", "description": "Untagged objective", "bloom": "evaluate"}
    )
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    bump_mtime(manifest_path)

    entry4 = _assert_gradebook_objective_parity(enrolled, "test-course")
    assert entry4["provisional_mastered_objectives"] == 1
    assert entry4["total_objectives"] == 5

    # Upgrading course version isolates prior version's mastered objectives back to 0.
    manifest["version"] = "0.2.0"
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    bump_mtime(manifest_path)
    assert enrolled.put("/api/v1/enrollments/test-course/version").status_code == 200

    entry5 = _assert_gradebook_objective_parity(enrolled, "test-course")
    assert entry5["provisional_mastered_objectives"] == 0
    assert entry5["total_objectives"] == 5


def test_learning_summary_preserves_distinct_objective_id_snapshots_on_same_question_version(
    app, enrolled, content_root
):
    course_dir = content_root / "courses" / "test-course"
    manifest_path = course_dir / "course.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["lesson_objectives"] = [
        {"id": "obj-1", "description": "Primary objective", "bloom": "analyze"},
        {"id": "obj-2", "description": "Added objective without version bump", "bloom": "apply"},
    ]
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    bump_mtime(manifest_path)

    practice_path = course_dir / "question-banks" / "practice.json"
    practice = json.loads(practice_path.read_text(encoding="utf-8"))
    for question in practice["questions"]:
        if question["id"] in {"choice", "numeric", "multi"}:
            question["objective_ids"] = ["obj-1", "obj-2"]
    practice_path.write_text(json.dumps(practice), encoding="utf-8")
    bump_mtime(practice_path)

    # Attempt numeric (1/1; 2 sig figs via "80.") and partial multi (2/3) tagged with both ["obj-1", "obj-2"].
    numeric_attempt = enrolled.post(
        "/api/v1/courses/test-course/questions/numeric/attempts",
        json={"response": "80. μmol/min"},
    )
    assert numeric_attempt.status_code == 201
    assert numeric_attempt.json()["score"] == 1.0
    partial_multi = enrolled.post(
        "/api/v1/courses/test-course/questions/multi/attempts",
        json={"response": [0, 1]},
    )
    assert partial_multi.status_code == 201
    assert partial_multi.json()["score"] == 2.0

    # Insert three attempts on "choice" on the SAME (course_id, question_id, content_version):
    # - Higher-scoring snapshot ["obj-1"] (2.0/2.0)
    # - Lower-scoring snapshot ["obj-1", "obj-2"] (1.0/2.0)
    # - Identical-tag retry ["obj-1", "obj-2"] (0.0/2.0) that must collapse in SQL.
    user_id = enrolled.get("/api/v1/auth/session").json()["user"]["id"]
    base_time = now()
    with app.state.sessions() as db:
        db.add_all(
            [
                Attempt(
                    user_id=user_id,
                    course_id="test-course",
                    question_id="choice",
                    content_version="0.1.0",
                    response={"response": 0},
                    score=2.0,
                    max_score=2.0,
                    result={"correct": True},
                    objective_ids=["obj-1"],
                    created_at=base_time,
                ),
                Attempt(
                    user_id=user_id,
                    course_id="test-course",
                    question_id="choice",
                    content_version="0.1.0",
                    response={"response": 0},
                    score=1.0,
                    max_score=2.0,
                    result={"correct": False},
                    objective_ids=["obj-1", "obj-2"],
                    created_at=base_time + timedelta(seconds=1),
                ),
                Attempt(
                    user_id=user_id,
                    course_id="test-course",
                    question_id="choice",
                    content_version="0.1.0",
                    response={"response": 1},
                    score=0.0,
                    max_score=2.0,
                    result={"correct": False},
                    objective_ids=["obj-1", "obj-2"],
                    created_at=base_time + timedelta(seconds=2),
                ),
            ]
        )
        db.commit()

    # Step 1: obj-1 uses 2.0 -> 5/6 = 83.3% (mastered); obj-2 uses 1.0 -> 4/6 = 66.7% (needs_practice).
    entry1 = _assert_gradebook_objective_parity(enrolled, "test-course")
    assert entry1["attempted_questions"] == 3
    assert entry1["provisional_mastered_objectives"] == 1

    # Step 2: Retrying multi for full 3/3 lifts obj-2 to 5/6 = 83.3% (mastered), proving the
    # lower-scoring ["obj-1", "obj-2"] snapshot on "choice" survived SQL collapse alongside ["obj-1"].
    assert (
        enrolled.post(
            "/api/v1/courses/test-course/questions/multi/attempts",
            json={"response": [0, 1, 2]},
        ).status_code
        == 201
    )
    entry2 = _assert_gradebook_objective_parity(enrolled, "test-course")
    assert entry2["attempted_questions"] == 3
    assert entry2["provisional_mastered_objectives"] == 2

    # Direct query verification: identical-tag retry collapsed, distinct snapshots survived in best-score order.
    with app.state.sessions() as db:
        best_by_course = best_attempts_by_course_and_question(
            db, user_id, [("test-course", "0.1.0")]
        )
    assert best_by_course["test-course"]["choice"] == [
        BestQuestionAttempt(effective_score=2.0, max_score=2.0, objective_ids=("obj-1",)),
        BestQuestionAttempt(effective_score=1.0, max_score=2.0, objective_ids=("obj-1", "obj-2")),
    ]
