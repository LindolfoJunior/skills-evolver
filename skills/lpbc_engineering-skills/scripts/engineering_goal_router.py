#!/usr/bin/env python3
"""engineering_goal_router.py - deterministic lane router for the engineering-skills area.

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
    "SENIOR_ARCHITECT": {
        "skill": "lpbc_senior-architect",
        "path": "skills/lpbc_senior-architect",
        "seeds": [],
        "keywords": [
            "senior architect", "architect", "dependencies", "scalability",
            "dependency", "generating", "technical", "decision", "diagrams",
            "monolith", "plantuml", "diagram", "generat", "mermaid",
        ],
    },
    "SENIOR_FRONTEND": {
        "skill": "lpbc_senior-frontend",
        "path": "skills/lpbc_senior-frontend",
        "seeds": [
            "react", "next js", "tailwind", "bundle size",
        ],
        "keywords": [
            "senior frontend", "frontend", "accessibility", "typescript",
            "analyzing", "reviewing", "projects", "analyz", "bundle",
            "review", "sizes", "size",
        ],
    },
    "SENIOR_BACKEND": {
        "skill": "lpbc_senior-backend",
        "path": "skills/lpbc_senior-backend",
        "seeds": [
            "api endpoint", "database query", "orm", "fastify",
        ],
        "keywords": [
            "senior backend", "backend", "js/express/fastify", "implements",
            "migrations", "postgresql", "implement", "including",
            "migration", "designs", "graphql", "queries", "handle",
            "includ",
        ],
    },
    "SENIOR_FULLSTACK": {
        "skill": "lpbc_senior-fullstack",
        "path": "skills/lpbc_senior-fullstack",
        "seeds": [],
        "keywords": [
            "senior fullstack", "fullstack", "boilerplate", "comparison",
            "complexity", "selection", "codebase", "guidance", "mentions",
            "fastapi", "mention", "django", "stacks",
        ],
    },
    "SENIOR_QA": {
        "skill": "lpbc_senior-qa",
        "path": "skills/lpbc_senior-qa",
        "seeds": [],
        "keywords": [
            "senior qa", "istanbul/lcov", "integration", "configures",
            "playwright", "react/next", "configure", "scaffolds",
            "analyzes", "configur", "fixtures", "scaffold", "improve",
            "library",
        ],
    },
    "SENIOR_DEVOPS": {
        "skill": "lpbc_senior-devops",
        "path": "skills/lpbc_senior-devops",
        "seeds": [
            "ci/cd", "pipeline", "docker", "terraform", "deploy",
        ],
        "keywords": [
            "senior devops", "devops", "containerization", "comprehensive",
            "automation", "platforms", "processes", "managing", "platform",
            "process", "azure", "devop", "manag", "implementing monitoring",
        ],
    },
    "SENIOR_SECURITY": {
        "skill": "lpbc_senior-security",
        "path": "skills/lpbc_senior-security",
        "seeds": [],
        "keywords": [
            "senior security", "security", "data-flow-diagram",
            "pen-testing", "everything", "pen-test", "response", "everyth",
            "hunting", "posture", "routing", "sibling", "secret", "stride",
        ],
    },
    "SENIOR_DATA_ENGINEER": {
        "skill": "lpbc_senior-data-engineer",
        "path": "skills/lpbc_senior-data-engineer",
        "seeds": [],
        "keywords": [
            "senior data engineer", "troubleshooting", "orchestration",
            "troubleshoot", "governance", "expertise", "workflows",
            "scalable", "workflow", "airflow", "dataops", "etl/elt",
            "dataop",
        ],
    },
    "SENIOR_ML_ENGINEER": {
        "skill": "lpbc_senior-ml-engineer",
        "path": "skills/lpbc_senior-ml-engineer",
        "seeds": [],
        "keywords": [
            "senior ml engineer", "productionizing", "productioniz",
            "integrating", "operational", "kubernetes", "concerns",
            "integrat", "kubeflow", "kubernet", "research", "concern",
            "focused",
        ],
    },
    "SENIOR_DATA_SCIENTIST": {
        "skill": "lpbc_senior-data-scientist",
        "path": "skills/lpbc_senior-data-scientist",
        "seeds": [],
        "keywords": [
            "senior data scientist", "scientist",
            "difference-in-differences", "difference-in-differenc",
            "cross-validated", "classification", "two-proportion",
            "observational", "scikit-learn", "specialising", "data-driven",
            "experiments", "statistical", "translating",
        ],
    },
    "SENIOR_COMPUTER_VISION": {
        "skill": "lpbc_senior-computer-vision",
        "path": "skills/lpbc_senior-computer-vision",
        "seeds": [],
        "keywords": [
            "senior computer vision", "computer", "vision", "onnx/tensorrt",
            "segmentation", "mmdetection", "transformer", "ultralytics",
            "yolo/faster", "detectron2", "frameworks", "r-cnn/detr",
            "ultralytic", "detection",
        ],
    },
    "SENIOR_SECOPS": {
        "skill": "lpbc_senior-secops",
        "path": "skills/lpbc_senior-secops",
        "seeds": [],
        "keywords": [
            "senior secops", "secops", "vulnerabilities", "vulnerability",
            "verification", "application", "penetration", "remediation",
            "compliance", "conducting", "management", "responding",
            "automates", "enforcing",
        ],
    },
    "SENIOR_PROMPT_ENGINEER": {
        "skill": "lpbc_senior-prompt-engineer",
        "path": "skills/lpbc_senior-prompt-engineer",
        "seeds": [],
        "keywords": [
            "senior prompt engineer", "prompt", "structured-output",
            "configurations", "model-agnostic", "configuration",
            "faithfulness", "eval-driven", "faithfulnes", "agent/tool",
            "token/cost", "validation", "budgeting",
        ],
    },
}

SAMPLE_GOAL = 'scaffold react components and analyze the bundle sizes'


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
        description="Deterministic lane router for engineering-skills goals.")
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
        "area": "engineering-skills",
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
