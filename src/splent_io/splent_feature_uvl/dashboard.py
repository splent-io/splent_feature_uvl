"""What the UVL layer adds to statistics' dashboard (its slots, which
__init__.py fills when the product has statistics): how many feature
models the hub holds, how many a dataset holds on average, and the datasets
with the most. statistics used to reach the feature models through
FeatureModelService itself, so it could not run without a UVL layer.

Each counts the version each dataset lineage shows (D15), only what anyone
may read: the context statistics hands every slot.
"""

from flask_babel import lazy_gettext as _l
from sqlalchemy import func

from splent_framework.db import db
from splent_io.splent_feature_uvl.models import FeatureModel


def _shown(context):
    return FeatureModel.dataset_id.in_(context.shown_ids or [-1])


def feature_models(context) -> int:
    return int(
        db.session.query(func.count(FeatureModel.id)).filter(_shown(context)).scalar()
        or 0
    )


def models_per_dataset(context) -> float:
    datasets = len(context.shown_ids)
    return round(feature_models(context) / datasets, 2) if datasets else 0.0


def most_models(context, limit):
    """(dataset, its number of models), the most first."""
    from splent_io.splent_feature_dataset.models import DataSet

    count = func.count(FeatureModel.id)
    return (
        db.session.query(DataSet, count)
        .join(FeatureModel, FeatureModel.dataset_id == DataSet.id)
        .filter(_shown(context))
        .group_by(DataSet.id)
        .order_by(count.desc(), DataSet.id.desc())
        .limit(limit)
        .all()
    )


def register(slots) -> None:
    """Fill statistics' slots (``slots`` is its slots module)."""
    slots.register_kpi(
        "feature_models",
        _l("Feature models"),
        feature_models,
        icon="file",
        home=True,
        order=10,
    )
    slots.register_kpi(
        "models_per_dataset",
        _l("Models per dataset"),
        models_per_dataset,
        icon="layers",
        order=11,
    )
    slots.register_top(
        "most_models",
        _l("Datasets with most feature models"),
        most_models,
        value_label=_l("Models"),
        icon="award",
        badge="text-bg-primary",
        order=10,
    )
