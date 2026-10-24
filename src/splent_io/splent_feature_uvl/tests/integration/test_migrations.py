"""846acdf9eed2 against the real database: the takeover of featuremodel's
schema.

The revision keeps the id featuremodel gave the same schema, so a database
featuremodel migrated comes through with no DDL at all, and a new one gets
the table and the column. Its downgrade drops them only when they hold no
feature model. The tests run the script on the test database, whose tables
every test rebuilds.
"""

import importlib.util
from pathlib import Path

import sqlalchemy as sa
from alembic.operations import Operations
from alembic.runtime.migration import MigrationContext

from splent_framework.db import db
from splent_io import splent_feature_uvl

VERSIONS = Path(splent_feature_uvl.__file__).parent / "migrations" / "versions"


def _script(filename):
    spec = importlib.util.spec_from_file_location(filename[:-3], VERSIONS / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


REVISION = _script("846acdf9eed2_feature_model.py")


def _run(step):
    with db.engine.begin() as connection:
        with Operations.context(MigrationContext.configure(connection)):
            step()


def _execute(sql):
    with db.engine.begin() as connection:
        connection.execute(sa.text(sql))


def _schema():
    inspector = sa.inspect(db.engine)
    has_table = inspector.has_table("feature_model")
    has_column = any(
        column["name"] == "feature_model_id"
        for column in inspector.get_columns("hubfiles")
    )
    return has_table, has_column


def _drop_schema():
    _execute("ALTER TABLE hubfiles DROP FOREIGN KEY fk_hubfiles_feature_model_id")
    _execute("ALTER TABLE hubfiles DROP COLUMN feature_model_id")
    _execute("DROP TABLE feature_model")


def _foreign_key_names():
    return {
        fk["name"]
        for fk in sa.inspect(db.engine).get_foreign_keys("hubfiles")
        if fk["referred_table"] == "feature_model"
    }


def _rename_foreign_key():
    """The test database is built from the models, whose foreign key has no
    name; featuremodel's revision named it, as this one does."""
    for name in _foreign_key_names():
        _execute(f"ALTER TABLE hubfiles DROP FOREIGN KEY {name}")
    _execute(
        "ALTER TABLE hubfiles ADD CONSTRAINT fk_hubfiles_feature_model_id "
        "FOREIGN KEY (feature_model_id) REFERENCES feature_model (id)"
    )


def test_it_is_featuremodels_first_revision():
    assert (REVISION.revision, REVISION.down_revision) == ("846acdf9eed2", None)


def _a_feature_model(make_user, make_dataset) -> int:
    from splent_io.splent_feature_uvl.models import FeatureModel

    feature_model = FeatureModel(dataset_id=make_dataset(make_user()).id)
    db.session.add(feature_model)
    db.session.commit()
    feature_model_id = feature_model.id
    db.session.remove()
    return feature_model_id


def test_a_database_featuremodel_migrated_is_left_as_it_is(
    test_client, make_user, make_dataset
):
    """The table and the column are there, with a feature model in them:
    nothing is created again, and nothing moves."""
    with test_client.application.app_context():
        _rename_foreign_key()
        feature_model_id = _a_feature_model(make_user, make_dataset)

        _run(REVISION.upgrade)

        assert _schema() == (True, True)
        with db.engine.connect() as connection:
            kept = connection.execute(sa.text("SELECT id FROM feature_model")).scalar()
        assert kept == feature_model_id


def test_a_new_database_gets_the_table_and_the_column(test_client):
    with test_client.application.app_context():
        _rename_foreign_key()
        _drop_schema()
        assert _schema() == (False, False)

        _run(REVISION.upgrade)

        assert _schema() == (True, True)
        assert _foreign_key_names() == {"fk_hubfiles_feature_model_id"}


def test_the_downgrade_keeps_feature_models_it_may_not_have_stored(
    test_client, make_user, make_dataset
):
    with test_client.application.app_context():
        _rename_foreign_key()
        _a_feature_model(make_user, make_dataset)

        _run(REVISION.downgrade)

        assert _schema() == (True, True)


def test_the_downgrade_drops_an_empty_schema(test_client):
    with test_client.application.app_context():
        _rename_foreign_key()

        _run(REVISION.downgrade)

        assert _schema() == (False, False)


def test_the_downgrade_without_the_schema_does_nothing(test_client):
    with test_client.application.app_context():
        _rename_foreign_key()
        _drop_schema()

        _run(REVISION.downgrade)

        assert _schema() == (False, False)
