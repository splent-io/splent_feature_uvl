"""CLI commands contributed by splent_feature_uvl (uvlhub's rosemary
formats:generate and formats:pending).

Exposed under the ``feature:uvl`` group::

    splent feature:uvl generate [--force] [--dataset ID]
    splent feature:uvl pending [--dataset ID]

The transformations run in this process, one after the other: a background
thread would die with the command.
"""

import click
from flask import current_app

from splent_framework.services.service_locator import service_proxy

flamapy_service = service_proxy("FlamapyService")


@click.command("generate")
@click.option(
    "--force",
    is_flag=True,
    help="Regenerate every format even if it already exists on disk.",
)
@click.option(
    "--dataset",
    "dataset_id",
    type=int,
    default=None,
    help="Only process the hubfiles of this dataset id.",
)
@click.option(
    "--timeout",
    default=120,
    show_default=True,
    type=int,
    help="Timeout (in seconds) for each transform task.",
)
def generate(force, dataset_id, timeout):
    """Generate the missing download formats (Glencoe, DIMACS, SPLOT) of the UVL models."""
    current_app.config["HUBFILE_TASKS_MODE"] = "sync"
    scope = f"dataset {dataset_id}" if dataset_id is not None else "all datasets"
    summary = flamapy_service.enqueue_missing_format_transforms(
        dataset_id=dataset_id, force=force, timeout=timeout
    )

    if summary["total"] == 0:
        click.echo(click.style("No hubfiles found for the given scope.", fg="yellow"))
        return

    click.echo(
        click.style(f"🔎 Checked {summary['total']} hubfiles ({scope}).", fg="cyan")
    )
    for hubfile_id, pending in summary["enqueued"]:
        click.echo(
            click.style(
                f"📤 Hubfile {hubfile_id} transformed (missing: {', '.join(pending)})",
                fg="cyan",
            )
        )
    for hubfile_id in summary["missing_source"]:
        click.echo(
            click.style(
                f"⚠️  Hubfile {hubfile_id} skipped — no UVL file on disk.", fg="yellow"
            )
        )
    for hubfile_id, error in summary["failed"]:
        click.echo(
            click.style(
                f"❌ Hubfile {hubfile_id} could not be transformed: {error}", fg="red"
            )
        )

    click.echo("")
    click.echo(
        click.style(f"🎉 Transformed {len(summary['enqueued'])} hubfiles.", fg="green")
    )
    if summary["up_to_date"]:
        click.echo(
            click.style(
                f"   {summary['up_to_date']} hubfiles already had every format.",
                fg="green",
            )
        )


@click.command("pending")
@click.option(
    "--dataset",
    "dataset_id",
    type=int,
    default=None,
    help="Only check the hubfiles of this dataset id.",
)
def pending(dataset_id):
    """Show how many hubfiles are missing at least one download format."""
    result = flamapy_service.count_hubfiles_missing_formats(dataset_id=dataset_id)

    if result["pending"] == 0:
        click.echo(
            click.style("✅ Every hubfile has all its download formats.", fg="green")
        )
    else:
        click.echo(
            click.style(
                f"⌛ {result['pending']} hubfiles are missing at least one download format.",
                fg="yellow",
            )
        )
    if result["missing_source"]:
        click.echo(
            click.style(
                f"⚠️  {result['missing_source']} hubfiles have no UVL file on disk.",
                fg="yellow",
            )
        )


cli_commands = [generate, pending]
