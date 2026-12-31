import logging
import os
import shutil
import tempfile

from flamapy.metamodels.fm_metamodel.transformations import (
    GlencoeWriter,
    SPLOTWriter,
    UVLReader,
)
from flamapy.metamodels.pysat_metamodel.transformations import DimacsWriter, FmToPysat

from flask import current_app
from splent_framework.tasks.isolated import IsolatedFailed, run_isolated

from splent_io.splent_feature_hubfile.storage import StorageService

logger = logging.getLogger(__name__)


def check_uvl(filepath: str):
    from splent_io.splent_feature_uvl.services import FlamapyService

    return FlamapyService().check_uvl(filepath)


def _write_glencoe(fm, path):
    GlencoeWriter(path, fm).transform()


def _write_splot(fm, path):
    SPLOTWriter(path, fm).transform()


def _write_dimacs(fm, path):
    DimacsWriter(path, FmToPysat(fm).transform()).transform()


# Each derived format and how it is written from the model flamapy read.
WRITERS = {"glencoe": _write_glencoe, "splot": _write_splot, "dimacs": _write_dimacs}

#: The formats that hold the Boolean part of a model only. For a model with
#: constraints above that level (arithmetic, aggregate and string ones)
#: flamapy writes DIMACS and SPLOT leaving them out, without a word
#: (flamapy/flamapy#5), and refuses to write Glencoe. None of them is made.
BOOLEAN_FORMATS = {"dimacs", "glencoe", "splot"}

#: How the reason starts when a format cannot hold the model. Nothing broke:
#: it is said in the log and nobody is alerted.
NOT_MADE = "not made: "


def _beyond_boolean(fm) -> list:
    """The constraints of ``fm`` above the Boolean level."""
    return [c for c in fm.get_constraints() if not c.is_logical_constraint()]


def write_formats(source: str, folder: str, formats: list) -> dict:
    """Read the model at ``source`` once and write each of ``formats`` into
    ``folder`` under its own name. Answers ``{format: None or the error}``:
    a Boolean format of a model above that level (BOOLEAN_FORMATS) is not
    written, with the reason.
    Runs in a child process with a time and a memory limit (transform_hubfile),
    so a model too big for flamapy never takes the web process with it."""
    try:
        fm = UVLReader(source).transform()
    except Exception as error:  # noqa: BLE001 - reported, per format
        return {fmt: f"the model could not be read: {error}" for fmt in formats}
    beyond = _beyond_boolean(fm)
    outcome = {}
    for fmt in formats:
        if beyond and fmt in BOOLEAN_FORMATS:
            outcome[fmt] = (
                f"{NOT_MADE}{len(beyond)} constraint(s) of the model are above "
                f"the Boolean level, which {fmt} cannot hold ({beyond[0].ast})"
            )
            continue
        try:
            WRITERS[fmt](fm, os.path.join(folder, fmt))
            outcome[fmt] = None
        except Exception as error:  # noqa: BLE001 - reported, per format
            # MemoryError() has no message, and an empty one reads as success.
            outcome[fmt] = str(error) or type(error).__name__
    return outcome


def transform_hubfile(hubfile_id):
    """Transform the UVL model of a hubfile into the formats the hub makes
    (formats.enabled: Glencoe JSON, SPLOT SPLX and DIMACS CNF by default),
    each written under its key of the storage, whole or not at all. A
    format it cannot make takes away the one an earlier making left: that
    came of the model read otherwise, or of a writer that left part of it
    out.

    After the commit that stored the model (hubfile's run_task), in an app
    context of its own: it reads the row and its content.
    """
    from splent_io.splent_feature_uvl.formats import DERIVED_FORMATS, enabled
    from splent_io.splent_feature_uvl.repositories import ModelFileRepository

    hubfile = ModelFileRepository().get_by_id(hubfile_id)
    if hubfile is None:
        logger.error(f"Hubfile {hubfile_id} not found. Aborting transformation.")
        return
    storage = StorageService()
    if not storage.exists(hubfile):
        logger.error(
            f"The content of hubfile {hubfile_id} is not in the storage. "
            "Aborting transformation."
        )
        return

    logger.info(f"Processing UVL model of hubfile {hubfile_id}")

    config = current_app.config
    formats = list(enabled())
    try:
        with (
            storage.readable_file(hubfile) as source,
            tempfile.TemporaryDirectory() as folder,
        ):
            outcome = run_isolated(
                write_formats,
                source,
                folder,
                formats,
                timeout=int(config.get("UVL_TRANSFORM_TIMEOUT") or 300),
                memory_mb=int(config.get("UVL_TRANSFORM_MEMORY_MB") or 1536),
            )
            for fmt in formats:
                error = outcome.get(fmt, "not written")
                if error:
                    if error.startswith(NOT_MADE):
                        logger.info(f"{fmt} of hubfile {hubfile_id} {error}")
                    else:
                        logger.error(
                            f"Error in the {fmt} transformation of hubfile {hubfile_id}: {error}"
                        )
                    if storage.discard_derived(hubfile, fmt, DERIVED_FORMATS[fmt]):
                        logger.info(
                            f"The old {fmt} file of hubfile {hubfile_id} was taken away"
                        )
                    continue
                with storage.writing_derived(hubfile, fmt) as path:
                    shutil.copyfile(os.path.join(folder, fmt), path)
                logger.info(f"{fmt} file created for hubfile {hubfile_id}")
    except IsolatedFailed as error:
        logger.warning(f"The formats of hubfile {hubfile_id} were not made: {error}")
