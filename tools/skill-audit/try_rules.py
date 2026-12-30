"""Score candidate narrowings of the slash-command pattern.

The pattern has been narrowed three times, and twice the narrowing introduced
a new wrong reading. So each candidate is scored here against every SKILL.md
before it goes into the checker: how many false positives it removes, and how
many real commands it costs.

A candidate is only worth taking when it removes many and costs nearly none.

Reads only. Run it through Document Lab.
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


def collect(root: Path, base: re.Pattern[str]) -> list[dict]:
    out = []
    for name, body in iter_skills(root):
        spans = fence_spans(body)
        for m in base.finditer(body):
            i = m.start()
            line = line_of(body, i)
            out.append(
                {
                    "skill": name,
                    "token": m.group(0),
                    "prev": body[i - 1] if i else "\n",
                    "after": body[m.end()] if m.end() < len(body) else "\n",
                    "fence": any(a <= i < b for a, b in spans),
                    "table": line.lstrip().startswith("|"),
                    "line": line.strip(),
                    "fp": m.group(0) in FALSE_POSITIVE,
                }
            )
    return out


# Each rule answers: should this hit be REJECTED (not a command)?
def rule_quote_prev(h: dict) -> bool:
    return h["prev"] in "'\""


def rule_punct_prev(h: dict) -> bool:
    return h["prev"] in ")>]*,"


def rule_table_needs_backtick(h: dict) -> bool:
    return h["table"] and h["prev"] != "`"


def rule_fence_needs_line_start(h: dict) -> bool:
    """Inside a fence, a command is the first thing on its line."""
    return h["fence"] and h["prev"] not in "\n`"


def rule_query_after(h: dict) -> bool:
    """`/search?q=...` is a URL with a query string."""
    return h["after"] == "?"


def rule_equals_after(h: dict) -> bool:
    """`/href="..."` is a regex literal or an attribute, not a command."""
    return h["after"] == "="


RULES = {
    "aspas antes ('\")": rule_quote_prev,
    "pontuacao antes ()>]*,)": rule_punct_prev,
    "em tabela sem crase": rule_table_needs_backtick,
    "em fence fora do inicio da linha": rule_fence_needs_line_start,
    "seguido de ? (query string)": rule_query_after,
    "seguido de = (regex/atributo)": rule_equals_after,
}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--skills-root", required=True)
    ap.add_argument("--checker", default=str(default_checker(__file__)))
    args = ap.parse_args()
    root = Path(args.skills_root)
    if not root.is_dir():
        print(f"nao e diretorio: {root}", file=sys.stderr)
        return 2

    hits = collect(root, load(args.checker))
    fp_total = sum(1 for h in hits if h["fp"])
    cmd_total = len(hits) - fp_total
    print(f"marcas: {len(hits)}  comando: {cmd_total}  falso-positivo: {fp_total}\n")

    print(f"  {'regra':<34} {'tira FP':>8} {'custa real':>11}  {'veredito'}")
    for name, fn in RULES.items():
        tira = sum(1 for h in hits if h["fp"] and fn(h))
        custa = sum(1 for h in hits if not h["fp"] and fn(h))
        verdict = "boa" if tira >= 5 and custa <= 1 else ("cara" if custa > tira else "fraca")
        print(f"  {name:<34} {tira:>8} {custa:>11}  {verdict}")

    # The combination actually worth taking.
    take = [RULES["aspas antes ('\")"], RULES["pontuacao antes ()>]*,)"],
            RULES["em tabela sem crase"]]
    tira = sum(1 for h in hits if h["fp"] and any(fn(h) for fn in take))
    custa = sum(1 for h in hits if not h["fp"] and any(fn(h) for fn in take))
    print(f"\n  combinadas (aspas + pontuacao + tabela sem crase):")
    print(f"    tira {tira} de {fp_total} falso-positivo, custa {custa} comando real")

    print("\n=== os comandos reais que a combinacao perderia ===")
    for h in hits:
        if not h["fp"] and any(fn(h) for fn in take):
            print(f"  {h['skill']:<30} {h['token']:<22} {h['line'][:70]}")

    print("\n=== os falso-positivo que sobrariam ===")
    rest = [h for h in hits if h["fp"] and not any(fn(h) for fn in take)]
    print(f"  {len(rest)} marcas")
    seen: dict[str, int] = {}
    for h in rest:
        seen[h["token"]] = seen.get(h["token"], 0) + 1
    for tok, n in sorted(seen.items(), key=lambda kv: -kv[1]):
        ex = next(h["line"] for h in rest if h["token"] == tok)
        print(f"  {tok:<22} {n:>2}x  {ex[:66]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
