"""A UVL model as LaTeX, for the workbench's "Export to LaTeX".

The .tex lists the model with uvlhighlight, José Miguel Horcas' LaTeX
package for UVL (LPPL-1.3c), which the ZIP carries so the .tex compiles. It
ships with this feature, with its LICENSE.txt, and is copied into the ZIP
whole.
"""

import zipfile
from io import BytesIO
from pathlib import Path

UVLHIGHLIGHT_DIR = (
    Path(__file__).resolve().parent / "assets" / "vendor" / "uvlhighlight"
)


def latex_content(uvl_content: str, include_document: bool = False) -> str:
    """The model in a uvlhighlight listing, as a fragment to paste into a
    document, or with ``include_document`` as the document's body."""
    latex = r"\usepackage{uvlhighlight}" + "\n\n"

    if include_document:
        latex += r"\begin{document}" + "\n\n"

    latex += r"\begin{lstlisting}[language=UVL]" + "\n"
    latex += uvl_content
    if not uvl_content.endswith("\n"):
        latex += "\n"
    latex += r"\end{lstlisting}" + "\n"

    if include_document:
        latex += "\n" + r"\end{document}" + "\n"

    return latex


def renamed(name: str, extension: str) -> str:
    """model.uvl as model.tex or model.zip, whatever the case of its
    extension; a name without one gets it."""
    path = Path(name)
    return f"{path.stem if path.suffix else path.name}{extension}"


def has_package() -> bool:
    """Whether uvlhighlight is there to go in the ZIP. Without it the .tex
    does not compile, so the export says so rather than hand over a ZIP
    that looks complete."""
    return (UVLHIGHLIGHT_DIR / "uvlhighlight.sty").is_file()


def latex_zip(tex_name: str, latex: str) -> BytesIO:
    """The .tex and the uvlhighlight package, under uvlhighlight/ in it."""
    buffer = BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as zip_file:
        zip_file.writestr(tex_name, latex)
        for file in sorted(UVLHIGHLIGHT_DIR.rglob("*")):
            if file.is_file():
                arcname = file.relative_to(UVLHIGHLIGHT_DIR.parent)
                zip_file.writestr(arcname.as_posix(), file.read_bytes())
    buffer.seek(0)
    return buffer
