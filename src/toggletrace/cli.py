"""CLI for toggletrace."""

from importlib.metadata import PackageNotFoundError
from importlib.metadata import version as get_version

import typer
from typer import Typer

from toggletrace import __version__

app: Typer = typer.Typer(
    name="toggletrace",
    help="Trace and audit feature toggles across your codebase.",
    add_completion=True,
    no_args_is_help=True,
)


def _version_callback(value: bool) -> None:
    if value:
        try:
            pkg_version = get_version("toggletrace")
        except PackageNotFoundError:  # pragma: no cover
            pkg_version = __version__  # pragma: no cover
        typer.echo(pkg_version)
        raise typer.Exit()


@app.callback(invoke_without_command=True)
def main(
    ctx: typer.Context,
    version: bool = typer.Option(
        None,
        "--version",
        "-V",
        help="Show version and exit.",
        callback=_version_callback,
        is_eager=True,
    ),
) -> None:
    """toggletrace CLI root."""
    # When no subcommand and no --version, Typer shows help due to no_args_is_help=True.
    # This callback exists to wire --version as eager option.
    if ctx.invoked_subcommand is None and not version:  # pragma: no cover
        # Show help when called with no args (Typer does this, but explicit for mypy)
        pass  # pragma: no cover


if __name__ == "__main__":  # pragma: no cover
    app()  # pragma: no cover
