#!/usr/bin/env python3
"""raqm_goal_router.py - deterministic lane router for the ra-qm-skills area.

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
    "REGULATORY_AFFAIRS_HEAD": {
        "skill": "lpbc_regulatory-affairs-head",
        "path": "skills/lpbc_regulatory-affairs-head",
        "seeds": [],
        "keywords": [
            "regulatory affairs head", "regulatory", "affairs",
            "pre-submission", "intelligence", "multi-market", "coordinates",
            "submissions", "deficiency", "strategies", "submission",
            "coordinat", "documents", "maintains",
        ],
    },
    "QUALITY_MANAGER_QMR": {
        "skill": "lpbc_quality-manager-qmr",
        "path": "skills/lpbc_quality-manager-qmr",
        "seeds": [],
        "keywords": [
            "quality manager qmr", "responsibilities", "responsibility",
            "performance", "responsible", "exercising", "leadership",
            "monitoring", "objectives", "oversight", "objectiv", "exercis",
            "leading",
        ],
    },
    "QUALITY_MANAGER_QMS_ISO13485": {
        "skill": "lpbc_quality-manager-qms-iso13485",
        "path": "skills/lpbc_quality-manager-qms-iso13485",
        "seeds": [
            "iso 13485", "iso13485", "qms",
        ],
        "keywords": [
            "quality manager qms iso13485", "organizations", "organization",
            "maintenance", "auditing", "programs", "actions", "program",
            "action", "useful", "preparation regulatory",
        ],
    },
    "RISK_MANAGEMENT_SPECIALIST": {
        "skill": "lpbc_risk-management-specialist",
        "path": "skills/lpbc_risk-management-specialist",
        "seeds": [],
        "keywords": [
            "risk management specialist", "management", "post-production",
            "identification", "acceptability", "benefit-risk", "throughout",
            "lifecycle", "residual", "product", "hazard", "matrix", "14971",
            "fault",
        ],
    },
    "CAPA_OFFICER": {
        "skill": "lpbc_capa-officer",
        "path": "skills/lpbc_capa-officer",
        "seeds": [
            "capa", "root cause", "corrective action", "preventive action",
            "nonconformance", "8d", "deviation",
        ],
        "keywords": [
            "capa officer", "investigations", "effectiveness",
            "investigation", "effectivenes", "optimization", "diagrams",
            "fishbone", "tracking", "diagram", "metrics", "metric", "5-why",
        ],
    },
    "QUALITY_DOCUMENTATION_MANAGER": {
        "skill": "lpbc_quality-documentation-manager",
        "path": "skills/lpbc_quality-documentation-manager",
        "seeds": [],
        "keywords": [
            "quality documentation manager", "documentation", "electronic",
            "procedures", "numbering", "signature", "procedur", "version",
            "change", "number", "part", "workflows document",
            "control workflows",
        ],
    },
    "QMS_AUDIT_EXPERT": {
        "skill": "lpbc_qms-audit-expert",
        "path": "skills/lpbc_qms-audit-expert",
        "seeds": [],
        "keywords": [
            "qms audit expert", "executing", "execution", "expertise",
            "external", "execut", "nonconformity classification",
            "classifying findings", "findings preparing",
            "capa verification", "planning internal", "13485 internal",
        ],
    },
    "ISMS_AUDIT_EXPERT": {
        "skill": "lpbc_isms-audit-expert",
        "path": "skills/lpbc_isms-audit-expert",
        "seeds": [],
        "keywords": [
            "isms audit expert", "nonconformities", "applicability",
            "nonconformity", "requirements", "requirement", "risk-based",
            "statement", "classify", "generate", "plans", "stage", "plan",
        ],
    },
    "INFORMATION_SECURITY_MANAGER_ISO27001": {
        "skill": "lpbc_information-security-manager-iso27001",
        "path": "skills/lpbc_information-security-manager-iso27001",
        "seeds": [
            "iso 27001", "iso27001", "isms", "annex a",
            "statement of applicability",
        ],
        "keywords": [
            "information security manager iso27001", "information",
            "security", "healthcare", "responding", "designing",
            "incidents", "verifying", "incident", "pursuing", "respond",
            "verify", "27002",
        ],
    },
    "MDR_745_SPECIALIST": {
        "skill": "lpbc_mdr-745-specialist",
        "path": "skills/lpbc_mdr-745-specialist",
        "seeds": [
            "mdr", "2017/745", "technical file", "udi",
        ],
        "keywords": [
            "mdr 745 specialist", "gap-checking", "integration",
            "gap-check", "schedules", "clinical", "pms/psur", "schedule",
            "cadence", "eudamed", "schedul", "ii/iii", "class", "rules",
        ],
    },
    "FDA_CONSULTANT_SPECIALIST": {
        "skill": "lpbc_fda-consultant-specialist",
        "path": "skills/lpbc_fda-consultant-specialist",
        "seeds": [
            "fda", "510(k)", "510k", "qsr", "21 cfr",
        ],
        "keywords": [
            "fda consultant specialist", "consultant", "incorporates",
            "equivalence", "substantial", "2026-02-02", "incorporat",
            "predicate", "premarket", "reference", "formerly", "guidance",
            "/pma/de", "pathway",
        ],
    },
    "GDPR_DSGVO_EXPERT": {
        "skill": "lpbc_gdpr-dsgvo-expert",
        "path": "skills/lpbc_gdpr-dsgvo-expert",
        "seeds": [
            "gdpr", "dsgvo", "dpia", "data subject", "lgpd",
        ],
        "keywords": [
            "gdpr dsgvo expert", "determinations", "automation",
            "generation", "protection", "codebases", "generates",
            "one-month", "deadline", "codebas", "counsel", "generat",
        ],
    },
    "EU_AI_ACT_SPECIALIST": {
        "skill": "lpbc_eu-ai-act-specialist",
        "path": "skills/lpbc_eu-ai-act-specialist",
        "seeds": [
            "ai act", "high-risk ai", "annex iv", "2024/1689",
        ],
        "keywords": [
            "eu ai act specialist", "organizational", "representative",
            "article-level", "limited-risk", "minimal-risk", "distributor",
            "obligations", "operational", "authorized", "conformity",
            "obligation", "prohibited", "regulation",
        ],
    },
    "ISO42001_SPECIALIST": {
        "skill": "lpbc_iso42001-specialist",
        "path": "skills/lpbc_iso42001-specialist",
        "seeds": [
            "iso 42001", "iso42001", "aims",
        ],
        "keywords": [
            "iso42001 specialist", "compliance-team-eu-ai-act",
            "onboarding", "satisfies", "12-month", "existing", "register",
            "clauses", "iso/iec", "onboard", "satisfy", "cycles", "42001",
        ],
    },
    "SOC2_COMPLIANCE": {
        "skill": "lpbc_soc2-compliance",
        "path": "skills/lpbc_soc2-compliance",
        "seeds": [
            "soc 2", "soc2", "trust service", "type ii",
        ],
        "keywords": [
            "soc2 compliance", "compliance", "readiness", "criteria",
            "matrices", "readines", "collect", "perform", "assess",
            "matric", "asses", "build", "trust", "type",
        ],
    },
}

SAMPLE_GOAL = 'prepare a capa investigation with root cause determination'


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
        description="Deterministic lane router for ra-qm-skills goals.")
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
        "area": "ra-qm-skills",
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
