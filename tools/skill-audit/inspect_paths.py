# -*- coding: utf-8 -*-
"""Inspect the client paths of a set of skills before declaring them.

A path a skill writes and its siblings read is canonical: naming a folder per
client fragments it and breaks the search between them. That mistake has been
made once in this hub already -- `.claude/product-marketing-context.md` was
split across 30 marketing skills before anyone read the sentence calling it
"the canonical path every marketing skill in this library reads".

So every path is printed with its line and with any nearby claim of canonicity,
and nothing is edited here.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from slash_pattern import iter_skills, line_of

PATH_RX = re.compile(r"(?<![\w-])(~?/?\.(?:claude|codex|agents|qwen|kimi-code)/[\w./*-]*|CLAUDE\.md|AGENTS\.md)")
CANON_RX = re.compile(
    r"(?i)(canonical|always write to this path|every .{0,40}skill .{0,30}reads|"
    r"single source|same path|shared path|todas as skills|caminho can[oô]nico)")
NOTE_RX = re.compile(r"(?mi)^>\s*\*\*(Portability|Portabilidade):?\*\*:?")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--skills-root", required=True)
    ap.add_argument("--skills", required=True, help="comma-separated names")
    args = ap.parse_args()

    wanted = set(args.skills.split(","))
    for name, body in iter_skills(Path(args.skills_root)):
        if name not in wanted:
            continue
        hits = list(PATH_RX.finditer(body))
        canon = CANON_RX.search(body)
        has_note = bool(NOTE_RX.search(body))
        paths: dict[str, str] = {}
        for m in hits:
            paths.setdefault(m.group(1), line_of(body, m.start()).strip())
        flag = "  <<< CANONICO?" if canon else ""
        print(f"=== {name} [{len(hits)} marcas, nota={'sim' if has_note else 'nao'}]{flag}")
        if canon:
            print(f"    frase: {canon.group(0)!r} em: {line_of(body, canon.start()).strip()[:110]}")
        for p, line in sorted(paths.items()):
            print(f"    {p:<42} {line[:95]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
