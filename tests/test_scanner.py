from __future__ import annotations

import socketserver
import threading
import unittest
from contextlib import suppress

from network_scanner.scanner import NetworkScanner, _clean_banner


def find_unused_local_port() -> int:
    import socket

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


class BannerHandler(socketserver.BaseRequestHandler):
    def handle(self) -> None:
        self.request.settimeout(1)
        with suppress(OSError):
            self.request.recv(1024)
        self.request.sendall(b"Test Service 1.0\r\nReady\r\n")


class ScannerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        socketserver.ThreadingTCPServer.allow_reuse_address = True
        cls.server = socketserver.ThreadingTCPServer(("127.0.0.1", 0), BannerHandler)
        cls.server.daemon_threads = True
        cls.port = cls.server.server_address[1]
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls) -> None:
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=2)

    def test_detects_open_port(self) -> None:
        scanner = NetworkScanner(["127.0.0.1"], [self.port], timeout=0.5, workers=4)
        results = scanner.scan()

        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].host, "127.0.0.1")
        self.assertEqual(results[0].port, self.port)

    def test_grabs_banner_from_open_port(self) -> None:
        scanner = NetworkScanner(["127.0.0.1"], [self.port], timeout=0.5, workers=4, banner=True)
        results = scanner.scan()

        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].banner, "Test Service 1.0 Ready")

    def test_ignores_closed_port(self) -> None:
        closed_port = find_unused_local_port()
        scanner = NetworkScanner(["127.0.0.1"], [closed_port], timeout=0.1, workers=2)
        self.assertEqual(scanner.scan(), [])

    def test_clean_banner_normalizes_text(self) -> None:
        self.assertEqual(_clean_banner(b"hello\r\nworld\n"), "hello world")
        self.assertIsNone(_clean_banner(b""))


if __name__ == "__main__":
    unittest.main()
