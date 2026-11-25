import json
import logging
import os
import re
import tempfile
from datetime import datetime, timezone
from importlib.metadata import PackageNotFoundError, version
from typing import Any

from antlr4 import CommonTokenStream, FileStream
from antlr4.error.ErrorListener import ErrorListener
from flamapy.core.discover import DiscoverMetamodels
from flamapy.metamodels.bdd_metamodel.operations import BDDMetrics
from flamapy.metamodels.bdd_metamodel.transformations import FmToBDD  # noqa
from flamapy.metamodels.fm_metamodel.models import FeatureModel as FlamaModel
from flamapy.metamodels.fm_metamodel.operations import FMMetrics
from flamapy.metamodels.pysat_metamodel.operations import PySATMetrics  # noqa
from flamapy.metamodels.pysat_metamodel.transformations import FmToPysat  # noqa
from uvl.UVLCustomLexer import UVLCustomLexer
from uvl.UVLPythonParser import UVLPythonParser

from splent_framework.services.BaseService import BaseService
from splent_framework.services.service_locator import service_proxy

from splent_io.splent_feature_hubfile.storage import StorageService
from splent_io.splent_feature_hubfile.tasks import run_task

from splent_io.splent_feature_uvl.artifact import UVL_TYPE
from splent_io.splent_feature_uvl.models import FeatureModel
from splent_io.splent_feature_uvl.repositories import FeatureModelRepository

logger = logging.getLogger(__name__)

TRANSFORM_TASK = "splent_io.splent_feature_uvl.tasks.transform_hubfile"

# A name the UVL lexer cannot read: one that starts with an underscore,
# outside a quoted name, a string or a comment (the alternatives before it,
# kept as they are). flamapy's reader dropped the underscore
# (flamapy/fm_metamodel#112), so the models stored before the check read the
# lexer's errors may hold such names; quoted, they are UVL.
_UNDERSCORE_NAME = re.compile(
    r'"[^"\n]*"|\'[^\'\n]*\'|//[^\n]*|/\*.*?\*/|(?<![\w."])(_\w*)', re.S
)


def quote_underscore_names(text: str) -> tuple[str, int]:
    """``text`` with every name that starts with an underscore quoted
    (``_A`` becomes ``"_A"``), and how many it quoted."""
    quoted = 0

    def quote(match):
        nonlocal quoted
        if match.group(1) is None:
            return match.group(0)
        quoted += 1
        return f'"{match.group(1)}"'

    return _UNDERSCORE_NAME.sub(quote, text), quoted


# The file in the feature's state where check --watch keeps what it found,
# and how often a long run saves it, so a run cut short loses little.
CHECK_STATE = "check.json"
CHECK_SAVE_EVERY = 500
# What reads a model in the check: when one of them changes version, every
# model is checked again.
CHECKER_PACKAGES = (
    "splent_feature_uvl",
    "uvlparser",
    "flamapy-fm",
    "antlr4-python3-runtime",
)


def _checker() -> str:
    found = []
    for name in CHECKER_PACKAGES:
        try:
            found.append(f"{name} {version(name)}")
        except PackageNotFoundError:
            found.append(f"{name} ?")
    return ", ".join(found)


def _read_state(path: str) -> dict:
    try:
        with open(path, encoding="utf-8") as handle:
            state = json.load(handle)
    except (OSError, ValueError):
        return {}
    return state if isinstance(state, dict) else {}


def _write_state(path: str, checker: str, models: dict, complete: bool) -> None:
    """Write the state whole, in place at once: a reader never sees half."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    state = {
        "checker": checker,
        "checked_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "complete": complete,
        "models": models,
    }
    with tempfile.NamedTemporaryFile(
        "w", dir=os.path.dirname(path), suffix=".tmp", delete=False, encoding="utf-8"
    ) as handle:
        json.dump(state, handle)
    os.replace(handle.name, path)


class FeatureModelService(BaseService):
    """The feature models of the datasets, one per UVL model (featuremodel's
    service, under the same name: statistics asks for it)."""

    def __init__(self):
        super().__init__(FeatureModelRepository())
        self.hubfile_service = service_proxy("HubfileService")

    def count_feature_models(self) -> int:
        return self.repository.count_feature_models()

    @staticmethod
    def attach_feature_model(hubfile) -> None:
        """Give a UVL model that joins a dataset its feature model, and count
        it on the dataset: the ingest handler of the uvl type (hubfile's
        registry), in the transaction that stores the file."""
        if hubfile.feature_model_id is not None:
            return
        feature_model = FeatureModel(dataset_id=hubfile.dataset_id)
        hubfile.feature_model = feature_model
        dataset = hubfile.dataset
        if dataset is not None:
            dataset.feature_model_count = (dataset.feature_model_count or 0) + 1

    @staticmethod
    def detach_feature_model(hubfile) -> None:
        """Let go of the feature model of a UVL model that leaves a dataset
        that stays (a file removed from a draft or from a new version, DL-4),
        and count it off the dataset: the removal handler of the uvl type
        (hubfile's registry), in the transaction that removes the file. A
        feature model another file still points at stays."""
        feature_model = hubfile.feature_model
        if feature_model is None:
            return
        others = [file for file in feature_model.hubfiles if file is not hubfile]
        hubfile.feature_model = None
        if others:
            return
        dataset = feature_model.dataset
        if dataset is None:
            return
        dataset.feature_models.remove(feature_model)
        dataset.feature_model_count = max((dataset.feature_model_count or 0) - 1, 0)

    def create_from_uvl_files(self, dataset, base_dir: str) -> list[FeatureModel]:
        """Store every UVL model under ``base_dir`` as a file of ``dataset``,
        each one with its feature model, keeping the folders it is in.

        The files go to the storage (hubfile's, by key)
        and leave ``base_dir`` once the batch, a single unit of work, commits.
        The files are taken as they are: the checks of their type are the
        upload's (hubfile's uploads).
        """
        from splent_io.splent_feature_hubfile import artifacts

        source_dir = base_dir
        kind = artifacts.get_type(UVL_TYPE)

        created_models = []
        for subdir, _, files in os.walk(source_dir):
            rel_dir = os.path.relpath(subdir, source_dir)
            rel_dir = "" if rel_dir == "." else rel_dir.replace(os.sep, "/")

            for filename in sorted(files):
                # Whatever the case of the extension: a Model.UVL was
                # skipped here, after the route had accepted it (UV-2).
                if kind is None or not kind.takes(filename):
                    continue

                hubfile = self.hubfile_service.store_file(
                    dataset.id,
                    os.path.join(subdir, filename),
                    directory_path=rel_dir,
                    artifact_type=UVL_TYPE,
                    release_source=True,
                )
                logger.info(
                    f"[FM] Hubfile {hubfile.id} created for FeatureModel "
                    f"{hubfile.feature_model_id}"
                )
                created_models.append(hubfile.feature_model)

        self.repository.session.commit()
        logger.info(
            f"[FM] {len(created_models)} feature models created for dataset {dataset.id}"
        )
        return created_models

    def group_loose_files(self, dataset) -> list[FeatureModel]:
        """Give every UVL model of the dataset without a feature model its
        own one: files stored before this feature was installed, which
        joined their dataset without the uvl type's handler."""
        from splent_io.splent_feature_hubfile.artifacts import type_of

        created = []
        for hubfile in dataset.files():
            if hubfile.feature_model_id is not None or type_of(hubfile) != UVL_TYPE:
                continue
            feature_model = self.repository.create(commit=False, dataset_id=dataset.id)
            hubfile.feature_model_id = feature_model.id
            created.append(feature_model)
        self.repository.session.commit()
        return created


class _UVLErrorListener(ErrorListener):
    """Collects lexer/parser syntax problems as human-readable messages."""

    def __init__(self):
        self.errors: list[str] = []

    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        kind = "warning" if "\\t" in msg else "error"
        self.errors.append(
            f"The UVL has the following {kind} that prevents reading it: Line {line}:{column} - {msg}"
        )


class FlamapyService:
    """Stateless service around the flamapy toolchain: the check of a model,
    its metrics and its derived formats. Owns no entity of its own."""

    def __init__(self):
        self.hubfile_service = service_proxy("HubfileService")

    @staticmethod
    def ide_url(hubfile) -> str:
        """URL that opens a hubfile in flamapyIDE (ide.ide_url), a template
        global as well."""
        from splent_io.splent_feature_uvl.ide import ide_url

        return ide_url(hubfile)

    def get_metrics(self, fm_model: FlamaModel) -> list[dict[str, Any]]:
        return FMMetrics().execute(fm_model).get_result()

    def get_analysis_results(self, fm_model: FlamaModel) -> list[dict[str, Any]]:
        return BDDMetrics().execute(fm_model).get_result()

    def send_transformed_file(self, file_id: int, subdirectory: str):
        """The response that hands a derived export of a hubfile over, as
        an attachment named after the model, or None if it has not been
        generated yet."""
        from splent_io.splent_feature_uvl.formats import DERIVED_FORMATS

        hubfile = self.hubfile_service.get_or_404(file_id)
        return StorageService().send_derived(
            hubfile, subdirectory, DERIVED_FORMATS[subdirectory], as_attachment=True
        )

    def _scoped_hubfiles(self, dataset_id):
        """The UVL models, of one dataset or of all of them, smallest first:
        a few huge models take each the whole UVL_TRANSFORM_TIMEOUT, and the
        thousands of small ones get their formats before them."""
        from splent_io.splent_feature_hubfile.artifacts import type_of
        from splent_io.splent_feature_hubfile.models import Hubfile

        query = Hubfile.query
        if dataset_id is not None:
            query = query.filter(Hubfile.dataset_id == dataset_id)
        return [
            hubfile
            for hubfile in query.order_by(Hubfile.size, Hubfile.id).all()
            if type_of(hubfile) == UVL_TYPE
        ]

    def count_hubfiles_missing_formats(self, dataset_id: int | None = None) -> dict:
        from splent_io.splent_feature_uvl.formats import missing_derived_formats

        storage = StorageService()
        pending = missing_source = 0
        for hubfile in self._scoped_hubfiles(dataset_id):
            if not storage.exists(hubfile):
                missing_source += 1
            elif missing_derived_formats(hubfile, storage):
                pending += 1
        return {"pending": pending, "missing_source": missing_source}

    def check_stored_models(self, dataset_id: int | None = None) -> dict:
        """Run the check of a model that comes in (validate_on_ingest) on the
        UVL models already stored, of one dataset or of all of them. A model
        stored before that check read lexer errors may not parse: a feature
        named ``_A`` was read as ``A``. Reads the copy analyses read (the
        repaired one when there is one) and changes nothing."""
        storage = StorageService()
        summary = {"total": 0, "invalid": [], "missing_source": []}
        for hubfile in self._scoped_hubfiles(dataset_id):
            summary["total"] += 1
            if not storage.exists(hubfile):
                summary["missing_source"].append(hubfile.id)
                continue
            with storage.readable_file(hubfile) as source:
                errors = self.validate_on_ingest(source, hubfile.name)
            if errors:
                summary["invalid"].append((hubfile.id, hubfile.dataset_id, errors))
        return summary

    def watch_stored_models(self, full: bool = False) -> dict:
        """The check of the stored models a periodic job runs (``check
        --watch``): it says when a model that passed, or a new one, fails.

        What it found is kept in the feature's state (CHECK_STATE): for each
        model, what was read (the key of the readable copy or of the file,
        and when it was written) and whether it failed. A run checks again
        only the models new or changed since, so a daily run takes seconds;
        all of them when the checker changed (this feature, uvlparser,
        flamapy or antlr, CHECKER_PACKAGES) or with ``full``. The first run
        records what fails as the baseline and reports nothing. After it,
        a model that fails and did not report_degraded, once per run, so
        the people who run the site are told (an alert, with
        splent_feature_observability).

        Raises BlockingIOError when another run holds the lock."""
        from splent_framework.observability import report_degraded
        from splent_framework.storage import feature_storage

        files = feature_storage(__name__)
        storage = StorageService()
        checker = _checker()
        summary = {
            "total": 0,
            "checked": 0,
            "invalid": [],
            "new": [],
            "fixed": [],
            "missing_source": [],
            "baseline": False,
        }
        with files.lock("check", blocking=False):
            path = os.path.join(files.state_dir, CHECK_STATE)
            state = _read_state(path)
            known = state.get("models")
            summary["baseline"] = known is None
            known = known or {}
            # A run cut short leaves its models: those it had not reached
            # are still part of the baseline, not new.
            unknown_is_new = not summary["baseline"] and state.get("complete", True)
            reuse = not full and state.get("checker") == checker
            models = {}
            for hubfile in self._scoped_hubfiles(None):
                summary["total"] += 1
                if not storage.exists(hubfile):
                    summary["missing_source"].append(hubfile.id)
                    continue
                key = storage.readable_key(hubfile) or storage.key_of(hubfile)
                read = f"{key}@{storage.backend.modified(key):.0f}"
                before = known.get(str(hubfile.id))
                if reuse and before and before.get("read") == read:
                    failing = bool(before.get("failing"))
                else:
                    with storage.readable_file(hubfile) as source:
                        errors = self.validate_on_ingest(source, hubfile.name)
                    failing = bool(errors)
                    summary["checked"] += 1
                    was_failing = (
                        bool(before.get("failing")) if before else not unknown_is_new
                    )
                    if failing and not was_failing:
                        summary["new"].append((hubfile.id, hubfile.dataset_id, errors))
                    if summary["checked"] % CHECK_SAVE_EVERY == 0:
                        _write_state(path, checker, {**known, **models}, False)
                if failing:
                    summary["invalid"].append(hubfile.id)
                elif before and before.get("failing"):
                    summary["fixed"].append(hubfile.id)
                models[str(hubfile.id)] = {"read": read, "failing": failing}
            _write_state(path, checker, models, True)

        if summary["new"]:
            report_degraded(
                "uvl",
                "Stored UVL models fail the upload check.",
                models=len(summary["new"]),
                hubfiles=[hubfile_id for hubfile_id, _, _ in summary["new"][:20]],
            )
        return summary

    def repair_stored_models(
        self, dataset_id: int | None = None, dry_run: bool = False, timeout: int = 120
    ) -> dict:
        """Repair the stored UVL models the upload check refuses for names
        that start with an underscore. Each is kept, with those names quoted,
        as the model's readable copy (hubfile's READABLE), which analyses,
        the code view and the formats read, and its download formats are
        made again from it: the ones there were made from the model flamapy
        misread. What was published stays as it was.

        A model the quoting does not make valid is left untouched and
        listed, for a curator. With ``dry_run`` nothing changes."""
        storage = StorageService()
        summary = {
            "total": 0,
            "valid": 0,
            "repaired": [],
            "unrepaired": [],
            "missing_source": [],
            "failed": [],
        }
        for hubfile in self._scoped_hubfiles(dataset_id):
            summary["total"] += 1
            if not storage.exists(hubfile):
                summary["missing_source"].append(hubfile.id)
                continue
            with storage.readable_file(hubfile) as source:
                errors = self.validate_on_ingest(source, hubfile.name)
                if not errors:
                    summary["valid"] += 1
                    continue
                try:
                    with open(source, encoding="utf-8-sig") as handle:
                        text = handle.read()
                except (OSError, UnicodeDecodeError):
                    text = ""
            repaired, quoted = quote_underscore_names(text)
            with tempfile.TemporaryDirectory() as folder:
                path = os.path.join(folder, "model.uvl")
                with open(path, "w", encoding="utf-8") as handle:
                    handle.write(repaired)
                if not quoted or self.validate_on_ingest(path, hubfile.name):
                    summary["unrepaired"].append(
                        (hubfile.id, hubfile.dataset_id, errors)
                    )
                    continue
                summary["repaired"].append((hubfile.id, hubfile.dataset_id, quoted))
                if dry_run:
                    continue
                storage.put_readable(hubfile, path)
            try:
                run_task(TRANSFORM_TASK, hubfile_id=hubfile.id, timeout=timeout)
            except Exception as exc:
                summary["failed"].append((hubfile.id, str(exc)))
        return summary

    def enqueue_missing_format_transforms(
        self, dataset_id: int | None = None, force: bool = False, timeout: int = 120
    ) -> dict:
        """Enqueue ``transform_hubfile`` for every UVL model missing a derived
        download format (or all of them when ``force``). Returns a summary."""
        from splent_io.splent_feature_uvl.formats import (
            enabled,
            missing_derived_formats,
        )

        storage = StorageService()
        hubfiles = self._scoped_hubfiles(dataset_id)
        summary = {
            "total": len(hubfiles),
            "enqueued": [],
            "up_to_date": 0,
            "missing_source": [],
            "failed": [],
        }

        for hubfile in hubfiles:
            if not storage.exists(hubfile):
                summary["missing_source"].append(hubfile.id)
                continue

            pending = enabled() if force else missing_derived_formats(hubfile, storage)
            if not pending:
                summary["up_to_date"] += 1
                continue

            try:
                run_task(TRANSFORM_TASK, hubfile_id=hubfile.id, timeout=timeout)
                summary["enqueued"].append((hubfile.id, pending))
            except Exception as exc:
                summary["failed"].append((hubfile.id, str(exc)))

        return summary

    @classmethod
    def validate_on_ingest(cls, path: str, name: str) -> list[str]:
        """The syntax check of a UVL model that comes in, the validator of
        the uvl type in hubfile's registry: what is wrong with it, nothing
        when it parses."""
        result, status_code = cls().check_uvl(path)
        if status_code == 200:
            return []
        errors = result.get("errors") or [result.get("error") or "Invalid UVL model."]
        return [f"{name}: {error}" for error in errors]

    def check_uvl(self, filepath: str):
        error_listener = _UVLErrorListener()
        try:
            # UTF-8, with or without a BOM: antlr reads ASCII by default, and
            # refused a model with an accent in a comment as an internal
            # error.
            input_stream = FileStream(filepath, encoding="utf-8-sig")
            lexer = UVLCustomLexer(input_stream)
            lexer.removeErrorListeners()
            lexer.addErrorListener(error_listener)

            stream = CommonTokenStream(lexer)
            parser = UVLPythonParser(stream)
            parser.removeErrorListeners()
            parser.addErrorListener(error_listener)
            # Actually drive the parser: antlr streams are lazy, so without
            # invoking the entry rule no token is consumed and the error
            # listener never fires, reporting garbage as a valid model.
            parser.featureModel()

            if error_listener.errors:
                logger.warning(
                    f"[UVL Parser] Syntax errors detected: {error_listener.errors}"
                )
                return {"errors": error_listener.errors}, 400

            try:
                DiscoverMetamodels().use_transformation_t2m(filepath, "fm")
                return {"message": "Valid Model"}, 200
            except Exception as fe:
                logger.warning(f"[UVL Parser] FLAMA failed but will be ignored: {fe}")
                return {
                    "message": "Valid Model (FLAMA transformation skipped due to unsupported attributes)"
                }, 200

        except Exception as e:
            logger.exception(f"[UVL Parser] Unexpected error during parsing: {e}")
            return {"error": f"Internal error during UVL check, {e}"}, 500
