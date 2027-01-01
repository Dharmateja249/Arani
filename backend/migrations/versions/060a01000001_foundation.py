"""Authorize read-only readiness access to the Alembic revision table."""

from alembic import op

revision = "060a01000001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute("GRANT SELECT ON arani_meta.alembic_version TO arani_runtime")


def downgrade() -> None:
    op.execute("REVOKE SELECT ON arani_meta.alembic_version FROM arani_runtime")
