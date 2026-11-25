"""The models stored on uvlhub.io, not models written for a test: what the hub
does with each today (the upload check, the repair of names that start with
an underscore, the formats it makes) against what tests/corpus/manifest.json
records. A synthetic model of four lines let through for years models that
did not parse and CNF files that dropped constraints; these are the ones the
hub actually holds. A change of flamapy, of uvlparser or of this feature that
changes how any of them is read fails here, naming the model.

When a change is meant, record its outcome in the manifest with it."""

import json
import os
from pathlib import Path

import pytest

from splent_io.splent_feature_uvl import tasks
from splent_io.splent_feature_uvl.services import (
    FlamapyService,
    quote_underscore_names,
)

CORPUS = Path(__file__).resolve().parent.parent / "corpus"
MANIFEST = json.loads((CORPUS / "manifest.json").read_text(encoding="utf-8"))
MODELS = MANIFEST["models"]
FORMATS = ["glencoe", "dimacs", "splot"]


def _first_error(path) -> str | None:
    errors = FlamapyService.validate_on_ingest(str(path), "model.uvl")
    return errors[0].split(": ", 1)[1] if errors else None


def _formats(path, folder) -> dict:
    """What write_formats did with each format: made, left out for being
    above the Boolean level, unreadable, or another error."""
    outcome = tasks.write_formats(str(path), str(folder), FORMATS)
    made = {}
    for fmt, error in outcome.items():
        if error is None:
            assert os.path.getsize(folder / fmt) > 0, fmt
            made[fmt] = "made"
        elif "above the Boolean level" in error:
            made[fmt] = "beyond_boolean"
        elif "could not be read" in error:
            made[fmt] = "unreadable"
        else:
            made[fmt] = "error"
    return made


def _outcome(model, path, tmp_path) -> dict:
    found = {"check": _first_error(path)}
    if found["check"] is None:
        found["formats"] = _formats(path, tmp_path)
        return found
    text = path.read_text(encoding="utf-8-sig", errors="replace")
    repaired, quoted = quote_underscore_names(text)
    if not quoted:
        found["repair"] = None
        return found
    fixed = tmp_path / "repaired.uvl"
    fixed.write_text(repaired, encoding="utf-8")
    found["repair"] = {"quoted": quoted, "check": _first_error(fixed)}
    if found["repair"]["check"] is None:
        out = tmp_path / "repaired"
        out.mkdir()
        found["repair"]["formats"] = _formats(fixed, out)
    return found


@pytest.mark.parametrize("model", MODELS, ids=lambda m: f"hubfile-{m['hubfile']}")
def test_a_stored_model_is_read_as_recorded(model, tmp_path):
    expected = dict(model["expect"])
    expected_readable = expected.pop("readable", None)

    assert _outcome(model, CORPUS / model["model"], tmp_path) == expected, (
        f"{model['name']} ({model['doi']}) is not read as the manifest records"
    )

    if expected_readable is not None:
        folder = tmp_path / "readable"
        folder.mkdir()
        path = CORPUS / model["readable"]
        assert {
            "check": _first_error(path),
            "formats": _formats(path, folder),
        } == expected_readable


def test_the_manifest_names_every_file_of_the_corpus_and_where_it_comes_from():
    named = set()
    for model in MODELS:
        named.add(model["model"])
        if "readable" in model:
            named.add(model["readable"])
        assert model["doi"].startswith("10.5281/zenodo."), model["hubfile"]
        assert model["license"] == "cc-by-4.0", model["hubfile"]
        assert model["title"] and model["name"], model["hubfile"]
    on_disk = {f"models/{name}" for name in os.listdir(CORPUS / "models")}

    assert named == on_disk


def test_the_corpus_holds_the_cases_the_hub_has_met():
    """Not only valid models: the traps the issues found stay in it."""
    by_id = {model["hubfile"]: model["expect"] for model in MODELS}

    # Refused for names that start with an underscore, and repaired.
    assert any(e.get("repair") and e["repair"]["check"] is None for e in by_id.values())
    # Refused, and the repair does not apply.
    assert any(e["check"] and e.get("repair") is None for e in by_id.values())
    # Above the Boolean level: no DIMACS, no SPLOT.
    assert any(
        e.get("formats", {}).get("dimacs") == "beyond_boolean" for e in by_id.values()
    )
    # Valid, every format made.
    assert any(
        set(e.get("formats", {}).values()) == {"made"} for e in by_id.values()
    )
