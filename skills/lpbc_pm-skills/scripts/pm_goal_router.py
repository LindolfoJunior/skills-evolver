#!/usr/bin/env python3
"""pm_goal_router.py - deterministic lane router for the pm-skills area.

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
    "SENIOR_PM": {
        "skill": "lpbc_senior-pm",
        "path": "skills/lpbc_senior-pm",
        "seeds": [
            "project health", "raid", "portfolio", "risk register",
        ],
        "keywords": [
            "senior pm", "multi-dimensional", "enterprise-scale",
            "executive-level", "prioritization", "transformation",
            "methodologies", "multi-million", "dependencies",
            "optimization", "quantitative", "assessments", "initiatives",
            "methodology",
        ],
    },
    "SCRUM_MASTER": {
        "skill": "lpbc_scrum-master",
        "path": "skills/lpbc_scrum-master",
        "seeds": [
            "sprint", "retro", "velocity", "standup", "burndown",
        ],
        "keywords": [
            "scrum master", "scrum", "master", "improvement-velocity",
            "confidence-interval", "high-performing", "multi-dimension",
            "retrospectives", "retrospective", "facilitation",
            "high-perform", "retrospectiv", "action-item", "data-driven",
        ],
    },
    "JIRA_EXPERT": {
        "skill": "lpbc_jira-expert",
        "path": "skills/lpbc_jira-expert",
        "seeds": [
            "jql", "jira", "epic link", "board config",
        ],
        "keywords": [
            "jira expert", "configuring", "automation", "dashboards",
            "operations", "performing", "dashboard", "designing",
            "discovery", "operation", "technical", "configur", "features",
            "searches",
        ],
    },
    "CONFLUENCE_EXPERT": {
        "skill": "lpbc_confluence-expert",
        "path": "skills/lpbc_confluence-expert",
        "seeds": [],
        "keywords": [
            "confluence expert", "confluence", "collaborative",
            "documentation", "hierarchies", "restructure", "standardise",
            "configures", "permission", "taxonomies", "establish",
            "hierarchy", "knowledge", "standards",
        ],
    },
    "ATLASSIAN_ADMIN": {
        "skill": "lpbc_atlassian-admin",
        "path": "skills/lpbc_atlassian-admin",
        "seeds": [],
        "keywords": [
            "atlassian admin", "admin", "configuration", "integrations",
            "integration", "marketplace", "organizing", "bitbucket",
            "configure", "policies", "products", "security", "settings",
        ],
    },
    "ATLASSIAN_TEMPLATES": {
        "skill": "lpbc_atlassian-templates",
        "path": "skills/lpbc_atlassian-templates",
        "seeds": [],
        "keywords": [
            "atlassian templates", "templates", "creator/modifier",
            "standardized", "blueprints", "components", "generation",
            "automated", "blueprint", "component", "modifying", "reusable",
            "template",
        ],
    },
    "MEETING_ANALYZER": {
        "skill": "lpbc_meeting-analyzer",
        "path": "skills/lpbc_meeting-analyzer",
        "seeds": [],
        "keywords": [
            "meeting analyzer", "meeting", "analyzer", "anti-patterns",
            "anti-pattern", "transcripts", "actionable", "behavioral",
            "recordings", "transcript", "avoidance", "fireflies",
            "recording",
        ],
    },
    "TEAM_COMMUNICATIONS": {
        "skill": "lpbc_team-communications",
        "path": "skills/lpbc_team-communications",
        "seeds": [],
        "keywords": [
            "team communications", "communications",
            "progress/plans/problems", "progress/plans/problem",
            "company-wide", "newsletters", "leadership", "newsletter",
            "audiences", "something", "summarize", "teammates", "incident",
        ],
    },
}

SAMPLE_GOAL = 'our sprints feel off and the retrospectives never close their actions'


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
        description="Deterministic lane router for pm-skills goals.")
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
        "area": "pm-skills",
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
