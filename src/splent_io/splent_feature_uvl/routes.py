from flask import render_template
from splent_io.splent_feature_uvl import uvl_bp


@uvl_bp.route("/uvl", methods=["GET"])
def index():
    return render_template("uvl/index.html")
