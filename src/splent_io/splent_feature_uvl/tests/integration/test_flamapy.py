"""FlamapyService against real files and a real database, with run_task in
place of a queue."""

import logging
from unittest.mock import patch

import pytest

from splent_io.splent_feature_uvl.formats import (
    DERIVED_FORMATS,
    missing_derived_formats,
)
from splent_io.splent_feature_uvl.services import TRANSFORM_TASK, FlamapyService
from splent_io.splent_feature_uvl.tasks import transform_hubfile
from splent_io.splent_feature_hubfile.storage import StorageService

VALID_UVL = """features
    Pizza
        mandatory
            Dough
        optional
            Cheese
constraints
    Cheese => Dough
"""


def _derived(hubfile, fmt):
    return StorageService().derived_location(hubfile, fmt, DERIVED_FORMATS[fmt])


def test_a_transformed_file_is_sent_with_the_name_of_its_model(
    clean_database, storage, make_user, make_dataset, make_hubfile, test_app
):
    hubfile = make_hubfile(
        make_dataset(make_user()), name="pizza.uvl", content=VALID_UVL
    )

    StorageService().backend.delete(StorageService().derived_key(hubfile, "splot"))
    with test_app.test_request_context():
        response = FlamapyService().send_transformed_file(hubfile.id, "glencoe")
        missing = FlamapyService().send_transformed_file(hubfile.id, "splot")

    assert "pizza.json" in response.headers["Content-Disposition"]
    assert missing is None


def test_check_uvl_reports_internal_error_for_a_missing_file(test_app):
    payload, status = FlamapyService().check_uvl("/nonexistent/path.uvl")

    assert status == 500
    assert "error" in payload


def test_check_uvl_reports_syntax_errors_for_an_invalid_model(test_app, tmp_path):
    bad = tmp_path / "bad.uvl"
    bad.write_text("this is not a uvl model {{{\n")

    payload, status = FlamapyService().check_uvl(str(bad))

    assert status == 400
    assert payload["errors"]


def test_check_uvl_accepts_a_valid_model(test_app, tmp_path):
    good = tmp_path / "good.uvl"
    good.write_text(VALID_UVL)

    payload, status = FlamapyService().check_uvl(str(good))

    assert status == 200
    assert "message" in payload


def test_check_uvl_reads_utf8_with_or_without_a_bom(test_app, tmp_path):
    """antlr read ASCII, and a model with an accent in a comment was an
    internal error, which the check on ingest would now refuse."""
    accented = tmp_path / "accented.uvl"
    accented.write_bytes(
        "\ufeff// Modelo de pizzería\n".encode() + VALID_UVL.encode("utf-8")
    )

    payload, status = FlamapyService().check_uvl(str(accented))

    assert status == 200, payload


def test_the_check_on_ingest_names_the_file_and_what_is_wrong(test_app, tmp_path):
    bad = tmp_path / "bad.uvl"
    bad.write_text("this is not a uvl model {{{\n")
    good = tmp_path / "good.uvl"
    good.write_text(VALID_UVL)

    problems = FlamapyService.validate_on_ingest(str(bad), "models/bad.uvl")

    assert problems and all(p.startswith("models/bad.uvl: ") for p in problems)
    assert "Line" in problems[0]
    assert FlamapyService.validate_on_ingest(str(good), "good.uvl") == []


def test_transform_writes_every_derived_format_under_its_key(
    clean_database, storage, make_user, make_dataset, make_hubfile
):
    hubfile = make_hubfile(
        make_dataset(make_user()), name="pizza.uvl", content=VALID_UVL
    )
    for fmt in DERIVED_FORMATS:
        StorageService().backend.delete(StorageService().derived_key(hubfile, fmt))

    transform_hubfile(hubfile.id)

    for fmt in DERIVED_FORMATS:
        assert (
            _derived(hubfile, fmt)
            == f"datasets/{hubfile.dataset_id}/derived/{hubfile.id}/{fmt}"
        )


def test_a_new_hubfile_gets_its_formats(
    clean_database, storage, make_user, make_dataset, make_hubfile
):
    # TESTING runs the background task in place (HUBFILE_TASKS_MODE sync),
    # once the transaction that stored the model commits.
    hubfile = make_hubfile(
        make_dataset(make_user()), name="pizza.uvl", content=VALID_UVL
    )

    assert missing_derived_formats(hubfile) == []
    assert all(_derived(hubfile, fmt) for fmt in DERIVED_FORMATS)


# ---- enqueue_missing_format_transforms (backs `feature:flamapy generate`) ----


@pytest.fixture
def uvl_hubfile(clean_database, storage, make_user, make_dataset, make_hubfile):
    """A hubfile whose UVL is in the storage, with nothing derived yet."""

    def _make(name="model.uvl"):
        dataset = make_dataset(make_user(f"{name}@example.com"))
        with patch("splent_io.splent_feature_hubfile.tasks.run_task"):
            hubfile = make_hubfile(dataset, name=name, content="features")
        for fmt in DERIVED_FORMATS:
            StorageService().backend.delete(StorageService().derived_key(hubfile, fmt))
        return hubfile

    return _make


def _write_formats(hubfile, formats):
    for fmt in formats:
        with StorageService().writing_derived(hubfile, fmt) as path:
            open(path, "w").write("x")


def test_enqueue_missing_formats_only_touches_hubfiles_with_a_gap(uvl_hubfile):
    hubfile = uvl_hubfile()
    _write_formats(hubfile, ["glencoe"])  # dimacs + splot still missing

    with patch("splent_io.splent_feature_uvl.services.run_task") as run_task:
        summary = FlamapyService().enqueue_missing_format_transforms(
            dataset_id=hubfile.dataset_id
        )

    run_task.assert_called_once()
    args, kwargs = run_task.call_args
    assert args == (TRANSFORM_TASK,)
    assert kwargs["hubfile_id"] == hubfile.id
    assert summary["enqueued"] == [(hubfile.id, ["dimacs", "splot"])]


def test_enqueue_missing_formats_skips_a_fully_covered_hubfile(uvl_hubfile):
    hubfile = uvl_hubfile()
    _write_formats(hubfile, ["glencoe", "dimacs", "splot"])

    with patch("splent_io.splent_feature_uvl.services.run_task") as run_task:
        summary = FlamapyService().enqueue_missing_format_transforms(
            dataset_id=hubfile.dataset_id
        )

    run_task.assert_not_called()
    assert summary["up_to_date"] == 1


def test_enqueue_missing_formats_force_reprocesses_everything(uvl_hubfile):
    hubfile = uvl_hubfile()
    _write_formats(hubfile, ["glencoe", "dimacs", "splot"])

    with patch("splent_io.splent_feature_uvl.services.run_task") as run_task:
        FlamapyService().enqueue_missing_format_transforms(
            dataset_id=hubfile.dataset_id, force=True
        )

    run_task.assert_called_once()


def test_enqueue_missing_formats_reports_a_hubfile_whose_uvl_is_gone(uvl_hubfile):
    hubfile = uvl_hubfile()
    StorageService().backend.delete(hubfile.storage_key)

    with patch("splent_io.splent_feature_uvl.services.run_task") as run_task:
        summary = FlamapyService().enqueue_missing_format_transforms(
            dataset_id=hubfile.dataset_id
        )

    run_task.assert_not_called()
    assert summary["missing_source"] == [hubfile.id]


def test_count_hubfiles_missing_formats(uvl_hubfile):
    _write_formats(uvl_hubfile("a.uvl"), ["glencoe", "dimacs", "splot"])
    _write_formats(uvl_hubfile("b.uvl"), ["glencoe"])

    assert FlamapyService().count_hubfiles_missing_formats() == {
        "pending": 1,
        "missing_source": 0,
    }


def test_the_hub_makes_only_the_formats_it_keeps(
    clean_database,
    storage,
    make_user,
    make_dataset,
    make_hubfile,
    test_app,
    monkeypatch,
):
    monkeypatch.setitem(test_app.config, "UVL_DERIVED_FORMATS", ["splot"])
    hubfile = make_hubfile(
        make_dataset(make_user()), name="pizza.uvl", content=VALID_UVL
    )
    for fmt in DERIVED_FORMATS:
        StorageService().backend.delete(StorageService().derived_key(hubfile, fmt))

    transform_hubfile(hubfile.id)

    assert _derived(hubfile, "splot")
    assert not _derived(hubfile, "glencoe")
    assert missing_derived_formats(hubfile) == []


PRICED_UVL = """features
    R
        mandatory
            A {Price 5}
        optional
            B {Price 4}
constraints
    A.Price + B.Price < 6
"""


def test_a_format_that_cannot_be_made_takes_the_old_one_away(
    clean_database, storage, make_user, make_dataset, make_hubfile, caplog
):
    """The DIMACS and SPLOT files of a model above the Boolean level would
    describe it without those constraints: one made before is not served.
    The model is as it should be, so nobody is alerted."""
    with patch("splent_io.splent_feature_hubfile.tasks.run_task"):
        hubfile = make_hubfile(
            make_dataset(make_user()), name="priced.uvl", content=PRICED_UVL
        )
    _write_formats(hubfile, ["dimacs", "splot"])

    transform_hubfile(hubfile.id)

    assert not _derived(hubfile, "dimacs")
    assert not _derived(hubfile, "splot")
    assert set(missing_derived_formats(hubfile)) == {"glencoe", "dimacs", "splot"}
    assert not [r for r in caplog.records if r.levelno >= logging.ERROR]
