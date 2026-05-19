"""Port parsing helpers."""

from __future__ import annotations

from .exceptions import PortParseError

MIN_PORT = 1
MAX_PORT = 65535


def parse_ports(value: str) -> list[int]:
    """Parse comma-separated ports and ranges into a sorted unique list."""
    if not value or not value.strip():
        raise PortParseError("Port degeri bos olamaz.")

    ports: set[int] = set()
    for chunk in value.split(","):
        part = chunk.strip()
        if not part:
            continue

        if "-" in part:
            start_text, end_text = part.split("-", 1)
            start = _parse_port(start_text)
            end = _parse_port(end_text)
            if start > end:
                raise PortParseError(f"Gecersiz port araligi: {part}")
            ports.update(range(start, end + 1))
        else:
            ports.add(_parse_port(part))

    if not ports:
        raise PortParseError("Taranacak port bulunamadi.")
    return sorted(ports)


def _parse_port(value: str) -> int:
    value = value.strip()
    if not value.isdigit():
        raise PortParseError(f"Gecersiz port: {value}")

    port = int(value)
    if port < MIN_PORT or port > MAX_PORT:
        raise PortParseError(f"Port 1-65535 arasinda olmali: {port}")
    return port
