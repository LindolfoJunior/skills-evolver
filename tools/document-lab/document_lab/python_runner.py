from __future__ import annotations

import os
import subprocess
import sys
import time
from pathlib import Path
from typing import Any


MAX_CAPTURE_CHARS = 100_000
ALLOWED_PYTHON_COMMANDS = {"python", "python3"}


def validate_python_command(command: list[str]) -> None:
    if not command:
        raise ValueError("Python command cannot be empty")
    executable = Path(command[0]).name.lower()
    if executable.endswith(".exe"):
        executable = executable[:-4]
    if executable not in ALLOWED_PYTHON_COMMANDS:
        raise ValueError(
            "Python operations must start with 'python' or 'python3'; "
            f"received: {command[0]}"
        )


def execute_python_command(
    command: list[str],
    workspace: Path,
    output_dir: Path,
    timeout_seconds: int,
) -> dict[str, Any]:
    validate_python_command(command)
    workspace = workspace.resolve()
    output_dir = output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    actual_command = [sys.executable, *command[1:]]
    environment = os.environ.copy()
    environment.update(
        {
            "DOCUMENT_LAB": "1",
            "DOCUMENT_LAB_WORKSPACE": str(workspace),
            "DOCUMENT_LAB_OUTPUT": str(output_dir),
            "PYTHONDONTWRITEBYTECODE": "1",
        }
    )
    started = time.monotonic()
    try:
        result = subprocess.run(
            actual_command,
            cwd=workspace,
            env=environment,
            capture_output=True,
            text=True,
            timeout=timeout_seconds,
            check=False,
        )
        return_code = result.returncode
        stdout = result.stdout
        stderr = result.stderr
        timed_out = False
    except subprocess.TimeoutExpired as exc:
        return_code = 124
        stdout = exc.stdout or ""
        stderr = exc.stderr or ""
        timed_out = True
        if isinstance(stdout, bytes):
            stdout = stdout.decode(errors="replace")
        if isinstance(stderr, bytes):
            stderr = stderr.decode(errors="replace")

    return {
        "command": command,
        "return_code": return_code,
        "duration_seconds": round(time.monotonic() - started, 3),
        "timed_out": timed_out,
        "stdout": _truncate(stdout),
        "stderr": _truncate(stderr),
    }


def _truncate(value: str) -> str:
    if len(value) <= MAX_CAPTURE_CHARS:
        return value
    omitted = len(value) - MAX_CAPTURE_CHARS
    return value[:MAX_CAPTURE_CHARS] + f"\n... <{omitted} characters omitted>"

