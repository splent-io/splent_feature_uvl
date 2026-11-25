"""Template hooks for splent_feature_uvl.

What a UVL model adds to hubfile's file workbench, in the room hubfile
leaves there for the domain features (its hooks.py), so hubfile shows any
file and knows nothing of UVL:

- hubfile.workbench.panel(kind): a hub of UVL models browses models, and its
  workbench remembers the panels it collapsed under UVL_WORKBENCH_STORAGE,
- hubfile.workbench.file_view(hubfile): how a UVL model is shown, in the
  editor's uvl mode under the UVL logo,
- hubfile.workbench.export_items and file_urls: the derived formats the hub
  makes (Glencoe, DIMACS, SPLOT) and the LaTeX of the model,
- hubfile.workbench.actions: "Export to LaTeX" and "Open with Flamapy IDE",
- hubfile.workbench.dialogs: the two dialogs of the LaTeX export,
- hubfile.workbench.scripts: the uvl mode of CodeMirror, its colours and the
  script of the LaTeX export,
- hubfile.workbench.content(hubfile): the IDE address of the open model.

What dataset's pages call a dataset's files (dataset.files.nouns): models,
on a hub of UVL models, as the workbench does: "3 models" on the dataset
page, the count of its UVL models.

And on dataset's upload form (dataset.form.scripts), this feature's bundle,
which checks the syntax of a model as it is dropped in hubfile's zone,
before the server checks it again.
"""

from flask import current_app, render_template, url_for
from markupsafe import Markup

from splent_framework.hooks.template_hooks import register_template_hook
from splent_framework.managers.security_headers_manager import csp_nonce


def _is_uvl(hubfile) -> bool:
    from splent_io.splent_feature_hubfile.artifacts import type_of

    from splent_io.splent_feature_uvl.artifact import UVL_TYPE

    return hubfile is not None and type_of(hubfile) == UVL_TYPE


def workbench_panel(kind):
    """What hubfile's workbench and upload zone call the files of a hub
    whose one type is the UVL model (``kind``, None when it takes several):
    models, and the panel's state under <UVL_WORKBENCH_STORAGE>.panel.*, the
    prefix a hub sets to keep the keys its visitors' browsers already hold."""
    from splent_io.splent_feature_uvl.config import DEFAULT_WORKBENCH_STORAGE
    from splent_io.splent_feature_uvl.artifact import UVL_TYPE

    if kind is None or kind.name != UVL_TYPE:
        return {}
    return {
        "noun": "model",
        "nouns": "models",
        "storage": current_app.config.get("UVL_WORKBENCH_STORAGE")
        or DEFAULT_WORKBENCH_STORAGE,
        "example": "models/feature.uvl",
    }


def dataset_nouns():
    """The words of workbench_panel for dataset's pages, on a hub whose one
    type is the UVL model: {"noun": "model", "nouns": "models"}."""
    from splent_io.splent_feature_hubfile.artifacts import artifact_types

    kinds = artifact_types()
    panel = workbench_panel(kinds[0] if len(kinds) == 1 else None)
    return {key: panel[key] for key in ("noun", "nouns") if key in panel}


def file_view(hubfile):
    if not _is_uvl(hubfile):
        return {}
    return {
        "mode": "uvl",
        "label": "UVL",
        "logo": url_for("uvl.assets", subfolder="vendor", filename="uvl/uvl_logo.svg"),
    }


def export_items(selected_file):
    from splent_io.splent_feature_uvl.formats import LABELS, enabled

    return render_template(
        "hooks/uvl_export_items.html",
        formats=[(fmt, LABELS[fmt]) for fmt in enabled()],
    )


#: The route of each derived format.
FORMAT_ENDPOINTS = {
    "glencoe": "uvl.to_glencoe",
    "dimacs": "uvl.to_cnf",
    "splot": "uvl.to_splot",
}


def file_urls(hubfile):
    from splent_io.splent_feature_uvl.formats import enabled

    if not _is_uvl(hubfile):
        return {}
    urls = {
        fmt: url_for(FORMAT_ENDPOINTS[fmt], file_id=hubfile.id) for fmt in enabled()
    }
    urls["latex"] = url_for("uvl.to_latex_content", file_id=hubfile.id)
    urls["latex_zip"] = url_for("uvl.to_latex_zip", file_id=hubfile.id)
    return urls


def latex_button(selected_file):
    return render_template("hooks/uvl_latex_button.html", shown=_is_uvl(selected_file))


def ide_link(selected_file):
    from splent_io.splent_feature_uvl.ide import ide_url

    if not current_app.config.get("FLAMAPY_IDE_URL"):
        return ""
    url = ide_url(selected_file) if _is_uvl(selected_file) else ""
    return render_template("hooks/uvl_ide_link.html", url=url)


def dialogs(selected_file):
    return render_template("hooks/uvl_latex_dialogs.html")


def workbench_scripts(dataset):
    return render_template("hooks/uvl_workbench_scripts.html")


def workbench_content(hubfile):
    from splent_io.splent_feature_uvl.ide import ide_url

    if not _is_uvl(hubfile):
        return {}
    url = ide_url(hubfile)
    return {"ide_url": url} if url else {}


def form_scripts():
    src = url_for("uvl.assets", subfolder="dist", filename="uvl.bundle.js")
    return Markup('<script src="{}" nonce="{}"></script>').format(src, csp_nonce())


register_template_hook("hubfile.workbench.panel", workbench_panel)
register_template_hook("hubfile.workbench.file_view", file_view)
register_template_hook("hubfile.workbench.export_items", export_items)
register_template_hook("hubfile.workbench.file_urls", file_urls)
register_template_hook("hubfile.workbench.actions", latex_button, order=10)
register_template_hook("hubfile.workbench.actions", ide_link, order=20)
register_template_hook("hubfile.workbench.dialogs", dialogs)
register_template_hook("hubfile.workbench.scripts", workbench_scripts)
register_template_hook("hubfile.workbench.content", workbench_content)
register_template_hook("dataset.form.scripts", form_scripts)
register_template_hook("dataset.files.nouns", dataset_nouns)
