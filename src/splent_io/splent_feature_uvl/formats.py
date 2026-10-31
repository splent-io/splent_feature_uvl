"""The download formats derived from a UVL model.

Each model is transformed into them when it joins a dataset
(tasks.transform_hubfile), and hubfile's storage keeps them under the
model's key::

    datasets/<dataset_id>/derived/<hubfile_id>/glencoe   model.json
    datasets/<dataset_id>/derived/<hubfile_id>/dimacs    model.cnf
    datasets/<dataset_id>/derived/<hubfile_id>/splot     model.splx

They are registered as derived formats of the uvl type in hubfile's registry
(register), so a dataset's archive carries them as uvlhub did, in a folder
per format that mirrors the folders of the models (glencoe/<sub>/model.json),
and storage-migrate takes along the ones the layout of hubfile 0.4 kept
beside each model.

UVL_DERIVED_FORMATS says which of them the hub makes: the ones it leaves out
are neither made, nor archived, nor offered.
"""

from flask import current_app, has_app_context

from splent_io.splent_feature_hubfile.storage import StorageService

from splent_io.splent_feature_uvl.artifact import UVL_TYPE

#: The file type they derive from.
SOURCE_TYPE = UVL_TYPE

# format name -> file extension of the derived artifact, in uvlhub's order
DERIVED_FORMATS = {
    "glencoe": ".json",
    "dimacs": ".cnf",
    "splot": ".splx",
}

#: How the workbench's export menu names each one.
LABELS = {"glencoe": "Glencoe", "dimacs": "DIMACS", "splot": "SPLOT"}

#: What the download menus say of each format, under its name.
DESCRIPTIONS = {
    "uvl": "The models as they were uploaded",
    "glencoe": "Converted from the UVL, for the Glencoe online editor",
    "dimacs": "Converted from the UVL to CNF, for SAT solvers",
    "splot": "Converted from the UVL, for SPLOT and FeatureIDE",
}


def enabled(config=None) -> list[str]:
    """The formats UVL_DERIVED_FORMATS keeps, in uvlhub's order: all of them
    when it names none, or outside an app."""
    if config is None:
        config = current_app.config if has_app_context() else {}
    chosen = config.get("UVL_DERIVED_FORMATS")
    if chosen is None:
        return list(DERIVED_FORMATS)
    if isinstance(chosen, str):
        chosen = chosen.split(",")
    wanted = {str(name).strip().lower() for name in chosen}
    return [fmt for fmt in DERIVED_FORMATS if fmt in wanted]


def register(config=None) -> None:
    """Register the formats the hub makes in hubfile's registry."""
    from splent_io.splent_feature_hubfile import artifacts

    for fmt in enabled(config):
        artifacts.register_derived_format(fmt, DERIVED_FORMATS[fmt], SOURCE_TYPE)


def missing_derived_formats(hubfile, storage=None) -> list[str]:
    """Which of the formats the hub makes are not there yet for this model."""
    storage = storage or StorageService()
    return [
        fmt
        for fmt in enabled()
        if not storage.has_derived(hubfile, fmt, DERIVED_FORMATS[fmt])
    ]
