"""Importing a model by URL, flamapyIDE's way in (UV-1).

The IDE sends the user to /dataset/import?import=<url>, the address of a
model it holds. The GET only names the model and asks to confirm, and the
POST of that confirmation, with the form's CSRF token, fetches it: a page
that sends a signed-in user there makes the hub fetch nothing.

The fetch is the safe one (splent_framework.fetch): only the hosts in
UVL_IMPORT_ALLOWED_HOSTS, never an address that is not public, no redirect,
at most UVL_IMPORT_MAX_SIZE and within UVL_IMPORT_TIMEOUT seconds. The model
is staged in an upload of its own (hubfile's uploads), checked as every file
that comes in is, and the upload form opens with it.
"""

import os
import uuid
from urllib import parse as urllib_parse

from flask import current_app
from splent_framework import fetch as safe_fetch
from splent_framework.db import db
from splent_framework.services.service_locator import service_proxy
from werkzeug.utils import secure_filename

from splent_io.splent_feature_uvl.artifact import is_uvl
from splent_io.splent_feature_uvl.config import (
    DEFAULT_IMPORT_MAX_SIZE,
    DEFAULT_IMPORT_TIMEOUT,
    import_hosts,
)

DEFAULT_NAME = "imported_model.uvl"


class RemoteImportError(ValueError):
    """Why a model was not imported, as the upload form shows it."""


def imported_name(import_url: str) -> str:
    """The name the model at ``import_url`` is staged as: its file name,
    made safe, or RemoteImportError when it is not a UVL model."""
    url = (import_url or "").strip()
    if not url:
        raise RemoteImportError("Missing import URL.")
    parsed = urllib_parse.urlsplit(url)
    if parsed.scheme not in {"http", "https"}:
        raise RemoteImportError("Import URL must use HTTP or HTTPS.")
    original = os.path.basename(urllib_parse.unquote(parsed.path)) or DEFAULT_NAME
    name = secure_filename(original) or DEFAULT_NAME
    if not is_uvl(name):
        raise RemoteImportError("The imported resource must be a .uvl file.")
    return name


def fetch_model(import_url: str) -> bytes:
    """The model at ``import_url``, through the safe fetch."""
    config = current_app.config
    return safe_fetch.fetch(
        import_url.strip(),
        allowed_hosts=import_hosts(config.get("UVL_IMPORT_ALLOWED_HOSTS")),
        # An import always has a cap, whatever the product says.
        max_bytes=config.get("UVL_IMPORT_MAX_SIZE") or DEFAULT_IMPORT_MAX_SIZE,
        timeout=config.get("UVL_IMPORT_TIMEOUT") or DEFAULT_IMPORT_TIMEOUT,
        user_agent="splent_feature_uvl UVL import",
    )


def import_remote_uvl(import_url: str, user) -> tuple[str, dict]:
    """Fetch the model at ``import_url`` and stage it in an upload of its
    own, checked as every file that comes in is. Answers the upload and the
    file as the upload zone shows it."""
    name = imported_name(import_url)
    try:
        raw_content = fetch_model(import_url)
    except safe_fetch.FetchError as exc:
        raise RemoteImportError(str(exc)) from exc

    if not raw_content:
        raise RemoteImportError("The imported UVL file is empty.")
    try:
        raw_content.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise RemoteImportError("The imported UVL file must be UTF-8 encoded.") from exc

    uploads = service_proxy("UploadSessionService")
    part = uuid.uuid4().hex
    try:
        upload = uploads.open(user)
        staged = uploads.stage_bytes(upload, part, name, raw_content)
        db.session.commit()
    except uploads.UploadError as exc:
        db.session.rollback()
        raise RemoteImportError(str(exc)) from exc

    return upload.id, {
        "name": name,
        "part": part,
        "size": sum(file.size for file in staged),
        "sourceUrl": import_url.strip(),
    }
