"""The feature_model table, and hubfiles.feature_model_id.

The revision keeps the id featuremodel gave the same schema (846acdf9eed2),
since this feature took featuremodel over (H4). A database featuremodel
migrated already has both, and this feature's version table starts empty:
the script finds them there and leaves them alone, so nothing is created
twice and no row moves. A new database gets them here.

The downgrade drops them only when they hold no feature model, and
otherwise leaves them where they are. When the upgrade finds them it records
nothing, so at downgrade time this revision cannot tell a table it created
from one featuremodel created and filled, and dropping it would delete
feature models this feature never stored. An empty table holds nothing to
lose, whoever made it, so it goes.

Revision ID: 846acdf9eed2
Revises:
Create Date: 2026-10-16 21:42:40.093007

"""

import logging

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "846acdf9eed2"
down_revision = None
branch_labels = None
depends_on = None

TABLE = "feature_model"
HUBFILES = "hubfiles"
COLUMN = "feature_model_id"
FOREIGN_KEY = "fk_hubfiles_feature_model_id"

logger = logging.getLogger("alembic.runtime.migration")


def _has_table() -> bool:
    return sa.inspect(op.get_bind()).has_table(TABLE)


def _has_column() -> bool:
    columns = sa.inspect(op.get_bind()).get_columns(HUBFILES)
    return any(column["name"] == COLUMN for column in columns)


def _holds_feature_models() -> bool:
    """Whether a feature model exists, or a file points at one."""
    bind = op.get_bind()
    if _has_table():
        query = sa.select(sa.literal(1)).select_from(sa.table(TABLE)).limit(1)
        if bind.execute(query).first() is not None:
            return True
    if _has_column():
        column = sa.column(COLUMN)
        query = (
            sa.select(sa.literal(1))
            .select_from(sa.table(HUBFILES, column))
            .where(column.is_not(None))
            .limit(1)
        )
        if bind.execute(query).first() is not None:
            return True
    return False


def upgrade():
    if not _has_table():
        op.create_table(
            TABLE,
            sa.Column("id", sa.Integer(), nullable=False),
            sa.Column("dataset_id", sa.Integer(), nullable=False),
            sa.ForeignKeyConstraint(
                ["dataset_id"],
                ["datasets.id"],
            ),
            sa.PrimaryKeyConstraint("id"),
        )
        op.create_index(
            op.f("ix_feature_model_dataset_id"), TABLE, ["dataset_id"], unique=False
        )

    # Hubfile.feature_model_id (HubfileFeatureModelMixin): Alembic cannot see
    # a column a refinement adds at runtime, so it is written by hand.
    if not _has_column():
        op.add_column(HUBFILES, sa.Column(COLUMN, sa.Integer(), nullable=True))
        op.create_index(
            op.f("ix_hubfiles_feature_model_id"), HUBFILES, [COLUMN], unique=False
        )
        op.create_foreign_key(FOREIGN_KEY, HUBFILES, TABLE, [COLUMN], ["id"])


def downgrade():
    if _holds_feature_models():
        logger.warning(
            "846acdf9eed2: %s holds feature models, which this revision may "
            "not have stored (featuremodel created the same schema), so it "
            "and %s.%s are kept. Drop them by hand once they are no longer "
            "needed.",
            TABLE,
            HUBFILES,
            COLUMN,
        )
        return
    if _has_column():
        op.drop_constraint(FOREIGN_KEY, HUBFILES, type_="foreignkey")
        op.drop_index(op.f("ix_hubfiles_feature_model_id"), table_name=HUBFILES)
        op.drop_column(HUBFILES, COLUMN)
    if _has_table():
        # Its index goes with it: MariaDB keeps the index for the foreign key
        # to datasets, and refuses to drop it on its own (featuremodel's
        # downgrade tried, and stopped there).
        op.drop_table(TABLE)
