#!/usr/bin/env python3
"""engadv_goal_router.py - deterministic lane router for the engineering-advanced-skills area.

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
    "API_DESIGN_REVIEWER": {
        "skill": "lpbc_api-design-reviewer",
        "path": "skills/lpbc_api-design-reviewer",
        "seeds": [],
        "keywords": [
            "api design reviewer", "reviewer", "breaking-change",
            "comprehensive", "establishing", "inconsistent", "conventions",
            "convention", "scorecards", "versioning", "automated",
            "detection", "endpoints", "establish",
        ],
    },
    "MIGRATION_ARCHITECT": {
        "skill": "lpbc_migration-architect",
        "path": "skills/lpbc_migration-architect",
        "seeds": [],
        "keywords": [
            "migration architect", "migration", "compatibility",
            "zero-downtime", "replacement", "generation", "transition",
            "validation", "high-risk", "business", "explicit", "rollback",
            "strategy",
        ],
    },
    "OBSERVABILITY_DESIGNER": {
        "skill": "lpbc_observability-designer",
        "path": "skills/lpbc_observability-designer",
        "seeds": [],
        "keywords": [
            "observability designer", "production-ready", "golden-signals",
            "golden-signal", "refactoring", "monitoring", "combining",
            "designing", "alerting", "includes", "refactor", "metrics",
        ],
    },
    "SLO_ARCHITECT": {
        "skill": "lpbc_slo-architect",
        "path": "skills/lpbc_slo-architect",
        "seeds": [
            "slo", "sli", "error budget", "burn rate", "burn-rate",
            "availability target", "reliability target",
        ],
        "keywords": [
            "slo architect", "error-budget", "google-sre-workbook",
            "slos/slis/error", "multi-window", "composition", "conflicting",
            "aggressive", "definition",
        ],
    },
    "CHAOS_ENGINEERING": {
        "skill": "lpbc_chaos-engineering",
        "path": "skills/lpbc_chaos-engineering",
        "seeds": [
            "chaos", "fault injection", "game day", "blast radius",
        ],
        "keywords": [
            "chaos engineering", "engineering", "chaos-engineering",
            "resilience", "fault-injection", "gameday", "chaos-toolkit",
            "chaos-mesh", "litmus", "gremlin", "aws-fis",
            "feature-flags-architect",
        ],
    },
    "FEATURE_FLAGS_ARCHITECT": {
        "skill": "lpbc_feature-flags-architect",
        "path": "skills/lpbc_feature-flags-architect",
        "seeds": [
            "feature flag", "rollout", "kill switch", "toggle",
        ],
        "keywords": [
            "feature flags architect", "feature", "flags", "feature-flags",
            "progressive-delivery", "kill-switch", "launchdarkly",
            "growthbook", "statsig", "unleash", "flipt",
            "release-engineering",
        ],
    },
    "KUBERNETES_OPERATOR": {
        "skill": "lpbc_kubernetes-operator",
        "path": "skills/lpbc_kubernetes-operator",
        "seeds": [
            "kubernetes", "k8s", "operator", "crd", "helm",
        ],
        "keywords": [
            "kubernetes operator", "controller-runtime", "kubebuilder",
            "operator-sdk", "metacontroller", "kopf", "reconcile", "devops",
            "controllers", "capability", "controller", "validator",
        ],
    },
    "HELM_CHART_BUILDER": {
        "skill": "lpbc_helm-chart-builder",
        "path": "skills/lpbc_helm-chart-builder",
        "seeds": [],
        "keywords": [
            "helm chart builder", "chart", "builder", "development",
            "scaffolding", "dependency", "hardening", "lint/test",
            "openclaw", "policies", "scaffold", "security", "template",
            "helpers",
        ],
    },
    "SECRETS_VAULT_MANAGER": {
        "skill": "lpbc_secrets-vault-manager",
        "path": "skills/lpbc_secrets-vault-manager",
        "seeds": [],
        "keywords": [
            "secrets vault manager", "secrets", "vault", "configure",
            "hashicorp", "integrate", "rotation", "access", "secret",
            "stores", "acces", "azure", "cloud", "stor",
        ],
    },
    "DATABASE_DESIGNER": {
        "skill": "lpbc_database-designer",
        "path": "skills/lpbc_database-designer",
        "seeds": [],
        "keywords": [
            "database designer", "database", "relationships",
            "relationship", "optimize", "between", "queries", "schemas",
            "choose", "schema", "model", "nosql", "query",
        ],
    },
    "COLLAB_PROOF": {
        "skill": "lpbc_collab-proof",
        "path": "skills/lpbc_collab-proof",
        "seeds": [],
        "keywords": [
            "collab proof", "collab", "proof", "retrospective",
            "contribution", "contributed", "understand", "evidence",
            "session", "drove",
        ],
    },
    "AGENTHUB": {
        "skill": "lpbc_agenthub",
        "path": "skills/lpbc_agenthub",
        "seeds": [],
        "keywords": [
            "agenthub", "independently", "competition", "exploration",
            "multi-agent", "approaches", "competing", "evaluated",
            "isolation", "subagents", "variation", "approach", "benefits",
            "multiple",
        ],
    },
    "KARPATHY_CODER": {
        "skill": "lpbc_karpathy-coder",
        "path": "skills/lpbc_karpathy-coder",
        "seeds": [],
        "keywords": [
            "karpathy coder", "coder", "code-quality", "simplicity",
            "surgical-changes", "anti-patterns", "review",
            "overcomplicating", "overcomplicat", "assumptions",
            "assumption", "committing",
        ],
    },
    "LLM_WIKI": {
        "skill": "lpbc_llm-wiki",
        "path": "skills/lpbc_llm-wiki",
        "seeds": [],
        "keywords": [
            "llm wiki", "knowledge-management", "obsidian", "second-brain",
            "rag-alternative", "wiki", "memex", "paper/article/book",
            "cross-references", "cross-referenc", "entity/concept",
            "incrementally", "maintaining",
        ],
    },
}

SAMPLE_GOAL = 'design slo error budgets and the burn-rate alerts'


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
        description="Deterministic lane router for engineering-advanced-skills goals.")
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
        "area": "engineering-advanced-skills",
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
