"""UV-1 (P0): the import by URL reads only where it may, and only when the
user asks for it.

/dataset/import?import=<url>, flamapyIDE's way in, fetched any http(s) URL
from the server on a GET: any host, any address, redirects followed and no
size limit. dataset 0.3 patched the fetch (allowed hosts, public addresses,
no redirects, a size limit) and left a strict xfail for the rest: a GET
fetched all the same. Here the GET only names the model and asks to
confirm, and the POST of that confirmation, with the form's CSRF token,
fetches it through the safe fetch (splent_framework.fetch, its own tests).

The model is staged in an upload of its own (hubfile's), checked as every
file that comes in is, and the upload form opens with it.
"""

import re
from types import SimpleNamespace
from unittest.mock import patch

import pytest

from splent_framework import fetch as safe_fetch

from splent_io.splent_feature_uvl import remote_import, routes
from splent_io.splent_feature_uvl.remote_import import RemoteImportError

RAW = "https://raw.githubusercontent.com/acme/models/main/model.uvl"
VALID_UVL = "features\n    Pizza\n        optional\n            Cheese\n"


@pytest.fixture
def user(test_client, make_user, storage):
    """An account, by its id: the import stages in an upload of its own."""
    with test_client.application.app_context():
        return SimpleNamespace(id=make_user().id)


def _fetched(body=VALID_UVL.encode()):
    return patch.object(remote_import.safe_fetch, "fetch", return_value=body)


# ── What the GET and the POST do ─────────────────────────────────────────────


def test_a_get_of_the_import_page_fetches_nothing(test_client, make_user, login):
    """A GET names the model to import and asks to confirm; the fetch is a
    POST with the form's CSRF token. dataset 0.5 left this as a strict
    xfail (test_uv1_remote_import.py there)."""
    with test_client.application.app_context():
        make_user()
    login()

    staged = {"name": "model.uvl", "part": "1234", "size": 8}
    with patch.object(
        routes, "import_remote_uvl", return_value=("a" * 32, staged)
    ) as fetch:
        response = test_client.get(f"/dataset/import?import={RAW}")

    fetch.assert_not_called()
    assert response.status_code == 200
    body = response.data.decode()
    assert RAW in body
    form = re.search(r'<form method="post"[^>]*>(.*?)</form>', body, re.S).group(1)
    assert 'name="csrf_token"' in form
    assert f'name="import" value="{RAW}"' in form


def test_the_post_of_the_confirmation_imports_the_model(
    test_client, make_user, login, storage
):
    with test_client.application.app_context():
        make_user()
    login()

    with _fetched() as fetch:
        response = test_client.post("/dataset/import", data={"import": RAW})

    assert response.status_code == 200
    assert fetch.call_args.args == (RAW,)
    body = response.data.decode()
    assert "model.uvl" in body
    # The upload form, with the model staged in the upload it names.
    assert re.search(r'data-upload-id="[0-9a-f]{32}"', body)


def test_a_refused_import_says_why_on_the_upload_form(
    test_client, make_user, login, storage
):
    with test_client.application.app_context():
        make_user()
    login()

    response = test_client.post(
        "/dataset/import", data={"import": "https://evil.example.org/model.uvl"}
    )

    assert response.status_code == 400
    assert "can only be imported from" in response.data.decode()


def test_the_import_asks_to_sign_in_first(test_client):
    response = test_client.get(f"/dataset/import?import={RAW}")

    assert response.status_code in (302, 401)


def test_without_an_address_the_page_is_the_upload_form(test_client, make_user, login):
    with test_client.application.app_context():
        make_user()
    login()

    body = test_client.get("/dataset/import").data.decode()

    assert "data-hubfile-upload" in body


def test_the_post_is_not_exempt_from_csrf(test_client):
    """dataset exempts its token API from CSRF, and nothing exempts this
    route, so the framework checks the form's token (it is off in tests)."""
    csrf = test_client.application.extensions.get("splent_csrf")
    if csrf is None:
        pytest.skip("CSRF is off in this app")
    assert f"{routes.__name__}.import_dataset" not in csrf._exempt_views


# ── What is imported, and how ────────────────────────────────────────────────


def test_an_allowed_public_model_is_staged(test_client, user):
    with (
        test_client.application.app_context(),
        _fetched() as fetch,
    ):
        upload_id, imported = remote_import.import_remote_uvl(RAW, user)

    assert imported["name"] == "model.uvl"
    assert imported["sourceUrl"] == RAW
    assert len(upload_id) == 32 and imported["part"]
    config = test_client.application.config
    assert fetch.call_args.kwargs["max_bytes"] == config["UVL_IMPORT_MAX_SIZE"]
    assert fetch.call_args.kwargs["timeout"] == config["UVL_IMPORT_TIMEOUT"]
    assert fetch.call_args.kwargs["allowed_hosts"] == [
        "ide.flamapy.org",
        "raw.githubusercontent.com",
    ]


@pytest.mark.parametrize(
    "url",
    [
        "http://169.254.169.254/latest/meta-data/model.uvl",
        "http://localhost:5000/model.uvl",
        "https://evil.example.org/model.uvl",
        "file:///etc/passwd.uvl",
    ],
)
def test_a_host_off_the_allowlist_is_refused_before_any_lookup(test_client, user, url):
    with (
        test_client.application.app_context(),
        patch.object(safe_fetch.socket, "getaddrinfo") as lookup,
        pytest.raises(RemoteImportError),
    ):
        remote_import.import_remote_uvl(url, user)

    lookup.assert_not_called()


def test_an_allowed_host_that_resolves_to_a_private_address_is_refused(
    test_client, user
):
    with (
        test_client.application.app_context(),
        patch.object(
            safe_fetch.socket,
            "getaddrinfo",
            return_value=[(None, None, None, "", ("10.0.0.5", 443))],
        ),
        patch.object(safe_fetch, "_connection") as connection,
        pytest.raises(RemoteImportError, match="not public"),
    ):
        remote_import.import_remote_uvl(RAW, user)

    connection.assert_not_called()


def test_the_allowlist_is_a_setting(test_client, user, monkeypatch):
    monkeypatch.setitem(
        test_client.application.config,
        "UVL_IMPORT_ALLOWED_HOSTS",
        ["models.example.org"],
    )
    with test_client.application.app_context():
        with _fetched():
            remote_import.import_remote_uvl("https://models.example.org/m.uvl", user)
        with pytest.raises(RemoteImportError):
            remote_import.import_remote_uvl(RAW, user)


@pytest.mark.parametrize(
    "url, message",
    [
        ("", "Missing import URL"),
        ("ftp://raw.githubusercontent.com/model.uvl", "HTTP or HTTPS"),
        ("https://raw.githubusercontent.com/acme/notes.txt", "must be a .uvl file"),
    ],
)
def test_what_is_not_a_uvl_model_over_http_is_refused_before_any_fetch(
    test_client, user, url, message
):
    with (
        test_client.application.app_context(),
        _fetched() as fetch,
        pytest.raises(RemoteImportError, match=message),
    ):
        remote_import.import_remote_uvl(url, user)

    fetch.assert_not_called()


def test_a_model_in_any_case_is_a_model(test_client, user):
    with test_client.application.app_context(), _fetched():
        _, imported = remote_import.import_remote_uvl(
            "https://raw.githubusercontent.com/acme/Model.UVL", user
        )

    assert imported["name"] == "Model.UVL"


@pytest.mark.parametrize(
    "body, message",
    [(b"", "is empty"), (b"\xff\xfe\x00", "UTF-8"), (b"not a { model", "Line")],
)
def test_a_model_that_cannot_be_read_is_refused(test_client, user, body, message):
    """Checked as every file that comes in is: a model that does not parse
    is refused by the uvl type's check."""
    with (
        test_client.application.app_context(),
        _fetched(body),
        pytest.raises(RemoteImportError, match=message),
    ):
        remote_import.import_remote_uvl(RAW, user)


def test_a_fetch_error_reads_as_a_message(test_client, user):
    error = safe_fetch.FetchError("The file could not be fetched (HTTP 404).")
    with (
        test_client.application.app_context(),
        patch.object(remote_import.safe_fetch, "fetch", side_effect=error),
        pytest.raises(RemoteImportError, match="HTTP 404"),
    ):
        remote_import.import_remote_uvl(RAW, user)


def test_an_import_always_has_a_cap(test_client, user, monkeypatch):
    monkeypatch.setitem(test_client.application.config, "UVL_IMPORT_MAX_SIZE", None)
    with test_client.application.app_context(), _fetched() as fetch:
        remote_import.import_remote_uvl(RAW, user)

    assert fetch.call_args.kwargs["max_bytes"] == 10 * 1024 * 1024
