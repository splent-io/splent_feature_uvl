from splent_framework.db import db


class FeatureModel(db.Model):
    """One UVL feature model of a dataset. Same table as uvlhub's.

    The table and its columns are featuremodel's, as uvlhub 2.12 has them:
    API v1 hands out feature_model_id, so the table stays while that API
    does (D14). This feature took it over from featuremodel, keeping the
    revision that created it (migrations/versions/846acdf9eed2), so a
    database migrated by featuremodel is not migrated again.

    Each of its files (in uvlhub, always one UVL) points back through
    Hubfile.feature_model_id, the column this feature adds to the hubfile
    feature's table.
    """

    __tablename__ = "feature_model"

    id = db.Column(db.Integer, primary_key=True)
    dataset_id = db.Column(
        db.Integer, db.ForeignKey("datasets.id"), nullable=False, index=True
    )

    hubfiles = db.relationship(
        "Hubfile", backref="feature_model", lazy=True, cascade="all, delete"
    )
    # DataSet.feature_models, as uvlhub had it on the dataset model.
    dataset = db.relationship(
        "DataSet",
        backref=db.backref("feature_models", lazy=True, cascade="all, delete-orphan"),
    )

    def __repr__(self):
        return f"FeatureModel<{self.id}>"


class HubfileFeatureModelMixin:
    """uvlhub's Hubfile.feature_model_id, applied to hubfile's Hubfile.

    Declared in pyproject.toml ([tool.splent.refinement.extends]), so the
    framework adds the column to Hubfile when this feature loads, and this
    feature's migrations own it.

    Nullable, unlike in uvlhub: the hubfile feature can hold files of its own
    before this feature groups them, and the column is added to a table that
    may already have rows. Every file of the uvl type this feature stores
    sets it.
    """

    feature_model_id = db.Column(
        db.Integer, db.ForeignKey("feature_model.id"), nullable=True, index=True
    )
