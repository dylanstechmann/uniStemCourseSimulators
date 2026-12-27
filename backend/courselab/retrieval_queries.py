"""Shared enrollment, review-schedule, and windowed CardReview query helpers."""

from __future__ import annotations

import logging
from collections.abc import Callable, Sequence
from datetime import datetime
from typing import Any, Protocol, TypeVar

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from .content import ContentInvalid, ContentMissing
from .db import CardReview, Enrollment
from .serialization import timestamp

logger = logging.getLogger(__name__)

_COURSE_ID_CHUNK_SIZE = 500


class HasContentVersion(Protocol):
    version: str


_PackageT = TypeVar("_PackageT", bound=HasContentVersion)


class CardScheduleFields(Protocol):
    policy_version: str
    rating: str
    repetitions: int
    ease: float
    interval_days: float
    due_at: datetime
    reviewed_at: datetime


class LatestCardReviewRow(CardScheduleFields, Protocol):
    course_id: str
    card_id: str
    card_sha256: str
    review_count: int


def build_card_schedule(
    latest: CardScheduleFields,
    review_count: int,
    reference_time: datetime,
) -> dict[str, Any]:
    """Build the learner-facing schedule view shared across review endpoints."""
    return {
        "policy_version": latest.policy_version,
        "last_rating": latest.rating,
        "review_count": int(review_count),
        "repetitions": latest.repetitions,
        "ease": float(latest.ease),
        "interval_days": float(latest.interval_days),
        "due_at": timestamp(latest.due_at),
        "reviewed_at": timestamp(latest.reviewed_at),
        "due": latest.due_at <= reference_time,
    }


def load_current_enrollments(
    db: Session,
    user_id: str,
    loader: Callable[[str], _PackageT],
    *,
    endpoint: str,
    course_ids: set[str] | None = None,
    log: logging.Logger | None = None,
) -> list[tuple[str, _PackageT]]:
    """Load current-version enrollments deterministically with PII-free skip logging."""
    active_logger = log or logger
    statement = (
        select(Enrollment)
        .where(Enrollment.user_id == user_id)
        .order_by(Enrollment.created_at.desc(), Enrollment.course_id.asc())
    )
    if course_ids is not None:
        if not course_ids:
            return []
        statement = statement.where(Enrollment.course_id.in_(sorted(course_ids)))

    eligible: list[tuple[str, _PackageT]] = []
    for enrollment in db.scalars(statement):
        enrolled_course_id = enrollment.course_id
        try:
            package = loader(enrolled_course_id)
        except ContentMissing:
            active_logger.warning(
                "Skipping enrolled course with missing content package: endpoint=%s course_id=%s",
                endpoint,
                enrolled_course_id,
            )
            continue
        except ContentInvalid as exc:
            active_logger.error(
                "Skipping enrolled course with invalid content package: endpoint=%s course_id=%s (%s)",
                endpoint,
                enrolled_course_id,
                exc,
            )
            continue
        if enrollment.content_version != package.version:
            continue
        eligible.append((enrolled_course_id, package))
    return eligible


def latest_card_reviews_by_digest(
    db: Session,
    user_id: str,
    course_ids: Sequence[str],
) -> list[LatestCardReviewRow]:
    """Fetch the latest review and review count per (course_id, card_id, card_sha256).

    Partitions by exact card digest and orders by ``(reviewed_at DESC, id DESC)``,
    matching ``single_card_review_history`` + ``current_card_reviews[-1]``. Chunks course IDs
    at 500 so normal workloads issue 1 SQL query while huge catalogs stay within
    SQLite/PostgreSQL bind-parameter limits.
    """
    if not course_ids:
        return []
    rows: list[LatestCardReviewRow] = []
    for start in range(0, len(course_ids), _COURSE_ID_CHUNK_SIZE):
        chunk = course_ids[start : start + _COURSE_ID_CHUNK_SIZE]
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
                CardReview.user_id == user_id,
                CardReview.course_id.in_(chunk),
            )
            .subquery()
        )
        rows.extend(
            db.execute(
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
            )
        )
    return rows
