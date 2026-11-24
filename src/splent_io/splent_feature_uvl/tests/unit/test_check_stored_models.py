"""The check of the UVL models already stored: the upload check run again on
each of them, listing those that fail it and changing nothing."""

from contextlib import contextmanager
from types import SimpleNamespace

from splent_io.splent_feature_uvl import services
from splent_io.splent_feature_uvl.services import FlamapyService

VALID = "features\n    Root\n        optional\n            A\n            B\n"
# A leading underscore is not a UVL name: the lexer cannot read it.
LEXER_ERROR = "features\n    Root\n        optional\n            _A\n            B\n"


class _FakeStorage:
    def __init__(self, files):
        self.files = files

    def exists(self, hubfile):
        return hubfile.id in self.files

    @contextmanager
    def readable_file(self, hubfile):
        yield self.files[hubfile.id]


def _check(tmp_path, monkeypatch, models, missing=()):
    hubfiles, files = [], {}
    for i, text in enumerate(models, start=1):
        path = tmp_path / f"m{i}.uvl"
        path.write_text(text)
        files[i] = str(path)
        hubfiles.append(SimpleNamespace(id=i, name=f"m{i}.uvl", dataset_id=7))
    for i in missing:
        hubfiles.append(SimpleNamespace(id=i, name=f"m{i}.uvl", dataset_id=7))
    monkeypatch.setattr(services, "StorageService", lambda: _FakeStorage(files))
    monkeypatch.setattr(
        FlamapyService, "_scoped_hubfiles", lambda self, dataset_id: hubfiles
    )
    return FlamapyService().check_stored_models()


def test_a_model_with_a_lexer_error_is_listed(tmp_path, monkeypatch):
    summary = _check(tmp_path, monkeypatch, [VALID, LEXER_ERROR])

    assert summary["total"] == 2
    assert [(i, d) for i, d, _ in summary["invalid"]] == [(2, 7)]
    assert "m2.uvl" in summary["invalid"][0][2][0]


def test_valid_models_pass(tmp_path, monkeypatch):
    summary = _check(tmp_path, monkeypatch, [VALID, VALID])

    assert summary == {"total": 2, "invalid": [], "missing_source": []}


def test_a_model_not_in_the_storage_is_reported_apart(tmp_path, monkeypatch):
    summary = _check(tmp_path, monkeypatch, [VALID], missing=[9])

    assert summary["missing_source"] == [9]
    assert summary["invalid"] == []
