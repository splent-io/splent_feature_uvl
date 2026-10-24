"""What a UVL model gives explore's search to narrow by (explore's facet
registry, which __init__.py fills when the product has explore)."""

from splent_io.splent_feature_uvl.repositories import FeatureModelRepository


def models_in(dataset) -> int:
    """How many UVL models a dataset holds: its feature models, counted, not
    the dataset's running count (UV-8)."""
    return FeatureModelRepository().count_by_dataset(dataset.id)


def feature_model_of(hubfile) -> int | None:
    """The feature model of a file, which a hit on a file carries."""
    return getattr(hubfile, "feature_model_id", None)
