"""Command-line entry point for AGRAT."""

from __future__ import annotations

import json

import typer
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from agrat.application import get_case_service, get_runtime_status
from agrat.domain import CaseStatus
from agrat.storage import default_database_path

app = typer.Typer(
    name="agrat",
    help="AGRAT – BAT MAHLAT | Local-first digital-forensics test beta.",
    no_args_is_help=True,
    add_completion=False,
)
case_app = typer.Typer(help="Manage local test-case metadata.", no_args_is_help=True)
app.add_typer(case_app, name="case")
console = Console()


@app.command()
def status() -> None:
    """Display implemented and unavailable capabilities."""

    runtime = get_runtime_status()
    table = Table.grid(padding=(0, 2))
    table.add_column(style="bold")
    table.add_column()
    table.add_row("Version", runtime.version)
    table.add_row("Phase", runtime.phase)
    table.add_row(
        "Application core",
        "available" if runtime.implementation_ready else "not implemented",
    )
    table.add_row(
        "Local case storage",
        "available" if runtime.case_storage_available else "not implemented",
    )
    table.add_row(
        "Evidence acquisition",
        "available" if runtime.evidence_acquisition_available else "not implemented",
    )
    console.print(
        Panel(
            table,
            title=f"[bold cyan]{runtime.application}[/bold cyan]",
            subtitle="TEST BETA · no device access · synthetic data only",
            border_style="blue",
        )
    )


@app.command()
def version() -> None:
    """Print the application version."""

    console.print(get_runtime_status().version)


@case_app.command("db-path")
def case_database_path() -> None:
    """Print the location of the local test-beta database."""

    console.print(str(default_database_path()))


@case_app.command("create")
def create_case(
    title: str = typer.Option(..., prompt=True, help="Short case title."),
    purpose: str = typer.Option(..., prompt=True, help="Purpose of the test case."),
    authorization_basis: str = typer.Option(
        ..., prompt=True, help="Declared authorization basis."
    ),
    authorization_reference: str = typer.Option(
        ..., prompt=True, help="Reference to the authorization record."
    ),
    authorization_scope: str = typer.Option(
        ..., prompt=True, help="Exact scope declared for this test."
    ),
    authorized_by: str = typer.Option(
        ..., prompt=True, help="Person or role declaring authorization."
    ),
    responsible_analyst: str = typer.Option(
        ..., prompt=True, help="Responsible analyst."
    ),
) -> None:
    """Create a local metadata-only case."""

    record = get_case_service().create(
        title=title,
        purpose=purpose,
        authorization_basis=authorization_basis,
        authorization_reference=authorization_reference,
        authorization_scope=authorization_scope,
        authorized_by=authorized_by,
        responsible_analyst=responsible_analyst,
    )
    console.print(f"[green]Case created:[/green] {record.case_uuid}")


@case_app.command("list")
def list_cases() -> None:
    """List local cases."""

    records = get_case_service().list_cases()
    if not records:
        console.print("No cases found.")
        return
    table = Table(title="Local cases")
    table.add_column("UUID", style="cyan")
    table.add_column("Title")
    table.add_column("Status")
    table.add_column("Created (UTC)")
    for record in records:
        table.add_row(
            record["case_uuid"],
            record["title"],
            record["status"],
            record["created_at"],
        )
    console.print(table)


@case_app.command("show")
def show_case(case_uuid: str) -> None:
    """Show all metadata for one case."""

    record = get_case_service().get(case_uuid)
    console.print_json(json.dumps(record, ensure_ascii=False, indent=2))


@case_app.command("set-status")
def set_case_status(
    case_uuid: str,
    status: CaseStatus = typer.Argument(...),
) -> None:
    """Apply a permitted case lifecycle transition."""

    get_case_service().set_status(case_uuid, status)
    console.print(f"[green]Case status updated:[/green] {status.value}")


if __name__ == "__main__":
    app()
