from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from network_scanner.exporters import export_results
from network_scanner.scanner import ScanResult


class ExporterTests(unittest.TestCase):
    def test_writes_json_results(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "results.json"
            export_results([ScanResult("127.0.0.1", 80, "http", "ok")], str(path), "json")

            self.assertEqual(
                json.loads(path.read_text(encoding="utf-8")),
                [{"banner": "ok", "host": "127.0.0.1", "port": 80, "service": "http"}],
            )

    def test_writes_csv_results(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "results.csv"
            export_results([ScanResult("127.0.0.1", 22, "ssh", None)], str(path), "csv")

            self.assertIn("host,port,service,banner", path.read_text(encoding="utf-8"))
            self.assertIn("127.0.0.1,22,ssh,", path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
