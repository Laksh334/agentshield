"""Command-line interface for AgentShield, built with Typer."""

import typer

from agentshield import __version__

app = typer.Typer(
    name="agentshield",
    help="Security scanner for AI agents and MCP servers.",
    no_args_is_help=True,
)


def _version_callback(show: bool) -> None:
    """Print the version and exit when --version is passed."""
    if show:
        typer.echo(f"agentshield {__version__}")
        raise typer.Exit()


@app.callback()
def main(
    version: bool = typer.Option(
        False,
        "--version",
        "-V",
        help="Show the version and exit.",
        callback=_version_callback,
        is_eager=True,
    ),
) -> None:
    """Security scanner for AI agents and MCP servers."""


@app.command()
def version() -> None:
    """Print the AgentShield version."""
    typer.echo(f"agentshield {__version__}")
