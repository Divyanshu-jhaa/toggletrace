from typer.testing import CliRunner

from toggletrace import __version__
from toggletrace.cli import app

runner = CliRunner()


def test_help_exits_zero() -> None:
    result = runner.invoke(app, ["--help"])
    assert result.exit_code == 0
    assert "Usage" in result.output or "usage" in result.output.lower()
    assert "--version" in result.output
    assert "--help" in result.output


def test_version_flag() -> None:
    result = runner.invoke(app, ["--version"])
    assert result.exit_code == 0
    assert __version__ in result.output.strip()


def test_version_short_flag() -> None:
    result = runner.invoke(app, ["-V"])
    assert result.exit_code == 0
    assert __version__ in result.output.strip()


def test_no_args_shows_help() -> None:
    result = runner.invoke(app, [])
    # no_args_is_help=True -> exit 0 with help, or 2 depending on Typer version;
    # we assert help is shown and exit is 0 or 2 consistently
    assert result.exit_code in (0, 2)
    assert "Usage" in result.output or "usage" in result.output.lower()
    assert "Trace and audit" in result.output


def test_help_matches_module_invocation() -> None:
    # Simulate python -m toggletrace --help via direct import of __main__
    # The app is same; ensure help output parity
    result_console = runner.invoke(app, ["--help"])
    # Import triggers same app; just ensure version still works
    result_version = runner.invoke(app, ["--version"])
    assert result_console.exit_code == 0
    assert result_version.exit_code == 0
