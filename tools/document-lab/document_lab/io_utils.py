from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any


def safe_stem(path: Path) -> str:
    normalized = re.sub(r"[^A-Za-z0-9._-]+", "-", path.stem).strip("-.")
    return normalized or "document"


def ensure_output_dir(input_path: Path, output: Path | None) -> Path:
    target = output or Path.cwd() / ".document-lab" / safe_stem(input_path)
    target.mkdir(parents=True, exist_ok=True)
    return target.resolve()


def write_json(path: Path, payload: dict[str, Any]) -> None:
    path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def load_json(path: Path) -> dict[str, Any]:
    with path.open(encoding="utf-8") as handle:
        value = json.load(handle)
    if not isinstance(value, dict):
        raise ValueError(f"Expected a JSON object in {path}")
    return value

