#!/usr/bin/env python3
"""marketing_goal_router.py - deterministic lane router for the marketing-skills area.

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
    "MARKETING_OPS": {
        "skill": "lpbc_marketing-ops",
        "path": "skills/lpbc_marketing-ops",
        "seeds": [],
        "keywords": [
            "marketing ops", "orchestrating", "coordinating", "multi-skill",
            "coordinate", "orchestrat", "priorities", "coordinat",
            "ecosystem", "analytic", "priority", "central",
        ],
    },
    "MARKETING_STRATEGY_PMM": {
        "skill": "lpbc_marketing-strategy-pmm",
        "path": "skills/lpbc_marketing-strategy-pmm",
        "seeds": [],
        "keywords": [
            "marketing strategy pmm", "international", "deliverables",
            "intelligence", "battlecards", "competitive", "positioning",
            "battlecard", "definition", "deliverabl", "enablement",
            "statements",
        ],
    },
    "MARKETING_DEMAND_ACQUISITION": {
        "skill": "lpbc_marketing-demand-acquisition",
        "path": "skills/lpbc_marketing-demand-acquisition",
        "seeds": [],
        "keywords": [
            "marketing demand acquisition", "demand", "acquisition",
            "internationally", "multi-channel", "plg/sales-led",
            "eu/us/canada", "partnerships", "calibration", "partnership",
            "benchmarks", "generation", "structures",
        ],
    },
    "CONTENT_PRODUCTION": {
        "skill": "lpbc_content-production",
        "path": "skills/lpbc_content-production",
        "seeds": [],
        "keywords": [
            "content production", "content", "published-ready",
            "repurposing", "end-to-end", "captions", "repurpos", "article",
            "caption", "execute", "blank", "draft", "guide", "piece",
        ],
    },
    "SEO_AUDIT": {
        "skill": "lpbc_seo-audit",
        "path": "skills/lpbc_seo-audit",
        "seeds": [
            "seo", "core web vitals", "crawl", "indexacao", "sitemap",
        ],
        "keywords": [
            "seo audit", "audit", "local/internacional/e-commerce",
            "rastreamento/indexa", "metadados/open", "bing/indexnow",
            "monitoramento", "antes/depois", "diagnosticar", "estruturados",
            "overviews/ai", "antes/depoi", "arquitetura", "estruturado",
        ],
    },
    "AEO": {
        "skill": "lpbc_aeo",
        "path": "skills/lpbc_aeo",
        "seeds": [],
        "keywords": [
            "aeo", "citation-friendly", "authoritative", "llm-generated",
            "integration", "stdlib-only", "audiences", "responses",
            "ai-first", "auditing", "citation", "distinct", "language",
            "markdown",
        ],
    },
    "PAGE_CRO": {
        "skill": "lpbc_page-cro",
        "path": "skills/lpbc_page-cro",
        "seeds": [
            "conversion rate", "cro", "landing page", "signup flow",
        ],
        "keywords": [
            "page cro", "signup/registration", "signup-flow-cro",
            "popups/modals", "popups/modal", "conversions", "post-signup",
            "activation", "conversion", "converting", "popup-cro",
            "form-cro", "homepage", "increase",
        ],
    },
    "PAID_ADS": {
        "skill": "lpbc_paid-ads",
        "path": "skills/lpbc_paid-ads",
        "seeds": [],
        "keywords": [
            "paid ads", "facebook/instagram", "retargeting", "targeting",
            "twitter/x", "creation", "creative", "retarget", "target",
            "copy", "campaign strategy", "paid advertising",
            "covers campaign", "ad platforms",
        ],
    },
    "SOCIAL_MEDIA_MANAGER": {
        "skill": "lpbc_social-media-manager",
        "path": "skills/lpbc_social-media-manager",
        "seeds": [],
        "keywords": [
            "social media manager", "social", "media", "engagement",
            "individual", "management", "calendars", "community",
            "followers", "calendar", "follower", "presence", "develop",
            "writing",
        ],
    },
    "CAMPAIGN_ANALYTICS": {
        "skill": "lpbc_campaign-analytics",
        "path": "skills/lpbc_campaign-analytics",
        "seeds": [],
        "keywords": [
            "campaign analytics", "campaign", "calculating", "calculation",
            "multi-touch", "analyzes", "calculat", "metrics", "analyz",
            "funnel", "metric", "rates", "rate",
        ],
    },
    "LAUNCH_STRATEGY": {
        "skill": "lpbc_launch-strategy",
        "path": "skills/lpbc_launch-strategy",
        "seeds": [],
        "keywords": [
            "launch strategy", "launch", "announcement", "checklist",
            "momentum", "waitlist", "channel", "ongoing", "release",
            "access", "phased", "update", "acces",
        ],
    },
    "EMAIL_SEQUENCE": {
        "skill": "lpbc_email-sequence",
        "path": "skills/lpbc_email-sequence",
        "seeds": [],
        "keywords": [
            "email sequence", "email", "sequence", "re-engagement",
            "automation", "onboarding", "automated", "lifecycle", "nurture",
            "onboard", "program", "welcome", "in-app", "drip",
        ],
    },
}

SAMPLE_GOAL = 'audit the conversion rate on our homepage and signup flow'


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
        description="Deterministic lane router for marketing-skills goals.")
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
        "area": "marketing-skills",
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
