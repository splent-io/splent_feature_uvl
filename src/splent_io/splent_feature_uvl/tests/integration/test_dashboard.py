"""What the UVL layer adds to statistics' dashboard (dashboard.py): the
feature models of the versions each lineage shows, and how they go into
statistics' slots when the product has them."""

from types import SimpleNamespace

import pytest

from splent_io.splent_feature_uvl import dashboard


def _context(*shown):
    return SimpleNamespace(shown_ids=[dataset.id for dataset in shown])


def test_the_feature_models_of_the_versions_shown(
    clean_database, storage, make_user, make_dataset, make_hubfile
):
    user = make_user()
    big = make_dataset(user, doi="10.1/big", title="Big")
    small = make_dataset(user, doi="10.1/small", title="Small")
    hidden = make_dataset(user, doi=None, title="Draft")
    for dataset, models in ((big, 3), (small, 1), (hidden, 2)):
        for i in range(models):
            make_hubfile(dataset, name=f"m{i}.uvl")
    context = _context(big, small)

    assert dashboard.feature_models(context) == 4
    assert dashboard.models_per_dataset(context) == 2.0
    assert [
        (d.ds_meta_data.title, n) for d, n in dashboard.most_models(context, 5)
    ] == [("Big", 3), ("Small", 1)]
    assert dashboard.models_per_dataset(_context()) == 0.0


def test_the_uvl_layer_fills_the_slots_it_is_given():
    registered = {"kpi": [], "top": []}
    slots = SimpleNamespace(
        register_kpi=lambda key, label, value, **kw: registered["kpi"].append(
            (key, value, kw.get("home", False))
        ),
        register_top=lambda key, title, rows, **kw: registered["top"].append(
            (key, rows)
        ),
    )

    dashboard.register(slots)

    assert registered["kpi"] == [
        ("feature_models", dashboard.feature_models, True),
        ("models_per_dataset", dashboard.models_per_dataset, False),
    ]
    assert registered["top"] == [("most_models", dashboard.most_models)]


def test_statistics_shows_the_feature_models_when_the_product_has_it(
    test_client, storage, make_user, make_dataset, make_hubfile
):
    slots = pytest.importorskip("splent_io.splent_feature_statistics.slots")
    if slots.get_kpi("feature_models") is None:
        pytest.skip("this statistics has none of the UVL layer's slots")
    # The neutral app can import statistics without loading it, and then
    # has no dashboard to draw.
    if not any(
        rule.rule == "/statistics"
        for rule in test_client.application.url_map.iter_rules()
    ):
        pytest.skip("the app does not load statistics")
    with test_client.application.app_context():
        make_hubfile(make_dataset(make_user()), name="m.uvl")

    body = test_client.get("/statistics").get_data(as_text=True)

    assert "Feature models" in body
    assert "Datasets with most feature models" in body
