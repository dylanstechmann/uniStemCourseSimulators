"""Enrollment lifecycle and the learner-facing assessment-plan view."""

import logging
from collections import defaultdict
from datetime import datetime

from fastapi import APIRouter, HTTPException, Request
from sqlalchemy import and_, func, or_, select

from .assessment import effective_protection
from .content import ContentInvalid, ContentMissing, CourseSummaryMetadata
from .db import AssessmentInstance, Attempt, CardReview, Enrollment, GradedSubmission, Progress, now
from .dependencies import DB, require_csrf, require_enrollment, require_identity
from .schemas import AssessmentPlanResponse, EnrollmentRequest, LearningSummaryResponse
from .serialization import timestamp

logger = logging.getLogger(__name__)
router = APIRouter()


@router.post("/api/v1/enrollments", status_code=201)
def enroll(body: EnrollmentRequest, request: Request, db: DB):
    identity = require_identity(request, db)
    require_csrf(request, identity)
    content = request.app.state.content
    manifest = content.manifest(body.course_id)
    if manifest["maturity"] in {"catalog-only", "outlined"} and not manifest["modules"]:
        raise HTTPException(409, "This course has no authored lessons yet")
    existing = db.scalar(
        select(Enrollment).where(
            Enrollment.user_id == identity[0].id,
            Enrollment.course_id == body.course_id,
        )
    )
    if not existing:
        existing = Enrollment(
            user_id=identity[0].id,
            course_id=body.course_id,
            content_version=manifest["version"],
        )
        db.add(existing)
        db.flush()
    if existing.content_version == manifest["version"]:
        request.app.state.assessment_plans.ensure_assessment_plan(db, existing, manifest)
        request.app.state.course_archives.ensure_archive(
            db, body.course_id, manifest["version"]
        )
    db.commit()
    return {
        "course_id": existing.course_id,
        "content_version": existing.content_version,
        "created_at": timestamp(existing.created_at),
    }


@router.put("/api/v1/enrollments/{course_id}/version")
def upgrade_enrollment(course_id: str, request: Request, db: DB):
    identity = require_identity(request, db)
    require_csrf(request, identity)
    content = request.app.state.content
    manifest = content.manifest(course_id)
    enrollment = db.scalar(
        select(Enrollment).where(
            Enrollment.user_id == identity[0].id,
            Enrollment.course_id == course_id,
        )
    )
    if not enrollment:
        raise HTTPException(403, "Enroll in this course before updating its version")
    # This explicit operation preserves every prior attempt and its original version.
    enrollment.content_version = manifest["version"]
    request.app.state.assessment_plans.ensure_assessment_plan(db, enrollment, manifest)
    request.app.state.course_archives.ensure_archive(db, course_id, manifest["version"])
    db.commit()
    return {
        "course_id": enrollment.course_id,
        "content_version": enrollment.content_version,
        "created_at": timestamp(enrollment.created_at),
    }


@router.get("/api/v1/enrollments")
def enrollments(request: Request, db: DB):
    user, _ = require_identity(request, db)
    return [
        {
            "course_id": item.course_id,
            "content_version": item.content_version,
            "created_at": timestamp(item.created_at),
        }
        for item in db.scalars(
            select(Enrollment)
            .where(Enrollment.user_id == user.id)
            .order_by(Enrollment.created_at.desc(), Enrollment.course_id)
        )
    ]


@router.get("/api/v1/learning/summary", response_model=LearningSummaryResponse)
def learning_summary(request: Request, db: DB):
    """Read-only per-course reading and spaced-retrieval summary across enrolled courses.

    Enrollments pinned to an outdated ``content_version`` are omitted until upgraded
    via ``PUT /api/v1/enrollments/{course_id}/version``, matching ``GET /api/v1/notes``
    and ``require_enrollment()``.

    Retrieval cards are partitioned to match ``GET /api/v1/reviews/{course_id}`` 1:1
    (``due_cards + new_cards + scheduled_cards == total_cards``), where ``due_cards``
    matches ``counts["due"]``, ``new_cards`` matches ``counts["new"]``, and
    ``scheduled_cards`` matches ``counts["upcoming"]``.

    Courses are ordered deterministically by ``created_at DESC, course_id ASC``,
    matching ``GET /api/v1/enrollments``.
    """
    user, _ = require_identity(request, db)
    content = request.app.state.content
    user_enrollments = list(
        db.scalars(
            select(Enrollment)
            .where(Enrollment.user_id == user.id)
            .order_by(Enrollment.created_at.desc(), Enrollment.course_id.asc())
        )
    )
    if not user_enrollments:
        return {"courses": []}

    eligible: list[tuple[str, CourseSummaryMetadata]] = []
    for enrollment in user_enrollments:
        course_id = enrollment.course_id
        try:
            metadata = content.course_summary_metadata(course_id)
        except ContentMissing:
            logger.warning(
                "Skipping enrolled course with missing content package: course_id=%s",
                course_id,
            )
            continue
        except ContentInvalid as exc:
            logger.error(
                "Skipping enrolled course with invalid content package: course_id=%s (%s)",
                course_id,
                exc,
            )
            continue
        if enrollment.content_version != metadata.version:
            continue
        eligible.append((course_id, metadata))

    if not eligible:
        return {"courses": []}

    eligible_ids = [course_id for course_id, _ in eligible]

    # Single batched query for completed lessons across eligible courses (no N+1).
    completed_by_course: dict[str, set[str]] = defaultdict(set)
    for course_id, lesson_id in db.execute(
        select(Progress.course_id, Progress.lesson_id).where(
            Progress.user_id == user.id,
            Progress.course_id.in_(eligible_ids),
            Progress.completed.is_(True),
        )
    ):
        completed_by_course[course_id].add(lesson_id)

    # Single scalar window query fetching only the latest due_at per
    # (course_id, card_id, card_sha256) ordered by (reviewed_at DESC, id DESC),
    # matching retrieval_routes.card_review_history + current_card_reviews[-1].
    ranked_reviews = (
        select(
            CardReview.course_id,
            CardReview.card_id,
            CardReview.card_sha256,
            CardReview.due_at,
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
        )
        .where(
            CardReview.user_id == user.id,
            CardReview.course_id.in_(eligible_ids),
        )
        .subquery()
    )
    latest_due_by_key: dict[tuple[str, str, str], datetime] = {}
    for course_id, card_id, card_sha256, due_at in db.execute(
        select(
            ranked_reviews.c.course_id,
            ranked_reviews.c.card_id,
            ranked_reviews.c.card_sha256,
            ranked_reviews.c.due_at,
        ).where(ranked_reviews.c.rn == 1)
    ):
        latest_due_by_key[(course_id, card_id, card_sha256)] = due_at

    # Single batched query for distinct attempted questions pinned to each course's current version.
    attempted_by_course: dict[str, set[str]] = defaultdict(set)
    for course_id, question_id in db.execute(
        select(Attempt.course_id, Attempt.question_id)
        .distinct()
        .where(
            Attempt.user_id == user.id,
            or_(
                *[
                    and_(
                        Attempt.course_id == course_id,
                        Attempt.content_version == metadata.version,
                    )
                    for course_id, metadata in eligible
                ]
            ),
        )
    ):
        attempted_by_course[course_id].add(question_id)

    reference_time = now()
    summaries = []
    for course_id, metadata in eligible:
        completed = completed_by_course.get(course_id, set())
        total_lessons = len(metadata.authored_lesson_ids)
        completed_lessons = len(completed & metadata.authored_lesson_ids)

        next_lesson_id: str | None = None
        next_lesson_title: str | None = None
        for lesson_id, lesson_title in metadata.lessons:
            if lesson_id not in completed:
                next_lesson_id = lesson_id
                next_lesson_title = lesson_title
                break

        due_cards = 0
        new_cards = 0
        scheduled_cards = 0
        for card_id, digest in metadata.card_digests:
            latest_due = latest_due_by_key.get((course_id, card_id, digest))
            if latest_due is None:
                new_cards += 1
            elif latest_due <= reference_time:
                due_cards += 1
            else:
                scheduled_cards += 1

        attempted_questions = len(
            attempted_by_course.get(course_id, set()) & metadata.published_question_ids
        )
        total_questions = len(metadata.published_question_ids)

        summaries.append(
            {
                "course_id": course_id,
                "completed_lessons": completed_lessons,
                "total_lessons": total_lessons,
                "due_cards": due_cards,
                "new_cards": new_cards,
                "scheduled_cards": scheduled_cards,
                "total_cards": len(metadata.card_digests),
                "attempted_questions": attempted_questions,
                "total_questions": total_questions,
                "next_lesson_id": next_lesson_id,
                "next_lesson_title": next_lesson_title,
            }
        )
    return {"courses": summaries}


@router.get("/api/v1/assessments/{course_id}", response_model=AssessmentPlanResponse)
def assessment_plan(course_id: str, request: Request, db: DB):
    user, _ = require_identity(request, db)
    content = request.app.state.content
    enrollment = require_enrollment(db, user, course_id, content)
    manifest = content.manifest(course_id)
    plan = request.app.state.assessment_plans.ensure_assessment_plan(db, enrollment, manifest)
    db.commit()
    policy = plan.policy_json
    instances = list(
        db.scalars(
            select(AssessmentInstance)
            .where(AssessmentInstance.plan_id == plan.id)
            .order_by(AssessmentInstance.week, AssessmentInstance.assessment_id)
        )
    )
    submission_count = (
        db.scalar(
            select(func.count())
            .select_from(GradedSubmission)
            .where(
                GradedSubmission.enrollment_id == enrollment.id,
                GradedSubmission.plan_id == plan.id,
            )
        )
        or 0
    )
    current = now()
    visible_assessments = []
    for item in instances:
        if item.mode != "graded":
            schedule_status = "practice"
        elif item.release_at and current < item.release_at:
            schedule_status = "upcoming"
        elif item.due_at and current > item.due_at:
            schedule_status = "closed"
        else:
            schedule_status = "open"
        visible_assessments.append(
            {
                "id": item.assessment_id,
                "title": item.title or item.assessment_id.replace("-", " ").title(),
                "type": item.assessment_type,
                "mode": item.mode,
                "category_id": item.category_id,
                "week": item.week,
                "points": item.points,
                "item_count": len(item.question_ids),
                "objective_count": len(item.objective_ids),
                "release_at": timestamp(item.release_at) if item.release_at else None,
                "due_at": timestamp(item.due_at) if item.due_at else None,
                "attempt_limit": item.attempt_limit,
                "attempt_scoring": item.attempt_scoring,
                "schedule_status": schedule_status,
            }
        )
    return {
        "course_id": course_id,
        "content_version": plan.content_version,
        "assessment_protection": effective_protection(
            dict(policy or {}), request.app.state.settings.assessment_protection
        ),
        "grading_mode": plan.grading_mode,
        "course_grade_status": (
            ("configured_with_submissions" if submission_count else "configured_no_submissions")
            if plan.grading_mode == "graded-course"
            else "not_configured"
        ),
        "categories": policy["categories"],
        "category_aggregation": policy.get("category_aggregation", "points"),
        "attempt_policy": policy["attempt_policy"],
        "solution_release": policy["solution_release"],
        "late_policy": policy["late_policy"],
        "appeals": policy["appeals"],
        "assessments": visible_assessments,
    }
