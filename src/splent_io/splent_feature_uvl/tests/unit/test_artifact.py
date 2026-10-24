"""Which files are UVL models: one answer for every place that asks."""

import pytest

from splent_io.splent_feature_uvl.artifact import UVL_TYPE, is_uvl


@pytest.mark.parametrize(
    "name", ["model.uvl", "Model.UVL", "deep/path/m.Uvl", "/abs/x.uvl"]
)
def test_a_uvl_model_whatever_the_case(name):
    assert is_uvl(name) is True


@pytest.mark.parametrize("name", ["model.txt", "uvl", "model.uvl.zip", "", None, 3])
def test_anything_else_is_not(name):
    assert is_uvl(name) is False


def test_in_an_app_the_extensions_are_the_configurations(test_app, monkeypatch):
    monkeypatch.setitem(test_app.config, "UVL_EXTENSIONS", [".uvl", ".uvlx"])
    with test_app.app_context():
        assert is_uvl("a.UVLX") is True
        assert is_uvl("a.txt") is False


def test_the_uvl_type_is_registered_with_its_parts(test_app):
    from splent_io.splent_feature_hubfile import artifacts

    from splent_io.splent_feature_uvl.services import (
        FeatureModelService,
        FlamapyService,
    )

    with test_app.app_context():
        kind = artifacts.type_for("Model.UVL")

    assert kind.name == UVL_TYPE and kind.folder == "uvl"
    assert FlamapyService.validate_on_ingest in artifacts._validators[UVL_TYPE]
    assert FeatureModelService.attach_feature_model in artifacts._handlers[UVL_TYPE]
