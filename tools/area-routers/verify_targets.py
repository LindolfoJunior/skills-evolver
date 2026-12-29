#!/usr/bin/env python3
"""verify_targets.py - check that every lane of every area router points at a
skill that exists.

A router that routes to a folder nobody promoted sends the agent to a dead end,
which is exactly the class of breakage the hub's reference audit chased down.
Reads a manifest of {router -> [skill folder, ...]} so it needs no access to
the hub tree itself, which the container mounts read-only anyway.

Stdlib only.
"""

import argparse
import json
import sys


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--manifest", required=True,
                    help="JSON: {router: {lane: {skill, exists: bool}}}")
    args = ap.parse_args()

    with open(args.manifest, encoding="utf-8-sig") as fh:
        data = json.load(fh)

    missing = 0
    for router in sorted(data):
        lanes = data[router]
        bad = [lane for lane, spec in lanes.items() if not spec["exists"]]
        if bad:
            missing += len(bad)
            print(f"FALHA  {router}: {len(bad)} alvo(s) inexistente(s)")
            for lane in bad:
                print(f"       {lane} -> {lanes[lane]['skill']}")
        else:
            print(f"ok     {router:<30} {len(lanes):>2} alvos existem")

    print(f"\n{len(data)} routers, {missing} alvo(s) inexistente(s)")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
