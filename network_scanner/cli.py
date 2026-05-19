"""Argparse-powered command-line interface."""

from __future__ import annotations

import argparse
import sys

from rich.console import Console

from . import __version__
from .exceptions import ScannerError
from .exporters import export_results
from .output import print_header, print_results, run_with_spinner
from .ports import parse_ports
from .scanner import NetworkScanner
from .targets import parse_targets

console = Console(stderr=True)


def positive_int(value: str) -> int:
    parsed = int(value)
    if parsed < 1:
        raise argparse.ArgumentTypeError("value must be greater than 0")
    return parsed


def positive_float(value: str) -> float:
    parsed = float(value)
    if parsed <= 0:
        raise argparse.ArgumentTypeError("value must be greater than 0")
    return parsed


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="netwatch-scanner",
        description="Modern, threaded TCP network scanner with optional banner grabbing.",
    )
    parser.add_argument(
        "-t",
        "--targets",
        required=True,
        help=(
            "Target IP, CIDR, range, or comma list. "
            "Example: 192.168.1.10, 192.168.1.0/24"
        ),
    )
    parser.add_argument(
        "-p",
        "--ports",
        default="1-1024",
        help="Port, range, or comma list. Example: 22,80,443 or 1-1000",
    )
    parser.add_argument(
        "-w",
        "--workers",
        type=positive_int,
        default=100,
        help="Number of worker threads. Default: 100",
    )
    parser.add_argument(
        "--timeout",
        type=positive_float,
        default=1.0,
        help="Socket timeout in seconds. Default: 1.0",
    )
    parser.add_argument(
        "-b",
        "--banner",
        action="store_true",
        help="Enable lightweight banner grabbing for open ports.",
    )
    parser.add_argument(
        "-f",
        "--format",
        choices=("table", "json", "csv"),
        default="table",
        help="Output format. Default: table",
    )
    parser.add_argument(
        "-o",
        "--output",
        help="Write JSON or CSV output to a file. Example: results.json",
    )
    parser.add_argument(
        "--no-color",
        action="store_true",
        help="Disable colored terminal output.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.output and args.format == "table":
        parser.error("--output requires --format json or --format csv")

    try:
        targets = parse_targets(args.targets)
        ports = parse_ports(args.ports)

        scanner = NetworkScanner(
            targets=targets,
            ports=ports,
            timeout=args.timeout,
            workers=args.workers,
            banner=args.banner,
        )

        color_system = None if args.no_color else "auto"
        output_console = Console(color_system=color_system)

        print_header(len(targets), len(ports), scanner.workers, args.banner, output_console)
        results, elapsed = run_with_spinner("Scanning targets...", scanner.scan, output_console)
        print_results(results, elapsed, args.format, output_console)

        if args.output:
            export_results(results, args.output, args.format)
            output_console.print(f"[green]Saved results:[/green] {args.output}")

        return 0
    except ScannerError as exc:
        console.print(f"[bold red]Input error:[/bold red] {exc}")
        return 2
    except KeyboardInterrupt:
        console.print("\n[yellow]Scan interrupted by user.[/yellow]")
        return 130
    except Exception as exc:
        console.print(f"[bold red]Unexpected error:[/bold red] {exc}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
