from typer.testing import CliRunner

from agrat.cli import app

runner = CliRunner()


def test_status_command_reports_foundation_limits() -> None:
    result = runner.invoke(app, ["status"])

    assert result.exit_code == 0
    assert "FOUNDATION" in result.output
    assert "not implemented" in result.output
    assert "no device access" in result.output


def test_version_command_returns_package_version() -> None:
    result = runner.invoke(app, ["version"])

    assert result.exit_code == 0
    from importlib.metadata import version as distribution_version

    assert result.output.strip() == distribution_version("agrat-bat-mahlat")


def test_help_is_available_without_running_commands() -> None:
    result = runner.invoke(app, ["--help"])

    assert result.exit_code == 0
    assert "status" in result.output
    assert "version" in result.output
