#!/usr/bin/env python3
"""check_routers.py - smoke-test every generated area router.

For each router: it must compile, --list-lanes must work, --sample must route
(exit 0) to the lane the generator declared, and empty text must refuse to
guess (exit 3). Reports per router and exits non-zero if any check fails.
"""

import argparse
import glob
import json
import os
import subprocess
import sys

EXPECTED = {
    "growth_goal_router.py": "CHURN_PREVENTION",
    "bizops_goal_router.py": "PROCESS_MAPPER",
    "clevel_goal_router.py": "BOARD_MEETING",
    "commercial_goal_router.py": "DEAL_DESK",
    "engineering_goal_router.py": "SENIOR_FRONTEND",
    "engadv_goal_router.py": "SLO_ARCHITECT",
    "finance_goal_router.py": "SAAS_METRICS_COACH",
    "marketing_goal_router.py": "PAGE_CRO",
    "pm_goal_router.py": "SCRUM_MASTER",
    "product_goal_router.py": "EXPERIMENT_DESIGNER",
    "raqm_goal_router.py": "CAPA_OFFICER",
    "research_goal_router.py": "MARKET_RESEARCH",
}


def run(script, *args):
    proc = subprocess.run([sys.executable, script, *args],
                          capture_output=True, text=True)
    return proc.returncode, proc.stdout, proc.stderr


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", required=True)
    args = ap.parse_args()

    scripts = sorted(glob.glob(os.path.join(args.root, "**", "*_goal_router.py"),
                               recursive=True))
    if not scripts:
        print("nenhum router encontrado", file=sys.stderr)
        return 1

    failures = 0
    for script in scripts:
        name = os.path.basename(script)
        problems = []

        try:
            with open(script, encoding="utf-8") as fh:
                compile(fh.read(), script, "exec")
        except SyntaxError as exc:
            print(f"FALHA  {name}: nao compila -- {exc}")
            failures += 1
            continue

        rc, out, err = run(script, "--list-lanes")
        if rc != 0:
            problems.append(f"--list-lanes saiu com {rc}: {err.strip()[:120]}")
        n_lanes = sum(1 for line in out.splitlines() if line and line[0].isalpha())

        rc, out, err = run(script, "--sample", "--output", "json")
        if rc != 0:
            problems.append(f"--sample saiu com {rc} (esperado 0): "
                            f"{out.strip()[:160] or err.strip()[:160]}")
            routed = None
        else:
            payload = json.loads(out)
            routed = payload.get("route_to", "")
            want = EXPECTED.get(name)
            if want and routed != "lpbc_" + want.lower().replace("_", "-"):
                problems.append(f"--sample roteou para {routed}, "
                                f"esperado lpbc_{want.lower().replace('_','-')}")

        rc, out, err = run(script, "--text", "  ", "--output", "json")
        if rc != 3:
            problems.append(f"texto vazio saiu com {rc} (esperado 3 NO_SIGNAL)")

        rc, out, err = run(script, "--text",
                           "quantos quilos pesa um elefante africano adulto",
                           "--output", "json")
        if rc not in (2, 3):
            problems.append(f"texto fora do dominio saiu com {rc} "
                            f"(esperado 2 ou 3), roteou "
                            f"{json.loads(out).get('route_to')}")

        if problems:
            failures += 1
            print(f"FALHA  {name} ({n_lanes} lanes)")
            for p in problems:
                print(f"       {p}")
        else:
            print(f"ok     {name:<30} {n_lanes:>2} lanes, sample -> {routed}")

    print(f"\n{len(scripts)} routers, {failures} com falha")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
