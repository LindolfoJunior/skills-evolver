---
name: "lpbc_marketing-skills"
description: "Directory and router for the marketing skills library. Use when you need to find the right marketing skill for a task, see what marketing capabilities exist, or get oriented in this plugin. 44 specialist skills across 8 pods (content, SEO + AEO, CRO, channels, growth, intelligence, sales enablement, ops), 59 stdlib Python tools. Routes to one skill — it does not execute marketing work itself."
version: 2.10.3
author: Alireza Rezvani
license: MIT
tags:
  - marketing
  - router
  - index
agents:
  - claude-code
  - codex-cli
  - openclaw
context: fork
---

# Marketing Skills — Directory + Router

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> **Portability:** `.claude/product-marketing-context.md` is a fixed path this skill library creates and always uses — read the same way in Claude Code, Codex, Kimi, Qwen and Gemini. It is not the client's own config folder, so do not rewrite it per client: sibling skills look for exactly this path.

## Route the request (deterministic)

Classify the goal with this skill's own router before answering. Do not eyeball
the map further down — that map is the fallback, not the first move.

```bash
python3 scripts/marketing_goal_router.py --text "<the user's goal>" --output json
```

| Exit | `decision` | What to do |
|------|------------|------------|
| 0 | `ROUTE` | `route_to` names the sub-skill. Load its `SKILL.md` and follow its workflow. |
| 2 | `ASK` | Ask ONE clarifying question naming the listed candidates, with a recommended answer. Never guess silently. |
| 3 | `NO_SIGNAL` | The table has nothing to go on. Fall back to the map below; if that is also unclear, ask the user to restate the goal with the deliverable named. |

Two things the router is not. It is not an oracle: an explicit request ("use
`lpbc_<skill>`") wins over any score. And it is not a gate on scope — a goal
that belongs to another area goes to that area's orchestrator, not to a
Marketing lane that happens to score.

`python3 scripts/marketing_goal_router.py --list-lanes` prints the table it decides on;
`--sample` runs the built-in smoke case. Regenerate the table after editing a
target skill's `description`:

```powershell
pwsh tools/area-routers/regen-area-routers.ps1 -Apply
```

## Delivery loop

Once routed, run the work as a bounded loop, per the contract in
[`lpbc_loop-library`](../lpbc_loop-library/SKILL.md):

**Observe → Choose → Act → Verify → Record → Repeat-or-stop.**

What that demands of a Marketing deliverable:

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
This is the index skill for the marketing plugin. It does one job: route you to the right specialist skill, then get out of the way. For request-by-request routing logic, [../lpbc_marketing-ops/SKILL.md](../lpbc_marketing-ops/SKILL.md) is the canonical router — this file is the map.

**Counts (kept honest):** 44 specialist skills in `skills/` (plus this index and the deprecated `lpbc_content-creator` redirect), 1 video skill in `video-content-strategist/`, 59 stdlib-only Python tools. No pip installs needed.

## Start Here

1. **First run ever?** Use `skills/lpbc_marketing-context/` to create `.claude/product-marketing-context.md`. Every other skill reads it for brand voice, personas, and competitive landscape.
2. **Know your task?** Find it in the route table below and load only that skill's `SKILL.md`.
3. **Ambiguous request?** Load `skills/lpbc_marketing-ops/` — its routing matrix maps phrasings to skills.

## Route Table

All paths are relative to `marketing-skill/`.

### Foundation + Ops
| Task | Skill |
|---|---|
| Capture brand/product context (run first) | `skills/lpbc_marketing-context/` |
| Route a request, plan campaigns, pick channels | `skills/lpbc_marketing-ops/` |
| Demand gen programs, funnel + CRM ops | `skills/lpbc_marketing-demand-acquisition/` |
| Positioning, ICP, product marketing strategy | `skills/lpbc_marketing-strategy-pmm/` |
| Brand voice/visual consistency audits | `skills/lpbc_brand-guidelines/` |

### Content
| Task | Skill |
|---|---|
| Write blog posts, articles, guides | `skills/lpbc_content-production/` |
| Plan what content to create | `skills/lpbc_content-strategy/` |
| Edit copy (Seven Sweeps) | `skills/lpbc_copy-editing/` |
| Fix AI-sounding content | `skills/lpbc_content-humanizer/` |
| Landing/sales page copy | `skills/lpbc_copywriting/` |
| Headlines, hooks, idea generation | `skills/lpbc_marketing-ideas/` |
| Persuasion frameworks, mental models | `skills/lpbc_marketing-psychology/` |

### SEO + AEO
| Task | Skill |
|---|---|
| Traditional SEO audit | `skills/lpbc_seo-audit/` |
| AI search citations (ChatGPT, Perplexity, AI Overviews) | `skills/lpbc_aeo/` |
| Programmatic SEO at scale | `skills/lpbc_programmatic-seo/` |
| Structured data / schema.org | `skills/lpbc_schema-markup/` |
| Site structure, internal linking | `skills/lpbc_site-architecture/` |

### CRO (conversion)
| Task | Skill |
|---|---|
| Landing/marketing page conversion | `skills/lpbc_page-cro/` |
| Forms | `skills/lpbc_form-cro/` |
| Signup flow | `skills/lpbc_signup-flow-cro/` |
| Onboarding/activation | `skills/lpbc_onboarding-cro/` |
| Popups/modals | `skills/lpbc_popup-cro/` |
| Paywall/upgrade screens | `skills/lpbc_paywall-upgrade-cro/` |
| A/B test design + sample size | `skills/lpbc_ab-test-setup/` |

### Channels
| Task | Skill |
|---|---|
| Email sequences/drips | `skills/lpbc_email-sequence/` |
| Cold outbound email | `skills/lpbc_cold-email/` |
| Paid ads (Google/Meta/LinkedIn) | `skills/lpbc_paid-ads/` |
| Ad creative + copy | `skills/lpbc_ad-creative/` |
| Social calendar + management | `skills/lpbc_social-media-manager/` |
| Platform-native social posts | `skills/lpbc_social-content/` |
| X/Twitter growth | `skills/lpbc_x-twitter-growth/` |
| YouTube (data + strategy) | `skills/lpbc_youtube-full/` |
| Video content strategy | `video-content-strategist/` (sibling folder, own plugin) |
| Webinars (funnel math) | `skills/lpbc_webinar-marketing/` |
| App Store / Play Store (ASO) | `skills/lpbc_app-store-optimization/` |

### Growth
| Task | Skill |
|---|---|
| Launches (PH, HN, etc.) | `skills/lpbc_launch-strategy/` |
| Pricing + packaging | `skills/lpbc_pricing-strategy/` |
| Referral programs | `skills/lpbc_referral-program/` |
| Free tools as acquisition | `skills/lpbc_free-tool-strategy/` |
| Churn prevention | `skills/lpbc_churn-prevention/` |

### Intelligence + Sales Enablement
| Task | Skill |
|---|---|
| Campaign performance, attribution | `skills/lpbc_campaign-analytics/` |
| Tracking plans, UTM, GA4 key events | `skills/lpbc_analytics-tracking/` |
| Social account analysis | `skills/lpbc_social-media-analyzer/` |
| Competitor/alternatives pages | `skills/lpbc_competitor-alternatives/` |
| LLM prompt templates + governance for marketing teams | `skills/lpbc_prompt-engineer-toolkit/` |

## Python Tools

Each skill documents its own tools in its SKILL.md (a "Tools" or workflow section with exact CLI lines). Invoke from the skill's folder:

```bash
python3 skills/<skill>/scripts/<tool>.py --help
```

All 59 scripts are stdlib-only; most run a demo with no args.

## Rules

- Load ONE specialist skill per task — never bulk-load.
- If `.claude/product-marketing-context.md` exists, read it before any marketing task.
- `lpbc_content-creator` is deprecated — use `skills/lpbc_content-production/`.
- Don't pip-install anything for these tools.
