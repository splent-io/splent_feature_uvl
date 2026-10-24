"""A UVL model as LaTeX (ported from uvlhub's hubfile unit tests)."""

import io
import zipfile

from splent_io.splent_feature_uvl import latex

MODEL = "features\n  Pizza\n    optional\n      Cheese"


def test_the_listing_follows_the_package():
    content = latex.latex_content(MODEL)

    assert content.startswith(r"\usepackage{uvlhighlight}")
    assert content.index(r"\begin{lstlisting}[language=UVL]") < content.index(MODEL)
    assert content.index(MODEL) < content.index(r"\end{lstlisting}")
    assert r"\begin{document}" not in content


def test_the_document_wraps_the_listing_when_asked():
    content = latex.latex_content(MODEL, include_document=True)

    assert content.index(r"\begin{document}") < content.index(r"\begin{lstlisting}")
    assert content.rstrip().endswith(r"\end{document}")


def test_the_model_is_kept_as_it_is():
    model = "features\n  Pizza\n    optional\n      Cheese\n      Pepperoni\n"

    content = latex.latex_content(model)
    start = content.index("[language=UVL]") + len("[language=UVL]") + 1

    assert content[start : content.index(r"\end{lstlisting}")] == model


def test_the_names_of_the_tex_and_the_zip():
    assert latex.renamed("model.uvl", ".tex") == "model.tex"
    # The extension in any case: Model.UVL kept its name, and .tex was
    # never added.
    assert latex.renamed("Model.UVL", ".tex") == "Model.tex"
    assert latex.renamed("my.uvl.model.uvl", ".zip") == "my.uvl.model.zip"
    assert latex.renamed("model", ".tex") == "model.tex"


def test_the_zip_carries_the_tex_and_the_package_with_its_licence():
    with zipfile.ZipFile(io.BytesIO(latex.latex_zip("m.tex", "x").read())) as z:
        names = z.namelist()
        assert z.testzip() is None

    assert "m.tex" in names
    assert "uvlhighlight/uvlhighlight.sty" in names
    assert "uvlhighlight/LICENSE.txt" in names


def test_uvlhighlight_ships_with_its_licence():
    assert latex.has_package()
    licence = (latex.UVLHIGHLIGHT_DIR / "LICENSE.txt").read_text()
    assert "LaTeX Project Public License" in licence
