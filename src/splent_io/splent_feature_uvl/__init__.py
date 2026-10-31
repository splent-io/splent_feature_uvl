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
    """What the search narrows by and carries (the framework's search
    registry, which explore and the search feature read): the number of UVL
    models of a dataset, and the feature model of each file."""
    from splent_framework.search import (
        RANGE,
        integer,
        register_search_facet,
        register_search_field,
    )

    from splent_io.splent_feature_uvl.facets import feature_model_of, models_in

    register_search_field("dataset", "number_of_models", integer(), value=models_in)
    register_search_field(
        "hubfile", "feature_model_id", integer(), value=feature_model_of
    )
    register_search_facet(
        "models",
        _l("Number of models"),
        field="number_of_models",
        kind=RANGE,
        sources=("dataset",),
        group=_l("Size and structure"),
        order=120,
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
