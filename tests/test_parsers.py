from __future__ import annotations

import unittest

from network_scanner.exceptions import PortParseError, TargetParseError
from network_scanner.ports import parse_ports
from network_scanner.targets import parse_targets


class PortParserTests(unittest.TestCase):
    def test_parses_single_ports_ranges_and_deduplicates(self) -> None:
        self.assertEqual(parse_ports("80, 22, 80, 100-102"), [22, 80, 100, 101, 102])

    def test_rejects_invalid_port_values(self) -> None:
        for value in ("0", "65536", "abc", "10-1"):
            with self.subTest(value=value), self.assertRaises(PortParseError):
                parse_ports(value)


class TargetParserTests(unittest.TestCase):
    def test_parses_ip_cidr_range_and_deduplicates(self) -> None:
        targets = parse_targets("127.0.0.1, 127.0.0.0/30, 127.0.0.2-127.0.0.3")
        self.assertEqual(targets, ["127.0.0.1", "127.0.0.2", "127.0.0.3"])

    def test_rejects_invalid_targets(self) -> None:
        for value in ("not-an-ip", "10.0.0.5-10.0.0.1", "10.0.0.1-::1"):
            with self.subTest(value=value), self.assertRaises(TargetParseError):
                parse_targets(value)


if __name__ == "__main__":
    unittest.main()
