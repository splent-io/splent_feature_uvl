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
from splent_framework.db import db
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


def write_formats(source: str, folder: str, formats: list) -> dict:
    """Read the model at ``source`` once and write each of ``formats`` into
    ``folder`` under its own name. Answers ``{format: None or the error}``.
    Runs in a child process with a time and a memory limit (transform_hubfile),
    so a model too big for flamapy never takes the web process with it."""
    try:
        fm = UVLReader(source).transform()
    except Exception as error:  # noqa: BLE001 - reported, per format
        return {fmt: f"the model could not be read: {error}" for fmt in formats}
    outcome = {}
    for fmt in formats:
        try:
            WRITERS[fmt](fm, os.path.join(folder, fmt))
            outcome[fmt] = None
        except Exception as error:  # noqa: BLE001 - reported, per format
            outcome[fmt] = str(error)
    return outcome


def transform_hubfile(hubfile_id):
    """Transform the UVL model of a hubfile into the formats the hub makes
    (formats.enabled: Glencoe JSON, SPLOT SPLX and DIMACS CNF in uvlhub),
    each written under its key of the storage, whole or not at all.

    After the commit that stored the model (hubfile's run_task), in an app
    context of its own: it reads the row and its content.
    """
    from splent_io.splent_feature_hubfile.models import Hubfile

    from splent_io.splent_feature_uvl.formats import enabled

    hubfile = db.session.get(Hubfile, hubfile_id)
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
                    logger.error(
                        f"Error in the {fmt} transformation of hubfile {hubfile_id}: {error}"
                    )
                    continue
                with storage.writing_derived(hubfile, fmt) as path:
                    shutil.copyfile(os.path.join(folder, fmt), path)
                logger.info(f"{fmt} file created for hubfile {hubfile_id}")
    except IsolatedFailed as error:
        logger.warning(f"The formats of hubfile {hubfile_id} were not made: {error}")
