from __future__ import annotations

import os
import shutil
import subprocess
import sys
import uuid
from dataclasses import dataclass
from pathlib import Path

from document_lab.io_utils import load_json
from document_lab.python_runner import execute_python_command


@dataclass(slots=True)
class ToolAvailability:
    name: str
    available: bool
    path: str | None = None
    detail: str | None = None


def locate_command(*names: str) -> str | None:
    for name in names:
        found = shutil.which(name)
        if found:
            return found
    return None


def _run_checked(command: list[str], **kwargs) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
        check=False,
        **kwargs,
    )
    if result.returncode != 0:
        detail = (result.stderr or result.stdout).strip()
        raise RuntimeError(detail or f"Command failed with exit code {result.returncode}")
    return result


def docker_available() -> ToolAvailability:
    path = locate_command("docker")
    if not path:
        return ToolAvailability("docker", False, detail="docker command not found")
    try:
        result = subprocess.run(
            [path, "version", "--format", "{{.Server.Version}}"],
            capture_output=True,
            text=True,
            timeout=8,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        return ToolAvailability("docker", False, path, str(exc))
    if result.returncode != 0:
        detail = (result.stderr or result.stdout).strip() or "Docker daemon unavailable"
        return ToolAvailability("docker", False, path, detail)
    return ToolAvailability("docker", True, path, result.stdout.strip())


def local_tools() -> list[ToolAvailability]:
    tools = []
    for name, aliases in (
        ("libreoffice", ("soffice", "libreoffice")),
        ("pdftoppm", ("pdftoppm",)),
        ("pdftotext", ("pdftotext",)),
    ):
        path = locate_command(*aliases)
        tools.append(ToolAvailability(name, bool(path), path))
    if sys.platform == "win32":
        powershell = locate_command("pwsh", "powershell")
        tools.append(ToolAvailability("powershell", bool(powershell), powershell))
        tools.append(powerpoint_availability())
    return tools


def powerpoint_availability() -> ToolAvailability:
    if sys.platform != "win32":
        return ToolAvailability("powerpoint", False, detail="Windows only")
    try:
        import winreg

        with winreg.OpenKey(
            winreg.HKEY_CLASSES_ROOT, r"PowerPoint.Application\CLSID"
        ) as key:
            clsid, _ = winreg.QueryValueEx(key, None)
        return ToolAvailability("powerpoint", True, detail=str(clsid))
    except (ImportError, FileNotFoundError, OSError):
        return ToolAvailability("powerpoint", False, detail="COM registration not found")


def run_local_render(input_path: Path, output_dir: Path) -> tuple[str, list[Path]]:
    soffice = locate_command("soffice", "libreoffice")
    pdftoppm = locate_command("pdftoppm")
    if soffice and pdftoppm:
        _run_checked(
            [soffice, "--headless", "--convert-to", "pdf", "--outdir", str(output_dir), str(input_path)],
        )
        pdf = output_dir / f"{input_path.stem}.pdf"
        slides_dir = output_dir / "slides"
        slides_dir.mkdir(exist_ok=True)
        _run_checked(
            [pdftoppm, "-jpeg", "-r", "150", str(pdf), str(slides_dir / "slide")],
        )
        return "libreoffice", [pdf, *sorted(slides_dir.glob("slide-*.jpg"))]

    if sys.platform == "win32" and powerpoint_availability().available:
        powershell = locate_command("pwsh", "powershell")
        script = Path(__file__).resolve().parent.parent / "powershell" / "Export-Presentation.ps1"
        if powershell and script.exists():
            _run_checked(
                [powershell, "-NoProfile", "-File", str(script), "-InputPath", str(input_path), "-OutputPath", str(output_dir)],
            )
            return "powerpoint", sorted(path for path in output_dir.rglob("*") if path.is_file())

    raise RuntimeError(
        "No local renderer is available. Start Docker, install LibreOffice + Poppler, "
        "or install Microsoft PowerPoint on Windows."
    )


def run_docker_render(input_path: Path, output_dir: Path) -> tuple[str, list[Path]]:
    availability = docker_available()
    if not availability.available or not availability.path:
        raise RuntimeError(availability.detail or "Docker is unavailable")
    project_dir = Path(__file__).resolve().parent.parent
    compose = project_dir / "compose.yaml"
    workspace = input_path.parent.resolve()
    output_dir = output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    env.update({"DOCUMENT_LAB_INPUT": str(workspace), "DOCUMENT_LAB_OUTPUT": str(output_dir)})
    _run_checked(
        [
            availability.path,
            "compose",
            "-f",
            str(compose),
            "run",
            "--rm",
            "worker",
            "render-worker",
            f"/input/{input_path.name}",
            "--output",
            "/output",
        ],
        cwd=project_dir,
        env=env,
    )
    return "docker", sorted(path for path in output_dir.rglob("*") if path.is_file())


def run_local_python(
    command: list[str], workspace: Path, output_dir: Path, timeout_seconds: int
) -> tuple[str, dict]:
    return "local", execute_python_command(
        command, workspace, output_dir, timeout_seconds
    )


def _container_argument(value: str, workspace: Path, output_dir: Path) -> str:
    if value.startswith("-"):
        return value
    candidate = Path(value)
    if not candidate.is_absolute():
        candidate = workspace / candidate
    if not candidate.exists():
        return value
    try:
        relative = candidate.resolve().relative_to(workspace.resolve())
        return "/workspace/" + relative.as_posix()
    except (OSError, ValueError):
        pass
    return value


def run_docker_python(
    command: list[str], workspace: Path, output_dir: Path, timeout_seconds: int
) -> tuple[str, dict]:
    availability = docker_available()
    if not availability.available or not availability.path:
        raise RuntimeError(availability.detail or "Docker is unavailable")
    project_dir = Path(__file__).resolve().parent.parent
    compose = project_dir / "compose.yaml"
    workspace = workspace.resolve()
    output_dir = output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    report_name = f"python-worker-{uuid.uuid4().hex}.json"
    report_path = output_dir / report_name
    env = os.environ.copy()
    env.update(
        {
            "DOCUMENT_LAB_WORKSPACE": str(workspace),
            "DOCUMENT_LAB_OUTPUT": str(output_dir),
        }
    )
    container_command = [
        command[0],
        *(_container_argument(value, workspace, output_dir) for value in command[1:]),
    ]
    result = subprocess.run(
        [
            availability.path,
            "compose",
            "-f",
            str(compose),
            "run",
            "--rm",
            "worker",
            "python-worker",
            "--workspace",
            "/workspace",
            "--output",
            "/output",
            "--report",
            f"/output/{report_name}",
            "--timeout",
            str(timeout_seconds),
            "--",
            *container_command,
        ],
        cwd=project_dir,
        env=env,
        capture_output=True,
        text=True,
        check=False,
        timeout=timeout_seconds + 30,
    )
    if not report_path.exists():
        detail = (result.stderr or result.stdout).strip()
        raise RuntimeError(detail or "Docker worker did not produce an execution report")
    execution = load_json(report_path)
    execution["worker_report"] = str(report_path.resolve())
    return "docker", execution
