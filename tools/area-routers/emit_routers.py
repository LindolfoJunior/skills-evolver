#!/usr/bin/env python3
"""emit_routers.py - render one deterministic goal router per area orchestrator.

Reads the lane table produced by derive_lanes.py and prints a JSON object
mapping {relative path -> file content}. The caller writes the files; this
script touches nothing, so it runs fine with the workspace mounted read-only.

Stdlib only.
"""

import argparse
import io
import json
import sys

TEMPLATE = '''#!/usr/bin/env python3
"""{module} - deterministic lane router for the {area} area.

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

LANES = {lanes}

SAMPLE_GOAL = {sample!r}


SEED_WEIGHT = 2  # a curated term outweighs a term derived from prose


def score(text):
    low = text.lower()
    scores, hits = {{}}, {{}}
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
        return {{"decision": "NO_SIGNAL", "exit": 3}}
    if top >= 2 and (second == 0 or top >= 2 * second):
        return {{"decision": "ROUTE", "lane": top_lane, "exit": 0}}
    candidates = [top_lane] + ([second_lane] if second > 0 else [])
    return {{"decision": "ASK", "candidates": candidates, "exit": 2}}


def main():
    ap = argparse.ArgumentParser(
        description="Deterministic lane router for {area} goals.")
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
            print(f"{{lane:<34}} {{spec['skill']}}")
            if spec["seeds"]:
                print(f"  seeds:   {{', '.join(spec['seeds'])}}")
            print(f"  derived: {{', '.join(spec['keywords'])}}")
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

    out = {{
        "area": "{area}",
        "goal": text.strip()[:300],
        "scores": {{k: v for k, v in scores.items() if v}},
        "decision": verdict["decision"],
    }}

    if verdict["decision"] == "ROUTE":
        lane = verdict["lane"]
        out["route_to"] = LANES[lane]["skill"]
        out["skill_path"] = LANES[lane]["path"]
        out["matched_signals"] = hits[lane]
    elif verdict["decision"] == "ASK":
        out["candidates"] = [
            {{"lane": lane, "skill": LANES[lane]["skill"], "score": scores[lane]}}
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
        print(f"Decision: {{out['decision']}}")
        if "route_to" in out:
            print(f"Route to: {{out['route_to']}} ({{out['skill_path']}})")
            print(f"Signals:  {{', '.join(out['matched_signals'])}}")
        elif "candidates" in out:
            names = " vs ".join(c["skill"] for c in out["candidates"])
            print(f"Ambiguous: {{names}} -- ask one clarifying question.")
        else:
            print("No signal -- fall back to the map in SKILL.md.")

    return verdict["exit"]


if __name__ == "__main__":
    sys.exit(main())
'''

# One sample goal per area, worded the way a user would, used by --sample as a
# built-in smoke test. Each must route cleanly to the lane named in SAMPLES.
SAMPLES = {
    "business-growth-skills": (
        "churn is climbing in our mid-market accounts and i need a retention play",
        "CHURN_PREVENTION"),
    "business-operations-skills": (
        "map our onboarding process and find where it stalls",
        "PROCESS_MAPPER"),
    "c-level-skills": (
        "run a structured multi-perspective executive deliberation on this decision",
        "BOARD_MEETING"),
    "commercial-skills": (
        "we need a discount approval policy for the deal desk",
        "DEAL_DESK"),
    "engineering-skills": (
        "scaffold react components and analyze the bundle sizes",
        "SENIOR_FRONTEND"),
    "engineering-advanced-skills": (
        "design slo error budgets and the burn-rate alerts",
        "SLO_ARCHITECT"),
    "finance-skills": (
        "our arr mrr churn ltv cac numbers look off",
        "SAAS_METRICS_COACH"),
    "marketing-skills": (
        "audit the conversion rate on our homepage and signup flow",
        "PAGE_CRO"),
    "pm-skills": (
        "our sprints feel off and the retrospectives never close their actions",
        "SCRUM_MASTER"),
    "product-skills": (
        "design an experiment and pick the success metric",
        "EXPERIMENT_DESIGNER"),
    "ra-qm-skills": (
        "prepare a capa investigation with root cause determination",
        "CAPA_OFFICER"),
    "research-ops-skills": (
        "size the market with tam-sam-som and a survey",
        "MARKET_RESEARCH"),
}

MODULE = {
    "business-growth-skills": "growth_goal_router.py",
    "business-operations-skills": "bizops_goal_router.py",
    "c-level-skills": "clevel_goal_router.py",
    "commercial-skills": "commercial_goal_router.py",
    "engineering-skills": "engineering_goal_router.py",
    "engineering-advanced-skills": "engadv_goal_router.py",
    "finance-skills": "finance_goal_router.py",
    "marketing-skills": "marketing_goal_router.py",
    "pm-skills": "pm_goal_router.py",
    "product-skills": "product_goal_router.py",
    "ra-qm-skills": "raqm_goal_router.py",
    "research-ops-skills": "research_goal_router.py",
}


def render_lanes(lanes):
    """Pretty-print the LANES dict so the generated file stays readable."""
    out = ["{"]
    for lane in lanes:
        out.append(f'    "{lane["lane"]}": {{')
        out.append(f'        "skill": "{lane["skill"]}",')
        out.append(f'        "path": "{lane["path"]}",')
        for field in ("seeds", "keywords"):
            values = lane.get(field) or []
            if not values:
                out.append(f'        "{field}": [],')
                continue
            out.append(f'        "{field}": [')
            line = "           "
            for kw in values:
                piece = f' "{kw}",'
                if len(line) + len(piece) > 76:
                    out.append(line)
                    line = "           "
                line += piece
            if line.strip():
                out.append(line)
            out.append("        ],")
        out.append("    },")
    out.append("}")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--lanes", required=True)
    ap.add_argument("--out-dir", required=True,
                    help="Writable directory; the container exposes /output.")
    args = ap.parse_args()

    with open(args.lanes, encoding="utf-8-sig") as fh:
        table = json.load(fh)

    files, report = {}, []
    for area, lanes in sorted(table.items()):
        if not lanes:
            report.append(f"{area}: sem lanes, pulado")
            continue
        module = MODULE[area]
        sample, expected = SAMPLES[area]
        body = TEMPLATE.format(
            module=module,
            area=area,
            lanes=render_lanes(lanes),
            sample=sample,
        )
        files[f"lpbc_{area}/scripts/{module}"] = body
        report.append(f"{area}: {len(lanes)} lanes -> {module} "
                      f"(sample espera {expected})")

    import os
    for rel, body in files.items():
        dest = os.path.join(args.out_dir, rel.replace("/", os.sep))
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with io.open(dest, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(body)
        print(f"{rel}  ({len(body)} bytes)")

    for line in report:
        print(line, file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
