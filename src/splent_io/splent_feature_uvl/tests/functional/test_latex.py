"""The LaTeX export of a model (/hubfile/to_latex*, the addresses of version
2.12, which CO-1 keeps)."""

import io
import zipfile

MODEL = "features\n    Pizza\n"


def _file(test_client, make_user, make_dataset, make_hubfile, doi="10.1234/test1"):
    with test_client.application.app_context():
        dataset = make_dataset(make_user(), doi=doi)
        return make_hubfile(dataset, name="model.uvl", content=MODEL).id


def test_latex_content_and_zip(test_client, make_user, make_dataset, make_hubfile):
    file_id = _file(test_client, make_user, make_dataset, make_hubfile)

    content = test_client.get(f"/hubfile/to_latex/{file_id}").get_json()
    zipped = test_client.get(f"/hubfile/to_latex_zip/{file_id}?include_document=true")

    assert content["filename"] == "model.tex"
    assert content["content"].startswith("\\usepackage{uvlhighlight}")
    assert "features\n    Pizza" in content["content"]
    assert zipped.mimetype == "application/zip"
    assert "model.zip" in zipped.headers["Content-Disposition"]
    with zipfile.ZipFile(io.BytesIO(zipped.data)) as zf:
        names = zf.namelist()
        assert "model.tex" in names
        assert "\\begin{document}" in zf.read("model.tex").decode()
        # The uvlhighlight package travels with it, with its licence.
        assert "uvlhighlight/uvlhighlight.sty" in names
        assert "uvlhighlight/LICENSE.txt" in names


def test_latex_of_a_missing_file_is_404(test_client):
    assert test_client.get("/hubfile/to_latex/999").status_code == 404
    assert test_client.get("/hubfile/to_latex_zip/999").status_code == 404


def test_the_latex_of_a_local_file_is_for_its_owner(
    test_client, make_user, make_dataset, make_hubfile, login
):
    """Not there for anyone else, so the id says nothing (DS-2)."""
    file_id = _file(test_client, make_user, make_dataset, make_hubfile, doi=None)
    urls = [f"/hubfile/to_latex/{file_id}", f"/hubfile/to_latex_zip/{file_id}"]

    assert [test_client.get(u).status_code for u in urls] == [404, 404]
    login()
    assert [test_client.get(u).status_code for u in urls] == [200, 200]


def test_the_latex_zip_says_when_uvlhighlight_is_missing(
    test_client, make_user, make_dataset, make_hubfile, tmp_path, monkeypatch
):
    # Without the package the .tex does not compile: a ZIP without it used
    # to look complete.
    from splent_io.splent_feature_uvl import latex

    file_id = _file(test_client, make_user, make_dataset, make_hubfile)
    monkeypatch.setattr(latex, "UVLHIGHLIGHT_DIR", tmp_path / "missing")

    response = test_client.get(f"/hubfile/to_latex_zip/{file_id}")

    assert response.status_code == 500
    assert "uvlhighlight" in response.get_json()["error"]
