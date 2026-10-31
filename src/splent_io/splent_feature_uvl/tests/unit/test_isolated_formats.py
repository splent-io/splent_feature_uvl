"""The derived formats are written in a child process with a time and a
memory limit; a model too big for it makes none and takes nothing down."""

import os

from splent_io.splent_feature_uvl import tasks

PIZZA = "features\n    Pizza\n        mandatory\n            Dough\n        optional\n            Cheese\n"


def test_every_format_is_written_from_one_reading(tmp_path):
    source = tmp_path / "pizza.uvl"
    source.write_text(PIZZA)

    outcome = tasks.write_formats(
        str(source), str(tmp_path), ["glencoe", "splot", "dimacs"]
    )

    assert outcome == {"glencoe": None, "splot": None, "dimacs": None}
    for fmt in outcome:
        assert os.path.getsize(tmp_path / fmt) > 0


def test_a_model_that_cannot_be_read_is_reported_for_every_format(tmp_path):
    source = tmp_path / "broken.uvl"
    source.write_text("features\n    ((((\n")

    outcome = tasks.write_formats(str(source), str(tmp_path), ["glencoe", "splot"])

    assert set(outcome) == {"glencoe", "splot"}
    assert all("could not be read" in error for error in outcome.values())
