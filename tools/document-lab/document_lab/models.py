from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


SCHEMA_VERSION = "1.0"


@dataclass(slots=True)
class Finding:
    check: str
    severity: str
    message: str
    slide: int | None = None
    evidence: dict[str, Any] = field(default_factory=dict)


@dataclass(slots=True)
class Artifact:
    kind: str
    path: str


@dataclass(slots=True)
class OperationReport:
    operation: str
    input: str
    status: str = "completed"
    executor: str = "native"
    findings: list[Finding] = field(default_factory=list)
    artifacts: list[Artifact] = field(default_factory=list)
    data: dict[str, Any] = field(default_factory=dict)
    started_at: str = field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )
    schema_version: str = SCHEMA_VERSION

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    def add_artifact(self, kind: str, path: Path) -> None:
        self.artifacts.append(Artifact(kind=kind, path=str(path.resolve())))

