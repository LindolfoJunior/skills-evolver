#!/usr/bin/env python3
"""bizops_goal_router.py - deterministic lane router for the business-operations-skills area.

Scores a goal against this area's sub-skill lanes using keyword signals and
emits a routing decision the agent can branch on mechanically, instead of
eyeballing the map in SKILL.md.

Exit codes:
  0  confident route emitted (route_to set)
  2  ambiguous -- ask ONE clarifying question naming the top candidates
  3  no signal -- do not guess; fall back to the map in SKILL.md

Each lane carries two keyword sets. "seeds" are hand-picked terms a
practitioner actually types, owned by exactly one lane and worth double.
"keywords" are derived from the target skill's own frontmatter description,
folder name and tags, filtered so that no term is shared by two lanes of this
router and no bare word is common across the hub's catalogue. Regenerate with
`scripts/regen-area-routers.ps1` at the hub root after editing a target
skill's description.

Stdlib only. Deterministic: same text in, same route out.
"""

import argparse
import json
import sys

LANES = {
    "PROCESS_MAPPER": {
        "skill": "lpbc_process-mapper",
        "path": "skills/lpbc_process-mapper",
        "seeds": [
            "process map", "process", "swimlane", "bottleneck", "as-is",
            "to-be", "handoff", "sop", "workflow map",
        ],
        "keywords": [
            "process mapper", "mapper", "bpmn", "cycle-time", "lean",
            "six-sigma", "value-stream", "theory-of-constraints",
            "theory-of-constraint", "customer-onboarding",
            "system-reliability",
        ],
    },
    "VENDOR_MANAGEMENT": {
        "skill": "lpbc_vendor-management",
        "path": "skills/lpbc_vendor-management",
        "seeds": [],
        "keywords": [
            "vendor management", "vendor", "management", "third-party-risk",
            "vendor-management", "saas-management", "tprm", "relationships",
            "credit-claim", "relationship", "classifying", "performance",
            "third-party",
        ],
    },
    "CAPACITY_PLANNER": {
        "skill": "lpbc_capacity-planner",
        "path": "skills/lpbc_capacity-planner",
        "seeds": [],
        "keywords": [
            "capacity planner", "capacity", "planner", "headcount",
            "utilization", "queueing-theory", "ops-planning", "little-law",
            "workforce", "shrinkage-adjusted", "manager-trigger",
            "chro-advisor", "engineering",
        ],
    },
    "INTERNAL_COMMS": {
        "skill": "lpbc_internal-comms",
        "path": "skills/lpbc_internal-comms",
        "seeds": [],
        "keywords": [
            "internal comms", "internal", "comms", "internal-comms",
            "change-management", "adkar", "kotter", "all-hands",
            "town-hall", "prosci", "audience-segmented", "communications",
            "industry-tuned",
        ],
    },
    "KNOWLEDGE_OPS": {
        "skill": "lpbc_knowledge-ops",
        "path": "skills/lpbc_knowledge-ops",
        "seeds": [],
        "keywords": [
            "knowledge ops", "knowledge", "runbook", "knowledge-management",
            "5w2h", "wiki", "ops-documentation",
            "who-what-when-where-why-how-howmuch",
            "notion/confluence/obsidian", "incident-comms", "anti-patterns",
            "incident-comm", "anti-pattern",
        ],
    },
    "PROCUREMENT_OPTIMIZER": {
        "skill": "lpbc_procurement-optimizer",
        "path": "skills/lpbc_procurement-optimizer",
        "seeds": [],
        "keywords": [
            "procurement optimizer", "procurement", "optimizer",
            "spend-categorization", "supplier-consolidation", "unspsc",
            "saas-audit", "purchasing-cycle", "rationalization",
            "recommendations", "categorization", "category-level",
            "recommendation",
        ],
    },
}

SAMPLE_GOAL = 'map our onboarding process and find where it stalls'


SEED_WEIGHT = 2  # a curated term outweighs a term derived from prose


def score(text):
    low = text.lower()
    scores, hits = {}, {}
    for lane, spec in LANES.items():
        seeds = [kw for kw in spec["seeds"] if kw in low]
        derived = [kw for kw in spec["keywords"] if kw in low]
        scores[lane] = SEED_WEIGHT * len(seeds) + len(derived)
        hits[lane] = seeds + derived
    return scores, hits


def decide(scores):
    ranked = sorted(scores.items(), key=lambda kv: (-kv[1], kv[0]))
    (top_lane, top) = ranked[0]
    (second_lane, second) = ranked[1] if len(ranked) > 1 else (None, 0)
    if top == 0:
        return {"decision": "NO_SIGNAL", "exit": 3}
    if top >= 2 and (second == 0 or top >= 2 * second):
        return {"decision": "ROUTE", "lane": top_lane, "exit": 0}
    candidates = [top_lane] + ([second_lane] if second > 0 else [])
    return {"decision": "ASK", "candidates": candidates, "exit": 2}


def main():
    ap = argparse.ArgumentParser(
        description="Deterministic lane router for business-operations-skills goals.")
    src = ap.add_mutually_exclusive_group()
    src.add_argument("--text", help="Goal / inquiry text to classify.")
    src.add_argument("--input", help="Read goal text from a file ('-' for stdin).")
    ap.add_argument("--output", choices=["json", "human"], default="json")
    ap.add_argument("--sample", action="store_true",
                    help="Classify a built-in sample goal and exit.")
    ap.add_argument("--list-lanes", action="store_true",
                    help="Print the lane table and exit 0.")
    args = ap.parse_args()

    if args.list_lanes:
        for lane, spec in LANES.items():
            print(f"{lane:<34} {spec['skill']}")
            if spec["seeds"]:
                print(f"  seeds:   {', '.join(spec['seeds'])}")
            print(f"  derived: {', '.join(spec['keywords'])}")
        return 0

    if args.sample:
        text = SAMPLE_GOAL
    elif args.text:
        text = args.text
    elif args.input:
        text = (sys.stdin.read() if args.input == "-"
                else open(args.input, encoding="utf-8").read())
    else:
        ap.error("one of --text, --input, --sample or --list-lanes is required")

    scores, hits = score(text)
    verdict = decide(scores)

    out = {
        "area": "business-operations-skills",
        "goal": text.strip()[:300],
        "scores": {k: v for k, v in scores.items() if v},
        "decision": verdict["decision"],
    }

    if verdict["decision"] == "ROUTE":
        lane = verdict["lane"]
        out["route_to"] = LANES[lane]["skill"]
        out["skill_path"] = LANES[lane]["path"]
        out["matched_signals"] = hits[lane]
    elif verdict["decision"] == "ASK":
        out["candidates"] = [
            {"lane": lane, "skill": LANES[lane]["skill"], "score": scores[lane]}
            for lane in verdict["candidates"]
        ]
        out["instruction"] = (
            "Ask ONE clarifying question naming the candidate lanes, with a "
            "recommended answer. Never guess silently.")
    else:
        out["instruction"] = (
            "No lane signal. Fall back to the map in SKILL.md; if that is also "
            "unclear, ask the user to restate the goal with the deliverable "
            "named. Do not route on fuzz.")

    if args.output == "json":
        print(json.dumps(out, indent=2, ensure_ascii=False))
    else:
        print(f"Decision: {out['decision']}")
        if "route_to" in out:
            print(f"Route to: {out['route_to']} ({out['skill_path']})")
            print(f"Signals:  {', '.join(out['matched_signals'])}")
        elif "candidates" in out:
            names = " vs ".join(c["skill"] for c in out["candidates"])
            print(f"Ambiguous: {names} -- ask one clarifying question.")
        else:
            print("No signal -- fall back to the map in SKILL.md.")

    return verdict["exit"]


if __name__ == "__main__":
    sys.exit(main())
