"""What a UVL model gives explore's search to narrow by: the number of
models of a dataset, counted, and the feature model of each file."""

import pytest

from splent_io.splent_feature_uvl.facets import feature_model_of, models_in


def test_the_models_of_a_dataset_are_counted(
    clean_database, storage, make_user, make_dataset, make_hubfile
):
    dataset = make_dataset(make_user())
    first = make_hubfile(dataset, name="a.uvl")
    make_hubfile(dataset, name="b.uvl")

    assert models_in(dataset) == 2
    assert first.feature_model_id is not None
    assert feature_model_of(first) == first.feature_model_id


def test_explore_offers_the_facet_when_the_product_has_it(test_app):
    if "explore" not in test_app.blueprints:
        pytest.skip("the product has no explore")
    facets = pytest.importorskip("splent_io.splent_feature_explore.facets")
    if not hasattr(facets, "get_facet"):
        pytest.skip("this explore has no facet registry")

    models = facets.get_facet("models")

    assert models.field == "number_of_models"
    assert models.dataset_value is models_in
    assert facets.get_facet("feature_model").hubfile_value is feature_model_of
