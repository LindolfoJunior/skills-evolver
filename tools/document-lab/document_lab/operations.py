from __future__ import annotations

from pathlib import Path

from document_lab.executors import (
    run_docker_python,
    run_docker_render,
    run_local_python,
    run_local_render,
)
from document_lab.io_utils import ensure_output_dir, load_json, write_json
from document_lab.models import Finding, OperationReport
from document_lab.pptx_inspector import content_markdown, inspect_pptx
from document_lab.profiles import load_profile
from document_lab.qa import run_structural_checks


def inspect_document(input_path: Path, output: Path | None = None) -> OperationReport:
    target = ensure_output_dir(input_path, output)
    report = OperationReport(operation="inspect", input=str(input_path.resolve()))
    document = inspect_pptx(input_path)
    report.data["document"] = document
    content_path = target / "content.md"
    content_path.write_text(content_markdown(document), encoding="utf-8")
    report.add_artifact("extracted_content", content_path)
    report_path = target / "inspection.json"
    report.add_artifact("inspection_report", report_path)
    write_json(report_path, report.to_dict())
    return report


def render_document(
    input_path: Path, output: Path | None = None, executor: str = "auto"
) -> OperationReport:
    target = ensure_output_dir(input_path, output)
    report = OperationReport(operation="render", input=str(input_path.resolve()))
    attempts = [executor] if executor != "auto" else ["docker", "local"]
    errors = []
    for candidate in attempts:
        try:
            if candidate == "docker":
                actual, artifacts = run_docker_render(input_path, target)
            elif candidate == "local":
                actual, artifacts = run_local_render(input_path, target)
            else:
                raise ValueError(f"Unknown executor: {candidate}")
            report.executor = actual
            for artifact in artifacts:
                kind = "rendered_pdf" if artifact.suffix.lower() == ".pdf" else "slide_image"
                report.add_artifact(kind, artifact)
            break
        except Exception as exc:  # executor failures need to be aggregated
            errors.append(f"{candidate}: {exc}")
    else:
        report.status = "failed"
        report.findings.append(
            Finding("renderer", "critical", "; ".join(errors))
        )
    report_path = target / "render.json"
    report.add_artifact("render_report", report_path)
    write_json(report_path, report.to_dict())
    return report


def test_document(
    input_path: Path,
    output: Path | None = None,
    profile_path: Path | None = None,
    render: bool = False,
    executor: str = "auto",
) -> OperationReport:
    target = ensure_output_dir(input_path, output)
    report = OperationReport(operation="test", input=str(input_path.resolve()))
    document = inspect_pptx(input_path)
    profile = load_profile(profile_path)
    report.data.update({"profile": profile.get("name", "unnamed"), "document": document})
    report.findings.extend(run_structural_checks(document, profile))

    if render:
        render_report = render_document(input_path, target / "rendered", executor)
        report.data["render"] = render_report.to_dict()
        if render_report.status == "failed":
            report.findings.extend(render_report.findings)

    failure_severities = set(profile.get("fail_on", ["critical", "high"]))
    if any(finding.severity in failure_severities for finding in report.findings):
        report.status = "failed"
    report_path = target / "qa-report.json"
    report.add_artifact("qa_report", report_path)
    write_json(report_path, report.to_dict())
    return report


def run_python(
    command: list[str],
    workspace: Path,
    output: Path | None = None,
    executor: str = "auto",
    timeout_seconds: int = 120,
    operation: str = "python",
) -> OperationReport:
    workspace = workspace.resolve()
    if not workspace.is_dir():
        raise ValueError(f"Workspace directory does not exist: {workspace}")
    target = (output or workspace / ".document-lab" / operation).resolve()
    target.mkdir(parents=True, exist_ok=True)
    report = OperationReport(operation=operation, input=str(workspace))
    attempts = [executor] if executor != "auto" else ["docker", "local"]
    errors: list[str] = []
    for candidate in attempts:
        try:
            if candidate == "docker":
                actual, execution = run_docker_python(
                    command, workspace, target, timeout_seconds
                )
            elif candidate == "local":
                actual, execution = run_local_python(
                    command, workspace, target, timeout_seconds
                )
            else:
                raise ValueError(f"Unknown executor: {candidate}")
            report.executor = actual
            report.data["execution"] = execution
            if execution["return_code"] != 0:
                report.status = "failed"
                report.findings.append(
                    Finding(
                        "python_execution",
                        "high",
                        f"Python command exited with code {execution['return_code']}",
                        evidence={
                            "return_code": execution["return_code"],
                            "timed_out": execution.get("timed_out", False),
                        },
                    )
                )
            break
        except Exception as exc:
            errors.append(f"{candidate}: {exc}")
    else:
        report.status = "failed"
        report.findings.append(
            Finding("python_executor", "critical", "; ".join(errors))
        )
    report_path = target / f"{operation}-report.json"
    report.add_artifact("python_report", report_path)
    worker_report = report.data.get("execution", {}).get("worker_report")
    if worker_report:
        report.add_artifact("worker_report", Path(worker_report))
    write_json(report_path, report.to_dict())
    return report


def validate_python(
    target_path: Path,
    workspace: Path,
    output: Path | None = None,
    executor: str = "auto",
    timeout_seconds: int = 120,
    runner: str = "pytest",
) -> OperationReport:
    output_dir = (output or workspace / ".document-lab" / "validate-python").resolve()
    relative_target = _relative_argument(target_path, workspace)
    steps = [
        ("compile", ["python", "-m", "document_lab.syntax_check", relative_target]),
        (
            "tests",
            ["python", "-m", "pytest", "-p", "no:cacheprovider", relative_target]
            if runner == "pytest"
            else ["python", "-m", "unittest", "discover", "-s", relative_target],
        ),
    ]
    report = OperationReport(operation="validate-python", input=str(target_path.resolve()))
    report.data["steps"] = []
    report.executor = executor
    for name, command in steps:
        step = run_python(
            command,
            workspace,
            output_dir / name,
            executor,
            timeout_seconds,
            operation=f"validate-{name}",
        )
        report.data["steps"].append(step.to_dict())
        report.executor = step.executor
        if step.status != "completed":
            report.status = "failed"
            report.findings.extend(step.findings)
            break
    report_path = output_dir / "validation-report.json"
    output_dir.mkdir(parents=True, exist_ok=True)
    report.add_artifact("validation_report", report_path)
    write_json(report_path, report.to_dict())
    return report


def run_manifest(
    manifest_path: Path,
    executor_override: str | None = None,
    output_override: Path | None = None,
) -> OperationReport:
    manifest = load_json(manifest_path)
    if manifest.get("version") != 1 or manifest.get("runtime") != "python":
        raise ValueError("Manifest must declare version 1 and runtime 'python'")
    base = manifest_path.resolve().parent
    workspace = (base / manifest.get("workspace", ".")).resolve()
    output = output_override or (base / manifest.get("output", ".document-lab/manifest"))
    executor = executor_override or manifest.get("executor", "auto")
    timeout_seconds = int(manifest.get("timeout_seconds", 120))
    steps = manifest.get("steps")
    if not isinstance(steps, list) or not steps:
        raise ValueError("Manifest must contain a non-empty steps array")
    report = OperationReport(operation="run", input=str(manifest_path.resolve()))
    report.data.update({"manifest": manifest, "steps": []})
    for index, step_config in enumerate(steps, start=1):
        if not isinstance(step_config, dict) or not isinstance(step_config.get("command"), list):
            raise ValueError(f"Manifest step {index} must contain a command array")
        name = str(step_config.get("name", f"step-{index}"))
        command = [str(value) for value in step_config["command"]]
        step = run_python(
            command,
            workspace,
            output.resolve() / name,
            executor,
            int(step_config.get("timeout_seconds", timeout_seconds)),
            operation=name,
        )
        report.data["steps"].append(step.to_dict())
        report.executor = step.executor
        if step.status != "completed":
            report.status = "failed"
            report.findings.extend(step.findings)
            break
    report_path = output.resolve() / "manifest-report.json"
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report.add_artifact("manifest_report", report_path)
    write_json(report_path, report.to_dict())
    return report


def _relative_argument(path: Path, workspace: Path) -> str:
    try:
        return path.resolve().relative_to(workspace.resolve()).as_posix()
    except ValueError as exc:
        raise ValueError(f"Target must be inside workspace: {path}") from exc
