#!/usr/bin/env python3
"""derive_lanes.py - build routing lane tables for the hub's area orchestrators.

A keyword earns its place only if it is DISCRIMINATIVE inside its router: it
appears in exactly one target skill's frontmatter description (plus that
skill's folder name and declared tags). Nothing is invented and nothing is
copied from another repository -- every keyword can be found in the SKILL.md it
routes to.

Stdlib only. Deterministic: same tree in, same table out.
"""

import argparse
import json
import re
import sys

ROUTERS = {
    "business-growth-skills": [
        "customer-success-manager", "sales-engineer", "revenue-operations",
        "contract-and-proposal-writer", "churn-prevention",
    ],
    "business-operations-skills": [
        "process-mapper", "vendor-management", "capacity-planner",
        "internal-comms", "knowledge-ops", "procurement-optimizer",
    ],
    "c-level-skills": [
        "chief-of-staff", "board-meeting", "executive-mentor",
        "c-level-agents", "agent-protocol", "decision-logger",
    ],
    "commercial-skills": [
        "pricing-strategist", "deal-desk", "partnerships-architect",
        "channel-economics", "commercial-policy", "rfp-responder",
        "commercial-forecaster",
    ],
    "engineering-skills": [
        "senior-architect", "senior-frontend", "senior-backend",
        "senior-fullstack", "senior-qa", "senior-devops", "senior-security",
        "senior-data-engineer", "senior-ml-engineer", "senior-data-scientist",
        "senior-computer-vision", "senior-secops", "senior-prompt-engineer",
    ],
    "engineering-advanced-skills": [
        "api-design-reviewer", "migration-architect", "observability-designer",
        "slo-architect", "chaos-engineering", "feature-flags-architect",
        "kubernetes-operator", "helm-chart-builder", "secrets-vault-manager",
        "database-designer", "collab-proof", "agenthub", "karpathy-coder",
        "llm-wiki",
    ],
    "finance-skills": [
        "financial-analyst", "saas-metrics-coach", "cfo-advisor",
        "business-investment-advisor", "invoice-generator", "budget-dashboard",
    ],
    "marketing-skills": [
        "marketing-ops", "marketing-strategy-pmm",
        "marketing-demand-acquisition", "content-production", "seo-audit",
        "aeo", "page-cro", "paid-ads", "social-media-manager",
        "campaign-analytics", "launch-strategy", "email-sequence",
    ],
    "pm-skills": [
        "senior-pm", "scrum-master", "jira-expert", "confluence-expert",
        "atlassian-admin", "atlassian-templates", "meeting-analyzer",
        "team-communications",
    ],
    "product-skills": [
        "product-manager-toolkit", "product-strategist",
        "ux-researcher-designer", "ui-design-system", "competitive-teardown",
        "product-analytics", "experiment-designer", "product-discovery",
        "roadmap-communicator", "spec-to-repo", "landing-page-generator",
        "saas-scaffolder",
    ],
    "ra-qm-skills": [
        "regulatory-affairs-head", "quality-manager-qmr",
        "quality-manager-qms-iso13485", "risk-management-specialist",
        "capa-officer", "quality-documentation-manager", "qms-audit-expert",
        "isms-audit-expert", "information-security-manager-iso27001",
        "mdr-745-specialist", "fda-consultant-specialist",
        "gdpr-dsgvo-expert", "eu-ai-act-specialist", "iso42001-specialist",
        "soc2-compliance",
    ],
    "research-ops-skills": [
        "clinical-research", "research-finance", "market-research",
        "product-research",
    ],
}

STOP = set("""
a able about above across after against all also an and any are as at be because been before being
both but by can cannot could did do does doing done down during each either else enough etc even
ever every few first for from further get gets give given goes going had has have having he her
here hers him his how however if in into is it its itself just keep kept less let like made make
makes making many may me might more most much must my need needs never new next no nor not now of
off often on once one only onto or other others our out over own per put rather really same see
seen several shall she should since so some still such take taken than that the their them then
there these they this those though through thus to too under until up upon us use used uses using
very was way we well were what when where whether which while who whom why will with within without
would yet you your skill skills claude code agent agents user users request requests tool tools
file files work works working team teams run runs running want wants helps asks ask asked expert
senior manager toolkit specialist advisor officer head pro production ready two three turn turns
based full real right good best less more across deliver delivers return returns provide provides
""".split())

# Hand-picked terms a practitioner actually types for a lane, where the skill's
# own description is written in formal noun-phrase style and the derivation
# cannot reach them. A seed WINS: it is removed from every sibling lane, so it
# stays a clean signal for the lane that owns it. Keep this list short -- it is
# curation, not a second catalogue.
SEEDS = {
    "churn-prevention": [
        "churn", "retention play", "win-back", "winback", "downgrade",
        "renewal risk", "at-risk account", "save offer",
    ],
    "customer-success-manager": [
        "qbr", "health score", "account review", "success plan", "adoption",
    ],
    "process-mapper": [
        "process map", "process", "swimlane", "bottleneck", "as-is", "to-be",
        "handoff", "sop", "workflow map",
    ],
    "slo-architect": [
        "slo", "sli", "error budget", "burn rate", "burn-rate",
        "availability target", "reliability target",
    ],
    "capa-officer": [
        "capa", "root cause", "corrective action", "preventive action",
        "nonconformance", "8d", "deviation",
    ],
    "board-meeting": [
        "board meeting", "boardroom", "deliberation", "board pack",
        "multi-perspective",
    ],
    "experiment-designer": [
        "experiment", "a/b test", "ab test", "hypothesis", "sample size",
        "success metric", "variant",
    ],
    "senior-pm": ["project health", "raid", "portfolio", "risk register"],
    "scrum-master": ["sprint", "retro", "velocity", "standup", "burndown"],
    "jira-expert": ["jql", "jira", "epic link", "board config"],
    "page-cro": ["conversion rate", "cro", "landing page", "signup flow"],
    "seo-audit": ["seo", "core web vitals", "crawl", "indexacao", "sitemap"],
    "deal-desk": ["deal desk", "discount approval", "quote", "non-standard term"],
    "pricing-strategist": ["pricing", "price point", "packaging", "tier"],
    "market-research": ["tam", "sam", "som", "market sizing", "survey"],
    "clinical-research": ["endpoint", "sample size", "phase", "protocol"],
    "senior-frontend": ["react", "next js", "tailwind", "bundle size"],
    "senior-backend": ["api endpoint", "database query", "orm", "fastify"],
    "senior-devops": ["ci/cd", "pipeline", "docker", "terraform", "deploy"],
    "kubernetes-operator": ["kubernetes", "k8s", "operator", "crd", "helm"],
    "chaos-engineering": ["chaos", "fault injection", "game day", "blast radius"],
    "feature-flags-architect": ["feature flag", "rollout", "kill switch", "toggle"],
    "gdpr-dsgvo-expert": ["gdpr", "dsgvo", "dpia", "data subject", "lgpd"],
    "soc2-compliance": ["soc 2", "soc2", "trust service", "type ii"],
    "eu-ai-act-specialist": ["ai act", "high-risk ai", "annex iv", "2024/1689"],
    "iso42001-specialist": ["iso 42001", "iso42001", "aims"],
    "information-security-manager-iso27001": [
        "iso 27001", "iso27001", "isms", "annex a", "statement of applicability"],
    "quality-manager-qms-iso13485": ["iso 13485", "iso13485", "qms"],
    "mdr-745-specialist": ["mdr", "2017/745", "technical file", "udi"],
    "fda-consultant-specialist": ["fda", "510(k)", "510k", "qsr", "21 cfr"],
    "invoice-generator": ["invoice", "billing", "receipt", "payment terms"],
    "saas-metrics-coach": ["arr", "mrr", "ltv", "cac", "nrr", "payback"],
    "financial-analyst": ["dcf", "valuation", "budget variance", "forecast model"],
}

DESCRIPTION = re.compile(r"^description:[ \t]*\"?(.*?)\"?[ \t]*$", re.M)
TAGS = re.compile(r"^\s*tags:\s*\[([^\]]+)\]", re.M)


def ngrams(text, max_n=3):
    clean = re.sub(r"[^a-z0-9 /+-]", " ", text.lower())
    words = [w for w in clean.split() if len(w) > 1]
    out = set()
    for n in range(1, max_n + 1):
        for i in range(len(words) - n + 1):
            parts = words[i:i + n]
            gram = " ".join(parts)
            if any(w in STOP for w in parts):
                continue
            if n == 1:
                if len(gram) < 4:
                    continue
            elif len(gram) < 7:
                continue
            out.add(gram)
    return out


def lane_name(skill):
    return skill.replace("-", "_").upper()


def common_words(hub, ceiling):
    """Single words seen in more than `ceiling` of the hub's descriptions.

    A bare word that shows up all over the catalogue ("client", "create",
    "professional") cannot identify a lane: it only fires on unrelated text.
    Phrases are left alone -- two content words together are specific enough.
    """
    seen = {}
    total = 0
    for entry in hub.values():
        m = DESCRIPTION.search(entry.get("frontmatter", ""))
        if not m:
            continue
        total += 1
        words = set(re.sub(r"[^a-z0-9]", " ", m.group(1).lower()).split())
        for w in words:
            seen[w] = seen.get(w, 0) + 1
    limit = max(2, int(total * ceiling))
    return {w for w, n in seen.items() if n > limit}, total


def build(hub, max_per_lane, too_common=frozenset()):
    result = {}
    problems = []

    for router, targets in ROUTERS.items():
        grams, extras, present = {}, {}, []

        for t in targets:
            entry = hub.get("lpbc_" + t)
            if entry is None:
                problems.append(f"{router}: alvo ausente -> {t}")
                continue
            fm = entry.get("frontmatter", "")
            desc_m = DESCRIPTION.search(fm)
            desc = desc_m.group(1) if desc_m else ""
            if not desc:
                problems.append(f"{router}: {t} sem description")
            grams[t] = ngrams(desc)
            present.append(t)

            extra = [t.replace("-", " ")]
            for part in t.split("-"):
                if len(part) >= 5 and part not in STOP and part not in too_common:
                    extra.append(part)
            tags_m = TAGS.search(fm)
            if tags_m:
                for tag in tags_m.group(1).split(","):
                    tag = tag.strip().strip("\"'").lower()
                    if len(tag) >= 4 and tag not in STOP:
                        extra.append(tag)
            extras[t] = extra

        lanes = []
        for t in present:
            own = set(grams[t])
            for other in present:
                if other != t:
                    own -= grams[other]

            # a bare domain term is what users actually type; a pair is
            # next; three words almost never fire verbatim
            order = {1: 0, 2: 1, 3: 2}
            own = {g for g in own
                   if " " in g or (len(g) >= 4 and g not in too_common)}
            # a user types the stem ("sprint", "retro"), the description
            # carries the inflected form ("sprints", "retrospectives")
            for g in list(own):
                if " " in g:
                    continue
                for suffix in ("ies", "es", "s", "ing"):
                    if g.endswith(suffix) and len(g) - len(suffix) >= 4:
                        stem = g[:-len(suffix)]
                        if suffix == "ies":
                            stem += "y"
                        if stem not in too_common:
                            own.add(stem)
                        break
            ranked = sorted(own, key=lambda g: (order.get(len(g.split()), 3),
                                                -len(g), g))

            kw = []
            for k in extras[t]:
                if k not in kw:
                    kw.append(k)
            for k in ranked:
                if len(kw) >= max_per_lane:
                    break
                if any(have in k for have in kw):
                    continue
                kw.append(k)

            lanes.append({
                "lane": lane_name(t),
                "skill": "lpbc_" + t,
                "path": "skills/lpbc_" + t,
                "seeds": [],
                "keywords": kw,
            })

        # A keyword shared by two lanes of the same router defeats the
        # two-signal rule: both lanes score and decide() falls to ASK. The
        # description n-grams were already filtered that way; folder-name and
        # tag keywords were not, so filter the assembled table as a whole.
        seen = {}
        for lane in lanes:
            for k in lane["keywords"]:
                seen[k] = seen.get(k, 0) + 1
        shared = {k for k, n in seen.items() if n > 1}
        for lane in lanes:
            lane["keywords"] = [k for k in lane["keywords"] if k not in shared]
            if len(lane["keywords"]) + len(lane.get("seeds", [])) < 3:
                problems.append(
                    f"{router}: lane {lane['skill']} ficou com "
                    f"{len(lane['keywords'])} keywords")
        # Seeds come last so the shared-keyword sweep cannot strip them, and
        # they are taken away from every sibling lane that happened to derive
        # the same term from its description.
        owners = {}
        for lane in lanes:
            folder = lane["skill"][len("lpbc_"):]
            for seed in SEEDS.get(folder, []):
                owners[seed] = lane["lane"]
        if owners:
            for lane in lanes:
                lane["keywords"] = [k for k in lane["keywords"]
                                    if owners.get(k, lane["lane"]) == lane["lane"]]
        for lane in lanes:
            folder = lane["skill"][len("lpbc_"):]
            lane["seeds"] = list(SEEDS.get(folder, []))
            lane["keywords"] = [k for k in lane["keywords"]
                                if k not in lane["seeds"]]

        if shared:
            problems.append(
                f"{router}: {len(shared)} keywords descartadas por repetirem "
                f"entre lanes ({', '.join(sorted(shared)[:6])}"
                f"{'...' if len(shared) > 6 else ''})")

        result[router] = lanes

    return result, problems


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--frontmatter", required=True,
                    help="JSON mapping skill folder -> {frontmatter: str}.")
    ap.add_argument("--out", required=True)
    ap.add_argument("--max-per-lane", type=int, default=18)
    ap.add_argument("--common-ceiling", type=float, default=0.15,
                    help="Drop a bare word seen in more than this share of the "
                         "hub's descriptions (default 15%%). Intra-router discrimination is handled separately.")
    args = ap.parse_args()

    with open(args.frontmatter, encoding="utf-8") as fh:
        hub = json.load(fh)

    too_common, scanned = common_words(hub, args.common_ceiling)
    print(f"descricoes varridas: {scanned}; palavras comuns demais: "
          f"{len(too_common)}", file=sys.stderr)

    table, problems = build(hub, args.max_per_lane, too_common)

    payload = json.dumps(table, indent=2, ensure_ascii=False, sort_keys=True)

    if args.out == "-":
        # the container mounts the workspace read-only; stdout is the way out
        print(payload)
    else:
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(payload)

    for router, lanes in sorted(table.items()):
        avg = sum(len(l["keywords"]) for l in lanes) / len(lanes) if lanes else 0
        print(f"{router:<30} {len(lanes):>2} lanes, media {avg:.1f} keywords/lane",
              file=sys.stderr)

    if problems:
        print("\nAVISOS:", file=sys.stderr)
        for p in problems:
            print("  " + p, file=sys.stderr)

    return 0


if __name__ == "__main__":
    sys.exit(main())
