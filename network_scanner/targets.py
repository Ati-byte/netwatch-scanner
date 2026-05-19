"""Target parsing helpers."""

from __future__ import annotations

import ipaddress

from .exceptions import TargetParseError


def parse_targets(value: str) -> list[str]:
    """Parse IP, CIDR, range, and comma-separated target expressions."""
    if not value or not value.strip():
        raise TargetParseError("Hedef degeri bos olamaz.")

    targets: list[str] = []
    seen: set[str] = set()

    for chunk in value.split(","):
        part = chunk.strip()
        if not part:
            continue

        parsed = _parse_target_part(part)
        for target in parsed:
            if target not in seen:
                seen.add(target)
                targets.append(target)

    if not targets:
        raise TargetParseError("Taranacak hedef bulunamadi.")
    return targets


def _parse_target_part(value: str) -> list[str]:
    if "/" in value:
        try:
            network = ipaddress.ip_network(value, strict=False)
        except ValueError as exc:
            raise TargetParseError(f"Gecersiz CIDR hedefi: {value}") from exc
        return [str(ip) for ip in network.hosts()] or [str(network.network_address)]

    if "-" in value:
        return _parse_ip_range(value)

    try:
        return [str(ipaddress.ip_address(value))]
    except ValueError as exc:
        raise TargetParseError(f"Gecersiz IP adresi: {value}") from exc


def _parse_ip_range(value: str) -> list[str]:
    start_text, end_text = value.split("-", 1)
    try:
        start = ipaddress.ip_address(start_text.strip())
        end = ipaddress.ip_address(end_text.strip())
    except ValueError as exc:
        raise TargetParseError(f"Gecersiz IP araligi: {value}") from exc

    if start.version != end.version:
        raise TargetParseError(f"IP araligi ayni IP surumunu kullanmali: {value}")
    if int(start) > int(end):
        raise TargetParseError(f"Gecersiz IP araligi: {value}")

    return [str(ipaddress.ip_address(ip)) for ip in range(int(start), int(end) + 1)]
