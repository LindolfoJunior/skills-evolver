from __future__ import annotations

from pathlib import Path
from typing import Any

from document_lab.io_utils import load_json


BUILTIN_PROFILE = Path(__file__).resolve().parent.parent / "profiles" / "presentation.json"


def load_profile(path: Path | None) -> dict[str, Any]:
    profile_path = path or BUILTIN_PROFILE
    profile = load_json(profile_path)
    if "checks" not in profile or not isinstance(profile["checks"], dict):
        raise ValueError(f"Profile has no checks object: {profile_path}")
    return profile

