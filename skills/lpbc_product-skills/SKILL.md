---
name: "lpbc_product-skills"
description: "Router/index for the 12 product skills bundled in this plugin (RICE prioritization, OKRs, UX research, design tokens, competitive teardown, analytics, experiments, discovery, roadmaps, spec-to-repo, landing pages, SaaS scaffolding). Use when a product request doesn't obviously match one skill and you need to pick the right one (e.g., 'help me prioritize features', 'plan a product experiment')."
version: 2.9.0
author: Alireza Rezvani
license: MIT
tags:
  - product
  - product-management
  - ux
  - ui
  - saas
  - agile
agents:
  - claude-code
  - codex-cli
  - openclaw
context: fork
---

# Product Skills — Router

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

## Route the request (deterministic)

Classify the goal with this skill's own router before answering. Do not eyeball
the map further down — that map is the fallback, not the first move.

```bash
python3 scripts/product_goal_router.py --text "<the user's goal>" --output json
```

| Exit | `decision` | What to do |
|------|------------|------------|
| 0 | `ROUTE` | `route_to` names the sub-skill. Load its `SKILL.md` and follow its workflow. |
| 2 | `ASK` | Ask ONE clarifying question naming the listed candidates, with a recommended answer. Never guess silently. |
| 3 | `NO_SIGNAL` | The table has nothing to go on. Fall back to the map below; if that is also unclear, ask the user to restate the goal with the deliverable named. |

Two things the router is not. It is not an oracle: an explicit request ("use
`lpbc_<skill>`") wins over any score. And it is not a gate on scope — a goal
that belongs to another area goes to that area's orchestrator, not to a
Product lane that happens to score.

`python3 scripts/product_goal_router.py --list-lanes` prints the table it decides on;
`--sample` runs the built-in smoke case. Regenerate the table after editing a
target skill's `description`:

```powershell
pwsh tools/area-routers/regen-area-routers.ps1 -Apply
```

## Delivery loop

Once routed, run the work as a bounded loop, per the contract in
[`lpbc_loop-library`](../lpbc_loop-library/SKILL.md):

**Observe → Choose → Act → Verify → Record → Repeat-or-stop.**

What that demands of a Product deliverable:

- **Observable gate.** Name, before acting, the check that says the step
  worked — a number, a file, a passing test. "Looks right" is not a gate.
- **Named terminal states.** Finish in one of: success, clean no-op, blocked,
  approval-required, exhausted, stagnated. An error or a spent budget is never
  reported as success.
- **A stop.** Every loop carries a user-set limit and a no-progress stop. Two
  passes with no change in the gate's reading means stop and report, not a
  third pass.
- **Fresh state.** Re-read the inputs at the top of each pass. Never decide a
  second pass from the first pass's memory of the data.
- **Approval before the irreversible.** Anything destructive, anything in
  production, anything financial, anything touching personal data, and any
  message leaving the organization waits for the user's explicit yes.
- **Separate the signal from the gate.** The thing that triggers a pass is not
  the thing that accepts it; verification is independent of the actor.
This plugin bundles **12 product skills** (this router is the 13th folder under `product-team/skills/`). Each skill is self-contained: read its `SKILL.md`, run its `scripts/`, apply its `references/` and `assets/`.

## Routing table

Match the request against the signals below, then load `product-team/skills/<skill>/SKILL.md`. If two or more rows match, ask the user one clarifying question before loading anything.

| Request signals | Skill | Path |
|---|---|---|
| Prioritize features, RICE scores, interview synthesis | product-manager-toolkit | `skills/lpbc_product-manager-toolkit/` |
| OKRs, strategy cascade, objective alignment | product-strategist | `skills/lpbc_product-strategist/` |
| Personas, usability findings, research synthesis | ux-researcher-designer | `skills/lpbc_ux-researcher-designer/` |
| Design tokens, component specs, WCAG contrast | ui-design-system | `skills/lpbc_ui-design-system/` |
| Competitor analysis, feature/pricing matrix | competitive-teardown | `skills/lpbc_competitive-teardown/` |
| Retention, cohorts, funnel analysis | product-analytics | `skills/lpbc_product-analytics/` |
| A/B test design, sample size, hypothesis gates | experiment-designer | `skills/lpbc_experiment-designer/` |
| Opportunity trees, assumption mapping, discovery | product-discovery | `skills/lpbc_product-discovery/` |
| Roadmap formats per audience, changelogs | roadmap-communicator | `skills/lpbc_roadmap-communicator/` |
| Turn a written spec into a repo scaffold | spec-to-repo | `skills/lpbc_spec-to-repo/` |
| Landing page (Next.js TSX + Tailwind) | landing-page-generator | `skills/lpbc_landing-page-generator/` |
| Bootstrap a SaaS app skeleton | saas-scaffolder | `skills/lpbc_saas-scaffolder/` |

## Quick start

```bash
# Example: route a prioritization request
cat product-team/skills/product-manager-toolkit/SKILL.md
python3 product-team/skills/product-manager-toolkit/scripts/rice_prioritizer.py --help
```

## Related product-team plugins (packaged separately, not in this bundle)

- `product-team/agile-product-owner/` — user stories, sprint capacity
- `product-team/code-to-prd/` — reverse-engineer a PRD from a codebase
- `product-team/apple-hig-expert/` — Apple HIG audits (Liquid Glass era)
- `product-team/research-summarizer/` — document summarization with citation extraction

## Rules

- Route to exactly one skill, then follow that skill's own workflow.
- This router ships no tools of its own — if no row matches, say so and ask rather than improvising.
