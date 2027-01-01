"""Protected graded assessment loading and persisted authored-form assignments."""

import secrets
from typing import Literal

from fastapi import HTTPException
from sqlalchemy import func, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from .assessment import (
    PROTECTION_VALUES,
    assessment_spec_digest,
    effective_protection,
    load_verified_question_bank,
    verify_assignment_binding,
)
from .assessment_plans import AssessmentPlanService
from .config import Settings
from .content import ContentInvalid, ContentMissing, ContentRepository
from .db import (
    AssessmentInstance,
    AssessmentPlan,
    Enrollment,
    GradedAssessmentAssignment,
    GradedSubmission,
    User,
)
from .variants import (
    VariantTokenError,
    assignment_form_ids,
    resolve_variant,
    variant_ids,
)


class GradedAssessmentService:
    def __init__(
        self,
        settings: Settings,
        content: ContentRepository,
        plans: AssessmentPlanService,
    ):
        self.settings = settings
        self.content = content
        self.plans = plans

    def load(
        self,
        db: Session,
        enrollment: Enrollment,
        manifest: dict,
        assessment_id: str,
        *,
        user: User | None = None,
    ) -> tuple[AssessmentPlan, AssessmentInstance, list[dict], int, str]:
        """Load only an enrollment-pinned graded activity with verified source bytes."""
        plan = self.plans.ensure_assessment_plan(db, enrollment, manifest)
        if plan.grading_mode != "graded-course":
            raise HTTPException(404, "No graded assessments are configured for this course")
        instance = db.scalar(
            select(AssessmentInstance).where(
                AssessmentInstance.plan_id == plan.id,
                AssessmentInstance.assessment_id == assessment_id,
            )
        )
        if not instance or instance.mode != "graded":
            raise HTTPException(404, "Graded assessment not found")
        try:
            protection = effective_protection(
                dict(plan.policy_json or {}), self.settings.assessment_protection
            )
        except ValueError as exc:
            raise HTTPException(409, "The assessment protection setting is invalid") from exc
        if protection == "protected" and not str(instance.source_path).startswith("private://"):
            raise HTTPException(
                409, "Assessment protection is on and this assessment is not in the private store"
            )
        if protection == "protected" and user is not None and user.is_guest:
            raise HTTPException(
                403, "A registered account is required for protected graded assessments"
            )
        try:
            source_path = self.content.assessment_source_file(
                enrollment.course_id, instance.source_path
            )
            source_bytes = source_path.read_bytes()
        except (ContentInvalid, ContentMissing, OSError) as exc:
            raise HTTPException(409, "The pinned assessment source is unavailable") from exc
        try:
            questions = load_verified_question_bank(
                source_bytes,
                course_id=enrollment.course_id,
                expected_sha256=instance.source_sha256,
                question_ids=instance.question_ids,
                expected_points=float(instance.points),
                source_label="assessment",
            )
        except ValueError as exc:
            raise HTTPException(409, str(exc)) from exc
        self.plans.archive_graded_source(
            db,
            enrollment.course_id,
            enrollment.content_version,
            instance.assessment_id,
            source_bytes,
        )
        try:
            assignment_form_ids(questions)
        except VariantTokenError as exc:
            raise HTTPException(
                409, "The pinned assessment authored-form configuration is invalid"
            ) from exc
        attempts_used = (
            db.scalar(
                select(func.count())
                .select_from(GradedSubmission)
                .where(
                    GradedSubmission.enrollment_id == enrollment.id,
                    GradedSubmission.assessment_instance_id == instance.id,
                )
            )
            or 0
        )
        try:
            spec_digest = assessment_spec_digest(questions, None, instance.source_sha256)
        except (TypeError, ValueError) as exc:
            raise HTTPException(
                409, "The pinned assessment grading specification is invalid"
            ) from exc
        return plan, instance, questions, int(attempts_used), spec_digest

    def assignment_form(
        self,
        db: Session,
        enrollment: Enrollment,
        instance: AssessmentInstance,
        questions: list[dict],
        attempts_used: int,
        schedule_status: str,
        *,
        protection: Literal["protected", "open"],
    ) -> tuple[list[dict], str | None]:
        """Load or persist the exact authored form for this learner's next attempt."""
        if protection not in PROTECTION_VALUES:
            raise ValueError(f"Unsupported effective protection mode: {protection!r}")
        if protection == "protected" and schedule_status == "closed" and attempts_used == 0:
            return [], None
        try:
            forms = assignment_form_ids(questions)
        except VariantTokenError as exc:
            raise HTTPException(
                409, "The pinned assessment authored-form configuration is invalid"
            ) from exc
        if not forms:
            return questions, None

        has_attempt_slot = instance.attempt_limit is None or attempts_used < instance.attempt_limit
        if schedule_status == "open" and has_attempt_slot:
            attempt_number = attempts_used + 1
        elif attempts_used:
            attempt_number = attempts_used
        else:
            # A closed, not-yet-started open assessment need not create a usable attempt assignment.
            return [
                resolve_variant(question, "base" if variant_ids(question) else None)
                for question in questions
            ], None

        assignment = db.scalar(
            select(GradedAssessmentAssignment).where(
                GradedAssessmentAssignment.enrollment_id == enrollment.id,
                GradedAssessmentAssignment.assessment_instance_id == instance.id,
                GradedAssessmentAssignment.attempt_number == attempt_number,
            )
        )
        if assignment is None:
            if schedule_status != "open" or not has_attempt_slot:
                raise HTTPException(409, "The saved authored-form assignment is unavailable")
            cycle_start = ((attempt_number - 1) // len(forms)) * len(forms) + 1
            prior = list(
                db.scalars(
                    select(GradedAssessmentAssignment).where(
                        GradedAssessmentAssignment.enrollment_id == enrollment.id,
                        GradedAssessmentAssignment.assessment_instance_id == instance.id,
                        GradedAssessmentAssignment.attempt_number >= cycle_start,
                        GradedAssessmentAssignment.attempt_number < attempt_number,
                    )
                )
            )
            used_forms = {
                variant_id
                for item in prior
                for variant_id in (item.variant_ids_json or {}).values()
                if variant_id is not None
            }
            available = [variant_id for variant_id in forms if variant_id not in used_forms]
            selected = secrets.choice(available or forms)
            variant_map = {
                question["id"]: selected if variant_ids(question) else None
                for question in questions
            }
            resolved = [
                resolve_variant(question, variant_map[question["id"]]) for question in questions
            ]
            try:
                digest = assessment_spec_digest(resolved, variant_map, instance.source_sha256)
            except (TypeError, ValueError) as exc:
                raise HTTPException(
                    409, "The pinned assessment grading specification is invalid"
                ) from exc
            assignment = GradedAssessmentAssignment(
                id=secrets.token_urlsafe(32),
                enrollment_id=enrollment.id,
                assessment_instance_id=instance.id,
                attempt_number=attempt_number,
                content_version=enrollment.content_version,
                source_sha256=instance.source_sha256,
                variant_ids_json=variant_map,
                question_spec_sha256=digest,
            )
            db.add(assignment)
            try:
                db.commit()
            except IntegrityError:
                db.rollback()
                assignment = db.scalar(
                    select(GradedAssessmentAssignment).where(
                        GradedAssessmentAssignment.enrollment_id == enrollment.id,
                        GradedAssessmentAssignment.assessment_instance_id == instance.id,
                        GradedAssessmentAssignment.attempt_number == attempt_number,
                    )
                )
                if assignment is None:
                    raise HTTPException(
                        409, "A concurrent request could not persist this attempt assignment"
                    )

        try:
            resolved, _ = verify_assignment_binding(
                assignment,
                enrollment_id=enrollment.id,
                assessment_instance_id=instance.id,
                content_version=enrollment.content_version,
                source_sha256=instance.source_sha256,
                questions=questions,
                expected_attempt_number=attempt_number,
            )
        except ValueError as exc:
            raise HTTPException(409, str(exc)) from exc
        return resolved, assignment.id
