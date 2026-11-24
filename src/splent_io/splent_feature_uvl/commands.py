"""CLI commands contributed by splent_feature_uvl (uvlhub's rosemary
formats:generate and formats:pending).

Exposed under the ``feature:uvl`` group::

    splent feature:uvl generate [--force] [--dataset ID]
    splent feature:uvl pending [--dataset ID]
    splent feature:uvl check [--dataset ID]
    splent feature:uvl repair [--dataset ID] [--dry-run]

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


@click.command("check")
@click.option(
    "--dataset",
    "dataset_id",
    type=int,
    default=None,
    help="Only check the hubfiles of this dataset id.",
)
def check(dataset_id):
    """Run the upload check on the UVL models already stored and list those that fail it."""
    scope = f"dataset {dataset_id}" if dataset_id is not None else "all datasets"
    summary = flamapy_service.check_stored_models(dataset_id=dataset_id)

    if summary["total"] == 0:
        click.echo(click.style("No hubfiles found for the given scope.", fg="yellow"))
        return

    click.echo(
        click.style(f"🔎 Checked {summary['total']} hubfiles ({scope}).", fg="cyan")
    )
    for hubfile_id, hubfile_dataset_id, errors in summary["invalid"]:
        click.echo(
            click.style(
                f"❌ Hubfile {hubfile_id} (dataset {hubfile_dataset_id}): {errors[0]}",
                fg="red",
            )
        )
    for hubfile_id in summary["missing_source"]:
        click.echo(
            click.style(
                f"⚠️  Hubfile {hubfile_id} skipped — no UVL file on disk.", fg="yellow"
            )
        )

    click.echo("")
    if summary["invalid"]:
        click.echo(
            click.style(
                f"{len(summary['invalid'])} stored models fail the upload check.",
                fg="red",
            )
        )
    else:
        click.echo(
            click.style("✅ Every stored model passes the upload check.", fg="green")
        )


@click.command("repair")
@click.option(
    "--dataset",
    "dataset_id",
    type=int,
    default=None,
    help="Only repair the hubfiles of this dataset id.",
)
@click.option(
    "--dry-run",
    is_flag=True,
    help="List what would be repaired and change nothing.",
)
@click.option(
    "--timeout",
    default=120,
    show_default=True,
    type=int,
    help="Timeout (in seconds) for each transform task.",
)
def repair(dataset_id, dry_run, timeout):
    """Repair the stored UVL models refused for names that start with an underscore."""
    current_app.config["HUBFILE_TASKS_MODE"] = "sync"
    scope = f"dataset {dataset_id}" if dataset_id is not None else "all datasets"
    summary = flamapy_service.repair_stored_models(
        dataset_id=dataset_id, dry_run=dry_run, timeout=timeout
    )

    if summary["total"] == 0:
        click.echo(click.style("No hubfiles found for the given scope.", fg="yellow"))
        return

    click.echo(
        click.style(f"🔎 Checked {summary['total']} hubfiles ({scope}).", fg="cyan")
    )
    verb = "would get" if dry_run else "got"
    for hubfile_id, hubfile_dataset_id, quoted in summary["repaired"]:
        click.echo(
            click.style(
                f"🔧 Hubfile {hubfile_id} (dataset {hubfile_dataset_id}) {verb} a "
                f"readable copy ({quoted} names quoted).",
                fg="green",
            )
        )
    for hubfile_id, hubfile_dataset_id, errors in summary["unrepaired"]:
        click.echo(
            click.style(
                f"✋ Hubfile {hubfile_id} (dataset {hubfile_dataset_id}) needs a "
                f"curator: {errors[0]}",
                fg="yellow",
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
                f"❌ Hubfile {hubfile_id}: its formats were not made again ({error}). "
                "Run generate --force on its dataset.",
                fg="red",
            )
        )

    click.echo("")
    done = "would be repaired" if dry_run else "repaired"
    click.echo(
        click.style(
            f"{len(summary['repaired'])} models {done}, "
            f"{len(summary['unrepaired'])} need a curator, "
            f"{summary['valid']} pass the check.",
            fg="cyan",
        )
    )


cli_commands = [generate, pending, check, repair]
