"""/api/v1/auth/status, which flamapyIDE asks before it saves a model to the
hub. The contract is uvlhub's (app/features/auth/routes.py in v2.12): a 401
with the ways in for a visitor, and the user for a signed-in session."""

import pytest
from flask import url_for
from splent_framework.utils.feature_utils import get_features_from_pyproject

STATUS_URL = "/api/v1/auth/status"
ORCID = "0000-0002-1825-0097"


def _serves(app, rule: str) -> bool:
    """Whether the app has a route for RULE: the upload is dataset's API,
    which the neutral app of uvl's release gate may not load."""
    return any(r.rule == rule for r in app.url_map.iter_rules())


def _product_has(feature: str) -> bool:
    """Whether the product these tests run in installs the feature."""
    names = {
        entry.split("/")[-1].split("@")[0] for entry in get_features_from_pyproject()
    }
    return f"splent_feature_{feature}" in names


@pytest.fixture
def make_profile():
    """A profile for the user, with the fields the product's profile keeps."""
    profile_repositories = pytest.importorskip(
        "splent_io.splent_feature_profile.repositories"
    )
    from splent_io.splent_feature_profile.models import UserProfile

    def _make(user, **fields):
        if not hasattr(UserProfile, "affiliation"):
            fields.pop("affiliation", None)
        return profile_repositories.UserProfileRepository().create(
            user_id=user.id, **fields
        )

    return _make


def test_a_visitor_gets_a_401_with_the_ways_in(test_client):
    response = test_client.get(STATUS_URL)

    assert response.status_code == 401
    data = response.get_json()
    assert data["authenticated"] is False
    assert data["message"]
    with test_client.application.test_request_context():
        assert data["login_url"] == url_for("auth.login", _external=True)


def test_the_ways_in_are_the_ones_the_upload_names(test_client):
    """dataset's upload answers a visitor with the same pages, so the IDE
    sends them to one place whichever of the two calls it made."""
    if not _serves(test_client.application, "/api/v1/datasets/upload"):
        pytest.skip("the app does not serve dataset's upload API")
    status = test_client.get(STATUS_URL).get_json()
    upload = test_client.post("/api/v1/datasets/upload").get_json()

    def links(data):
        return {key: value for key, value in data.items() if key.endswith("_url")}

    assert links(status) == links(upload)
    assert set(status) == {"authenticated", "message", *links(upload)}


@pytest.mark.parametrize(
    "blueprint, key", [("signup", "signup_url"), ("orcid", "orcid_url")]
)
def test_a_product_with_sign_up_or_orcid_links_it(test_client, blueprint, key):
    """Asked of the feature the product loads, not of the endpoint the link
    is built from, so a renamed endpoint fails here instead of dropping the
    link uvlhub 2.12 gave."""
    if blueprint not in test_client.application.blueprints:
        pytest.skip(f"the product has no {blueprint}")

    assert test_client.get(STATUS_URL).get_json()[key].startswith("http")


def test_the_message_names_the_site_it_runs_on(test_client, monkeypatch):
    monkeypatch.setitem(
        test_client.application.config, "DATASET_PUBLISHER_NAME", "Model Archive"
    )

    message = test_client.get(STATUS_URL).get_json()["message"]

    assert message == (
        "You need to sign in before saving a model from flamapyIDE to Model Archive."
    )


def test_a_signed_in_user_is_described(test_client, make_user, make_profile, login):
    with test_client.application.app_context():
        user = make_user()
        user_id = user.id
        make_profile(user, name="Ada", surname="Lovelace")
    login()

    response = test_client.get(STATUS_URL)

    assert response.status_code == 200
    data = response.get_json()
    assert data["authenticated"] is True
    user = data["user"]
    assert set(user) == {"id", "email", "name", "surname", "affiliation", "orcid"}
    assert user["id"] == user_id
    assert user["email"] == "ada@example.com"
    assert user["name"] == "Ada"
    assert user["surname"] == "Lovelace"
    assert user["orcid"] is None


def test_the_affiliation_comes_from_academic_profile(
    test_client, make_user, make_profile, login
):
    if not _product_has("academic_profile"):
        pytest.skip("the product has no academic_profile")
    with test_client.application.app_context():
        make_profile(make_user(), name="Ada", surname="Lovelace", affiliation="US")
    login()

    assert test_client.get(STATUS_URL).get_json()["user"]["affiliation"] == "US"


def test_the_orcid_comes_from_orcid(test_client, make_user, make_profile, login):
    if not _product_has("orcid"):
        pytest.skip("the product has no orcid")
    from splent_framework.db import db

    # Since orcid 0.2 the iD is the account's ORCID identity in identities'
    # external_identity, which is what signing in with ORCID leaves, and
    # orcid keeps no table of its own.
    identities = pytest.importorskip("splent_io.splent_feature_identities.models")

    with test_client.application.app_context():
        user = make_user()
        make_profile(user, name="Ada", surname="Lovelace")
        db.session.add(
            identities.ExternalIdentity(
                user_id=user.id, provider="orcid", provider_id=ORCID
            )
        )
        db.session.commit()
    login()

    assert test_client.get(STATUS_URL).get_json()["user"]["orcid"] == ORCID


def test_a_user_without_a_profile_gets_nulls(test_client, make_user, login):
    with test_client.application.app_context():
        make_user()
    login()

    user = test_client.get(STATUS_URL).get_json()["user"]

    assert user["email"] == "ada@example.com"
    assert user["name"] is None
    assert user["surname"] is None
    assert user["affiliation"] is None
    assert user["orcid"] is None


def test_no_cache_keeps_the_answer(test_client):
    response = test_client.get(STATUS_URL)

    assert response.headers["Cache-Control"] == "no-store"
