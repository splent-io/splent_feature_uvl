"""Signal handlers for splent_feature_uvl."""

from splent_framework.signals.signal_utils import connect_signal


@connect_signal("hubfile-created", "splent_feature_uvl")
def enqueue_uvl_transformation(sender, hubfile_id, path, **kwargs):
    """When a UVL model joins a dataset, transform it into the export
    formats, once the transaction that stored it commits: the task reads the
    row and its content, and a rollback leaves nothing to transform."""
    from splent_io.splent_feature_hubfile.artifacts import type_of
    from splent_io.splent_feature_hubfile.tasks import run_task

    from splent_io.splent_feature_uvl.artifact import UVL_TYPE
    from splent_io.splent_feature_uvl.services import TRANSFORM_TASK

    if type_of(sender) != UVL_TYPE:
        return
    run_task(TRANSFORM_TASK, hubfile_id=hubfile_id, after_commit=True, timeout=5)
