"""The configuration of the UVL layer: the flamapyIDE sites, which reach
the hub with the user's cookies, so only exact origins count, and the
declarations product:validate and the framework check values against."""

import tomllib
from pathlib import Path

from flask import Flask
from splent_framework.params.schema import parse_schema

from splent_io import splent_feature_uvl
from splent_io.splent_feature_uvl.config import import_hosts, inject_config
from splent_io.splent_feature_uvl.ide import ide_origins, open_to_flamapy_ide

EVIL = "https://evil.example"
PYPROJECT = Path(splent_feature_uvl.__file__).resolve().parents[3] / "pyproject.toml"


def _splent():
    return tomllib.loads(PYPROJECT.read_text())["tool"]["splent"]


def test_the_defaults(monkeypatch):
    for key in ("FLAMAPY_IDE_ORIGINS", "UVL_IMPORT_ALLOWED_HOSTS", "UVL_MAX_SIZE"):
        monkeypatch.delenv(key, raising=False)
    app = Flask(__name__)

    inject_config(app)

    assert ide_origins(app.config["FLAMAPY_IDE_ORIGINS"]) == ["https://ide.flamapy.org"]
    assert app.config["FLAMAPY_IDE_URL"] == "https://ide.flamapy.org"
    assert app.config["UVL_EXTENSIONS"] == [".uvl"]
    assert app.config["UVL_MAX_SIZE"] == 10 * 1024 * 1024
    assert app.config["UVL_DERIVED_FORMATS"] == ["glencoe", "dimacs", "splot"]
    assert app.config["UVL_IMPORT_ALLOWED_HOSTS"] == [
        "ide.flamapy.org",
        "raw.githubusercontent.com",
    ]
    assert app.config["UVL_IMPORT_MAX_SIZE"] == 10 * 1024 * 1024
    assert app.config["UVL_IMPORT_TIMEOUT"] == 15


def test_a_comma_separated_value_lists_each_origin(monkeypatch):
    monkeypatch.setenv(
        "FLAMAPY_IDE_ORIGINS", "https://ide.flamapy.org, http://localhost:3000/"
    )
    app = Flask(__name__)

    inject_config(app)

    assert ide_origins(app.config["FLAMAPY_IDE_ORIGINS"]) == [
        "https://ide.flamapy.org",
        "http://localhost:3000",
    ]


def test_wildcards_and_patterns_are_left_out():
    assert ide_origins("*, https://*.flamapy.org, .*, ide.flamapy.org") == []
    assert ide_origins(["*", "https://ide.flamapy.org/"]) == ["https://ide.flamapy.org"]


def test_the_import_hosts_are_lower_case_without_a_trailing_dot():
    assert import_hosts("IDE.flamapy.org., raw.githubusercontent.com") == [
        "ide.flamapy.org",
        "raw.githubusercontent.com",
    ]
    assert import_hosts(["models.example.org"]) == ["models.example.org"]


def _bare_app(origins) -> Flask:
    app = Flask(__name__)
    app.config["FLAMAPY_IDE_ORIGINS"] = origins

    @app.get("/api/v1/auth/status")
    def status():
        return {}

    open_to_flamapy_ide(app)
    return app


def test_a_wildcard_opens_the_routes_to_no_site():
    client = _bare_app("*").test_client()

    response = client.get("/api/v1/auth/status", headers={"Origin": EVIL})

    assert "Access-Control-Allow-Origin" not in response.headers
    assert "Access-Control-Allow-Credentials" not in response.headers


def test_a_listed_origin_is_echoed_never_starred():
    client = _bare_app(["*", "https://ide.flamapy.org"]).test_client()

    listed = client.get(
        "/api/v1/auth/status", headers={"Origin": "https://ide.flamapy.org"}
    )
    other = client.get("/api/v1/auth/status", headers={"Origin": EVIL})

    assert listed.headers["Access-Control-Allow-Origin"] == "https://ide.flamapy.org"
    assert listed.headers["Access-Control-Allow-Credentials"] == "true"
    assert "Access-Control-Allow-Origin" not in other.headers


def test_every_key_of_the_configuration_has_a_schema():
    splent = _splent()

    assert set(splent["config"]) == set(splent["config_schema"])


def test_the_schema_reads_and_takes_the_defaults():
    splent = _splent()

    declared = parse_schema(
        "splent_feature_uvl", splent["config_schema"], splent["config"]
    )

    assert declared.errors == []
    for key, param in declared.params.items():
        param.convert(param.default)  # the default passes its own schema
    origins = declared.get("FLAMAPY_IDE_ORIGINS")
    assert origins.convert(["https://ide.flamapy.org", "http://localhost:3000/"])
    for refused in ("*", "https://*.flamapy.org", "ide.flamapy.org"):
        try:
            origins.convert([refused])
        except ValueError:
            continue
        raise AssertionError(f"{refused} passed as an origin")


def test_the_formats_choose_among_the_three():
    declared = parse_schema(
        "splent_feature_uvl", _splent()["config_schema"], _splent()["config"]
    )
    formats = declared.get("UVL_DERIVED_FORMATS")

    assert formats.convert(["splot"]) == ["splot"]
    try:
        formats.convert(["pdf"])
    except ValueError:
        return
    raise AssertionError("pdf passed as a derived format")


def test_the_workbench_keeps_its_panels_under_a_neutral_prefix(monkeypatch):
    monkeypatch.delenv("UVL_WORKBENCH_STORAGE", raising=False)
    app = Flask(__name__)

    inject_config(app)

    assert app.config["UVL_WORKBENCH_STORAGE"] == "uvl.wb"
    assert _splent()["config"]["UVL_WORKBENCH_STORAGE"] == "uvl.wb"


def test_a_hub_sets_the_prefix_its_visitors_browsers_already_hold(monkeypatch):
    monkeypatch.setenv("UVL_WORKBENCH_STORAGE", "acmehub.wb")
    app = Flask(__name__)

    inject_config(app)

    assert app.config["UVL_WORKBENCH_STORAGE"] == "acmehub.wb"
    storage = parse_schema(
        "splent_feature_uvl", _splent()["config_schema"], _splent()["config"]
    ).get("UVL_WORKBENCH_STORAGE")
    assert storage.convert("acmehub.wb") == "acmehub.wb"
    try:
        storage.convert("no spaces or slashes/")
    except ValueError:
        return
    raise AssertionError("a prefix with a space and a slash passed")
