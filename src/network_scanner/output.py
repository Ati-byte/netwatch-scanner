"""Terminal rendering helpers."""

from __future__ import annotations

from collections import defaultdict
from time import perf_counter

from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn, TimeElapsedColumn
from rich.table import Table

from .exporters import OutputFormat
from .scanner import ScanResult

console = Console()


def print_header(
    target_count: int,
    port_count: int,
    workers: int,
    banner: bool,
    output_console: Console = console,
) -> None:
    output_console.print(
        Panel.fit(
            (
                f"[bold cyan]NetWatch Scanner[/bold cyan]\n"
                f"[white]Targets:[/white] {target_count}  "
                f"[white]Ports:[/white] {port_count}  "
                f"[white]Threads:[/white] {workers}  "
                f"[white]Banner:[/white] {'on' if banner else 'off'}"
            ),
            border_style="cyan",
        )
    )


def run_with_spinner(description: str, callback, output_console: Console = console):
    started_at = perf_counter()
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        TimeElapsedColumn(),
        console=output_console,
        transient=True,
    ) as progress:
        progress.add_task(description=description, total=None)
        result = callback()
    return result, perf_counter() - started_at


def print_results(
    results: list[ScanResult],
    elapsed: float,
    output_format: OutputFormat = "table",
    output_console: Console = console,
) -> None:
    if output_format != "table":
        message = f"Found {len(results)} open port(s) in {elapsed:.2f}s."
        style = "green" if results else "yellow"
        output_console.print(f"[{style}]{message}[/{style}]")
        return

    if not results:
        output_console.print(f"[yellow]Acik port bulunamadi.[/yellow] [dim]({elapsed:.2f}s)[/dim]")
        return

    grouped: dict[str, list[ScanResult]] = defaultdict(list)
    for result in results:
        grouped[result.host].append(result)

    table = Table(title=f"Open Ports ({len(results)}) - {elapsed:.2f}s", show_lines=False)
    table.add_column("Host", style="bold cyan", no_wrap=True)
    table.add_column("Port", style="bold green", justify="right")
    table.add_column("Service", style="magenta")
    table.add_column("Banner", style="white", overflow="fold")

    for host in sorted(grouped):
        for item in grouped[host]:
            table.add_row(host, str(item.port), item.service, item.banner or "[dim]-[/dim]")

    output_console.print(table)
