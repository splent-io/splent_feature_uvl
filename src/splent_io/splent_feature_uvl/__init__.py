import importlib
import logging

from flask_babel import lazy_gettext as _l
from splent_framework.blueprints.base_blueprint import create_blueprint
from splent_framework.refinement import refine_model
from splent_framework.services.service_locator import register_service

from splent_io.splent_feature_uvl.models import HubfileFeatureModelMixin
from splent_io.splent_feature_uvl.services import (
    FeatureModelService,
    FlamapyService,
)

logger = logging.getLogger(__name__)

uvl_bp = create_blueprint(__name__)


def init_feature(app):
    from splent_io.splent_feature_uvl.artifact import register_uvl_type
    from splent_io.splent_feature_uvl.ide import open_to_flamapy_ide

    register_service(app, "FeatureModelService", FeatureModelService)
    register_service(app, "FlamapyService", FlamapyService)
    # The framework applies the declared extension before this runs
    # ([tool.splent.refinement.extends]); calling it again is a no-op that
    # keeps the column where nothing reads the declaration (a script that
    # builds the app by hand).
    refine_model("Hubfile", HubfileFeatureModelMixin)
    # The UVL model, a file type of the hub, with its check, its feature
    # model and its derived formats (artifact.py).
    register_uvl_type(app.config)
    open_to_flamapy_ide(app)
    # The IDE link of a model, for templates, as flamapy exposed it.
    app.add_template_global(FlamapyService.ide_url, name="ide_url")
    _register_facets()
    _register_dashboard()


def _register_facets():
    """What explore's page can narrow by: the number of UVL models of a
    dataset, and the feature model of each file. explore is optional, and
    a release of it older than its facet registry leaves them out."""
    try:
        explore = importlib.import_module("splent_io.splent_feature_explore.facets")
    except ImportError:
        return
    from splent_io.splent_feature_uvl.facets import (
        feature_model_of,
        models_in,
    )

    register_facet = explore.register_facet
    register_facet(
        "models",
        _l("Number of models"),
        field="number_of_models",
        dataset_value=models_in,
        order=20,
    )
    register_facet(
        "feature_model",
        None,
        field="feature_model_id",
        hubfile_value=feature_model_of,
    )


def _register_dashboard():
    """The feature models in statistics' dashboard: how many, how many a
    dataset holds, and the datasets with the most. statistics is optional,
    and a release of it older than its slots (0.5.0) counted them itself,
    through FeatureModelService."""
    try:
        slots = importlib.import_module("splent_io.splent_feature_statistics.slots")
    except ImportError:
        return
    from splent_io.splent_feature_uvl import dashboard

    dashboard.register(slots)


def inject_context_vars(app):
    return {}
