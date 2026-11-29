"""uncaptured model changes. I forgot to run this again after new model changes

Revision ID: aab7a35cf9ee
Revises: 1c4ab9b44bfc
Create Date: 2026-11-22 17:32:33.837034

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

import sqlmodel

# revision identifiers, used by Alembic.
revision: str = "aab7a35cf9ee"
down_revision: Union[str, Sequence[str], None] = "1c4ab9b44bfc"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    with op.batch_alter_table("admin", schema=None) as batch_op:
        batch_op.alter_column(
            "refresh_token",
            existing_type=sqlmodel.sql.sqltypes.AutoString(),
            nullable=False,
        )
        batch_op.create_unique_constraint(batch_op.f("uq_admin_username"), ["username"])

    with op.batch_alter_table("genre", schema=None) as batch_op:
        batch_op.create_unique_constraint(batch_op.f("uq_genre_name"), ["name"])

    with op.batch_alter_table("theater", schema=None) as batch_op:
        batch_op.create_unique_constraint(batch_op.f("uq_theater_name"), ["name"])

    with op.batch_alter_table("user", schema=None) as batch_op:
        batch_op.alter_column(
            "refresh_token",
            existing_type=sqlmodel.sql.sqltypes.AutoString(),
            nullable=False,
        )
        batch_op.create_unique_constraint(batch_op.f("uq_user_username"), ["username"])


def downgrade() -> None:
    """Downgrade schema."""
    with op.batch_alter_table("user", schema=None) as batch_op:
        batch_op.drop_constraint(batch_op.f("uq_user_username"), type_="unique")
        batch_op.alter_column(
            "refresh_token",
            existing_type=sqlmodel.sql.sqltypes.AutoString(),
            nullable=True,
        )

    with op.batch_alter_table("theater", schema=None) as batch_op:
        batch_op.drop_constraint(batch_op.f("uq_theater_name"), type_="unique")

    with op.batch_alter_table("genre", schema=None) as batch_op:
        batch_op.drop_constraint(batch_op.f("uq_genre_name"), type_="unique")

    with op.batch_alter_table("admin", schema=None) as batch_op:
        batch_op.drop_constraint(batch_op.f("uq_admin_username"), type_="unique")
        batch_op.alter_column(
            "refresh_token",
            existing_type=sqlmodel.sql.sqltypes.AutoString(),
            nullable=True,
        )
