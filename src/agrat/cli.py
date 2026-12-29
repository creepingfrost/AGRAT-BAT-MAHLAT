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


@app.command()
def status() -> None:
    """Display the current implementation capabilities."""

    status = get_runtime_status()
    details = Table.grid(padding=(0, 2))
    details.add_column(style="bold")
    details.add_column()
    details.add_row("Version", status.version)
    details.add_row("Phase", status.phase)
    details.add_row("Case storage", "not implemented")
    details.add_row("Evidence acquisition", "not implemented")
    console.print(
        Panel(
            details,
            title=f"[bold cyan]{status.application}[/bold cyan]",
            subtitle="Foundation build · no device access · no case data",
            border_style="blue",
        )
    )


@app.command()
def version() -> None:
    """Print the application version."""

    console.print(get_runtime_status().version)
