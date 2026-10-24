"""The bridge with flamapyIDE (https://ide.flamapy.org), which this feature
alone owns (UV-11): the UVL layer is what the IDE talks to.

The IDE asks who is signed in (/api/v1/auth/status, routes.py) and saves a
model to the hub (dataset's /api/v1/datasets/upload) from its own site, with
the user's session, so those two routes answer the sites in
FLAMAPY_IDE_ORIGINS with CORS and credentials, and no other route gets CORS
here. The workbench's "Open with Flamapy IDE" link goes the other way: it
opens a model of the hub in FLAMAPY_IDE_URL.
"""

import logging
import re

from flask import current_app

logger = logging.getLogger(__name__)

# The routes flamapyIDE calls from its own site with the user's session: the
# auth status this feature serves (routes.py) and dataset's upload.
FLAMAPY_IDE_ROUTES = ("/api/v1/auth/status", "/api/v1/datasets/upload")

# An origin as a browser sends it: scheme, host and an optional port.
_ORIGIN = re.compile(r"^https?://[A-Za-z0-9.-]+(:\d+)?$")


def ide_origins(value) -> list[str]:
    """The sites FLAMAPY_IDE_ORIGINS names, a list or a comma separated
    string, each without a trailing slash.

    Only exact origins are kept. A "*", or any other pattern, is left out
    with a warning: the routes these sites reach answer with the user's
    cookies, so a pattern would open them to sites nobody listed. The
    schema refuses one already (product:validate, and the framework at
    boot); this is for a framework that does not read the schema.
    """
    items = value if isinstance(value, (list, tuple)) else str(value or "").split(",")
    origins = []
    for item in items:
        origin = str(item).strip().rstrip("/")
        if not origin:
            continue
        if _ORIGIN.match(origin):
            origins.append(origin)
        else:
            logger.warning(
                "FLAMAPY_IDE_ORIGINS: %r is not an origin such as "
                "https://ide.flamapy.org, so it is left out",
                origin,
            )
    return origins


def open_to_flamapy_ide(app):
    """Give FLAMAPY_IDE_ROUTES the CORS of the sites in FLAMAPY_IDE_ORIGINS,
    with credentials.

    CORS decides which sites may read these answers, not which ones may send
    a request. The cookies only travel from the IDE's site if the session
    cookie allows cross-site requests, and the framework's SameSite=Lax does
    not. Relaxing it would let any site post to the upload as the user (the
    upload is outside CSRF), so the upload needs a CSRF defence first.

    The upload's CORS lived in dataset up to 0.1.1 and in featuremodel up to
    0.4.0, and moved here with the rest of the UVL layer, so one feature
    alone answers the route.
    """
    from flask_cors import CORS

    origins = ide_origins(app.config.get("FLAMAPY_IDE_ORIGINS"))
    if not origins:
        return
    CORS(
        app,
        resources={
            route: {"origins": origins, "supports_credentials": True}
            for route in FLAMAPY_IDE_ROUTES
        },
    )


def ide_url(hubfile) -> str:
    """The address that opens ``hubfile`` in flamapyIDE, from the file's
    public raw URL (hubfile's, readable from any site), or "" when the
    product sets no FLAMAPY_IDE_URL."""
    base = (current_app.config.get("FLAMAPY_IDE_URL") or "").rstrip("/")
    if not base:
        return ""
    return f"{base}/?import={hubfile.public_raw_url()}"
