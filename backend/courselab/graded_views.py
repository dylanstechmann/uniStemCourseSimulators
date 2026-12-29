"""Verified learner and reviewer views for graded submissions."""

import base64
import binascii
import json
import math
from decimal import Decimal
from typing import Any

from sqlalchemy import and_, or_, select
from sqlalchemy.orm import Session

from .assessment import (
    assessment_spec_digest,
    digests_equal,
    effective_protection,
    load_verified_question_bank,
)
from .content import ContentInvalid, ContentMissing, ContentRepository
from .db import (
    AssessmentInstance,
    AssessmentPlan,
    AssessmentSourceArchive,
    Enrollment,
    GradedSubmission,
    GradedSubmissionAppeal,
    GradedSubmissionAppealReview,
    User,
    now,
)
from .schemas import MAX_CSV_UPLOAD_BYTES, ReviewedAttemptResponse
from .serialization import timestamp
from .variants import resolve_variant

_UNSET: Any = object()
_ARCHIVE_KEY_CHUNK_SIZE = 100
_MALFORMED_UPLOAD_NOTICE = "[Malformed or non-UTF-8 upload; raw bytes omitted]"


def _should_redact_open_protected_feedback(
    instance: AssessmentInstance,
    plan: AssessmentPlan | None,
    protection_override: str = "course",
) -> bool:
    """Return True when item hints/misconceptions must stay hidden for an open protected activity."""
    if instance.mode != "graded" or plan is None:
        return False
    try:
        protection = effective_protection(dict(plan.policy_json or {}), protection_override)
    except ValueError:
        return True
    if protection != "protected":
        return False
    return instance.due_at is None or now() <= instance.due_at


def _redact_results_feedback(results: list[dict]) -> list[dict]:
    """Return a copy of per-question results with hints, misconceptions, and variant IDs suppressed."""
    redacted: list[dict] = []
    for entry in results:
        item = dict(entry)
        item["variant_id"] = None
        feedback = item.get("feedback")
        if isinstance(feedback, dict):
            copied_feedback = dict(feedback)
            copied_feedback["hint"] = None
            copied_feedback["misconception"] = None
            item["feedback"] = copied_feedback
        redacted.append(item)
    return redacted


class GradedSubmissionViews:
    def __init__(self, content: ContentRepository):
        self.content = content

    def appeal_view(
        self,
        appeal: GradedSubmissionAppeal,
        submission: GradedSubmission,
        instance: AssessmentInstance,
        course_id: str,
        review: GradedSubmissionAppealReview | None = None,
    ) -> dict:
        effective_score = (
            float(review.override_score)
            if review and review.decision == "adjusted"
            else float(submission.score)
        )
        return {
            "id": appeal.id,
            "submission_id": submission.id,
            "course_id": course_id,
            "assessment_id": instance.assessment_id,
            "attempt_number": submission.attempt_number,
            "reason": appeal.reason,
            "status": review.decision if review else "open",
            "decision": review.decision if review else None,
            "review_note": review.review_note if review else None,
            "original_score": float(submission.score),
            "effective_score": effective_score,
            "max_score": float(submission.max_score),
            "created_at": timestamp(appeal.created_at),
            "reviewed_at": timestamp(review.created_at) if review else None,
        }

    def submission_view(
        self,
        item: GradedSubmission,
        instance: AssessmentInstance,
        course_id: str,
        db: Session,
        *,
        appeal: GradedSubmissionAppeal | None = _UNSET,
        review: GradedSubmissionAppealReview | None = _UNSET,
        plan: AssessmentPlan | None = _UNSET,
        protection_override: str = "course",
    ) -> dict:
        if appeal is _UNSET:
            appeal = db.scalar(
                select(GradedSubmissionAppeal).where(GradedSubmissionAppeal.submission_id == item.id)
            )
        if review is _UNSET:
            review = (
                db.scalar(
                    select(GradedSubmissionAppealReview).where(
                        GradedSubmissionAppealReview.appeal_id == appeal.id
                    )
                )
                if appeal
                else None
            )
        if plan is _UNSET:
            plan = db.get(AssessmentPlan, item.plan_id)
        effective_score = (
            float(review.override_score)
            if review and review.decision == "adjusted"
            else float(item.score)
        )
        results = (
            _redact_results_feedback(item.results_json)
            if _should_redact_open_protected_feedback(instance, plan, protection_override)
            else item.results_json
        )
        return {
            "id": item.id,
            "course_id": course_id,
            "assessment_id": instance.assessment_id,
            "content_version": item.content_version,
            "attempt_number": item.attempt_number,
            "responses": item.responses_json,
            "results": results,
            "score": float(item.score),
            "effective_score": effective_score,
            "max_score": float(item.max_score),
            "score_percent": round(float(item.score) / float(item.max_score) * 100, 2),
            "effective_score_percent": round(effective_score / float(item.max_score) * 100, 2),
            "submitted_at": timestamp(item.submitted_at),
            "appeal": self.appeal_view(appeal, item, instance, course_id, review) if appeal else None,
        }

    def verified_review_questions(
        self,
        db: Session,
        submission: GradedSubmission,
        enrollment: Enrollment,
        plan: AssessmentPlan,
        instance: AssessmentInstance,
        *,
        archive: AssessmentSourceArchive | None = _UNSET,
    ) -> list[dict] | None:
        """Return exact answer-free question specs only while every saved digest matches."""
        try:
            if (
                submission.enrollment_id != enrollment.id
                or submission.plan_id != plan.id
                or submission.assessment_instance_id != instance.id
                or instance.plan_id != plan.id
                or plan.enrollment_id != enrollment.id
                or plan.grading_mode != "graded-course"
                or plan.content_version != submission.content_version
                or instance.mode != "graded"
                or not digests_equal(instance.source_sha256, submission.source_sha256)
            ):
                return None
            if archive is _UNSET:
                archive = db.scalar(
                    select(AssessmentSourceArchive).where(
                        AssessmentSourceArchive.course_id == enrollment.course_id,
                        AssessmentSourceArchive.content_version == submission.content_version,
                        AssessmentSourceArchive.assessment_id == instance.assessment_id,
                        AssessmentSourceArchive.source_sha256 == instance.source_sha256,
                    )
                )
            if archive is None:
                return None
            source_questions = load_verified_question_bank(
                bytes(archive.source_bytes),
                course_id=enrollment.course_id,
                expected_sha256=instance.source_sha256,
                question_ids=instance.question_ids,
                expected_points=float(instance.points),
                source_label="assessment",
            )
            points = float(
                sum((Decimal(str(question["points"])) for question in source_questions), Decimal(0))
            )
            if not math.isclose(points, float(submission.max_score), rel_tol=0, abs_tol=1e-8):
                return None
            question_ids = instance.question_ids
            results = submission.results_json
            if not isinstance(results, list) or len(results) != len(question_ids):
                return None
            result_by_id = {
                result.get("question_id"): result
                for result in results
                if isinstance(result, dict) and isinstance(result.get("question_id"), str)
            }
            if set(result_by_id) != set(question_ids):
                return None
            questions = []
            variant_map = {}
            for question in source_questions:
                variant_id = result_by_id[question["id"]].get("variant_id")
                if variant_id is not None and not isinstance(variant_id, str):
                    return None
                questions.append(resolve_variant(question, variant_id))
                variant_map[question["id"]] = variant_id
            spec_digest = assessment_spec_digest(questions, variant_map, instance.source_sha256)
            if not digests_equal(spec_digest, submission.question_spec_sha256):
                return None
            if (
                not isinstance(submission.responses_json, dict)
                or set(submission.responses_json) != set(question_ids)
            ):
                return None
            return questions
        except (
            ContentInvalid,
            ContentMissing,
            OSError,
            UnicodeDecodeError,
            json.JSONDecodeError,
            AttributeError,
            KeyError,
            TypeError,
            ValueError,
            ArithmeticError,
        ):
            return None

    def instructor_appeal_record(
        self,
        appeal: GradedSubmissionAppeal,
        submission: GradedSubmission,
        db: Session,
        *,
        enrollment: Enrollment | None = _UNSET,
        instance: AssessmentInstance | None = _UNSET,
        plan: AssessmentPlan | None = _UNSET,
        review: GradedSubmissionAppealReview | None = _UNSET,
        learner: User | None = _UNSET,
        archive: AssessmentSourceArchive | None = _UNSET,
    ) -> dict:
        if enrollment is _UNSET:
            enrollment = db.get(Enrollment, submission.enrollment_id)
        if instance is _UNSET:
            instance = db.get(AssessmentInstance, submission.assessment_instance_id)
        if plan is _UNSET:
            plan = db.get(AssessmentPlan, submission.plan_id)
        if review is _UNSET:
            review = db.scalar(
                select(GradedSubmissionAppealReview).where(
                    GradedSubmissionAppealReview.appeal_id == appeal.id
                )
            )
        if learner is _UNSET:
            learner = db.get(User, appeal.user_id)
        questions = (
            self.verified_review_questions(
                db, submission, enrollment, plan, instance, archive=archive
            )
            if enrollment and plan and instance
            else None
        )
        public_questions = None
        public_responses = {}
        if questions is not None:
            public_questions = [
                self.content.public_question(question)
                .model_copy(update={"assessment_role": "graded"})
                .model_dump()
                for question in questions
            ]
            question_by_id = {question["id"]: question for question in questions}
            try:
                for question_id, raw_response in submission.responses_json.items():
                    data = dict(raw_response)
                    value = data.get("response")
                    if question_by_id[question_id].get("type") == "file_upload":
                        encoded = (
                            value["content_base64"]
                            if isinstance(value, dict) and set(value) == {"content_base64"}
                            else None
                        )
                        if isinstance(encoded, str):
                            try:
                                raw_bytes = base64.b64decode(encoded, validate=True)
                                if len(raw_bytes) > MAX_CSV_UPLOAD_BYTES:
                                    value = {"content_text": _MALFORMED_UPLOAD_NOTICE}
                                else:
                                    decoded = raw_bytes.decode("utf-8-sig")
                                    if "\x00" in decoded:
                                        value = {"content_text": _MALFORMED_UPLOAD_NOTICE}
                                    else:
                                        value = {"content_text": decoded}
                            except (binascii.Error, UnicodeDecodeError, ValueError):
                                value = {"content_text": _MALFORMED_UPLOAD_NOTICE}
                        else:
                            value = {"content_text": _MALFORMED_UPLOAD_NOTICE}
                    data["response"] = value
                    public_responses[question_id] = ReviewedAttemptResponse.model_validate(
                        data
                    ).model_dump(exclude_none=True)
            except (
                AttributeError,
                KeyError,
                TypeError,
                ValueError,
            ):
                questions = None
                public_questions = None
                public_responses = {}
        view = (
            self.appeal_view(appeal, submission, instance, enrollment.course_id, review)
            if instance and enrollment
            else {
                "id": appeal.id,
                "submission_id": submission.id,
                "course_id": enrollment.course_id if enrollment else "",
                "assessment_id": "",
                "attempt_number": submission.attempt_number,
                "reason": appeal.reason,
                "status": review.decision if review else "open",
                "decision": review.decision if review else None,
                "review_note": review.review_note if review else None,
                "original_score": float(submission.score),
                "effective_score": (
                    float(review.override_score)
                    if review and review.decision == "adjusted"
                    else float(submission.score)
                ),
                "max_score": float(submission.max_score),
                "created_at": timestamp(appeal.created_at),
                "reviewed_at": timestamp(review.created_at) if review else None,
            }
        )
        return {
            **view,
            "learner": learner.email if learner and learner.email else "Guest account",
            "specification_verified": questions is not None,
            "assessment_title": (
                instance.title or instance.assessment_id if instance else "Unavailable assessment"
            ),
            "questions": public_questions,
            "responses": public_responses,
            "automatic_results": submission.results_json,
            "specification_pinned": bool(submission.question_spec_sha256),
        }

    def submission_views(
        self,
        db: Session,
        enrollment_id: str,
        plan_id: str,
        course_id: str,
        *,
        plan: AssessmentPlan | None = _UNSET,
        protection_override: str = "course",
    ) -> list[dict]:
        """Load one enrollment plan's graded submissions with appeals/reviews in one query."""
        query = (
            select(
                GradedSubmission,
                AssessmentInstance,
                AssessmentPlan,
                GradedSubmissionAppeal,
                GradedSubmissionAppealReview,
            )
            .join(
                AssessmentInstance,
                and_(
                    AssessmentInstance.id == GradedSubmission.assessment_instance_id,
                    AssessmentInstance.plan_id == plan_id,
                ),
            )
            .join(AssessmentPlan, AssessmentPlan.id == GradedSubmission.plan_id)
            .outerjoin(
                GradedSubmissionAppeal,
                GradedSubmissionAppeal.submission_id == GradedSubmission.id,
            )
            .outerjoin(
                GradedSubmissionAppealReview,
                GradedSubmissionAppealReview.appeal_id == GradedSubmissionAppeal.id,
            )
            .where(
                GradedSubmission.enrollment_id == enrollment_id,
                GradedSubmission.plan_id == plan_id,
            )
            .order_by(GradedSubmission.submitted_at, GradedSubmission.id)
        )
        return [
            self.submission_view(
                submission,
                instance,
                course_id,
                db,
                appeal=appeal,
                review=review,
                plan=row_plan if plan is _UNSET else plan,
                protection_override=protection_override,
            )
            for submission, instance, row_plan, appeal, review in db.execute(query)
        ]

    def learner_submission_views(
        self, db: Session, user_id: str, *, protection_override: str = "course"
    ) -> list[dict]:
        """Load all graded submissions for a learner across enrollments in one query."""
        query = (
            select(
                GradedSubmission,
                AssessmentInstance,
                AssessmentPlan,
                Enrollment,
                GradedSubmissionAppeal,
                GradedSubmissionAppealReview,
            )
            .join(Enrollment, Enrollment.id == GradedSubmission.enrollment_id)
            .join(
                AssessmentInstance,
                AssessmentInstance.id == GradedSubmission.assessment_instance_id,
            )
            .join(AssessmentPlan, AssessmentPlan.id == GradedSubmission.plan_id)
            .outerjoin(
                GradedSubmissionAppeal,
                GradedSubmissionAppeal.submission_id == GradedSubmission.id,
            )
            .outerjoin(
                GradedSubmissionAppealReview,
                GradedSubmissionAppealReview.appeal_id == GradedSubmissionAppeal.id,
            )
            .where(Enrollment.user_id == user_id)
            .order_by(GradedSubmission.submitted_at, GradedSubmission.id)
        )
        return [
            self.submission_view(
                submission,
                instance,
                enrollment.course_id,
                db,
                appeal=appeal,
                review=review,
                plan=plan,
                protection_override=protection_override,
            )
            for submission, instance, plan, enrollment, appeal, review in db.execute(query)
        ]

    def learner_appeal_views(self, db: Session, user_id: str) -> list[dict]:
        """Load all graded-submission appeals for a learner in a single joined query."""
        query = (
            select(
                GradedSubmissionAppeal,
                GradedSubmission,
                AssessmentInstance,
                Enrollment,
                GradedSubmissionAppealReview,
            )
            .join(
                GradedSubmission,
                GradedSubmission.id == GradedSubmissionAppeal.submission_id,
            )
            .join(
                AssessmentInstance,
                AssessmentInstance.id == GradedSubmission.assessment_instance_id,
            )
            .join(
                Enrollment,
                Enrollment.id == GradedSubmission.enrollment_id,
            )
            .outerjoin(
                GradedSubmissionAppealReview,
                GradedSubmissionAppealReview.appeal_id == GradedSubmissionAppeal.id,
            )
            .where(GradedSubmissionAppeal.user_id == user_id)
            .order_by(GradedSubmissionAppeal.created_at, GradedSubmissionAppeal.id)
        )
        return [
            self.appeal_view(
                appeal, submission, instance, enrollment.course_id, review
            )
            for appeal, submission, instance, enrollment, review in db.execute(query)
        ]

    def _load_archives_by_keys(
        self,
        db: Session,
        archive_keys: list[tuple[str, str, str, str]],
    ) -> dict[tuple[str, str, str, str], AssessmentSourceArchive]:
        """Batch-load unique source archives in bounded composite-key chunks."""
        if not archive_keys:
            return {}
        archives_by_key: dict[tuple[str, str, str, str], AssessmentSourceArchive] = {}
        for start in range(0, len(archive_keys), _ARCHIVE_KEY_CHUNK_SIZE):
            chunk = archive_keys[start : start + _ARCHIVE_KEY_CHUNK_SIZE]
            for item in db.scalars(
                select(AssessmentSourceArchive).where(
                    or_(
                        *[
                            and_(
                                AssessmentSourceArchive.course_id == cid,
                                AssessmentSourceArchive.content_version == cver,
                                AssessmentSourceArchive.assessment_id == aid,
                                AssessmentSourceArchive.source_sha256 == sha,
                            )
                            for cid, cver, aid, sha in chunk
                        ]
                    )
                )
            ):
                archives_by_key[
                    (
                        item.course_id,
                        item.content_version,
                        item.assessment_id,
                        item.source_sha256,
                    )
                ] = item
        return archives_by_key

    def instructor_appeal_records(
        self,
        db: Session,
        *,
        reviewer_id: str,
        status: str,
        limit: int,
    ) -> list[dict]:
        """Hydrate instructor graded-appeal review records in O(1) bounded queries."""
        statement = (
            select(
                GradedSubmissionAppeal,
                GradedSubmission,
                Enrollment,
                AssessmentInstance,
                AssessmentPlan,
                GradedSubmissionAppealReview,
                User,
            )
            .join(
                GradedSubmission,
                GradedSubmission.id == GradedSubmissionAppeal.submission_id,
            )
            .outerjoin(Enrollment, Enrollment.id == GradedSubmission.enrollment_id)
            .outerjoin(
                AssessmentInstance,
                AssessmentInstance.id == GradedSubmission.assessment_instance_id,
            )
            .outerjoin(AssessmentPlan, AssessmentPlan.id == GradedSubmission.plan_id)
            .outerjoin(
                GradedSubmissionAppealReview,
                GradedSubmissionAppealReview.appeal_id == GradedSubmissionAppeal.id,
            )
            .outerjoin(User, User.id == GradedSubmissionAppeal.user_id)
            .where(GradedSubmissionAppeal.user_id != reviewer_id)
            .order_by(GradedSubmissionAppeal.created_at, GradedSubmissionAppeal.id)
        )
        if status == "open":
            statement = statement.where(GradedSubmissionAppealReview.id.is_(None))
        elif status == "reviewed":
            statement = statement.where(GradedSubmissionAppealReview.id.is_not(None))
        rows = list(db.execute(statement.limit(limit)))
        if not rows:
            return []

        archive_keys = sorted(
            {
                (
                    enrollment.course_id,
                    submission.content_version,
                    instance.assessment_id,
                    instance.source_sha256,
                )
                for _appeal, submission, enrollment, instance, _plan, _review, _learner in rows
                if enrollment is not None and instance is not None
            }
        )
        archives_by_key = self._load_archives_by_keys(db, archive_keys)

        records = []
        for appeal, submission, enrollment, instance, plan, review, learner in rows:
            archive = (
                archives_by_key.get(
                    (
                        enrollment.course_id,
                        submission.content_version,
                        instance.assessment_id,
                        instance.source_sha256,
                    )
                )
                if enrollment is not None and instance is not None
                else None
            )
            records.append(
                self.instructor_appeal_record(
                    appeal,
                    submission,
                    db,
                    enrollment=enrollment,
                    instance=instance,
                    plan=plan,
                    review=review,
                    learner=learner,
                    archive=archive,
                )
            )
        return records
