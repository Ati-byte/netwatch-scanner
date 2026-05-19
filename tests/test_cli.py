from __future__ import annotations

import unittest

from network_scanner.cli import build_parser, main


class CliTests(unittest.TestCase):
    def test_parser_accepts_valid_arguments(self) -> None:
        args = build_parser().parse_args(
            ["-t", "127.0.0.1", "-p", "80", "-w", "5", "--timeout", "0.2", "--format", "json"]
        )
        self.assertEqual(args.targets, "127.0.0.1")
        self.assertEqual(args.ports, "80")
        self.assertEqual(args.workers, 5)
        self.assertEqual(args.timeout, 0.2)
        self.assertEqual(args.format, "json")

    def test_parser_rejects_non_positive_workers(self) -> None:
        with self.assertRaises(SystemExit):
            build_parser().parse_args(["-t", "127.0.0.1", "-w", "0"])

    def test_main_returns_input_error_for_bad_target(self) -> None:
        self.assertEqual(main(["-t", "bad-target", "-p", "80"]), 2)

    def test_output_requires_machine_readable_format(self) -> None:
        with self.assertRaises(SystemExit):
            main(["-t", "127.0.0.1", "-p", "80", "--output", "results.txt"])


if __name__ == "__main__":
    unittest.main()
