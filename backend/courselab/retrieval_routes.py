"""Self-assessed retrieval-card queue and review endpoints."""

import logging
from collections import defaultdict

from fastapi import APIRouter, Query, Request
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from .content import CachedRetrievalCard, ContentInvalid, ContentMissing, CourseSummaryMetadata
from .db import CardReview, Enrollment, User, now
from .dependencies import DB, require_csrf, require_enrollment, require_identity
from .retrieval import (
    POLICY_SUMMARY,
    POLICY_VERSION,
    ScheduleState,
    current_card_reviews,
    next_state,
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


def card_schedule_view(reviews: list[CardReview], reference_time) -> dict:
    latest = reviews[-1]
    return {
        "policy_version": latest.policy_version,
        "last_rating": latest.rating,
        "review_count": len(reviews),
        "repetitions": latest.repetitions,
        "ease": float(latest.ease),
        "interval_days": float(latest.interval_days),
        "due_at": timestamp(latest.due_at),
        "reviewed_at": timestamp(latest.reviewed_at),
        "due": latest.due_at <= reference_time,
    }


def published_card(content, course_id: str, card_id: str) -> CachedRetrievalCard:
    for card in content.course_retrieval_cards_cached(course_id):
        if card.id == card_id:
            return card
    raise ContentMissing("Retrieval card not found")


@router.get("/reviews", response_model=DailyReviewQueueResponse)
def daily_review_queue(
    request: Request,
    db: DB,
    course_id: str | None = None,
    limit: int = Query(default=50, ge=1, le=200),
):
    """Cross-course daily review hub across all current-version enrolled courses."""
    user, _ = require_identity(request, db)
    content = request.app.state.content
    reference_time = now()

    user_enrollments = list(
        db.scalars(
            select(Enrollment)
            .where(Enrollment.user_id == user.id)
            .order_by(Enrollment.created_at.desc(), Enrollment.course_id.asc())
        )
    )
    eligible: list[tuple[str, CourseSummaryMetadata, tuple[CachedRetrievalCard, ...]]] = []
    for enrollment in user_enrollments:
        enrolled_course_id = enrollment.course_id
        try:
            metadata = content.course_summary_metadata(enrolled_course_id)
            cards = content.course_retrieval_cards_cached(enrolled_course_id)
        except ContentMissing:
            logger.warning(
                "Skipping enrolled course with missing content package: course_id=%s",
                enrolled_course_id,
            )
            continue
        except ContentInvalid as exc:
            logger.error(
                "Skipping enrolled course with invalid content package: course_id=%s (%s)",
                enrolled_course_id,
                exc,
            )
            continue
        if enrollment.content_version != metadata.version:
            continue
        eligible.append((enrolled_course_id, metadata, cards))

    if not eligible:
        return {
            "policy_version": POLICY_VERSION,
            "policy": POLICY_SUMMARY,
            "generated_at": timestamp(reference_time),
            "counts": {
                "due": 0,
                "new": 0,
                "upcoming": 0,
                "total_due_all_courses": 0,
                "total_new_all_courses": 0,
                "returned": 0,
            },
            "limit": limit,
            "due": [],
            "new": [],
            "limitations": REVIEW_LIMITATIONS,
        }

    eligible_ids = [cid for cid, _, _ in eligible]
    ranked_reviews = (
        select(
            CardReview.course_id,
            CardReview.card_id,
            CardReview.card_sha256,
            CardReview.policy_version,
            CardReview.rating,
            CardReview.repetitions,
            CardReview.ease,
            CardReview.interval_days,
            CardReview.due_at,
            CardReview.reviewed_at,
            func.row_number()
            .over(
                partition_by=(
                    CardReview.course_id,
                    CardReview.card_id,
                    CardReview.card_sha256,
                ),
                order_by=(CardReview.reviewed_at.desc(), CardReview.id.desc()),
            )
            .label("rn"),
            func.count(CardReview.id)
            .over(
                partition_by=(
                    CardReview.course_id,
                    CardReview.card_id,
                    CardReview.card_sha256,
                ),
            )
            .label("review_count"),
        )
        .where(
            CardReview.user_id == user.id,
            CardReview.course_id.in_(eligible_ids),
        )
        .subquery()
    )
    latest_by_digest: dict[tuple[str, str, str], object] = {}
    reviewed_cards: set[tuple[str, str]] = set()
    for row in db.execute(
        select(
            ranked_reviews.c.course_id,
            ranked_reviews.c.card_id,
            ranked_reviews.c.card_sha256,
            ranked_reviews.c.policy_version,
            ranked_reviews.c.rating,
            ranked_reviews.c.repetitions,
            ranked_reviews.c.ease,
            ranked_reviews.c.interval_days,
            ranked_reviews.c.due_at,
            ranked_reviews.c.reviewed_at,
            ranked_reviews.c.review_count,
        ).where(ranked_reviews.c.rn == 1)
    ):
        latest_by_digest[(row.course_id, row.card_id, row.card_sha256)] = row
        reviewed_cards.add((row.course_id, row.card_id))

    scoped_due: list[dict] = []
    scoped_new: list[dict] = []
    scoped_upcoming = 0
    total_due_all_courses = 0
    total_new_all_courses = 0

    for cid, metadata, cards in eligible:
        in_scope = course_id is None or cid == course_id
        for card in cards:
            latest = latest_by_digest.get((cid, card.id, card.digest))
            if latest is None:
                total_new_all_courses += 1
                if in_scope:
                    scoped_new.append(
                        {
                            "course_id": cid,
                            "course_title": metadata.title,
                            "card_id": card.id,
                            "lesson_id": card.lesson_id,
                            "lesson_title": card.lesson_title,
                            "front": card.front,
                            "back": card.back,
                            "learning_objective_ids": list(card.learning_objective_ids),
                            "schedule": None,
                            "content_changed_since_last_review": (cid, card.id) in reviewed_cards,
                        }
                    )
            elif latest.due_at <= reference_time:
                total_due_all_courses += 1
                if in_scope:
                    scoped_due.append(
                        {
                            "course_id": cid,
                            "course_title": metadata.title,
                            "card_id": card.id,
                            "lesson_id": card.lesson_id,
                            "lesson_title": card.lesson_title,
                            "front": card.front,
                            "back": card.back,
                            "learning_objective_ids": list(card.learning_objective_ids),
                            "schedule": {
                                "policy_version": latest.policy_version,
                                "last_rating": latest.rating,
                                "review_count": int(latest.review_count),
                                "repetitions": latest.repetitions,
                                "ease": float(latest.ease),
                                "interval_days": float(latest.interval_days),
                                "due_at": timestamp(latest.due_at),
                                "reviewed_at": timestamp(latest.reviewed_at),
                                "due": True,
                            },
                            "content_changed_since_last_review": False,
                        }
                    )
            elif in_scope:
                scoped_upcoming += 1

    scoped_due.sort(key=lambda item: item["schedule"]["due_at"])
    limited_due = scoped_due[:limit]
    remaining = max(0, limit - len(limited_due))
    limited_new = scoped_new[:remaining]

    return {
        "policy_version": POLICY_VERSION,
        "policy": POLICY_SUMMARY,
        "generated_at": timestamp(reference_time),
        "counts": {
            "due": len(scoped_due),
            "new": len(scoped_new),
            "upcoming": scoped_upcoming,
            "total_due_all_courses": total_due_all_courses,
            "total_new_all_courses": total_new_all_courses,
            "returned": len(limited_due) + len(limited_new),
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
