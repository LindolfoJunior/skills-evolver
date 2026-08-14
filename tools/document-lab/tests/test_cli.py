from __future__ import annotations

import unittest

from document_lab.cli import build_parser


class CliTests(unittest.TestCase):
    def test_commands_are_registered(self) -> None:
        help_text = build_parser().format_help()
        for command in (
            "doctor",
            "inspect",
            "render",
            "test",
            "python",
            "test-python",
            "validate-python",
            "run",
        ):
            self.assertIn(command, help_text)
        self.assertNotIn("==SUPPRESS==", help_text)


if __name__ == "__main__":
    unittest.main()
