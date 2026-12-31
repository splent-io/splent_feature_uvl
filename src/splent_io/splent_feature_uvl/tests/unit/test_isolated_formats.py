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


# R with A {Price 5} mandatory and B {Price 4} optional: one configuration
# (R, A), since 5 + 4 is not below 6. Without its constraint, two.
PRICED = (
    "features\n    R\n        mandatory\n            A {Price 5}\n"
    "        optional\n            B {Price 4}\n"
    "constraints\n    A.Price + B.Price < 6\n"
)


def test_a_model_above_the_boolean_level_gets_no_boolean_formats(tmp_path):
    source = tmp_path / "priced.uvl"
    source.write_text(PRICED)

    outcome = tasks.write_formats(
        str(source), str(tmp_path), ["dimacs", "glencoe", "splot"]
    )

    for fmt in ("dimacs", "glencoe", "splot"):
        assert "above the Boolean level" in outcome[fmt]
        assert not (tmp_path / fmt).exists()


def test_logical_constraints_keep_the_boolean_formats(tmp_path):
    source = tmp_path / "pizza.uvl"
    source.write_text(PIZZA + "constraints\n    Cheese => Dough\n    !Cheese | Dough\n")

    outcome = tasks.write_formats(str(source), str(tmp_path), ["dimacs", "splot"])

    assert outcome == {"dimacs": None, "splot": None}


def test_an_error_without_a_message_is_still_an_error(tmp_path, monkeypatch):
    # A writer past the memory limit raises MemoryError(), whose message is
    # empty: taken for a success, the missing file was then copied.
    source = tmp_path / "pizza.uvl"
    source.write_text(PIZZA)

    def out_of_memory(fm, path):
        raise MemoryError()

    monkeypatch.setitem(tasks.WRITERS, "dimacs", out_of_memory)

    outcome = tasks.write_formats(str(source), str(tmp_path), ["dimacs", "splot"])

    assert outcome == {"dimacs": "MemoryError", "splot": None}
