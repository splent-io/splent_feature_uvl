"""The repair of a name that starts with an underscore: quoted wherever it is
a name, and left alone in a string, a comment or a name already quoted."""

from splent_io.splent_feature_uvl.services import quote_underscore_names


def test_a_name_is_quoted_in_the_tree_and_in_the_constraints():
    text = (
        "features\n    _Root\n        optional\n            _A\nconstraints\n    !_A\n"
    )

    repaired, quoted = quote_underscore_names(text)

    assert repaired == (
        'features\n    "_Root"\n        optional\n            "_A"\n'
        'constraints\n    !"_A"\n'
    )
    assert quoted == 3


def test_a_name_is_quoted_before_its_attribute():
    repaired, quoted = quote_underscore_names("    _A.Price + B.Price < 6\n")

    assert repaired == '    "_A".Price + B.Price < 6\n'
    assert quoted == 1


def test_strings_comments_and_quoted_names_are_left_alone():
    text = "    A {doc '_x y'} // _comment\n" '    /* _block */ "_B"\n' "    A_b\n"

    assert quote_underscore_names(text) == (text, 0)
