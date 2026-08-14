from __future__ import annotations

import os
import unittest
from pathlib import Path

from document_lab.python_runner import execute_python_command, validate_python_command


class PythonRunnerTests(unittest.TestCase):
    def test_executes_python_and_captures_output(self) -> None:
        workspace = Path.cwd()
        output = Path(
            os.environ.get("DOCUMENT_LAB_OUTPUT", workspace / ".document-lab")
        ) / "runner-test"
        result = execute_python_command(
            ["python", "-c", "print('document-lab-ok')"],
            workspace,
            output,
            10,
        )
        self.assertEqual(result["return_code"], 0)
        self.assertEqual(result["stdout"].strip(), "document-lab-ok")

    def test_rejects_non_python_commands(self) -> None:
        with self.assertRaises(ValueError):
            validate_python_command(["powershell", "script.ps1"])


if __name__ == "__main__":
    unittest.main()
