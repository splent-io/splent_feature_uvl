import os

import pytest

from splent_framework.fixtures.fixtures import *  # noqa: F401,F403

PASSWORD = "secret-123456"


@pytest.fixture
def storage(tmp_path, monkeypatch, test_app):
    """Point the hub's storage (PROTECTED_UPLOADS_DIR, and HUBFILE_STORAGE_ROOT
    whatever the product sets it to) and the temp folders (UPLOADS_DIR) at
    tmp_path."""
    monkeypatch.setenv("WORKING_DIR", str(tmp_path))
    monkeypatch.setenv("PROTECTED_UPLOADS_DIR", str(tmp_path / "protected"))
    monkeypatch.setenv("UPLOADS_DIR", str(tmp_path / "uploads"))
    monkeypatch.setitem(
        test_app.config, "HUBFILE_STORAGE_ROOT", str(tmp_path / "protected" / "hubfile")
    )
    return tmp_path


@pytest.fixture
def make_user():
    from splent_io.splent_feature_auth.repositories import UserRepository

    def _make(email="ada@example.com"):
        return UserRepository().create(email=email, password=PASSWORD, active=True)

    return _make


@pytest.fixture
def make_dataset():
    from splent_io.splent_feature_dataset.models import (
        DataSet,
        DSMetaData,
        PublicationType,
    )
    from splent_framework.db import db

    def _make(user, doi="10.1234/test1", title="Test dataset"):
        meta = DSMetaData(
            title=title,
            description="d",
            publication_type=PublicationType.BOOK,
            dataset_doi=doi,
        )
        db.session.add(meta)
        db.session.flush()
        dataset = DataSet(user_id=user.id, ds_meta_data_id=meta.id)
        db.session.add(dataset)
        db.session.commit()
        return dataset

    return _make


@pytest.fixture
def make_hubfile(storage):
    """Write a UVL file into the dataset's storage and register it."""
    from splent_framework.db import db

    from splent_io.splent_feature_hubfile.services import HubfileService

    def _make(dataset, name="model.uvl", content="features\n    Root\n", directory=""):
        from splent_io.splent_feature_hubfile.storage import dataset_dir

        folder = os.path.join(
            dataset_dir(dataset.user_id, dataset.id),
            "uvl",
            *([directory] if directory else []),
        )
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, name)
        with open(path, "w") as f:
            f.write(content)
        hubfile = HubfileService().create_from_file(
            dataset.id, path, directory_path=directory
        )
        db.session.commit()
        return hubfile

    return _make


@pytest.fixture
def login(test_client):
    def _login(email="ada@example.com"):
        test_client.post("/login", data={"email": email, "password": PASSWORD})

    return _login
