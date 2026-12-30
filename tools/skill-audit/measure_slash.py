"""Where do the slash marks actually sit?

Before narrowing the pattern again, measure. The last two narrowings each fixed
one wrong reading and introduced another, so the rule has to come from the
data, not from a guess about how people write.

For every slash match in every SKILL.md this prints, split by whether the hit
is a real command or one of the known false positives:

  * inside a fenced code block or not
  * inside quotes or not
  * preceded by a character that already gives it away

Reads only; writes nothing. Run it through Document Lab.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from slash_pattern import default_checker, fence_spans, iter_skills, line_of, load

ROUTES = {
    "/login", "/dashboard", "/register", "/forgot-password", "/checkout",
    "/settings", "/users", "/docs", "/search", "/products", "/orders",
    "/billing", "/pricing", "/pricing-page", "/about",
    "/about-us-company-info", "/how-to-write-cold-emails", "/resource",
    "/metrics", "/ready", "/transcript",
}
FRAGMENTS = {
    "/memory", "/app", "/iteration-", "/eval-", "/test", "/cmdline", "/href",
    "/plugins", "/click", "/screenshot", "/scroll", "/eval", "/overflow",
    "/hr", "/month",
}
FALSE_POSITIVE = ROUTES | FRAGMENTS


def in_span(pos: int, spans: list[tuple[int, int]]) -> bool:
    return any(a <= pos < b for a, b in spans)


def quoted(body: str, pos: int) -> bool:
    """Is the hit inside a quoted string on its line?"""
    line = line_of(body, pos)
    col = pos - (body.rfind("\n", 0, pos) + 1)
    for quote in ('"', "'"):
        before = line.count(quote, 0, col)
        after = line.count(quote, col)
        if before % 2 == 1 and after > 0:
            return True
    return False


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--skills-root", required=True)
    ap.add_argument("--json-out")
    ap.add_argument("--checker", default=str(default_checker(__file__)))
    args = ap.parse_args()

    root = Path(args.skills_root)
    if not root.is_dir():
        print(f"nao e diretorio: {root}", file=sys.stderr)
        return 2

    buckets: Counter[tuple[str, str, str, str]] = Counter()
    prev_chars: Counter[tuple[str, str]] = Counter()
    rows = []

    slash_rx = load(args.checker)
    for name, body in iter_skills(root):
        spans = fence_spans(body)
        for m in slash_rx.finditer(body):
            token = m.group(0)
            kind = "falso-positivo" if token in FALSE_POSITIVE else "comando"
            fence = "fence" if in_span(m.start(), spans) else "prosa"
            quote = "aspas" if quoted(body, m.start()) else "sem-aspas"
            table = "tabela" if line_of(body, m.start()).lstrip().startswith("|") else "fora"
            buckets[(kind, fence, quote, table)] += 1
            prev = body[m.start() - 1] if m.start() else "\\n"
            prev_chars[(kind, prev)] += 1
            rows.append(
                {
                    "skill": name,
                    "token": token,
                    "kind": kind,
                    "fence": fence,
                    "quote": quote,
                    "table": table,
                    "line": line_of(body, m.start()).strip()[:120],
                }
            )

    total = sum(buckets.values())
    print(f"marcas: {total}")
    for kind in ("comando", "falso-positivo"):
        n = sum(v for k, v in buckets.items() if k[0] == kind)
        print(f"  {kind:<16} {n:>4}")

    print("\n=== fence x aspas x tabela, por natureza ===")
    print(f"  {'natureza':<16} {'onde':<7} {'aspas':<10} {'tabela':<7} {'n':>5}")
    for key, n in sorted(buckets.items(), key=lambda kv: (-kv[1], kv[0])):
        print(f"  {key[0]:<16} {key[1]:<7} {key[2]:<10} {key[3]:<7} {n:>5}")

    print("\n=== caractere imediatamente antes, por natureza ===")
    for kind in ("comando", "falso-positivo"):
        items = [(c, n) for (k, c), n in prev_chars.items() if k == kind]
        items.sort(key=lambda kv: -kv[1])
        shown = ", ".join(f"{c!r}:{n}" for c, n in items[:12])
        print(f"  {kind:<16} {shown}")

    if args.json_out:
        Path(args.json_out).write_text(
            json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8"
        )
        print(f"\ndetalhe em {args.json_out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
