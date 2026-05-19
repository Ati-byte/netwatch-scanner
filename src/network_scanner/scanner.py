"""Threaded TCP scanner and banner grabber."""

from __future__ import annotations

import socket
import ssl
from collections.abc import Iterable
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from itertools import product
from threading import Lock


@dataclass(frozen=True)
class ScanResult:
    """Single open-port scan result."""

    host: str
    port: int
    service: str
    banner: str | None = None


class NetworkScanner:
    """Fast TCP connect scanner with optional banner grabbing."""

    def __init__(
        self,
        targets: Iterable[str],
        ports: Iterable[int],
        timeout: float = 1.0,
        workers: int = 100,
        banner: bool = False,
    ) -> None:
        self.targets = list(targets)
        self.ports = list(ports)
        self.timeout = timeout
        self.workers = max(1, workers)
        self.banner = banner

    def scan(self) -> list[ScanResult]:
        """Scan all target/port pairs and return open ports."""
        jobs = product(self.targets, self.ports)
        jobs_lock = Lock()
        results_lock = Lock()
        results: list[ScanResult] = []

        def worker() -> None:
            while True:
                with jobs_lock:
                    try:
                        host, port = next(jobs)
                    except StopIteration:
                        return

                result = self._scan_port(host, port)
                if result:
                    with results_lock:
                        results.append(result)

        with ThreadPoolExecutor(max_workers=self.workers) as executor:
            futures = [executor.submit(worker) for _ in range(self.workers)]
            for future in futures:
                future.result()

        return sorted(results, key=lambda item: (item.host, item.port))

    def _scan_port(self, host: str, port: int) -> ScanResult | None:
        try:
            with socket.create_connection((host, port), timeout=self.timeout) as sock:
                sock.settimeout(self.timeout)
                service = _service_name(port)
                banner = self._grab_banner(sock, host, port) if self.banner else None
                return ScanResult(host=host, port=port, service=service, banner=banner)
        except (OSError, TimeoutError):
            return None

    def _grab_banner(self, sock: socket.socket, host: str, port: int) -> str | None:
        try:
            if port in {80, 8080, 8000, 8888}:
                sock.sendall(_http_probe(host))
            elif port == 443:
                return self._grab_tls_banner(host, port)
            else:
                sock.sendall(b"\r\n")

            data = sock.recv(1024)
            return _clean_banner(data)
        except (OSError, ssl.SSLError, TimeoutError):
            return None

    def _grab_tls_banner(self, host: str, port: int) -> str | None:
        context = ssl.create_default_context()
        context.check_hostname = False
        context.verify_mode = ssl.CERT_NONE

        try:
            with (
                socket.create_connection((host, port), timeout=self.timeout) as raw_sock,
                context.wrap_socket(raw_sock, server_hostname=host) as tls_sock,
            ):
                tls_sock.settimeout(self.timeout)
                tls_sock.sendall(_http_probe(host))
                return _clean_banner(tls_sock.recv(1024))
        except (OSError, ssl.SSLError, TimeoutError):
            return None


def _service_name(port: int) -> str:
    try:
        return socket.getservbyport(port, "tcp")
    except OSError:
        return "unknown"


def _http_probe(host: str) -> bytes:
    return f"HEAD / HTTP/1.1\r\nHost: {host}\r\nConnection: close\r\n\r\n".encode()


def _clean_banner(data: bytes) -> str | None:
    if not data:
        return None
    text = data.decode("utf-8", errors="replace")
    return " ".join(text.replace("\r", " ").replace("\n", " ").split())[:220] or None
