"""Tests for the AgentShield CLI."""

from typer.testing import CliRunner

from agentshield import __version__
from agentshield.cli import app

runner = CliRunner()


def test_version_flag_prints_version() -> None:
    result = runner.invoke(app, ["--version"])
    assert result.exit_code == 0
    assert f"agentshield {__version__}" in result.output


def test_version_command_prints_version() -> None:
    result = runner.invoke(app, ["version"])
    assert result.exit_code == 0
    assert f"agentshield {__version__}" in result.output
