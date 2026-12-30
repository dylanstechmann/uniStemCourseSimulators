"""Shared current-version enrollment query helpers."""

from __future__ import annotations

import logging
from collections.abc import Callable
from typing import Protocol, TypeVar

from sqlalchemy import select
from sqlalchemy.orm import Session

from .content import ContentInvalid, ContentMissing
from .db import Enrollment
from .logging_config import sanitize_log_value

logger = logging.getLogger(__name__)


class HasContentVersion(Protocol):
    version: str


_PackageT = TypeVar("_PackageT", bound=HasContentVersion)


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
                sanitize_log_value(enrolled_course_id),
            )
            continue
        except ContentInvalid as exc:
            active_logger.error(
                "Skipping enrolled course with invalid content package: endpoint=%s course_id=%s detail=%s",
                endpoint,
                sanitize_log_value(enrolled_course_id),
                sanitize_log_value(str(exc)),
            )
            continue
        if enrollment.content_version != package.version:
            continue
        eligible.append((enrolled_course_id, package))
    return eligible
