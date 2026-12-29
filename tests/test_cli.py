from typer.testing import CliRunner

import agrat.cli as cli
from agrat.application import RuntimeStatus

runner = CliRunner()


def test_status_command_reports_foundation_limits() -> None:
    result = runner.invoke(cli.app, ["status"])

    assert result.exit_code == 0
    assert "FOUNDATION" in result.output
    assert result.output.count("not implemented") == 3
    assert "no device access" in result.output


def test_status_command_reflects_runtime_capabilities(monkeypatch) -> None:
    monkeypatch.setattr(
        cli,
        "get_runtime_status",
        lambda: RuntimeStatus(
            implementation_ready=True,
            case_storage_available=True,
            evidence_acquisition_available=True,
        ),
    )

    result = runner.invoke(cli.app, ["status"])

    assert result.exit_code == 0
    assert result.output.count("available") == 3
    assert "not implemented" not in result.output


def test_version_command_returns_package_version() -> None:
    result = runner.invoke(cli.app, ["version"])

    assert result.exit_code == 0
    from importlib.metadata import version as distribution_version

    assert result.output.strip() == distribution_version("agrat-bat-mahlat")


def test_help_is_available_without_running_commands() -> None:
    result = runner.invoke(cli.app, ["--help"])

    assert result.exit_code == 0
    assert "status" in result.output
    assert "version" in result.output
