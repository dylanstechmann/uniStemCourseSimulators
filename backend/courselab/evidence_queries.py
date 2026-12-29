"""Shared version-pinned attempt and appeal-override query helpers."""

from __future__ import annotations

from collections.abc import Sequence

from sqlalchemy import Text, and_, cast, func, select, tuple_
from sqlalchemy.orm import Session

from .db import Appeal, AppealReview, Attempt
from .evidence import BestQuestionAttempt

_ATTEMPT_PAIR_CHUNK_SIZE = 250
_ADJUSTED_DECISION = "adjusted"


def load_course_attempts_with_overrides(
    db: Session,
    user_id: str,
    course_id: str,
    content_version: str,
) -> tuple[list[Attempt], dict[str, float]]:
    """Load version-pinned attempts and adjusted instructor appeal overrides for one course."""
    rows = list(
        db.scalars(
            select(Attempt)
            .where(
                Attempt.user_id == user_id,
                Attempt.course_id == course_id,
                Attempt.content_version == content_version,
            )
            .order_by(Attempt.created_at, Attempt.id)
        )
    )
    reviewed = db.execute(
        select(Appeal.attempt_id, AppealReview.override_score)
        .join(AppealReview, AppealReview.appeal_id == Appeal.id)
        .join(Attempt, Attempt.id == Appeal.attempt_id)
        .where(
            Attempt.user_id == user_id,
            Attempt.course_id == course_id,
            Attempt.content_version == content_version,
            AppealReview.decision == _ADJUSTED_DECISION,
        )
    )
    score_overrides = {attempt_id: float(score) for attempt_id, score in reviewed}
    return rows, score_overrides


def best_attempts_by_course_and_question(
    db: Session,
    user_id: str,
    course_versions: Sequence[tuple[str, str]],
) -> dict[str, dict[str, list[BestQuestionAttempt]]]:
    """Collapse version-pinned attempts in SQL to the best effective score per (course_id, question_id, objective_ids).

    Uses ``COALESCE(AppealReview.override_score, Attempt.score)`` with adjusted instructor
    appeal reviews, partitions by ``(course_id, question_id, CAST(objective_ids AS TEXT))``
    so distinct ``objective_ids`` snapshots survive while identical-tag retries collapse to
    one row, and orders the outer result by ``(effective_score DESC, created_at ASC, id ASC)``,
    matching ``load_course_attempts_with_overrides()`` + ``objective_evidence()`` 1:1.
    """
    result: dict[str, dict[str, list[BestQuestionAttempt]]] = {}
    if not course_versions:
        return result

    effective_score = func.coalesce(AppealReview.override_score, Attempt.score)
    for start in range(0, len(course_versions), _ATTEMPT_PAIR_CHUNK_SIZE):
        pair_chunk = list(course_versions[start : start + _ATTEMPT_PAIR_CHUNK_SIZE])
        ranked_attempts = (
            select(
                Attempt.course_id,
                Attempt.question_id,
                effective_score.label("effective_score"),
                Attempt.max_score,
                Attempt.objective_ids,
                Attempt.created_at,
                Attempt.id,
                func.row_number()
                .over(
                    partition_by=(
                        Attempt.course_id,
                        Attempt.question_id,
                        cast(Attempt.objective_ids, Text),
                    ),
                    order_by=(
                        effective_score.desc(),
                        Attempt.created_at.asc(),
                        Attempt.id.asc(),
                    ),
                )
                .label("rn"),
            )
            .outerjoin(Appeal, Appeal.attempt_id == Attempt.id)
            .outerjoin(
                AppealReview,
                and_(
                    AppealReview.appeal_id == Appeal.id,
                    AppealReview.decision == _ADJUSTED_DECISION,
                ),
            )
            .where(
                Attempt.user_id == user_id,
                tuple_(Attempt.course_id, Attempt.content_version).in_(pair_chunk),
            )
            .subquery()
        )
        for course_id, question_id, score, max_score, objective_ids in db.execute(
            select(
                ranked_attempts.c.course_id,
                ranked_attempts.c.question_id,
                ranked_attempts.c.effective_score,
                ranked_attempts.c.max_score,
                ranked_attempts.c.objective_ids,
            )
            .where(ranked_attempts.c.rn == 1)
            .order_by(
                ranked_attempts.c.effective_score.desc(),
                ranked_attempts.c.created_at.asc(),
                ranked_attempts.c.id.asc(),
            )
        ):
            result.setdefault(course_id, {}).setdefault(question_id, []).append(
                BestQuestionAttempt(
                    effective_score=float(score),
                    max_score=float(max_score),
                    objective_ids=tuple(objective_ids or ()),
                )
            )
    return result
