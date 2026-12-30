"""Read the slash-command pattern out of check-tool-coupling.ps1.

The checker is the single definition. measure_slash.py and try_rules.py used to
carry a copy, which is how the guard test once reported a failure the checker
did not have: the copy had drifted. Nothing here re-states the pattern.
"""

from __future__ import annotations

import re
from pathlib import Path

_ROOT_RX = re.compile(
    r"\$posixRoot = ((?:'[^']*'\s*\+\s*\r?\n\s*)*'[^']*')", re.S
)
_LOOKBEHIND_RX = re.compile(r"^\$lookbehind = '(.*)'$", re.M)
_SLASH_RX = re.compile(r'^\$slashRx = \$lookbehind \+ "(.*)"$', re.M)

FRONTMATTER_RX = re.compile(r"\A---\r?\n.*?\r?\n---\r?\n", re.S)
FENCE_RX = re.compile(r"^```", re.M)


def default_checker(here: str | Path) -> Path:
    return Path(here).resolve().parent / "check-tool-coupling.ps1"


def load(checker: str | Path) -> re.Pattern[str]:
    """Build the compiled pattern from the checker's own source."""
    src = Path(checker).read_text(encoding="utf-8", errors="replace")

    root_m = _ROOT_RX.search(src)
    if not root_m:
        raise ValueError(f"nao achei $posixRoot em {checker}")
    posix_root = "".join(re.findall(r"'([^']*)'", root_m.group(1)))

    lb_m = _LOOKBEHIND_RX.search(src)
    if not lb_m:
        raise ValueError(f"nao achei $lookbehind em {checker}")
    lookbehind = lb_m.group(1).replace("''", "'")

    rx_m = _SLASH_RX.search(src)
    if not rx_m:
        raise ValueError(f"nao achei $slashRx em {checker}")
    tail = rx_m.group(1).replace("$posixRoot", posix_root)

    return re.compile(lookbehind + tail)


def fence_spans(body: str) -> list[tuple[int, int]]:
    marks = [m.start() for m in FENCE_RX.finditer(body)]
    return [(marks[i], marks[i + 1]) for i in range(0, len(marks) - 1, 2)]


def line_of(body: str, pos: int) -> str:
    start = body.rfind("\n", 0, pos) + 1
    end = body.find("\n", pos)
    return body[start : end if end >= 0 else len(body)]


def iter_skills(root: Path):
    """Yield (name, body-without-frontmatter) for every skill with a SKILL.md."""
    for skill_dir in sorted(p for p in root.iterdir() if p.is_dir()):
        if skill_dir.name == "synced":
            continue
        f = skill_dir / "SKILL.md"
        if not f.is_file():
            continue
        text = f.read_text(encoding="utf-8", errors="replace")
        yield skill_dir.name, FRONTMATTER_RX.sub("", text)
