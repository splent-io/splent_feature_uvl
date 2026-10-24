"""
CLI commands contributed by splent_feature_uvl.

These commands are auto-discovered by the framework and exposed in the
SPLENT CLI under the ``feature:uvl`` group.

Usage::

    splent feature:uvl hello
"""

import click


@click.command("hello")
def hello():
    """An example command. Replace it with your own."""
    click.echo("  Hello from splent_feature_uvl!")


cli_commands = [hello]
