"""The formats derived from a UVL model (ported from uvlhub's flamapy unit
tests), and the check of a model, the uvl type's own."""

from splent_io.splent_feature_uvl.formats import (
    DERIVED_FORMATS,
    SOURCE_TYPE,
    enabled,
)
from splent_io.splent_feature_uvl.services import FlamapyService, _UVLErrorListener


def test_error_listener_starts_empty():
    assert _UVLErrorListener().errors == []


def test_error_listener_records_a_formatted_error():
    listener = _UVLErrorListener()

    listener.syntaxError(None, None, 3, 5, "unexpected token", None)

    assert len(listener.errors) == 1
    assert "Line 3:5" in listener.errors[0]
    assert "error" in listener.errors[0]


def test_the_formats_are_registered_as_derived_from_a_uvl_model(test_app):
    """hubfile's archive of a dataset carries them, and storage-migrate
    takes along the ones beside a model in the layout of hubfile 0.4."""
    from splent_io.splent_feature_hubfile import artifacts

    for fmt, extension in DERIVED_FORMATS.items():
        derived = artifacts.derived_format(fmt, SOURCE_TYPE)
        assert (derived.name, derived.extension) == (fmt, extension)
    assert [d.name for d in artifacts.derived_formats(SOURCE_TYPE)] == list(
        DERIVED_FORMATS
    )


def test_the_hub_makes_the_formats_the_configuration_keeps():
    assert enabled({}) == ["glencoe", "dimacs", "splot"]
    assert enabled({"UVL_DERIVED_FORMATS": ["splot", "glencoe"]}) == [
        "glencoe",
        "splot",
    ]
    assert enabled({"UVL_DERIVED_FORMATS": "DIMACS"}) == ["dimacs"]
    assert enabled({"UVL_DERIVED_FORMATS": []}) == []


def test_the_syntax_check_is_the_uvl_types_validator(test_app):
    from splent_io.splent_feature_hubfile import artifacts

    assert FlamapyService.validate_on_ingest in artifacts._validators[SOURCE_TYPE]
