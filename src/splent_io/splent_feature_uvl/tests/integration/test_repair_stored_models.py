"""feature:uvl repair against real files: a stored model refused for names
that start with an underscore gets them quoted in its readable copy, and its
formats made again from it; what was published stays as it was."""

from unittest.mock import patch

from splent_io.splent_feature_hubfile.storage import StorageService

from splent_io.splent_feature_uvl.services import FlamapyService

UNDERSCORE = (
    "features\n    Root\n        optional\n            _A\n            B\n"
    "constraints\n    _A => B\n"
)
VALID = "features\n    Root\n        optional\n            A\n            B\n"
# Refused for something else than an underscore: a curator's job.
OTHER_ERROR = "features\n    Root\n        optional\n            A-B\n"


def _stored(make_user, make_dataset, make_hubfile, content, name):
    user = make_user(f"{name}@example.com")
    dataset = make_dataset(user, doi=f"10.1234/{name}")
    return make_hubfile(dataset, name=name, content=content)


def _dimacs(hubfile) -> str:
    storage = StorageService()
    key = storage.derived_location(hubfile, "dimacs", ".cnf")
    with storage.backend.open(key) as handle:
        return handle.read().decode()


def test_underscore_names_are_quoted_in_a_readable_copy(
    clean_database, storage, make_user, make_dataset, make_hubfile
):
    hubfile = _stored(make_user, make_dataset, make_hubfile, UNDERSCORE, "u.uvl")
    # Made when it was stored, from the model flamapy misread: "_A" as "A".
    assert "c 2 A\n" in _dimacs(hubfile)

    summary = FlamapyService().repair_stored_models()

    assert summary["repaired"] == [(hubfile.id, hubfile.dataset_id, 2)]
    text, repaired = StorageService().read_readable_text(hubfile)
    assert repaired and '"_A"' in text
    assert StorageService().read_text(hubfile) == UNDERSCORE
    assert FlamapyService().check_stored_models()["invalid"] == []
    assert "c 2 _A\n" in _dimacs(hubfile)


def test_a_dry_run_changes_nothing(
    clean_database, storage, make_user, make_dataset, make_hubfile
):
    hubfile = _stored(make_user, make_dataset, make_hubfile, UNDERSCORE, "u.uvl")

    with patch("splent_io.splent_feature_uvl.services.run_task") as run_task:
        summary = FlamapyService().repair_stored_models(dry_run=True)

    assert summary["repaired"] == [(hubfile.id, hubfile.dataset_id, 2)]
    assert not StorageService().has_readable(hubfile)
    run_task.assert_not_called()


def test_a_model_refused_for_something_else_is_left_to_a_curator(
    clean_database, storage, make_user, make_dataset, make_hubfile
):
    broken = _stored(make_user, make_dataset, make_hubfile, OTHER_ERROR, "b.uvl")
    _stored(make_user, make_dataset, make_hubfile, VALID, "v.uvl")

    summary = FlamapyService().repair_stored_models()

    assert summary["repaired"] == []
    assert [(i, d) for i, d, _ in summary["unrepaired"]] == [
        (broken.id, broken.dataset_id)
    ]
    assert summary["valid"] == 1
    assert not StorageService().has_readable(broken)
