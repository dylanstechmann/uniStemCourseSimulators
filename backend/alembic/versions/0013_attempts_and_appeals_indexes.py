"""Add composite indexes for attempt history and instructor appeal queues."""

from alembic import op

revision = "0013"
down_revision = "0012"
branch_labels = None
depends_on = None


def upgrade():
    op.create_index(
        "ix_attempts_user_course_ver_q_created",
        "attempts",
        ["user_id", "course_id", "content_version", "question_id", "created_at", "id"],
    )
    op.create_index(
        "ix_appeals_created_at_id",
        "appeals",
        ["created_at", "id"],
    )
    op.create_index(
        "ix_graded_submission_appeals_created_at_id",
        "graded_submission_appeals",
        ["created_at", "id"],
    )


def downgrade():
    op.drop_index(
        "ix_graded_submission_appeals_created_at_id",
        table_name="graded_submission_appeals",
    )
    op.drop_index("ix_appeals_created_at_id", table_name="appeals")
    op.drop_index("ix_attempts_user_course_ver_q_created", table_name="attempts")
