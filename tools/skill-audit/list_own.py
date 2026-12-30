"""List the skills whose only undeclared marks are commands of their own.

Families already known to be blocked (/cs: /hub: /ar: /si: /pw: /em: /tc), MCP
tools, client paths and client tools are left out: each needs a decision of its
own. What remains is a command the skill itself wraps, or a reference to
another skill -- the case the conditional convention covers directly.
"""
from __future__ import annotations
import argparse, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from slash_pattern import default_checker, iter_skills, line_of, load

FAMILY_RX = re.compile(r"^/(cs|hub|ar|si|pw|em):|^/tc$")
# false positives the shape cannot tell from a command (measured residue)
RESIDUE = {
    "/app", "/docs", "/resource", "/register", "/forgot-password", "/settings",
    "/eval", "/screenshot", "/scroll", "/ready", "/memory", "/dashboard",
    "/login", "/click", "/how-to-write-cold-emails", "/pricing",
    "/pricing-page", "/about", "/about-us-company-info", "/users", "/orders",
    "/products", "/billing", "/search", "/metrics", "/test", "/plugins",
    "/iteration-", "/eval-", "/overflow", "/checkout",
}
CONVENTION_RX = re.compile(
    r"(?i)(onde registrado|where registered|se registrado|if registered|"
    r"Port[aá]vel \(qualquer cliente\)|Portable \(any client\))")
MCP = {"lpbc_jira-expert", "lpbc_confluence-expert", "lpbc_atlassian-templates",
       "lpbc_atlassian-admin", "lpbc_browserstack", "lpbc_testrail"}

ap = argparse.ArgumentParser()
ap.add_argument("--skills-root", required=True)
ap.add_argument("--checker", default=str(default_checker(__file__)))
a = ap.parse_args()

rx = load(a.checker)
for name, body in iter_skills(Path(a.skills_root)):
    if name in MCP:
        continue
    own = []
    blocked = False
    for m in rx.finditer(body):
        tok = m.group(0)
        if tok in RESIDUE:
            continue
        if FAMILY_RX.match(tok):
            blocked = True
            continue
        line = line_of(body, m.start())
        ctx_a = body.rfind("\n", 0, max(0, body.rfind("\n", 0, m.start())))
        ctx = body[max(0, ctx_a) : m.start() + 200]
        own.append((tok, line.strip(), bool(CONVENTION_RX.search(ctx))))
    if own and not blocked:
        undeclared = [o for o in own if not o[2]]
        if undeclared:
            print(f"=== {name} [{len(undeclared)} marcas] ===")
            for tok, line, _ in undeclared:
                print(f"  {tok:<24} {line[:110]}")
