"""Functional tests for splent_feature_uvl: the export routes and what
it adds to the file workbench."""

VALID_UVL = "features\n    Pizza\n        optional\n            Cheese\n"


def _file(test_client, make_user, make_dataset, make_hubfile, doi="10.1234/test1"):
    with test_client.application.app_context():
        dataset = make_dataset(make_user(), doi=doi)
        return make_hubfile(dataset, name="pizza.uvl", content=VALID_UVL).id


def test_valid_endpoint_returns_success(test_client):
    response = test_client.get("/flamapy/valid/1")
    assert response.get_json() == {"success": True, "file_id": 1}


def test_to_glencoe_returns_404_for_an_unknown_file(test_client):
    assert test_client.get("/flamapy/to_glencoe/999").status_code == 404


def test_exports_of_a_published_file(
    test_client, make_user, make_dataset, make_hubfile
):
    file_id = _file(test_client, make_user, make_dataset, make_hubfile)

    glencoe = test_client.get(f"/flamapy/to_glencoe/{file_id}")
    cnf = test_client.get(f"/flamapy/to_cnf/{file_id}")
    splot = test_client.get(f"/flamapy/to_splot/{file_id}")

    assert glencoe.status_code == 200 and b"Pizza" in glencoe.data
    assert "pizza.json" in glencoe.headers["Content-Disposition"]
    assert cnf.status_code == 200 and b"p cnf" in cnf.data
    assert (
        splot.status_code == 200
        and "pizza.splx" in splot.headers["Content-Disposition"]
    )


def test_exports_of_a_local_file_are_for_its_owner(
    test_client, make_user, make_dataset, make_hubfile, login
):
    file_id = _file(test_client, make_user, make_dataset, make_hubfile, doi=None)

    # Not there for anyone else, so the id says nothing (DS-2).
    assert test_client.get(f"/flamapy/to_cnf/{file_id}").status_code == 404
    login()
    assert test_client.get(f"/flamapy/to_cnf/{file_id}").status_code == 200


def test_the_workbench_offers_the_formats_and_the_ide(
    test_client, make_user, make_dataset, make_hubfile
):
    file_id = _file(test_client, make_user, make_dataset, make_hubfile)

    body = test_client.get("/doi/10.1234/test1/").data.decode()
    content = test_client.get(f"/hubfiles/{file_id}/workbench-content").get_json()

    for fmt in ("glencoe", "dimacs", "splot"):
        assert f'data-export="{fmt}"' in body
    assert f'"splot": "/flamapy/to_splot/{file_id}"' in body
    assert 'id="workbench-ide-link"' in body and 'data-workbench-href="ide_url"' in body
    assert content["ide_url"].startswith("https://ide.flamapy.org/?import=")


def test_the_download_menus_say_what_each_format_is(test_client):
    # UXA-30: a line under each format's name, that it is a conversion of
    # the UVL and what for.
    from splent_io.splent_feature_dataset import downloads

    with test_client.application.app_context():
        described = {
            name: downloads.format_description(name)
            for name in ("uvl", "glencoe", "dimacs", "splot")
        }

    assert described["uvl"] == "The models as they were uploaded"
    for name in ("glencoe", "dimacs", "splot"):
        assert described[name].startswith("Converted from the UVL")
