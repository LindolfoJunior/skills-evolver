#!/usr/bin/env python3
"""clevel_goal_router.py - deterministic lane router for the c-level-skills area.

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
    "CHIEF_OF_STAFF": {
        "skill": "lpbc_chief-of-staff",
        "path": "skills/lpbc_chief-of-staff",
        "seeds": [],
        "keywords": [
            "chief of staff", "staff", "orchestration", "multi-domain",
            "interaction", "synthesizes", "questions", "synthesiz",
            "convened", "question", "triggers", "company", "complex",
        ],
    },
    "BOARD_MEETING": {
        "skill": "lpbc_board-meeting",
        "path": "skills/lpbc_board-meeting",
        "seeds": [
            "board meeting", "boardroom", "deliberation", "board pack",
            "multi-perspective",
        ],
        "keywords": [
            "board", "meeting", "cross-pollination", "contributions",
            "contribution", "independent", "multi-agent", "extraction",
            "structured", "synthesis", "isolated", "synthesi",
        ],
    },
    "EXECUTIVE_MENTOR": {
        "skill": "lpbc_executive-mentor",
        "path": "skills/lpbc_executive-mentor",
        "seeds": [],
        "keywords": [
            "executive mentor", "executive", "mentor", "post-mortems",
            "stress-tests", "adversarial", "post-mortem", "stress-test",
            "understand", "actually", "avoiding", "dissects", "executiv",
            "founders",
        ],
    },
    "C_LEVEL_AGENTS": {
        "skill": "lpbc_c-level-agents",
        "path": "skills/lpbc_c-level-agents",
        "seeds": [],
        "keywords": [
            "c level agents", "level", "forcing-question", "orchestrating",
            "founder-mode", "orchestrat", "commands", "invoking",
            "pipeline", "command", "virtual", "office", "sprint",
        ],
    },
    "AGENT_PROTOCOL": {
        "skill": "lpbc_agent-protocol",
        "path": "skills/lpbc_agent-protocol",
        "seeds": [],
        "keywords": [
            "agent protocol", "protocol", "cross-functional",
            "communication", "inter-agent", "coordinate", "invocation",
            "prevention", "isolation", "multiple", "response", "defines",
            "formats", "format",
        ],
    },
    "DECISION_LOGGER": {
        "skill": "lpbc_decision-logger",
        "path": "skills/lpbc_decision-logger",
        "seeds": [],
        "keywords": [
            "decision logger", "decision", "logger", "board-meeting",
            "architecture", "transcripts", "board-meet", "transcript",
            "reviewing", "two-layer", "approval", "approved", "checking",
            "invoked",
        ],
    },
}

SAMPLE_GOAL = 'run a structured multi-perspective executive deliberation on this decision'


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
        description="Deterministic lane router for c-level-skills goals.")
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
        "area": "c-level-skills",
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
