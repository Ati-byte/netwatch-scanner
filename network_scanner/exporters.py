"""Result exporters for machine-readable scan output."""

from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Literal

from .scanner import ScanResult

OutputFormat = Literal["table", "json", "csv"]


def export_results(results: list[ScanResult], path: str, output_format: OutputFormat) -> None:
    """Write scan results to disk in JSON or CSV format."""
    destination = Path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)

    if output_format == "json":
        _write_json(results, destination)
        return
    if output_format == "csv":
        _write_csv(results, destination)
        return

    raise ValueError(f"Unsupported export format: {output_format}")


def _write_json(results: list[ScanResult], destination: Path) -> None:
    payload = [
        {
            "host": result.host,
            "port": result.port,
            "service": result.service,
            "banner": result.banner,
        }
        for result in results
    ]
    destination.write_text(json.dumps(payload, indent=2, sort_keys=True), encoding="utf-8")


def _write_csv(results: list[ScanResult], destination: Path) -> None:
    with destination.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["host", "port", "service", "banner"])
        writer.writeheader()
        for result in results:
            writer.writerow(
                {
                    "host": result.host,
                    "port": result.port,
                    "service": result.service,
                    "banner": result.banner or "",
                }
            )
