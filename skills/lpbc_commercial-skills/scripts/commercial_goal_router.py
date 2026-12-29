#!/usr/bin/env python3
"""commercial_goal_router.py - deterministic lane router for the commercial-skills area.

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
    "PRICING_STRATEGIST": {
        "skill": "lpbc_pricing-strategist",
        "path": "skills/lpbc_pricing-strategist",
        "seeds": [
            "pricing", "price point", "packaging", "tier",
        ],
        "keywords": [
            "pricing strategist", "strategist", "van-westendorp",
            "value-based-pricing", "saas-pricing", "good/better/best",
            "deal-by-deal", "subscription", "discounting", "positioning",
            "sensitivity",
        ],
    },
    "DEAL_DESK": {
        "skill": "lpbc_deal-desk",
        "path": "skills/lpbc_deal-desk",
        "seeds": [
            "deal desk", "discount approval", "quote", "non-standard term",
        ],
        "keywords": [
            "deal-desk", "discount", "margin", "approval", "redline",
            "terms", "named-approver", "auto-approves", "license-back",
            "auto-approv", "multi-year", "quantified",
        ],
    },
    "PARTNERSHIPS_ARCHITECT": {
        "skill": "lpbc_partnerships-architect",
        "path": "skills/lpbc_partnerships-architect",
        "seeds": [],
        "keywords": [
            "partnerships architect", "partnerships", "architect",
            "channel-partners", "joint-gtm", "revshare", "reseller",
            "strategic-alliance", "independent-demand",
            "preferential-terms", "preferential-term", "under-performing",
            "si-consulting",
        ],
    },
    "CHANNEL_ECONOMICS": {
        "skill": "lpbc_channel-economics",
        "path": "skills/lpbc_channel-economics",
        "seeds": [],
        "keywords": [
            "channel economics", "channel", "economics",
            "channel-economics", "cost-to-serve", "channel-mix",
            "channel-roi", "direct-vs-partner", "unit-economics",
            "diminishing-returns", "diminishing-return",
            "sensitivity-tested", "deal-velocity",
        ],
    },
    "COMMERCIAL_POLICY": {
        "skill": "lpbc_commercial-policy",
        "path": "skills/lpbc_commercial-policy",
        "seeds": [],
        "keywords": [
            "commercial policy", "policy", "discount-policy",
            "discount-matrix", "exception-flow", "governance",
            "deal-framework", "commercial-discipline", "contradictions",
            "contradiction", "application", "engagement", "thresholds",
        ],
    },
    "RFP_RESPONDER": {
        "skill": "lpbc_rfp-responder",
        "path": "skills/lpbc_rfp-responder",
        "seeds": [],
        "keywords": [
            "rfp responder", "responder", "shipley", "win-theme",
            "proof-points", "structured-response", "bid-management",
            "response-strategy", "buyer-dictated", "multi-section",
            "questionnaire", "articulating", "nice-to-have",
        ],
    },
    "COMMERCIAL_FORECASTER": {
        "skill": "lpbc_commercial-forecaster",
        "path": "skills/lpbc_commercial-forecaster",
        "seeds": [],
        "keywords": [
            "commercial forecaster", "forecaster", "forecasting",
            "bookings", "cohort", "funnel", "pipeline-math",
            "c-level-advisor/cro-advisor", "commit/best-case/pipe-only",
            "finance/financial-analysis", "finance/financial-analysi",
            "hiring/territory", "high-confidence",
        ],
    },
}

SAMPLE_GOAL = 'we need a discount approval policy for the deal desk'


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
        description="Deterministic lane router for commercial-skills goals.")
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
        "area": "commercial-skills",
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
