import logging

from flask import (
    current_app,
    jsonify,
    render_template,
    request,
    send_file,
)
from flask_login import current_user
from splent_framework.services.service_locator import service_proxy

from splent_io.splent_feature_auth.decorators import login_required
from splent_io.splent_feature_dataset import sign_in_links
from splent_io.splent_feature_dataset.fair_metadata import site_publisher
from splent_io.splent_feature_dataset.forms import DataSetForm
from splent_io.splent_feature_hubfile.storage import StorageService
from splent_io.splent_feature_uvl import latex, uvl_bp
from splent_io.splent_feature_uvl.config import import_hosts
from splent_io.splent_feature_uvl.remote_import import (
    RemoteImportError,
    import_remote_uvl,
)

logger = logging.getLogger(__name__)

flamapy_service = service_proxy("FlamapyService")
hubfile_service = service_proxy("HubfileService")
# Who may read a dataset, and so its files and what is derived from them
# (DS-2).
dataset_access = service_proxy("DatasetAccessPolicy")


# ── The bridge with flamapyIDE (ide.py) ──────────────────────────────────────


@uvl_bp.route("/api/v1/auth/status", methods=["GET"])
def auth_status():
    """Who is signed in, asked by flamapyIDE before it saves a model here.

    The IDE calls it from its own site with the user's cookies (ide.py). A
    visitor gets a 401 with the pages where they can sign in, the same ones
    dataset's upload names. A signed-in user gets who they are, with the
    name, the affiliation and the ORCID their profile holds, or null for
    what the product's profile does not keep. The contract is version
    2.12's (CO-1).
    """
    if not current_user.is_authenticated:
        payload = {
            "authenticated": False,
            "message": (
                "You need to sign in before saving a model from flamapyIDE to "
                f"{site_publisher().name}."
            ),
            **sign_in_links(),
        }
        return _private_json(payload, 401)

    profile = getattr(current_user, "profile", None)
    get_orcid = getattr(profile, "get_orcid", None)
    return _private_json(
        {
            "authenticated": True,
            "user": {
                "id": current_user.id,
                "email": current_user.email,
                "name": getattr(profile, "name", None),
                "surname": getattr(profile, "surname", None),
                "affiliation": getattr(profile, "affiliation", None),
                "orcid": get_orcid() if get_orcid else None,
            },
        },
        200,
    )


def _private_json(payload: dict, status: int):
    """The answer depends on the session, so no cache keeps it."""
    response = jsonify(payload)
    response.status_code = status
    response.headers["Cache-Control"] = "no-store"
    return response


@uvl_bp.route("/dataset/import", methods=["GET", "POST"])
@uvl_bp.route("/dataset/import/", methods=["GET", "POST"])
@login_required
def import_dataset():
    """flamapyIDE's way in: /dataset/import?import=<url of a model>.

    A GET names the model and asks to confirm, and fetches nothing. The POST
    of that confirmation, with the form's CSRF token (the framework's, for
    every POST), fetches it through the safe fetch and opens dataset's
    upload form with it staged (remote_import.py). Without an address the
    GET is the upload form, as version 2.12 had it.
    """
    form = DataSetForm()
    if request.method == "GET":
        import_url = (request.args.get("import") or "").strip()
        if not import_url:
            return render_template(
                "dataset/create_and_edit_dataset.html",
                form=form,
                preloaded_temp_files=[],
            )
        return render_template(
            "uvl/import.html",
            import_url=import_url,
            allowed_hosts=import_hosts(
                current_app.config.get("UVL_IMPORT_ALLOWED_HOSTS")
            ),
        )

    import_url = (request.form.get("import") or "").strip()
    try:
        upload_id, imported = import_remote_uvl(import_url, current_user)
    except RemoteImportError as exc:
        logger.warning("[UVL IMPORT] %s refused: %s", import_url, exc)
        return _upload_form(form, import_error=str(exc)), 400
    except Exception as exc:
        logger.exception("[UVL IMPORT] Unexpected error importing %s", import_url)
        return (
            _upload_form(
                form, import_error=f"Unexpected error importing dataset: {exc}"
            ),
            400,
        )
    return _upload_form(form, preloaded=[imported], upload_id=upload_id)


def _upload_form(form, preloaded=(), upload_id=None, import_error=None):
    """dataset's upload form, with what the import staged, or why not."""
    return render_template(
        "dataset/create_and_edit_dataset.html",
        form=form,
        preloaded_temp_files=list(preloaded),
        upload_id=upload_id,
        import_error=import_error,
    )


# ── The formats derived from a model (formats.py) ────────────────────────────


@uvl_bp.route("/flamapy/valid/<int:file_id>", methods=["GET"])
def valid(file_id):
    return jsonify({"success": True, "file_id": file_id})


def _send_transformed_file(file_id, subdirectory):
    # Read by whoever may read the dataset, as the UVL itself, and a 404
    # for anyone else: dataset's access policy (DS-2). Version 2.12 served
    # these to anyone.
    dataset_access.readable_or_404(hubfile_service.get_or_404(file_id).dataset)

    response = flamapy_service.send_transformed_file(file_id, subdirectory)
    if response is None:
        return jsonify({"error": "Transformed file not found"}), 404
    return response


@uvl_bp.route("/flamapy/to_glencoe/<int:file_id>", methods=["GET"])
def to_glencoe(file_id):
    return _send_transformed_file(file_id, "glencoe")


@uvl_bp.route("/flamapy/to_cnf/<int:file_id>", methods=["GET"])
def to_cnf(file_id):
    return _send_transformed_file(file_id, "dimacs")


@uvl_bp.route("/flamapy/to_splot/<int:file_id>", methods=["GET"])
def to_splot(file_id):
    return _send_transformed_file(file_id, "splot")


# ── LaTeX (latex.py) ─────────────────────────────────────────────────────────


def _readable_model(file_id):
    """The model ``file_id`` and its text, for whoever may read its
    dataset, a 404 for anyone else."""
    hubfile = hubfile_service.get_or_404(file_id)
    dataset_access.readable_or_404(hubfile.dataset)
    try:
        # The repaired copy when the model has one: LaTeX is made from a
        # model today's parser reads.
        return hubfile, StorageService().read_readable_text(hubfile)[0]
    except Exception as e:
        current_app.logger.error(f"Error reading UVL file {file_id}: {e}")
        return hubfile, None


@uvl_bp.route("/hubfile/to_latex/<int:file_id>", methods=["GET"])
def to_latex_content(file_id):
    """The LaTeX of a model as JSON, for the view dialog."""
    hubfile, uvl_content = _readable_model(file_id)
    if uvl_content is None:
        return jsonify({"error": "Could not read file"}), 500

    return jsonify(
        {
            "content": latex.latex_content(uvl_content),
            "filename": latex.renamed(hubfile.name, ".tex"),
        }
    ), 200


@uvl_bp.route("/hubfile/to_latex_zip/<int:file_id>", methods=["GET"])
def to_latex_zip(file_id):
    """The LaTeX of a model and the uvlhighlight package, as a ZIP."""
    hubfile, uvl_content = _readable_model(file_id)
    include_document = request.args.get("include_document", "false").lower() == "true"
    if uvl_content is None:
        return jsonify({"error": "Could not read file"}), 500
    # Without the package the .tex does not compile: say so rather than
    # hand over a ZIP that looks complete.
    if not latex.has_package():
        current_app.logger.error(
            "uvlhighlight is missing from %s", latex.UVLHIGHLIGHT_DIR
        )
        return jsonify({"error": "The uvlhighlight package is missing"}), 500

    content = latex.latex_content(uvl_content, include_document=include_document)
    return send_file(
        latex.latex_zip(latex.renamed(hubfile.name, ".tex"), content),
        as_attachment=True,
        download_name=latex.renamed(hubfile.name, ".zip"),
        mimetype="application/zip",
    )
