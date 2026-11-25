"""feature:uvl check --watch, the check a periodic job runs: the first run
records what fails as the baseline; after it, a model that fails and did not
is reported (report_degraded, which observability turns into an alert),
once; only what is new or changed is read again, unless the checker
changed."""

import json
import os
from unittest.mock import patch

import pytest
from click.testing import CliRunner

from splent_io.splent_feature_hubfile.storage import StorageService

from splent_io.splent_feature_uvl import services
from splent_io.splent_feature_uvl.commands import check
from splent_io.splent_feature_uvl.services import FlamapyService

VALID = "features\n    Root\n        optional\n            A\n"
BROKEN = "features\n    Root\n        optional\n            A-B\n"
REPORT = "splent_framework.observability.report_degraded"


@pytest.fixture
def state_dir(storage, test_app, monkeypatch):
    monkeypatch.setitem(test_app.config, "SPLENT_STORAGE_DIR", str(storage / "files"))
    return storage / "files" / "uvl" / "state"


@pytest.fixture
def stored(make_user, make_dataset, make_hubfile):
    count = iter(range(1, 100))

    def _stored(content):
        n = next(count)
        dataset = make_dataset(make_user(f"u{n}@example.com"), doi=f"10.1234/w{n}")
        return make_hubfile(dataset, name=f"m{n}.uvl", content=content)

    return _stored


def _watch(**kwargs):
    with patch(REPORT) as report:
        summary = FlamapyService().watch_stored_models(**kwargs)
    return summary, report


def test_the_first_run_is_the_baseline_and_alerts_nothing(
    clean_database, state_dir, stored
):
    stored(VALID)
    broken = stored(BROKEN)

    summary, report = _watch()

    assert summary["baseline"] is True
    assert summary["invalid"] == [broken.id]
    assert summary["new"] == []
    report.assert_not_called()
    state = json.loads((state_dir / services.CHECK_STATE).read_text())
    assert state["complete"] is True
    assert state["models"][str(broken.id)]["failing"] is True


def test_a_run_with_nothing_new_reads_nothing_again(clean_database, state_dir, stored):
    stored(VALID)
    stored(BROKEN)
    _watch()

    summary, report = _watch()

    assert summary["checked"] == 0
    assert summary["baseline"] is False
    report.assert_not_called()


def test_a_model_that_fails_after_the_baseline_is_reported_once(
    clean_database, state_dir, stored
):
    stored(VALID)
    stored(BROKEN)
    _watch()
    new = stored(BROKEN)

    summary, report = _watch()

    assert summary["checked"] == 1
    assert [hubfile_id for hubfile_id, _, _ in summary["new"]] == [new.id]
    report.assert_called_once()
    args, context = report.call_args
    assert args == ("uvl", "Stored UVL models fail the upload check.")
    assert context == {"models": 1, "hubfiles": [new.id]}

    summary, report = _watch()
    assert summary["new"] == []
    report.assert_not_called()


def test_a_readable_copy_is_read_again_and_its_model_passes(
    clean_database, state_dir, stored, tmp_path
):
    broken = stored(BROKEN)
    _watch()
    repaired = tmp_path / "fixed.uvl"
    repaired.write_text(VALID)
    StorageService().put_readable(broken, str(repaired))

    summary, report = _watch()

    assert summary["checked"] == 1
    assert summary["fixed"] == [broken.id]
    assert summary["invalid"] == []
    report.assert_not_called()


def test_a_new_checker_reads_every_model_again(
    clean_database, state_dir, stored, monkeypatch
):
    stored(VALID)
    passed = stored(VALID)
    _watch()
    # A parser that now refuses what it took: what a new version may do.
    monkeypatch.setattr(services, "_checker", lambda: "uvlparser 9.9.9")
    original = FlamapyService.validate_on_ingest.__func__

    def stricter(cls, path, name):
        if name == passed.name:
            return [f"{name}: refused now"]
        return original(cls, path, name)

    monkeypatch.setattr(FlamapyService, "validate_on_ingest", classmethod(stricter))

    summary, report = _watch()

    assert summary["checked"] == 2
    assert [hubfile_id for hubfile_id, _, _ in summary["new"]] == [passed.id]
    report.assert_called_once()


def test_full_reads_every_model_again(clean_database, state_dir, stored):
    stored(VALID)
    stored(BROKEN)
    _watch()

    summary, _ = _watch(full=True)

    assert summary["checked"] == 2
    assert summary["new"] == []


def test_a_run_cut_short_leaves_the_models_it_had_not_reached_in_the_baseline(
    clean_database, state_dir, stored
):
    first = stored(VALID)
    broken = stored(BROKEN)
    _watch()
    # As a run killed after saving its first models leaves the state.
    path = state_dir / services.CHECK_STATE
    state = json.loads(path.read_text())
    state["complete"] = False
    del state["models"][str(broken.id)]
    path.write_text(json.dumps(state))

    summary, report = _watch()

    assert summary["checked"] == 1
    assert summary["invalid"] == [broken.id]
    assert summary["new"] == []
    report.assert_not_called()
    assert first.id not in summary["invalid"]


def test_one_run_at_a_time(clean_database, state_dir, stored):
    from splent_framework.storage import feature_storage

    stored(VALID)
    with feature_storage("uvl").lock("check"):
        with pytest.raises(BlockingIOError):
            FlamapyService().watch_stored_models()


def test_the_command_says_what_fails_now(clean_database, state_dir, stored):
    stored(BROKEN)
    first = CliRunner().invoke(check, ["--watch"])
    new = stored(BROKEN)

    with patch(REPORT):
        second = CliRunner().invoke(check, ["--watch"])

    assert first.exit_code == 0, first.output
    assert "First run: 1 stored models fail the check" in first.output
    assert second.exit_code == 0, second.output
    assert f"Hubfile {new.id} (dataset {new.dataset_id}) fails now" in second.output
    assert "the operators were alerted" in second.output


def test_watch_goes_with_every_dataset_and_full_with_watch(clean_database, state_dir):
    assert CliRunner().invoke(check, ["--watch", "--dataset", "1"]).exit_code == 2
    assert CliRunner().invoke(check, ["--full"]).exit_code == 2
    assert not os.path.exists(state_dir / services.CHECK_STATE)
