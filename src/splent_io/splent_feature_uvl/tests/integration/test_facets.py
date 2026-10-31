"""What a UVL model gives explore's search to narrow by: the number of
models of a dataset, counted, and the feature model of each file."""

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


def test_the_search_offers_the_facet(test_app):
    """The number of models is a field of the datasets' documents and a
    facet of the framework's search, which explore draws."""
    from splent_framework.search import get_search_facet, get_search_fields

    models = get_search_facet("models")

    assert models is not None and models.field == "number_of_models"
    assert "number_of_models" in get_search_fields("dataset")
    assert "feature_model_id" in get_search_fields("hubfile")
