"""Self-assessed retrieval-card queue and review endpoints."""

import logging
from collections import defaultdict
from datetime import datetime

from fastapi import APIRouter, HTTPException, Query, Request
from sqlalchemy import select
from sqlalchemy.orm import Session

from .content import CachedRetrievalCard, ContentMissing
from .db import CardReview, User, now
from .dependencies import DB, require_csrf, require_enrollment, require_identity
from .retrieval import (
    POLICY_SUMMARY,
    POLICY_VERSION,
    ScheduleState,
    current_card_reviews,
    next_state,
)
from .retrieval_queries import (
    LatestCardReviewRow,
    build_card_schedule,
    latest_card_reviews_by_digest,
    load_current_enrollments,
)
from .schemas import (
    CardReviewRequest,
    CardReviewResponse,
    DailyReviewQueueResponse,
    ReviewQueueResponse,
)
from .serialization import timestamp

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/v1")

MAX_COURSE_ID_LENGTH = 100
MAX_COURSE_ID_FILTERS = 200

REVIEW_LIMITATIONS = (
    "Ratings are your own self-assessment after revealing an answer. The schedule only decides "
    "when to show a card again; it is not a practice score, objective evidence, or mastery."
)


def card_review_history(
    db: Session, user: User, course_id: str
) -> dict[str, list[CardReview]]:
    history: dict[str, list[CardReview]] = defaultdict(list)
    for item in db.scalars(
        select(CardReview)
        .where(CardReview.user_id == user.id, CardReview.course_id == course_id)
        .order_by(CardReview.reviewed_at, CardReview.id)
    ):
        history[item.card_id].append(item)
    return history


def single_card_review_history(
    db: Session, user: User, course_id: str, card_id: str
) -> list[CardReview]:
    return list(
        db.scalars(
            select(CardReview)
            .where(
                CardReview.user_id == user.id,
                CardReview.course_id == course_id,
                CardReview.card_id == card_id,
            )
            .order_by(CardReview.reviewed_at, CardReview.id)
        )
    )


def card_schedule_view(reviews: list[CardReview], reference_time: datetime) -> dict:
    return build_card_schedule(reviews[-1], len(reviews), reference_time)


def published_card(content, course_id: str, card_id: str) -> CachedRetrievalCard:
    for card in content.course_retrieval_cards_cached(course_id):
        if card.id == card_id:
            return card
    raise ContentMissing("Retrieval card not found")


def _normalize_course_id_filters(raw_course_ids: list[str] | None) -> set[str] | None:
    if raw_course_ids is None:
        return None
    unique_ids: set[str] = set()
    for raw_id in raw_course_ids:
        cid = raw_id.strip()
        if not cid:
            continue
        if len(cid) > MAX_COURSE_ID_LENGTH:
            raise HTTPException(
                422,
                f"Each course_id filter must be at most {MAX_COURSE_ID_LENGTH} characters",
            )
        unique_ids.add(cid)
        if len(unique_ids) > MAX_COURSE_ID_FILTERS:
            raise HTTPException(
                422,
                f"At most {MAX_COURSE_ID_FILTERS} unique course_id filters may be provided",
            )
    return unique_ids or None


@router.get("/reviews", response_model=DailyReviewQueueResponse)
def daily_review_queue(
    request: Request,
    db: DB,
    course_ids: list[str] | None = Query(default=None, alias="course_id"),
    limit: int = Query(default=50, ge=1, le=200),
):
    """Cross-course daily review hub across current-version enrolled courses.

    Course scope:
        Pass repeatable ``course_id`` query parameters (e.g. ``?course_id=a&course_id=b``)
        to restrict enrolled courses in SQL before applying ``limit`` truncation. Blank or
        whitespace-only ``course_id`` values are ignored so ``?course_id=`` behaves as
        unfiltered. Each non-empty ID must be at most 100 characters and at most 200 unique
        IDs may be supplied. Enrollments pinned to an outdated ``content_version`` are skipped.

    Batch-cap semantics:
        ``limit`` bounds total returned cards (``len(due) + len(new) <= limit``), filling due
        cards first in earliest-``due_at`` order and spending any remaining budget on new cards
        in enrollment and syllabus order. ``counts`` reports full totals across the selected
        course scope before ``limit`` truncation.

    Upcoming cards and empty scopes:
        Only ``counts.upcoming`` is returned; the full ``upcoming`` card array is omitted from
        this cross-course hub (use ``GET /api/v1/reviews/{course_id}`` for per-course upcoming
        cards). When no current-version enrollments match the requested scope, the endpoint
        returns 200 with zeroed ``counts`` and empty ``due`` and ``new`` arrays.
    """
    user, _ = require_identity(request, db)
    scoped_course_ids = _normalize_course_id_filters(course_ids)
    content = request.app.state.content
    reference_time = now()

    eligible = load_current_enrollments(
        db,
        user.id,
        content.course_retrieval_deck,
        endpoint="daily_review_queue",
        course_ids=scoped_course_ids,
        log=logger,
    )

    if not eligible:
        return {
            "policy_version": POLICY_VERSION,
            "policy": POLICY_SUMMARY,
            "generated_at": timestamp(reference_time),
            "counts": {"due": 0, "new": 0, "upcoming": 0},
            "limit": limit,
            "due": [],
            "new": [],
            "limitations": REVIEW_LIMITATIONS,
        }

    eligible_ids = [cid for cid, _ in eligible]
    latest_by_digest: dict[tuple[str, str, str], LatestCardReviewRow] = {}
    reviewed_cards: set[tuple[str, str]] = set()
    for row in latest_card_reviews_by_digest(db, user.id, eligible_ids):
        latest_by_digest[(row.course_id, row.card_id, row.card_sha256)] = row
        reviewed_cards.add((row.course_id, row.card_id))

    due_candidates: list[
        tuple[datetime, str, str, CachedRetrievalCard, LatestCardReviewRow]
    ] = []
    new_candidates: list[tuple[str, str, CachedRetrievalCard, bool]] = []
    new_count = 0
    upcoming_count = 0

    for cid, deck in eligible:
        for card in deck.cards:
            latest = latest_by_digest.get((cid, card.id, card.digest))
            if latest is None:
                new_count += 1
                if len(new_candidates) < limit:
                    new_candidates.append(
                        (cid, deck.title, card, (cid, card.id) in reviewed_cards)
                    )
            elif latest.due_at <= reference_time:
                due_candidates.append((latest.due_at, cid, deck.title, card, latest))
            else:
                upcoming_count += 1

    due_count = len(due_candidates)
    due_candidates.sort(key=lambda entry: entry[0])
    selected_due = due_candidates[:limit]
    remaining = max(0, limit - len(selected_due))
    selected_new = new_candidates[:remaining]

    limited_due = [
        {
            "course_id": cid,
            "course_title": course_title,
            "card_id": card.id,
            "lesson_id": card.lesson_id,
            "lesson_title": card.lesson_title,
            "front": card.front,
            "back": card.back,
            "learning_objective_ids": list(card.learning_objective_ids),
            "schedule": build_card_schedule(latest, latest.review_count, reference_time),
            "content_changed_since_last_review": False,
        }
        for _due_at, cid, course_title, card, latest in selected_due
    ]
    limited_new = [
        {
            "course_id": cid,
            "course_title": course_title,
            "card_id": card.id,
            "lesson_id": card.lesson_id,
            "lesson_title": card.lesson_title,
            "front": card.front,
            "back": card.back,
            "learning_objective_ids": list(card.learning_objective_ids),
            "schedule": None,
            "content_changed_since_last_review": changed,
        }
        for cid, course_title, card, changed in selected_new
    ]

    return {
        "policy_version": POLICY_VERSION,
        "policy": POLICY_SUMMARY,
        "generated_at": timestamp(reference_time),
        "counts": {
            "due": due_count,
            "new": new_count,
            "upcoming": upcoming_count,
        },
        "limit": limit,
        "due": limited_due,
        "new": limited_new,
        "limitations": REVIEW_LIMITATIONS,
    }


@router.get("/reviews/{course_id}", response_model=ReviewQueueResponse)
def review_queue(course_id: str, request: Request, db: DB):
    user, _ = require_identity(request, db)
    content = request.app.state.content
    enrollment = require_enrollment(db, user, course_id, content)
    reference_time = now()
    history = card_review_history(db, user, course_id)
    due, new, upcoming = [], [], []
    for card in content.course_retrieval_cards_cached(course_id):
        reviews = history.get(card.id, [])
        current = current_card_reviews(reviews, card.digest)
        item = {
            "card_id": card.id,
            "lesson_id": card.lesson_id,
            "lesson_title": card.lesson_title,
            "front": card.front,
            "back": card.back,
            "learning_objective_ids": list(card.learning_objective_ids),
            "schedule": card_schedule_view(current, reference_time) if current else None,
            "content_changed_since_last_review": bool(reviews) and not current,
        }
        if not current:
            new.append(item)
        elif current[-1].due_at <= reference_time:
            due.append(item)
        else:
            upcoming.append(item)
    due.sort(key=lambda item: item["schedule"]["due_at"])
    upcoming.sort(key=lambda item: item["schedule"]["due_at"])
    return {
        "course_id": course_id,
        "content_version": enrollment.content_version,
        "policy_version": POLICY_VERSION,
        "policy": POLICY_SUMMARY,
        "generated_at": timestamp(reference_time),
        "counts": {"due": len(due), "new": len(new), "upcoming": len(upcoming)},
        "due": due,
        "new": new,
        "upcoming": upcoming,
        "limitations": REVIEW_LIMITATIONS,
    }


@router.post(
    "/courses/{course_id}/cards/{card_id}/reviews",
    status_code=201,
    response_model=CardReviewResponse,
)
def review_card(course_id: str, card_id: str, body: CardReviewRequest, request: Request, db: DB):
    identity = require_identity(request, db)
    require_csrf(request, identity)
    content = request.app.state.content
    enrollment = require_enrollment(db, identity[0], course_id, content)
    card = published_card(content, course_id, card_id)
    digest = card.digest
    reviewed_at = now()
    current = current_card_reviews(
        single_card_review_history(db, identity[0], course_id, card_id), digest
    )
    previous = (
        ScheduleState(
            current[-1].repetitions,
            float(current[-1].ease),
            float(current[-1].interval_days),
            current[-1].due_at,
        )
        if current
        else None
    )
    state = next_state(previous, body.rating, reviewed_at)
    item = CardReview(
        user_id=identity[0].id,
        course_id=course_id,
        lesson_id=card.lesson_id,
        card_id=card_id,
        content_version=enrollment.content_version,
        card_sha256=digest,
        policy_version=POLICY_VERSION,
        rating=body.rating,
        repetitions=state.repetitions,
        ease=state.ease,
        interval_days=state.interval_days,
        due_at=state.due_at,
        reviewed_at=reviewed_at,
    )
    db.add(item)
    db.commit()
    return {
        "card_id": card_id,
        "lesson_id": card.lesson_id,
        "rating": body.rating,
        "schedule": card_schedule_view([*current, item], reviewed_at),
    }
