"""What a UVL model adds to hubfile's file workbench: the uvl mode and the
UVL logo, the derived formats, the LaTeX export and the IDE link, and none
of them on a file that is not a model; and a hub of models browses models."""

import re
from urllib.parse import unquote

from splent_framework.db import db

MODEL = "features\n    Pizza\n        optional\n            Cheese\n"


def _dataset(test_client, make_user, make_dataset, make_hubfile, notes=None):
    """A published dataset with a model, and the text file ``notes`` when
    one is given."""
    from splent_io.splent_feature_hubfile.services import HubfileService

    with test_client.application.app_context():
        dataset = make_dataset(make_user())
        model = make_hubfile(dataset, name="pizza.uvl", content=MODEL)
        ids = {"model": model.id}
        if notes is not None:
            notes.write_text("not a model")
            ids["notes"] = (
                HubfileService()
                .store_file(dataset.id, str(notes), artifact_type="file")
                .id
            )
            db.session.commit()
        return ids


def test_a_model_opens_in_the_uvl_mode_under_the_uvl_logo(
    test_client, make_user, make_dataset, make_hubfile
):
    ids = _dataset(test_client, make_user, make_dataset, make_hubfile)

    body = test_client.get("/doi/10.1234/test1/").data.decode()
    logo = re.search(r'id="workbench-file-logo"[^>]*src="([^"]+)"', body)

    assert logo and logo.group(1).startswith("/uvl/vendor/uvl/uvl_logo.svg")
    assert test_client.get(logo.group(1)).status_code == 200
    assert '"mode": "uvl"' in body
    assert 'CodeMirror.defineSimpleMode("uvl"' in body
    assert f'"latex": "/hubfile/to_latex/{ids["model"]}"' in body


def test_the_workbench_offers_the_formats_the_latex_and_the_ide(
    test_client, make_user, make_dataset, make_hubfile
):
    ids = _dataset(test_client, make_user, make_dataset, make_hubfile)

    body = test_client.get("/doi/10.1234/test1/").data.decode()
    content = test_client.get(f"/hubfiles/{ids['model']}/workbench-content").get_json()

    for fmt in ("glencoe", "dimacs", "splot"):
        assert f'data-export="{fmt}"' in body
    assert f'"splot": "/flamapy/to_splot/{ids["model"]}"' in body
    assert 'id="workbench-export-latex"' in body
    for dialog in ("latexExportModal", "latexViewModal"):
        start = body.index(f'id="{dialog}"')
        assert 'class="btn-close"' in body[start : start + 600]
    assert 'id="workbench-ide-link"' in body and 'data-workbench-href="ide_url"' in body
    assert content["ide_url"].startswith("https://ide.flamapy.org/?import=")
    # The model's public raw URL, percent-encoded into the IDE's query.
    assert unquote(content["ide_url"]).endswith(
        f"/hubfiles/raw/{ids['model']}/pizza.uvl"
    )


def test_a_file_that_is_not_a_model_gets_none_of_it(
    test_client, make_user, make_dataset, make_hubfile, monkeypatch, tmp_path
):
    monkeypatch.setitem(
        test_client.application.config, "HUBFILE_FILE_EXTENSIONS", ["*"]
    )
    ids = _dataset(
        test_client, make_user, make_dataset, make_hubfile, notes=tmp_path / "notes.txt"
    )

    body = test_client.get("/doi/10.1234/test1/files/notes.txt").data.decode()
    content = test_client.get(f"/hubfiles/{ids['notes']}/workbench-content").get_json()

    assert "ide_url" not in content
    # Opened on the text file, the LaTeX button and the IDE link start
    # hidden; the model beside it still has its links.
    button = re.search(r'<button[^>]*id="workbench-export-latex"', body).group(0)
    link = re.search(r'<a[^>]*id="workbench-ide-link"[^>]*>', body, re.S).group(0)
    assert "d-none" in button and "d-none" in link
    assert f'"latex": "/hubfile/to_latex/{ids["model"]}"' in body
    assert f'"latex": "/hubfile/to_latex/{ids["notes"]}"' not in body


def test_a_hub_of_models_browses_models(test_client, monkeypatch):
    """hubfile's workbench and upload zone call the files of a hub whose
    one type is the UVL model models, and keep the panels' state under
    UVL_WORKBENCH_STORAGE; a hub of any other files keeps hubfile's words
    (hubfile.workbench.panel)."""
    from splent_io.splent_feature_hubfile import artifacts

    from splent_io.splent_feature_uvl.hooks import workbench_panel

    monkeypatch.setitem(
        test_client.application.config, "UVL_WORKBENCH_STORAGE", "uvl.wb"
    )
    with test_client.application.app_context():
        panel = workbench_panel(artifacts.get_type("uvl"))
        assert (panel["noun"], panel["nouns"]) == ("model", "models")
        assert panel["storage"] == "uvl.wb"
        assert panel["example"].endswith(".uvl")
        assert workbench_panel(artifacts.get_type("file")) == {}
        assert workbench_panel(None) == {}


def test_dataset_counts_the_models_of_a_hub_of_models(
    test_client, make_user, make_dataset, make_hubfile, monkeypatch
):
    """dataset's page counts a dataset's files in the words uvl gives it
    (dataset.files.nouns); a hub that takes other files too keeps
    dataset's."""
    from splent_io.splent_feature_uvl.hooks import dataset_nouns

    _dataset(test_client, make_user, make_dataset, make_hubfile)

    with test_client.application.app_context():
        assert dataset_nouns() == {"noun": "model", "nouns": "models"}
        with monkeypatch.context() as patch:
            patch.setitem(
                test_client.application.config, "HUBFILE_FILE_EXTENSIONS", ["*"]
            )
            assert dataset_nouns() == {}
    body = test_client.get("/doi/10.1234/test1/").data.decode()

    if "dataset_files_nouns" in test_client.application.jinja_env.globals:
        assert "<li>1 model</li>" in body


def test_the_workbench_of_a_model_speaks_of_models(
    test_client, make_user, make_dataset, make_hubfile, monkeypatch
):
    monkeypatch.setitem(
        test_client.application.config, "UVL_WORKBENCH_STORAGE", "uvl.wb"
    )
    _dataset(test_client, make_user, make_dataset, make_hubfile)

    body = test_client.get("/doi/10.1234/test1/").data.decode()

    for words in ("Models</h2>", "Go to model", "Open a model", "No models match."):
        assert words in body
    assert '"panelStorage": "uvl.wb"' in body


def test_a_hub_keeps_the_panels_under_the_prefix_it_sets(
    test_client, make_user, make_dataset, make_hubfile, monkeypatch
):
    """A hub whose visitors' browsers hold the panels under another prefix
    sets UVL_WORKBENCH_STORAGE, and the workbench reads and writes there."""
    from splent_io.splent_feature_hubfile import artifacts

    from splent_io.splent_feature_uvl.hooks import workbench_panel

    monkeypatch.setitem(
        test_client.application.config, "UVL_WORKBENCH_STORAGE", "acmehub.wb"
    )
    _dataset(test_client, make_user, make_dataset, make_hubfile)

    with test_client.application.app_context():
        assert workbench_panel(artifacts.get_type("uvl"))["storage"] == "acmehub.wb"
    body = test_client.get("/doi/10.1234/test1/").data.decode()
    assert '"panelStorage": "acmehub.wb"' in body


def test_without_an_ide_there_is_no_ide_link(
    test_client, make_user, make_dataset, make_hubfile, monkeypatch
):
    monkeypatch.setitem(test_client.application.config, "FLAMAPY_IDE_URL", "")
    ids = _dataset(test_client, make_user, make_dataset, make_hubfile)

    body = test_client.get("/doi/10.1234/test1/").data.decode()
    content = test_client.get(f"/hubfiles/{ids['model']}/workbench-content").get_json()

    assert 'id="workbench-ide-link"' not in body
    assert "ide_url" not in content


def test_the_upload_form_checks_a_model_in_the_browser(test_client, make_user, login):
    """This feature's bundle registers the check in hubfile's zone, after
    hubfile's own bundle (dataset.form.scripts)."""
    with test_client.application.app_context():
        make_user()
    login()

    body = test_client.get("/datasets/upload").data.decode()

    assert '<script src="/uvl/dist/uvl.bundle.js' in body
    assert body.index("/hubfile/dist/hubfile.bundle.js") < body.index(
        "/uvl/dist/uvl.bundle.js"
    )
