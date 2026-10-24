"""FeatureModelService against a real database (ported from uvlhub's
featuremodel tests), and the column this feature adds to Hubfile."""

import os

import pytest

from splent_framework.db import db

from splent_io.splent_feature_uvl.models import FeatureModel
from splent_io.splent_feature_uvl.services import FeatureModelService
from splent_io.splent_feature_hubfile.models import Hubfile


def test_count_feature_models_is_zero_on_an_empty_database(clean_database):
    assert FeatureModelService().count_feature_models() == 0


def test_count_only_includes_published_datasets(
    clean_database, storage, make_user, make_dataset, tmp_path
):
    user = make_user()
    for n, doi in enumerate(("10.1/a", None)):
        stage = tmp_path / f"stage{n}"
        stage.mkdir()
        (stage / "m.uvl").write_text("features\n    Root")
        FeatureModelService().create_from_uvl_files(
            make_dataset(user, doi=doi), base_dir=str(stage)
        )

    assert FeatureModel.query.count() == 2
    assert FeatureModelService().count_feature_models() == 1


def test_create_from_uvl_files_creates_one_model_per_uvl(
    clean_database, storage, make_user, make_dataset, tmp_path
):
    dataset = make_dataset(make_user())
    stage = tmp_path / "stage"
    stage.mkdir()
    (stage / "a.uvl").write_text("features\n    A")
    (stage / "b.uvl").write_text("features\n    B")
    (stage / "ignore.txt").write_text("noise")

    models = FeatureModelService().create_from_uvl_files(dataset, base_dir=str(stage))

    assert len(models) == 2
    assert [fm.hubfiles[0].name for fm in models] == ["a.uvl", "b.uvl"]
    assert all(fm.dataset_id == dataset.id for fm in models)
    assert dataset.feature_models == models
    # The files were moved into the dataset's storage.
    assert not (stage / "a.uvl").exists()
    assert os.path.isfile(models[0].hubfiles[0].get_full_path())


def test_create_from_uvl_files_records_the_folder_of_each_file(
    clean_database, storage, make_user, make_dataset, tmp_path
):
    dataset = make_dataset(make_user())
    stage = tmp_path / "stage"
    (stage / "subsystems" / "auth").mkdir(parents=True)
    (stage / "root.uvl").write_text("features\n    Root")
    (stage / "subsystems" / "auth" / "login.uvl").write_text("features\n    Login")

    FeatureModelService().create_from_uvl_files(dataset, base_dir=str(stage))

    by_dir = {hf.directory_path: hf for hf in Hubfile.query.all()}
    assert set(by_dir) == {"", "subsystems/auth"}
    assert by_dir["subsystems/auth"].relative_path == "subsystems/auth/login.uvl"
    assert os.path.isfile(by_dir["subsystems/auth"].get_full_path())


def test_loose_files_get_a_feature_model_each(
    clean_database, storage, make_user, make_dataset
):
    """Files stored before this feature was installed, which joined their
    dataset without the uvl type's handler."""
    dataset = make_dataset(make_user())
    a, b = (
        Hubfile(name=name, checksum="c", size=1, dataset_id=dataset.id)
        for name in ("a.uvl", "b.uvl")
    )
    db.session.add_all([a, b])
    db.session.commit()

    created = FeatureModelService().group_loose_files(dataset)

    assert len(created) == 2
    assert a.feature_model is not None and b.feature_model is not None
    assert a.feature_model_id != b.feature_model_id
    assert FeatureModelService().group_loose_files(dataset) == []  # idempotent


def test_deleting_a_dataset_deletes_its_feature_models_and_files(
    clean_database, storage, make_user, make_dataset, tmp_path
):
    dataset = make_dataset(make_user())
    stage = tmp_path / "stage"
    stage.mkdir()
    (stage / "a.uvl").write_text("features\n    A")
    FeatureModelService().create_from_uvl_files(dataset, base_dir=str(stage))

    db.session.delete(dataset)
    db.session.commit()

    assert FeatureModel.query.count() == 0
    assert Hubfile.query.count() == 0


def test_create_from_uvl_files_takes_an_extension_in_any_case(
    clean_database, storage, make_user, make_dataset, tmp_path
):
    """The routes accept a Model.UVL, so this stores it too: it skipped it,
    and a new version reached Zenodo with no file (UV-2, DL-4)."""
    dataset = make_dataset(make_user())
    stage = tmp_path / "stage"
    stage.mkdir()
    (stage / "Model.UVL").write_text("features\n    Root")

    models = FeatureModelService().create_from_uvl_files(dataset, base_dir=str(stage))

    assert [fm.hubfiles[0].name for fm in models] == ["Model.UVL"]


def test_the_uvl_model_is_a_type_of_the_hub(test_app):
    """uvl registers it in hubfile's registry, with the extensions
    and the largest file the configuration says, whatever their case."""
    from splent_io.splent_feature_hubfile import artifacts

    with test_app.app_context():
        kind = artifacts.type_for("Model.UVL")

        assert kind.name == "uvl"
        assert kind.extensions() == [".uvl"]
        assert kind.max_bytes() == test_app.config["UVL_MAX_SIZE"]
        assert artifacts.archive_folder("uvl") == "uvl"


def test_a_uvl_model_gets_its_feature_model_as_it_joins_a_dataset(
    clean_database, storage, make_user, make_dataset, tmp_path
):
    """However it comes in: the upload's ingest stores it through hubfile,
    and the type's handler gives it its feature model there."""
    from splent_io.splent_feature_hubfile.services import HubfileService

    dataset = make_dataset(make_user())
    model = tmp_path / "m.uvl"
    model.write_text("features\n    Root")
    other = tmp_path / "notes.txt"
    other.write_text("not a model")

    uvl = HubfileService().store_file(dataset.id, str(model))
    text = HubfileService().store_file(dataset.id, str(other), artifact_type="file")
    db.session.commit()

    assert uvl.artifact_type == "uvl"
    assert uvl.feature_model is not None
    assert uvl.feature_model.dataset_id == dataset.id
    assert text.feature_model_id is None
    assert dataset.feature_model_count == 1


def test_the_extensions_of_a_uvl_model_are_the_configurations(
    clean_database, storage, make_user, make_dataset, tmp_path, monkeypatch, test_app
):
    monkeypatch.setitem(test_app.config, "UVL_EXTENSIONS", [".uvl", ".UVLX"])
    dataset = make_dataset(make_user())
    stage = tmp_path / "stage"
    stage.mkdir()
    (stage / "a.uvlx").write_text("features\n    A")
    (stage / "b.uvl").write_text("features\n    B")

    models = FeatureModelService().create_from_uvl_files(dataset, base_dir=str(stage))

    assert sorted(fm.hubfiles[0].name for fm in models) == ["a.uvlx", "b.uvl"]


def test_a_file_that_is_not_a_uvl_model_gets_no_feature_model(
    clean_database, storage, make_user, make_dataset
):
    """A hub with generic files beside its models: only a model is one."""
    dataset = make_dataset(make_user())
    notes = Hubfile(
        name="notes.txt",
        checksum="c",
        size=1,
        dataset_id=dataset.id,
        artifact_type="file",
    )
    db.session.add(notes)
    db.session.commit()

    assert FeatureModelService().group_loose_files(dataset) == []
    assert notes.feature_model_id is None


def _model_in(dataset, tmp_path, name):
    from splent_io.splent_feature_hubfile.services import HubfileService

    model = tmp_path / name
    model.write_text("features\n    Root")
    return HubfileService().store_file(dataset.id, str(model))


def test_a_uvl_model_that_leaves_a_dataset_takes_its_feature_model(
    clean_database, storage, make_user, make_dataset, tmp_path
):
    """A file removed from a draft or a new version (DL-4): the type's
    removal handler lets go of its feature model and counts it off."""
    dataset = make_dataset(make_user(), doi=None)
    kept = _model_in(dataset, tmp_path, "kept.uvl")
    gone = _model_in(dataset, tmp_path, "gone.uvl")
    db.session.commit()
    gone_model_id = gone.feature_model_id

    FeatureModelService.detach_feature_model(gone)
    db.session.delete(gone)
    db.session.commit()

    assert db.session.get(FeatureModel, gone_model_id) is None
    assert [fm.id for fm in dataset.feature_models] == [kept.feature_model_id]
    assert dataset.feature_model_count == 1


def test_the_removal_handler_is_the_uvl_types(test_app):
    from splent_io.splent_feature_hubfile import artifacts

    if not hasattr(artifacts, "register_removal_handler"):
        pytest.skip("hubfile older than 0.8.0 has no removal handlers")
    assert FeatureModelService.detach_feature_model in artifacts._removal_handlers.get(
        "uvl", []
    )


def test_hubfile_removes_a_uvl_model_with_its_feature_model(
    clean_database, storage, make_user, make_dataset, tmp_path
):
    from splent_io.splent_feature_hubfile.services import HubfileService

    if not hasattr(HubfileService, "remove"):
        pytest.skip("hubfile older than 0.8.0 removes no single file")
    dataset = make_dataset(make_user(), doi=None)
    hubfile = _model_in(dataset, tmp_path, "m.uvl")
    db.session.commit()
    feature_model_id = hubfile.feature_model_id

    HubfileService().remove(hubfile)
    db.session.commit()

    assert db.session.get(FeatureModel, feature_model_id) is None
    assert dataset.files() == []
    assert dataset.feature_model_count == 0
