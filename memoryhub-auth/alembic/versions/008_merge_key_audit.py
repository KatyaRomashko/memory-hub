"""Join the auth policy chain with the API-key security audit migration.

Revision ID: 008_merge_key_audit
Revises: 007, 004_key_audit_events
"""

from collections.abc import Sequence

revision: str = "008_merge_key_audit"
down_revision: tuple[str, str] = ("007", "004_key_audit_events")
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass
