"""
uvl feature configuration.

Injects environment variables into Flask app.config.
Every value has a working default, so the feature needs no .env entry to run.

[tool.splent.config_schema] in pyproject.toml declares the type of every
key. A framework that reads it (1.22.0 and later) resolves them itself right
after inject_config, over what this module wrote, so whatever reads a key
takes either shape: a list or a comma separated string, a size in bytes or
as 10M. An older framework leaves them to this module.

To regenerate from source code: splent feature:inject-config splent_feature_uvl
"""

import os

from splent_io.splent_feature_hubfile.artifacts import (
    normalize_extensions,
    size_in_bytes,
)

DEFAULT_IDE_ORIGINS = "https://ide.flamapy.org"
DEFAULT_IDE_URL = "https://ide.flamapy.org"
DEFAULT_UVL_EXTENSIONS = ".uvl"
DEFAULT_UVL_MAX_SIZE = 10 * 1024 * 1024
DEFAULT_DERIVED_FORMATS = "glencoe,dimacs,splot"
# Where a model may be imported from by URL (/dataset/import?import=<url>):
# the flamapy IDE and GitHub's raw files, the two places the IDE hands over.
DEFAULT_IMPORT_HOSTS = "ide.flamapy.org,raw.githubusercontent.com"
DEFAULT_IMPORT_MAX_SIZE = 10 * 1024 * 1024
DEFAULT_IMPORT_TIMEOUT = 15
# The browser storage prefix under which the workbench keeps the panels it
# collapsed. A hub that already kept them under another prefix sets it, so
# its visitors keep their panels.
DEFAULT_WORKBENCH_STORAGE = "uvl.wb"


def names(value) -> list[str]:
    """The items of a comma separated value (a list is taken as it is),
    without blanks."""
    items = value if isinstance(value, (list, tuple)) else str(value or "").split(",")
    return [str(item).strip() for item in items if str(item).strip()]


def import_hosts(value) -> list[str]:
    """The host names UVL_IMPORT_ALLOWED_HOSTS names, lower case and without
    a trailing dot."""
    return [name.lower().rstrip(".") for name in names(value)]


def _size(raw: str, default: int) -> int | None:
    """Bytes from 10M, 1G or 524288, None for no limit; a typo keeps the
    default, as before the schema."""
    try:
        return size_in_bytes(raw.strip() or default)
    except ValueError:
        return default


def _int(raw: str, default: int) -> int:
    try:
        return int(raw or default)
    except ValueError:
        return default


def inject_config(app):
    app.config.update(
        {
            # The flamapyIDE sites that may ask /api/v1/auth/status who is
            # signed in and post a model to dataset's /api/v1/datasets/upload,
            # both with the user's cookies (ide.py).
            "FLAMAPY_IDE_ORIGINS": names(
                os.getenv("FLAMAPY_IDE_ORIGINS", DEFAULT_IDE_ORIGINS)
            ),
            # The flamapyIDE the "Open with" link of the file workbench opens
            # a model in. Empty draws no link.
            "FLAMAPY_IDE_URL": os.getenv("FLAMAPY_IDE_URL", DEFAULT_IDE_URL),
            # The extensions of a UVL model, whatever their case, and the
            # largest one the hub takes.
            "UVL_EXTENSIONS": normalize_extensions(
                os.getenv("UVL_EXTENSIONS", "") or DEFAULT_UVL_EXTENSIONS
            ),
            "UVL_MAX_SIZE": _size(os.getenv("UVL_MAX_SIZE", ""), DEFAULT_UVL_MAX_SIZE),
            # The formats every model is transformed into, which a dataset's
            # archive carries and the workbench offers (formats.py).
            "UVL_DERIVED_FORMATS": names(
                os.getenv("UVL_DERIVED_FORMATS", "") or DEFAULT_DERIVED_FORMATS
            ),
            # The hosts a model may be imported from by URL, the flamapy
            # IDE's way in. Any other host is refused, and so is a host that
            # resolves to a private, loopback or link-local address, so the
            # import cannot be pointed at the hub's own network (UV-1).
            "UVL_IMPORT_ALLOWED_HOSTS": import_hosts(
                os.getenv("UVL_IMPORT_ALLOWED_HOSTS", DEFAULT_IMPORT_HOSTS)
            ),
            # The most bytes an imported model may have, and how long its
            # fetch may take in all.
            "UVL_IMPORT_MAX_SIZE": _size(
                os.getenv("UVL_IMPORT_MAX_SIZE", ""), DEFAULT_IMPORT_MAX_SIZE
            ),
            "UVL_IMPORT_TIMEOUT": _int(
                os.getenv("UVL_IMPORT_TIMEOUT", ""), DEFAULT_IMPORT_TIMEOUT
            ),
            # The browser storage prefix of the workbench's panels (hooks.py).
            "UVL_WORKBENCH_STORAGE": os.getenv("UVL_WORKBENCH_STORAGE", "").strip()
            or DEFAULT_WORKBENCH_STORAGE,
        }
    )
