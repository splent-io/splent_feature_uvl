"""flamapyIDE reaches two routes from its own site with the user's cookies:
this feature's /api/v1/auth/status and dataset's /api/v1/datasets/upload.
They answer the origins in FLAMAPY_IDE_ORIGINS with that exact origin and
credentials, any other site with no CORS at all, and nobody with a "*",
which a browser refuses alongside credentials."""

import pytest

from splent_io.splent_feature_uvl.ide import FLAMAPY_IDE_ROUTES

EVIL = "https://evil.example"

ACAO = "Access-Control-Allow-Origin"
ACAC = "Access-Control-Allow-Credentials"


@pytest.fixture
def ide_origin(test_client):
    origins = test_client.application.config["FLAMAPY_IDE_ORIGINS"]
    assert origins, "FLAMAPY_IDE_ORIGINS names no site"
    return origins[0]


def _call(test_client, route, origin):
    """The request flamapyIDE makes on each route, signed out."""
    headers = {"Origin": origin}
    if route == "/api/v1/datasets/upload":
        return test_client.post(
            route, json={"uvl_content": "features\n    Root"}, headers=headers
        )
    return test_client.get(route, headers=headers)


@pytest.mark.parametrize("route", FLAMAPY_IDE_ROUTES)
def test_the_ide_gets_its_origin_back_with_credentials(test_client, ide_origin, route):
    # The upload is dataset's API, which the neutral app of uvl's release
    # gate may not load: a route it does not serve answers no 401.
    if not any(r.rule == route for r in test_client.application.url_map.iter_rules()):
        pytest.skip(f"the app does not serve {route}")
    response = _call(test_client, route, ide_origin)

    assert response.status_code == 401
    assert response.headers.getlist(ACAO) == [ide_origin]
    assert response.headers[ACAC] == "true"


@pytest.mark.parametrize("route", FLAMAPY_IDE_ROUTES)
def test_another_site_gets_no_cors(test_client, route):
    response = _call(test_client, route, EVIL)

    assert ACAO not in response.headers
    assert ACAC not in response.headers


def test_the_upload_preflight_lets_the_ide_post(test_client, ide_origin):
    response = test_client.options(
        "/api/v1/datasets/upload",
        headers={
            "Origin": ide_origin,
            "Access-Control-Request-Method": "POST",
            "Access-Control-Request-Headers": "Content-Type",
        },
    )

    assert response.headers.getlist(ACAO) == [ide_origin]
    assert response.headers[ACAC] == "true"
    assert "POST" in response.headers["Access-Control-Allow-Methods"]


def test_the_upload_preflight_refuses_another_site(test_client):
    response = test_client.options(
        "/api/v1/datasets/upload",
        headers={"Origin": EVIL, "Access-Control-Request-Method": "POST"},
    )

    assert ACAO not in response.headers


@pytest.mark.parametrize("route", FLAMAPY_IDE_ROUTES)
@pytest.mark.parametrize("origin", ["https://ide.flamapy.org", EVIL, "null"])
def test_no_answer_carries_a_wildcard(test_client, route, origin):
    response = _call(test_client, route, origin)

    assert "*" not in response.headers.getlist(ACAO)
