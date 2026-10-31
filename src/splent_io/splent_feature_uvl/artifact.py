"""The UVL model, a file type of the hub.

hubfile keeps a registry of the file types a hub takes (its artifacts.py).
This feature registers the UVL model there as "uvl" and fills in what the
type is (register_uvl_type):

- what it takes: the extensions UVL_EXTENSIONS names, whatever their case,
  files of up to UVL_MAX_SIZE, in the uvl folder of a dataset's archive;
- its check, always on (UV-2): the syntax of every model that comes in,
  wherever from, flamapy's parser (FlamapyService.validate_on_ingest);
- what happens as a model joins a dataset: its feature model
  (FeatureModelService.attach_feature_model), and as it leaves one that
  stays, a file removed from a draft: the feature model goes with it
  (detach_feature_model);
- what is derived from each model: the formats of formats.py.

And what dataset says of the files of the type: their media type and the
specification they conform to, in a dataset's FAIR metadata, and the names
of the type and its formats in the download menus.

is_uvl answers, for every place that asks, whether a file is a UVL model.
"""

import os

from flask import has_app_context

#: The name of the UVL model in hubfile's registry of file types.
UVL_TYPE = "uvl"

#: Its extension when there is no app to read UVL_EXTENSIONS from.
UVL_EXTENSION = ".uvl"

#: The specification a UVL model conforms to, and its media type, which a
#: dataset's FAIR metadata names.
UVL_SPEC = "https://universal-variability-language.github.io/"
UVL_MEDIA_TYPE = "text/plain"


def is_uvl(name) -> bool:
    """Whether ``name`` (a file name or a path) is a UVL model: one of the
    extensions UVL_EXTENSIONS names, whatever their case.

    They used to ask with endswith(".uvl") each, some lowering the name
    first and some not, so a model called Model.UVL passed one check and
    was skipped by the next (DL-4, UV-2).
    """
    if not isinstance(name, str):
        return False
    base = os.path.basename(name)
    from splent_io.splent_feature_hubfile import artifacts

    kind = artifacts.get_type(UVL_TYPE)
    if kind is not None and has_app_context():
        return kind.takes(base)
    return base.lower().endswith(UVL_EXTENSION)


def register_uvl_type(config=None) -> None:
    """Register the uvl type in hubfile's registry, with its check, its
    handler and the derived formats ``config`` (the app's) keeps, and tell
    dataset what its files are. The registries keep each of them once,
    however many apps a process builds."""
    from splent_io.splent_feature_dataset import downloads, fair_metadata
    from splent_io.splent_feature_hubfile import artifacts

    from splent_io.splent_feature_uvl import formats
    from splent_io.splent_feature_uvl.services import (
        FeatureModelService,
        FlamapyService,
    )

    artifacts.register_artifact_type(
        UVL_TYPE,
        "UVL model",
        extensions="UVL_EXTENSIONS",
        max_size="UVL_MAX_SIZE",
        folder="uvl",
        noun="UVL files",
    )
    artifacts.register_ingest_validator(UVL_TYPE, FlamapyService.validate_on_ingest)
    artifacts.register_ingest_handler(
        UVL_TYPE, FeatureModelService.attach_feature_model
    )
    # hubfile 0.8.0 and later: a file taken out of a dataset that stays.
    register_removal = getattr(artifacts, "register_removal_handler", None)
    if register_removal is not None:
        register_removal(UVL_TYPE, FeatureModelService.detach_feature_model)
    formats.register(config)

    fair_metadata.register_format(UVL_TYPE, UVL_MEDIA_TYPE, UVL_SPEC)
    downloads.register_format_label("uvl", "UVL")
    for fmt, label in formats.LABELS.items():
        downloads.register_format_label(fmt, label)
    # dataset 0.16.0 and later: a line under each name in the download menus.
    describe = getattr(downloads, "register_format_description", None)
    if describe is not None:
        for fmt, text in formats.DESCRIPTIONS.items():
            describe(fmt, text)
