from __future__ import annotations

import argparse
import json
import platform
import sys
from pathlib import Path

from document_lab import __version__
from document_lab.executors import docker_available, local_tools, run_local_render
from document_lab.io_utils import ensure_output_dir, write_json
from document_lab.operations import (
    inspect_document,
    render_document,
    run_manifest,
    run_python,
    test_document,
    validate_python,
)
from document_lab.python_runner import execute_python_command


def _path(value: str) -> Path:
    return Path(value).expanduser().resolve()


def _input_path(value: str) -> Path:
    path = _path(value)
    if not path.is_file():
        raise argparse.ArgumentTypeError(f"input file does not exist: {path}")
    if path.suffix.lower() != ".pptx":
        raise argparse.ArgumentTypeError("the MVP currently accepts .pptx files only")
    return path


def _add_output(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("-o", "--output", type=_path, help="Output directory")


def _add_python_runtime(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "--executor", choices=("auto", "docker", "local"), default="auto"
    )
    parser.add_argument("--workspace", type=_path, default=Path.cwd().resolve())
    parser.add_argument("--timeout", type=int, default=120, help="Timeout in seconds")
    _add_output(parser)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="document-lab",
        description="Inspect, render, and test office documents reproducibly.",
    )
    parser.add_argument("--version", action="version", version=__version__)
    parser.add_argument("--json", action="store_true", help="Print the full JSON result")
    subparsers = parser.add_subparsers(dest="command", required=True)

    doctor = subparsers.add_parser("doctor", help="Check available executors and tools")
    doctor.add_argument("--capability", choices=("documents", "python"))
    doctor.set_defaults(handler=command_doctor)

    inspect = subparsers.add_parser("inspect", help="Extract PPTX structure and text")
    inspect.add_argument("input", type=_input_path)
    _add_output(inspect)
    inspect.set_defaults(handler=command_inspect)

    render = subparsers.add_parser("render", help="Render a PPTX to PDF and slide images")
    render.add_argument("input", type=_input_path)
    _add_output(render)
    render.add_argument(
        "--executor", choices=("auto", "docker", "local"), default="auto"
    )
    render.set_defaults(handler=command_render)

    test = subparsers.add_parser("test", help="Run profile-based structural QA")
    test.add_argument("input", type=_input_path)
    _add_output(test)
    test.add_argument("--profile", type=_path, help="QA profile JSON")
    test.add_argument("--render", action="store_true", help="Include visual rendering")
    test.add_argument(
        "--executor", choices=("auto", "docker", "local"), default="auto"
    )
    test.set_defaults(handler=command_test)

    python = subparsers.add_parser("python", help="Run a Python script reproducibly")
    _add_python_runtime(python)
    python.add_argument("script", type=_path)
    python.add_argument("script_args", nargs=argparse.REMAINDER)
    python.set_defaults(handler=command_python)

    test_python = subparsers.add_parser(
        "test-python", help="Run pytest or unittest reproducibly"
    )
    _add_python_runtime(test_python)
    test_python.add_argument("target", nargs="?", type=_path, default=Path.cwd().resolve())
    test_python.add_argument("--runner", choices=("pytest", "unittest"), default="pytest")
    test_python.set_defaults(handler=command_test_python)

    validate = subparsers.add_parser(
        "validate-python", help="Compile and test Python code reproducibly"
    )
    _add_python_runtime(validate)
    validate.add_argument("target", nargs="?", type=_path, default=Path.cwd().resolve())
    validate.add_argument("--runner", choices=("pytest", "unittest"), default="pytest")
    validate.set_defaults(handler=command_validate_python)

    manifest = subparsers.add_parser("run", help="Run a versioned Python manifest")
    manifest.add_argument("manifest", type=_path)
    manifest.add_argument("--executor", choices=("auto", "docker", "local"))
    _add_output(manifest)
    manifest.set_defaults(handler=command_manifest)

    worker = subparsers.add_parser("render-worker", help=argparse.SUPPRESS)
    worker.add_argument("input", type=_input_path)
    _add_output(worker)
    worker.set_defaults(handler=command_render_worker)

    python_worker = subparsers.add_parser("python-worker", help=argparse.SUPPRESS)
    python_worker.add_argument("--workspace", required=True, type=_path)
    python_worker.add_argument("--output", required=True, type=_path)
    python_worker.add_argument("--report", required=True, type=_path)
    python_worker.add_argument("--timeout", required=True, type=int)
    python_worker.add_argument("python_args", nargs=argparse.REMAINDER)
    python_worker.set_defaults(handler=command_python_worker)
    internal_commands = {"render-worker", "python-worker"}
    subparsers._choices_actions = [
        action
        for action in subparsers._choices_actions
        if action.dest not in internal_commands
    ]
    return parser


def command_doctor(args: argparse.Namespace) -> tuple[dict, int]:
    docker = docker_available()
    local = local_tools()
    local_python = bool(sys.executable and Path(sys.executable).exists())
    if args.capability == "python":
        recommended = "docker" if docker.available else "local" if local_python else None
    else:
        recommended = (
            "docker"
            if docker.available
            else "local"
            if any(tool.available for tool in local if tool.name in {"libreoffice", "powerpoint"})
            else None
        )
    payload = {
        "version": __version__,
        "python": {"version": platform.python_version(), "executable": sys.executable},
        "platform": platform.platform(),
        "docker": {
            "available": docker.available,
            "path": docker.path,
            "detail": docker.detail,
        },
        "local_tools": [
            {"name": tool.name, "available": tool.available, "path": tool.path}
            for tool in local
        ],
        "capability": args.capability,
        "recommended_executor": recommended,
    }
    return payload, 0 if payload["recommended_executor"] else 1


def command_inspect(args: argparse.Namespace) -> tuple[dict, int]:
    report = inspect_document(args.input, args.output)
    return report.to_dict(), 0


def command_render(args: argparse.Namespace) -> tuple[dict, int]:
    report = render_document(args.input, args.output, args.executor)
    return report.to_dict(), 0 if report.status == "completed" else 1


def command_test(args: argparse.Namespace) -> tuple[dict, int]:
    report = test_document(
        args.input, args.output, args.profile, args.render, args.executor
    )
    return report.to_dict(), 0 if report.status == "completed" else 1


def command_render_worker(args: argparse.Namespace) -> tuple[dict, int]:
    target = ensure_output_dir(args.input, args.output)
    executor, artifacts = run_local_render(args.input, target)
    return {
        "operation": "render-worker",
        "status": "completed",
        "executor": executor,
        "artifacts": [str(path.resolve()) for path in artifacts],
    }, 0


def command_python(args: argparse.Namespace) -> tuple[dict, int]:
    if not args.script.is_file():
        raise ValueError(f"Python script does not exist: {args.script}")
    try:
        script = args.script.relative_to(args.workspace).as_posix()
    except ValueError as exc:
        raise ValueError("Python script must be inside --workspace") from exc
    script_args = args.script_args[1:] if args.script_args[:1] == ["--"] else args.script_args
    report = run_python(
        ["python", script, *script_args],
        args.workspace,
        args.output,
        args.executor,
        args.timeout,
    )
    return report.to_dict(), 0 if report.status == "completed" else 1


def command_test_python(args: argparse.Namespace) -> tuple[dict, int]:
    try:
        target = args.target.relative_to(args.workspace).as_posix()
    except ValueError as exc:
        raise ValueError("Test target must be inside --workspace") from exc
    command = (
        ["python", "-m", "pytest", "-p", "no:cacheprovider", target]
        if args.runner == "pytest"
        else ["python", "-m", "unittest", "discover", "-s", target]
    )
    report = run_python(
        command,
        args.workspace,
        args.output,
        args.executor,
        args.timeout,
        operation="test-python",
    )
    return report.to_dict(), 0 if report.status == "completed" else 1


def command_validate_python(args: argparse.Namespace) -> tuple[dict, int]:
    report = validate_python(
        args.target,
        args.workspace,
        args.output,
        args.executor,
        args.timeout,
        args.runner,
    )
    return report.to_dict(), 0 if report.status == "completed" else 1


def command_manifest(args: argparse.Namespace) -> tuple[dict, int]:
    report = run_manifest(args.manifest, args.executor, args.output)
    return report.to_dict(), 0 if report.status == "completed" else 1


def command_python_worker(args: argparse.Namespace) -> tuple[dict, int]:
    command = args.python_args[1:] if args.python_args[:1] == ["--"] else args.python_args
    execution = execute_python_command(
        command, args.workspace, args.output, args.timeout
    )
    write_json(args.report, execution)
    return {
        "operation": "python-worker",
        "status": "completed" if execution["return_code"] == 0 else "failed",
        "executor": "local",
        "artifacts": [str(args.report)],
        "findings": [],
    }, execution["return_code"]


def _summary(payload: dict) -> str:
    if "operation" in payload:
        artifacts = payload.get("artifacts", [])
        findings = payload.get("findings", [])
        return (
            f"{payload['operation']}: {payload['status']} "
            f"({len(artifacts)} artifacts, {len(findings)} findings)"
        )
    executor = payload.get("recommended_executor") or "none"
    return f"doctor: recommended executor = {executor}"


def main(argv: list[str] | None = None) -> None:
    parser = build_parser()
    try:
        args = parser.parse_args(argv)
        payload, exit_code = args.handler(args)
        if args.json:
            print(json.dumps(payload, ensure_ascii=False, indent=2))
        else:
            print(_summary(payload))
            if exit_code:
                print("Run with --json for actionable diagnostics.", file=sys.stderr)
        raise SystemExit(exit_code)
    except KeyboardInterrupt:
        print("Operation cancelled.", file=sys.stderr)
        raise SystemExit(130)
    except (OSError, ValueError, RuntimeError) as exc:
        print(f"document-lab: {exc}", file=sys.stderr)
        raise SystemExit(1)
