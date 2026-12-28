import json
import logging
from datetime import datetime, timedelta
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from courselab import retrieval_routes as retrieval_module
from courselab.db import Enrollment
from courselab.retrieval import (
    MAX_INTERVAL_DAYS,
    MIN_EASE,
    RATINGS,
    ScheduleState,
    card_digest,
    next_state,
)
from tests._helpers import bump_mtime, count_sql

ORIGIN = "http://localhost:8080"

START = datetime(2026, 10, 7, 12, 0, 0)
CARD = {"id": "control-card", "lesson_id": "lesson-one", "front": "Front", "back": "Back"}


def test_good_sequence_follows_published_intervals():
    first = next_state(None, "good", START)
    second = next_state(first, "good", first.due_at)
    third = next_state(second, "good", second.due_at)
    assert [first.interval_days, second.interval_days, third.interval_days] == [1.0, 6.0, 15.0]
    assert [first.repetitions, second.repetitions, third.repetitions] == [1, 2, 3]
    assert first.due_at == START + timedelta(days=1)
    assert third.ease == 2.5


def test_again_restarts_sequence_and_returns_card_after_relearn_delay():
    learned = next_state(next_state(None, "good", START), "good", START)
    lapsed = next_state(learned, "again", START)
    assert lapsed.repetitions == 0
    assert lapsed.interval_days == 0.0
    assert lapsed.due_at == START + timedelta(minutes=10)
    assert lapsed.ease == pytest.approx(learned.ease - 0.2)
    relearned = next_state(lapsed, "good", lapsed.due_at)
    assert relearned.interval_days == 1.0


@pytest.mark.parametrize("prior", [
    None,
    ScheduleState(1, 2.5, 1.0, START),
    ScheduleState(2, 2.5, 6.0, START),
    ScheduleState(5, 1.3, 40.0, START),
    ScheduleState(3, 3.0, 20.0, START),
])
def test_ratings_order_intervals_from_any_state(prior):
    intervals = {rating: next_state(prior, rating, START).interval_days for rating in RATINGS}
    assert intervals["again"] < intervals["hard"] <= intervals["good"] < intervals["easy"]


def test_ease_is_bounded_and_interval_is_capped():
    state = None
    for _ in range(12):
        state = next_state(state, "again", START)
    assert state.ease == MIN_EASE
    long_state = ScheduleState(9, 3.0, 300.0, START)
    capped = next_state(long_state, "easy", START)
    assert capped.interval_days == MAX_INTERVAL_DAYS
    assert capped.ease == 3.0


def test_unknown_rating_is_rejected():
    with pytest.raises(ValueError):
        next_state(None, "perfect", START)


def test_card_digest_tracks_visible_text_and_identity():
    base = card_digest("test-course", CARD)
    assert base == card_digest("test-course", dict(CARD))
    assert base != card_digest("test-course", {**CARD, "back": "Edited back"})
    assert base != card_digest("other-course", CARD)


def review(client, rating, card_id="control-card"):
    return client.post(f"/api/v1/courses/test-course/cards/{card_id}/reviews", json={"rating": rating})


def test_review_requires_session_enrollment_and_csrf(client, guest):
    assert client.get("/api/v1/reviews/test-course").status_code in {401, 403}
    assert review(guest, "good").status_code == 403
    assert guest.post("/api/v1/enrollments", json={"course_id": "test-course"}).status_code == 201
    token = guest.headers.pop("X-CSRF-Token")
    assert review(guest, "good").status_code == 403
    guest.headers["X-CSRF-Token"] = token
    assert review(guest, "good").status_code == 201


def test_review_validates_rating_and_card(enrolled):
    assert review(enrolled, "perfect").status_code == 422
    assert review(enrolled, "good", card_id="missing-card").status_code == 404


def test_new_card_is_scheduled_and_queue_reports_it(enrolled, monkeypatch):
    queue = enrolled.get("/api/v1/reviews/test-course").json()
    assert queue["counts"] == {"due": 0, "new": 1, "upcoming": 0}
    assert queue["new"][0]["card_id"] == "control-card"
    assert queue["new"][0]["lesson_title"] == "Experiment"
    assert queue["new"][0]["schedule"] is None
    assert "not a practice score" in queue["limitations"]

    saved = review(enrolled, "good")
    assert saved.status_code == 201
    schedule = saved.json()["schedule"]
    assert schedule["interval_days"] == 1.0
    assert schedule["review_count"] == 1
    assert schedule["due"] is False

    queue = enrolled.get("/api/v1/reviews/test-course").json()
    assert queue["counts"] == {"due": 0, "new": 0, "upcoming": 1}

    later = retrieval_module.now() + timedelta(days=2)
    monkeypatch.setattr(retrieval_module, "now", lambda: later)
    queue = enrolled.get("/api/v1/reviews/test-course").json()
    assert queue["counts"] == {"due": 1, "new": 0, "upcoming": 0}
    assert queue["due"][0]["schedule"]["due"] is True

    second = review(enrolled, "good").json()["schedule"]
    assert second["interval_days"] == 6.0
    assert second["review_count"] == 2


def test_reviews_do_not_change_practice_gradebook(enrolled):
    before = enrolled.get("/api/v1/gradebook/test-course").json()
    assert review(enrolled, "easy").status_code == 201
    after = enrolled.get("/api/v1/gradebook/test-course").json()
    assert after == before


def test_edited_card_starts_a_new_schedule(enrolled, content_root):
    assert review(enrolled, "good").status_code == 201
    assert review(enrolled, "good").status_code == 201
    cards_path = content_root / "courses" / "test-course" / "question-banks" / "retrieval-cards.json"
    package = json.loads(cards_path.read_text())
    package["cards"][0]["back"] = "Vehicle controls match the delivery solution without the active agent."
    cards_path.write_text(json.dumps(package))

    queue = enrolled.get("/api/v1/reviews/test-course").json()
    assert queue["counts"]["new"] == 1
    assert queue["new"][0]["content_changed_since_last_review"] is True
    restarted = review(enrolled, "good").json()["schedule"]
    assert restarted["review_count"] == 1
    assert restarted["interval_days"] == 1.0


def test_card_reviews_are_exported_and_deleted_with_learner(enrolled):
    assert review(enrolled, "hard").status_code == 201
    exported = enrolled.get("/api/v1/learner/export").json()
    assert len(exported["card_reviews"]) == 1
    record = exported["card_reviews"][0]
    assert record["rating"] == "hard"
    assert record["policy_version"] == "retrieval-schedule-v1"
    assert len(record["card_sha256"]) == 64
    assert enrolled.delete("/api/v1/learner").status_code == 204


def test_gradebook_lists_authored_objectives_without_tagged_items(enrolled, content_root):
    course_path = content_root / "courses" / "test-course" / "course.json"
    manifest = json.loads(course_path.read_text())
    manifest["lesson_objectives"].append(
        {"id": "untagged-objective", "description": "Explain a not-yet-practiced idea", "bloom": "understand"}
    )
    course_path.write_text(json.dumps(manifest))
    response = enrolled.get("/api/v1/gradebook/test-course")
    assert response.status_code == 200
    evidence = response.json()["objective_evidence"]
    assert evidence["untagged-objective"]["status"] == "no_items"
    assert evidence["untagged-objective"]["item_count"] == 0
    assert evidence["objective"]["status"] == "no_evidence"


def _clone_course_with_cards(content_root: Path, course_id: str, title: str, card_ids: list[str]) -> None:
    src = content_root / "courses" / "test-course"
    dst = content_root / "courses" / course_id
    (dst / "modules").mkdir(parents=True)
    (dst / "question-banks").mkdir()
    (dst / "modules" / "one.md").write_text("# Intro\n\nContent.")
    (dst / "syllabus.md").write_text("# Syllabus\n\nFixture.")
    manifest = json.loads((src / "course.json").read_text())
    manifest["id"] = course_id
    manifest["title"] = title
    manifest["modules"][0]["lessons"][0]["card_ids"] = card_ids
    (dst / "course.json").write_text(json.dumps(manifest))
    cards = {
        "course_id": course_id,
        "cards": [
            {
                "id": cid,
                "lesson_id": "lesson-one",
                "front": f"Front for {course_id}:{cid}",
                "back": f"Back for {course_id}:{cid}",
                "objective_ids": ["objective"],
                "license": "CC-BY-4.0",
            }
            for cid in card_ids
        ],
    }
    (dst / "question-banks" / "retrieval-cards.json").write_text(json.dumps(cards))
    questions = json.loads((src / "question-banks" / "practice.json").read_text())
    questions["course_id"] = course_id
    (dst / "question-banks" / "practice.json").write_text(json.dumps(questions))


def test_daily_review_queue_requires_auth(client):
    assert client.get("/api/v1/reviews").status_code == 401


def test_daily_review_queue_handles_empty_and_validates_limit(guest):
    empty = guest.get("/api/v1/reviews")
    assert empty.status_code == 200
    payload = empty.json()
    assert payload["counts"] == {"due": 0, "new": 0, "upcoming": 0}
    assert payload["due"] == []
    assert payload["new"] == []
    assert payload["limit"] == 50
    assert guest.get("/api/v1/reviews?limit=0").status_code == 422
    assert guest.get("/api/v1/reviews?limit=201").status_code == 422


def test_daily_review_queue_cross_course_ordering_filters_limit_and_version_pin(
    app, enrolled, content_root, monkeypatch
):
    _clone_course_with_cards(content_root, "course-alpha", "Alpha Course", ["a-1", "a-2", "a-3"])
    _clone_course_with_cards(content_root, "course-beta", "Beta Course", ["b-1", "b-2"])
    assert enrolled.post("/api/v1/enrollments", json={"course_id": "course-alpha"}).status_code == 201
    assert enrolled.post("/api/v1/enrollments", json={"course_id": "course-beta"}).status_code == 201

    clock = [datetime(2026, 10, 10, 12, 0, 0)]
    monkeypatch.setattr(retrieval_module, "now", lambda: clock[0])

    # Review b-1 first ("again" -> due +10m), then control-card ("again" -> due +10m later),
    # then a-1 ("good" -> due +1d), and a-2 ("easy" -> due +4d, stays upcoming).
    assert (
        enrolled.post("/api/v1/courses/course-beta/cards/b-1/reviews", json={"rating": "again"}).status_code
        == 201
    )
    clock[0] += timedelta(minutes=2)
    assert (
        enrolled.post("/api/v1/courses/test-course/cards/control-card/reviews", json={"rating": "again"}).status_code
        == 201
    )
    clock[0] += timedelta(minutes=2)
    assert (
        enrolled.post("/api/v1/courses/course-alpha/cards/a-1/reviews", json={"rating": "good"}).status_code
        == 201
    )
    assert (
        enrolled.post("/api/v1/courses/course-alpha/cards/a-2/reviews", json={"rating": "easy"}).status_code
        == 201
    )

    # Advance 2 days: b-1 (earliest), control-card (2nd), a-1 (3rd) are due; a-2 is upcoming; a-3 and b-2 are new.
    clock[0] += timedelta(days=2)

    all_queue = enrolled.get("/api/v1/reviews").json()
    assert all_queue["counts"] == {"due": 3, "new": 2, "upcoming": 1}
    assert [(item["course_id"], item["card_id"]) for item in all_queue["due"]] == [
        ("course-beta", "b-1"),
        ("test-course", "control-card"),
        ("course-alpha", "a-1"),
    ]
    assert all_queue["due"][0]["course_title"] == "Beta Course"
    assert all_queue["due"][0]["schedule"]["due"] is True
    assert all_queue["due"][0]["schedule"]["review_count"] == 1
    assert {(item["course_id"], item["card_id"]) for item in all_queue["new"]} == {
        ("course-alpha", "a-3"),
        ("course-beta", "b-2"),
    }

    # Limit fills due first, then remaining budget from new.
    capped_due = enrolled.get("/api/v1/reviews?limit=2").json()
    assert len(capped_due["due"]) == 2
    assert len(capped_due["new"]) == 0
    assert capped_due["counts"] == {"due": 3, "new": 2, "upcoming": 1}

    capped_mixed = enrolled.get("/api/v1/reviews?limit=4").json()
    assert len(capped_mixed["due"]) == 3
    assert len(capped_mixed["new"]) == 1
    assert capped_mixed["counts"] == {"due": 3, "new": 2, "upcoming": 1}

    # ?course_id= restricts returned cards and scoped counts.
    filtered = enrolled.get("/api/v1/reviews?course_id=course-alpha").json()
    assert filtered["counts"] == {"due": 1, "new": 1, "upcoming": 1}
    assert [(item["course_id"], item["card_id"]) for item in filtered["due"]] == [("course-alpha", "a-1")]
    assert [(item["course_id"], item["card_id"]) for item in filtered["new"]] == [("course-alpha", "a-3")]

    # O(1) SQL query count check on GET /api/v1/reviews across 3 enrolled courses.
    with count_sql(app.state.engine) as statements:
        assert enrolled.get("/api/v1/reviews").status_code == 200
    # 2 auth lookups (session + user) + 1 Enrollment + 1 batched CardReview window query = 4.
    assert len(statements) == 4

    # Outdated enrollment version is skipped cleanly until upgraded.
    beta_manifest_path = content_root / "courses" / "course-beta" / "course.json"
    beta_manifest = json.loads(beta_manifest_path.read_text(encoding="utf-8"))
    beta_manifest["version"] = "0.2.0"
    beta_manifest_path.write_text(json.dumps(beta_manifest), encoding="utf-8")
    bump_mtime(beta_manifest_path)

    after_bump = enrolled.get("/api/v1/reviews").json()
    assert after_bump["counts"] == {"due": 2, "new": 1, "upcoming": 1}
    assert all(item["course_id"] != "course-beta" for item in after_bump["due"] + after_bump["new"])

    # Editing an already-reviewed card resets it into `new` with content_changed_since_last_review=True.
    alpha_cards_path = content_root / "courses" / "course-alpha" / "question-banks" / "retrieval-cards.json"
    alpha_cards = json.loads(alpha_cards_path.read_text(encoding="utf-8"))
    alpha_cards["cards"][0]["back"] = "Revised explanation invalidating prior card digest."
    alpha_cards_path.write_text(json.dumps(alpha_cards), encoding="utf-8")
    bump_mtime(alpha_cards_path)

    after_edit = enrolled.get("/api/v1/reviews?course_id=course-alpha").json()
    edited_item = next(item for item in after_edit["new"] if item["card_id"] == "a-1")
    assert edited_item["content_changed_since_last_review"] is True
    assert edited_item["schedule"] is None


def test_daily_review_queue_isolates_multiple_users(app, content_root):
    _clone_course_with_cards(content_root, "course-private", "Private Course", ["p-1", "p-2"])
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
        assert user_b.post("/api/v1/enrollments", json={"course_id": "course-private"}).status_code == 201
        assert (
            user_b.post("/api/v1/courses/test-course/cards/control-card/reviews", json={"rating": "good"}).status_code
            == 201
        )
        assert (
            user_b.post("/api/v1/courses/course-private/cards/p-1/reviews", json={"rating": "again"}).status_code
            == 201
        )

        queue_a = user_a.get("/api/v1/reviews").json()
        assert queue_a["counts"] == {"due": 0, "new": 1, "upcoming": 0}
        assert [(item["course_id"], item["card_id"]) for item in queue_a["new"]] == [
            ("test-course", "control-card")
        ]
        assert queue_a["due"] == []

        queue_b = user_b.get("/api/v1/reviews").json()
        assert queue_b["counts"] == {"due": 0, "new": 1, "upcoming": 2}
        assert [(item["course_id"], item["card_id"]) for item in queue_b["new"]] == [
            ("course-private", "p-2")
        ]


def test_daily_review_queue_multi_review_and_post_edit_digest_reset(enrolled, content_root, monkeypatch):
    clock = [datetime(2026, 10, 12, 9, 0, 0)]
    monkeypatch.setattr(retrieval_module, "now", lambda: clock[0])

    # First review: "good" (interval 1d, repetitions 1, ease 2.5).
    assert review(enrolled, "good").status_code == 201
    # Second review after 2 days: "hard" (interval 1.2d, repetitions 2, ease 2.35).
    clock[0] += timedelta(days=2)
    assert review(enrolled, "hard").status_code == 201

    # Advance past the 1.2-day interval so the card is due with review_count == 2.
    clock[0] += timedelta(days=2)
    queue = enrolled.get("/api/v1/reviews").json()
    assert queue["counts"] == {"due": 1, "new": 0, "upcoming": 0}
    card = queue["due"][0]
    assert card["card_id"] == "control-card"
    assert card["content_changed_since_last_review"] is False
    assert card["schedule"]["review_count"] == 2
    assert card["schedule"]["last_rating"] == "hard"
    assert card["schedule"]["repetitions"] == 2
    assert card["schedule"]["interval_days"] == 1.2
    assert card["schedule"]["ease"] == 2.35
    assert card["schedule"]["due"] is True

    # Edit card text to invalidate the prior digest, then review the edited card once.
    cards_path = content_root / "courses" / "test-course" / "question-banks" / "retrieval-cards.json"
    pkg = json.loads(cards_path.read_text(encoding="utf-8"))
    pkg["cards"][0]["back"] = "Updated vehicle control definition after course edit."
    cards_path.write_text(json.dumps(pkg), encoding="utf-8")
    bump_mtime(cards_path)

    edited_queue = enrolled.get("/api/v1/reviews").json()
    assert edited_queue["counts"] == {"due": 0, "new": 1, "upcoming": 0}
    assert edited_queue["new"][0]["content_changed_since_last_review"] is True
    assert edited_queue["new"][0]["schedule"] is None

    # Review the edited card with "again" (10m delay) and advance 15 minutes so it appears in `due`.
    assert review(enrolled, "again").status_code == 201
    clock[0] += timedelta(minutes=15)
    after_relearn = enrolled.get("/api/v1/reviews").json()
    assert after_relearn["counts"] == {"due": 1, "new": 0, "upcoming": 0}
    restarted = after_relearn["due"][0]
    assert restarted["content_changed_since_last_review"] is False
    assert restarted["schedule"]["review_count"] == 1
    assert restarted["schedule"]["last_rating"] == "again"
    assert restarted["schedule"]["repetitions"] == 0
    assert restarted["schedule"]["due"] is True


def test_daily_review_queue_repeatable_course_filter_normalization_and_bounds(
    enrolled, content_root, monkeypatch
):
    _clone_course_with_cards(content_root, "track-alpha", "Track Alpha", ["ta-1", "ta-2"])
    _clone_course_with_cards(content_root, "track-beta", "Track Beta", ["tb-1", "tb-2"])
    _clone_course_with_cards(
        content_root,
        "overflow-course",
        "Overflow Course",
        [f"ov-{idx:02d}" for idx in range(55)],
    )
    clock = [datetime(2026, 10, 14, 10, 0, 0)]
    monkeypatch.setattr(retrieval_module, "now", lambda: clock[0])

    # Enroll track courses first and overflow course last so overflow ranks first by created_at DESC.
    assert enrolled.post("/api/v1/enrollments", json={"course_id": "track-alpha"}).status_code == 201
    assert enrolled.post("/api/v1/enrollments", json={"course_id": "track-beta"}).status_code == 201
    assert enrolled.post("/api/v1/enrollments", json={"course_id": "overflow-course"}).status_code == 201

    # Schedule one card due in track-alpha and one upcoming in track-beta.
    assert (
        enrolled.post("/api/v1/courses/track-alpha/cards/ta-1/reviews", json={"rating": "again"}).status_code
        == 201
    )
    assert (
        enrolled.post("/api/v1/courses/track-beta/cards/tb-1/reviews", json={"rating": "easy"}).status_code
        == 201
    )
    clock[0] += timedelta(minutes=15)

    # Unfiltered default limit=50 fills with 1 due + 49 new (overflow dominates; track-beta new is cut off).
    unfiltered = enrolled.get("/api/v1/reviews").json()
    assert unfiltered["counts"] == {"due": 1, "new": 58, "upcoming": 1}
    assert len(unfiltered["due"]) + len(unfiltered["new"]) == 50

    # Empty / whitespace ?course_id= normalizes to unfiltered.
    assert enrolled.get("/api/v1/reviews?course_id=").json()["counts"] == unfiltered["counts"]
    assert enrolled.get("/api/v1/reviews?course_id=%20%20").json()["counts"] == unfiltered["counts"]

    # Repeatable ?course_id=track-alpha&course_id=track-beta filters in SQL BEFORE limit=50 truncation.
    scoped = enrolled.get("/api/v1/reviews?course_id=track-alpha&course_id=track-beta").json()
    assert scoped["counts"] == {"due": 1, "new": 2, "upcoming": 1}
    assert [(item["course_id"], item["card_id"]) for item in scoped["due"]] == [("track-alpha", "ta-1")]
    assert {(item["course_id"], item["card_id"]) for item in scoped["new"]} == {
        ("track-alpha", "ta-2"),
        ("track-beta", "tb-2"),
    }

    # Non-enrolled scope returns an empty 200 response cleanly.
    empty_scoped = enrolled.get("/api/v1/reviews?course_id=not-enrolled").json()
    assert empty_scoped["counts"] == {"due": 0, "new": 0, "upcoming": 0}
    assert empty_scoped["due"] == []
    assert empty_scoped["new"] == []

    # Validation bounds: >100-char course_id or >200 unique course_ids return 422.
    assert enrolled.get(f"/api/v1/reviews?course_id={'a' * 101}").status_code == 422
    too_many = "&".join(f"course_id=c-{idx}" for idx in range(201))
    assert enrolled.get(f"/api/v1/reviews?{too_many}").status_code == 422


def test_daily_review_queue_content_missing_vs_invalid_logging_and_no_practice_dependency(
    app, client, content_root, caplog, monkeypatch
):
    secret_email = "review-hub-pii-sentinel@example.com"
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

    # Course with valid course.json + retrieval-cards.json but missing practice.json must STILL work!
    _clone_course_with_cards(content_root, "no-practice-course", "No Practice Course", ["np-1"])
    (content_root / "courses" / "no-practice-course" / "question-banks" / "practice.json").unlink()

    # Course with valid course.json but missing referenced retrieval-cards.json -> ContentInvalid (ERROR).
    _clone_course_with_cards(content_root, "missing-cards-course", "Missing Cards Course", ["mc-1"])
    (content_root / "courses" / "missing-cards-course" / "question-banks" / "retrieval-cards.json").unlink()

    with app.state.sessions() as db:
        db.add(Enrollment(user_id=user_id, course_id="no-practice-course", content_version="0.1.0"))
        db.add(Enrollment(user_id=user_id, course_id="missing-cards-course", content_version="0.1.0"))
        db.add(Enrollment(user_id=user_id, course_id="missing-manifest-course", content_version="0.1.0"))
        db.commit()

    app.state.content._question_cache.clear()
    # Guard against alembic/env.py fileConfig(disable_existing_loggers=True) in earlier tests.
    route_logger = logging.getLogger("courselab.retrieval_routes")
    monkeypatch.setattr(route_logger, "disabled", False)
    monkeypatch.setattr(route_logger, "propagate", True)
    with caplog.at_level(logging.WARNING, logger="courselab.retrieval_routes"):
        response = client.get("/api/v1/reviews")

    assert response.status_code == 200
    payload = response.json()
    assert payload["counts"] == {"due": 0, "new": 2, "upcoming": 0}
    assert {(item["course_id"], item["card_id"]) for item in payload["new"]} == {
        ("test-course", "control-card"),
        ("no-practice-course", "np-1"),
    }
    # daily_review_queue never reads practice.json or touches _question_cache.
    assert app.state.content._question_cache == {}

    warning_messages = [
        record.getMessage() for record in caplog.records if record.levelno == logging.WARNING
    ]
    error_messages = [
        record.getMessage() for record in caplog.records if record.levelno == logging.ERROR
    ]
    assert any(
        "endpoint=daily_review_queue" in msg and "missing-manifest-course" in msg
        for msg in warning_messages
    )
    assert any(
        "endpoint=daily_review_queue" in msg and "missing-cards-course" in msg
        for msg in error_messages
    )
    assert not any("missing-cards-course" in msg for msg in warning_messages)

    all_logs = "\n".join(record.getMessage() for record in caplog.records)
    for pii_value in (user_id, secret_email, csrf_token, session_cookie):
        if pii_value:
            assert pii_value not in all_logs


def test_post_card_review_queries_only_single_card_history(app, enrolled, content_root):
    _clone_course_with_cards(content_root, "multi-card-course", "Multi Card", ["c-1", "c-2", "c-3"])
    assert enrolled.post("/api/v1/enrollments", json={"course_id": "multi-card-course"}).status_code == 201
    for cid in ("c-1", "c-2", "c-3"):
        assert (
            enrolled.post(
                f"/api/v1/courses/multi-card-course/cards/{cid}/reviews", json={"rating": "good"}
            ).status_code
            == 201
        )

    with count_sql(app.state.engine) as statements:
        response = enrolled.post(
            "/api/v1/courses/multi-card-course/cards/c-2/reviews", json={"rating": "good"}
        )

    card_review_selects = [
        stmt for stmt in statements if "SELECT" in stmt.upper() and "card_reviews" in stmt
    ]
    assert response.status_code == 201
    assert response.json()["schedule"]["review_count"] == 2
    assert len(card_review_selects) == 1
    assert "card_reviews.card_id =" in card_review_selects[0]


def test_course_review_queue_uses_windowed_sql_and_matches_multi_review_state(
    app, enrolled, content_root, monkeypatch
):
    _clone_course_with_cards(content_root, "windowed-course", "Windowed Course", ["w-1", "w-2", "w-3"])
    assert enrolled.post("/api/v1/enrollments", json={"course_id": "windowed-course"}).status_code == 201

    clock = [datetime(2026, 10, 20, 10, 0, 0)]
    monkeypatch.setattr(retrieval_module, "now", lambda: clock[0])

    # Review w-1 twice (becomes due), w-2 once with easy (stays upcoming), w-3 once then edit text (resets to new).
    assert (
        enrolled.post("/api/v1/courses/windowed-course/cards/w-1/reviews", json={"rating": "good"}).status_code
        == 201
    )
    clock[0] += timedelta(days=2)
    assert (
        enrolled.post("/api/v1/courses/windowed-course/cards/w-1/reviews", json={"rating": "hard"}).status_code
        == 201
    )
    assert (
        enrolled.post("/api/v1/courses/windowed-course/cards/w-2/reviews", json={"rating": "easy"}).status_code
        == 201
    )
    assert (
        enrolled.post("/api/v1/courses/windowed-course/cards/w-3/reviews", json={"rating": "good"}).status_code
        == 201
    )

    cards_path = content_root / "courses" / "windowed-course" / "question-banks" / "retrieval-cards.json"
    pkg = json.loads(cards_path.read_text(encoding="utf-8"))
    pkg["cards"][2]["back"] = "Edited card back invalidating prior digest."
    cards_path.write_text(json.dumps(pkg), encoding="utf-8")
    bump_mtime(cards_path)

    clock[0] += timedelta(days=2)

    with count_sql(app.state.engine) as statements:
        resp = enrolled.get("/api/v1/reviews/windowed-course")

    assert resp.status_code == 200
    payload = resp.json()
    assert payload["counts"] == {"due": 1, "new": 1, "upcoming": 1}
    assert payload["due"][0]["card_id"] == "w-1"
    assert payload["due"][0]["schedule"]["review_count"] == 2
    assert payload["due"][0]["schedule"]["last_rating"] == "hard"
    assert payload["due"][0]["content_changed_since_last_review"] is False
    assert payload["upcoming"][0]["card_id"] == "w-2"
    assert payload["upcoming"][0]["schedule"]["review_count"] == 1
    assert payload["new"][0]["card_id"] == "w-3"
    assert payload["new"][0]["schedule"] is None
    assert payload["new"][0]["content_changed_since_last_review"] is True

    card_review_selects = [
        stmt for stmt in statements if "SELECT" in stmt.upper() and "card_reviews" in stmt
    ]
    assert len(card_review_selects) == 1
    assert "ROW_NUMBER()" in card_review_selects[0].upper()
    assert not hasattr(retrieval_module, "card_review_history")
    assert not hasattr(retrieval_module, "card_schedule_view")
