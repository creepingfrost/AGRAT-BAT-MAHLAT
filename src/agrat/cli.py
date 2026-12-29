"""Command-line entry point. Commands are thin adapters over application services."""

import typer
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from agrat.application import get_runtime_status

app = typer.Typer(
    name="agrat",
    help="AGRAT – BAT MAHLAT | Local digital-forensics research foundation.",
    no_args_is_help=True,
    add_completion=False,
)
console = Console()


def _capability_label(available: bool) -> str:
    """Render a capability flag consistently in the status command."""

    return "available" if available else "not implemented"


@app.command()
def status() -> None:
    """Display the current implementation capabilities."""

    runtime_status = get_runtime_status()
    details = Table.grid(padding=(0, 2))
    details.add_column(style="bold")
    details.add_column()
    details.add_row("Version", runtime_status.version)
    details.add_row("Phase", runtime_status.phase)
    details.add_row(
        "Implementation",
        _capability_label(runtime_status.implementation_ready),
    )
    details.add_row(
        "Case storage",
        _capability_label(runtime_status.case_storage_available),
    )
    details.add_row(
        "Evidence acquisition",
        _capability_label(runtime_status.evidence_acquisition_available),
    )
    console.print(
        Panel(
            details,
            title=f"[bold cyan]{runtime_status.application}[/bold cyan]",
            subtitle="Foundation build · no device access · no case data",
            border_style="blue",
        )
    )


@app.command()
def version() -> None:
    """Print the application version."""

    console.print(get_runtime_status().version)
