import logging

from flamapy.metamodels.fm_metamodel.transformations import (
    GlencoeWriter,
    SPLOTWriter,
    UVLReader,
)
from flamapy.metamodels.pysat_metamodel.transformations import DimacsWriter, FmToPysat

from splent_framework.db import db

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

    try:
        with storage.local_file(hubfile) as path:
            fm = UVLReader(path).transform()
        logger.info("UVL file transformed successfully")
    except Exception as e:
        logger.error(f"Error transforming UVL file: {e}")
        return

    for fmt in enabled():
        try:
            with storage.writing_derived(hubfile, fmt) as path:
                WRITERS[fmt](fm, path)
            logger.info(f"{fmt} file created for hubfile {hubfile_id}")
        except Exception as e:
            logger.error(f"Error in the {fmt} transformation: {e}")
