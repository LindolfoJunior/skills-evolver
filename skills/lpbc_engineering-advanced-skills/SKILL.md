---
name: "lpbc_engineering-advanced-skills"
description: "Index of 37 advanced engineering agent skills for Claude Code, Codex, Gemini CLI, Cursor, OpenClaw. Use when browsing or choosing among the POWERFUL-tier engineering skills: agent design, RAG, MCP servers, CI/CD, database design, observability, security auditing, changelog/release automation, reliability (SLO/chaos/flags/operators), platform ops."
version: 2.9.0
author: Alireza Rezvani
license: MIT
tags:
  - engineering
  - architecture
  - agents
  - rag
  - mcp
  - ci-cd
  - observability
agents:
  - claude-code
  - codex-cli
  - openclaw
context: fork
---

# Engineering Advanced Skills (POWERFUL Tier)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

## Route the request (deterministic)

Classify the goal with this skill's own router before answering. Do not eyeball
the map further down — that map is the fallback, not the first move.

```bash
python3 scripts/engadv_goal_router.py --text "<the user's goal>" --output json
```

| Exit | `decision` | What to do |
|------|------------|------------|
| 0 | `ROUTE` | `route_to` names the sub-skill. Load its `SKILL.md` and follow its workflow. |
| 2 | `ASK` | Ask ONE clarifying question naming the listed candidates, with a recommended answer. Never guess silently. |
| 3 | `NO_SIGNAL` | The table has nothing to go on. Fall back to the map below; if that is also unclear, ask the user to restate the goal with the deliverable named. |

Two things the router is not. It is not an oracle: an explicit request ("use
`lpbc_<skill>`") wins over any score. And it is not a gate on scope — a goal
that belongs to another area goes to that area's orchestrator, not to a
Engineering (advanced tier) lane that happens to score.

`python3 scripts/engadv_goal_router.py --list-lanes` prints the table it decides on;
`--sample` runs the built-in smoke case. Regenerate the table after editing a
target skill's `description`:

```powershell
pwsh tools/area-routers/regen-area-routers.ps1 -Apply
```

## Delivery loop

Once routed, run the work as a bounded loop, per the contract in
[`lpbc_loop-library`](../lpbc_loop-library/SKILL.md):

**Observe → Choose → Act → Verify → Record → Repeat-or-stop.**

What that demands of a Engineering (advanced tier) deliverable:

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
37 advanced engineering skills for complex architecture, automation, reliability, and platform operations.

## Quick Start

### Claude Code
```
/read engineering/skills/agent-designer/SKILL.md
```

### Codex CLI
```bash
npx agent-skills-cli add alirezarezvani/claude-skills/engineering
```

## Skills Overview

| Skill | Folder | Focus |
|-------|--------|-------|
| Agent Designer | `agent-designer/` | Multi-agent architecture: plan, schema-generate, evaluate |
| Agent Workflow Designer | `agent-workflow-designer/` | Workflow orchestration scaffolds |
| API Design Reviewer | `api-design-reviewer/` | REST/GraphQL linting, breaking changes |
| API Test Suite Builder | `api-test-suite-builder/` | API test generation |
| Browser Automation | `browser-automation/` | Playwright/Selenium automation patterns |
| Changelog Generator | `changelog-generator/` | Changelogs, semantic version bumps, hotfix/rollback discipline |
| Chaos Engineering | `chaos-engineering/` | Experiment design, blast-radius, postmortems |
| CI/CD Pipeline Builder | `ci-cd-pipeline-builder/` | Pipeline generation |
| Codebase Onboarding | `codebase-onboarding/` | New dev onboarding guides |
| Database Designer | `database-designer/` | Schema analysis, index optimization, migrations |
| Database Schema Designer | `database-schema-designer/` | ERD, normalization |
| Dependency Auditor | `dependency-auditor/` | Dependency security scanning |
| Env Secrets Manager | `env-secrets-manager/` | Secrets rotation, vault |
| Feature Flags Architect | `feature-flags-architect/` | Flag debt, rollout plans, kill switches |
| Focused Fix | `focused-fix/` | Systematic feature/module repair |
| Full Page Screenshot | `full-page-screenshot/` | Full-page capture tooling |
| Git Worktree Manager | `git-worktree-manager/` | Parallel branch workflows |
| Interview System Designer | `interview-system-designer/` | Hiring pipeline design |
| Kubernetes Operator | `kubernetes-operator/` | CRD validation, reconcile linting |
| MCP Server Builder | `mcp-server-builder/` | MCP tool creation |
| Migration Architect | `migration-architect/` | System migration planning |
| Monorepo Navigator | `monorepo-navigator/` | Monorepo tooling |
| Observability Designer | `observability-designer/` | Dashboards, alert noise (SLOs → slo-architect) |
| Performance Profiler | `performance-profiler/` | CPU, memory, load profiling |
| PR Review Expert | `pr-review-expert/` | Pull request analysis |
| RAG Architect | `rag-architect/` | RAG design, chunking, retrieval evaluation |
| Runbook Generator | `runbook-generator/` | Operational runbooks |
| Secrets Vault Manager | `secrets-vault-manager/` | Vault patterns, HCL |
| Self-Eval | `self-eval/` | Honest work-quality scoring |
| Ship Gate | `ship-gate/` | Pre-production audit (89 checks) |
| Skill Security Auditor | `skill-security-auditor/` | Skill vulnerability scanning |
| Skill Tester | `skill-tester/` | Skill quality evaluation |
| SLO Architect | `slo-architect/` | SLO/SLI design, error budgets, burn-rate alerts |
| Spec-Driven Workflow | `spec-driven-workflow/` | Spec-first development gates |
| SQL Database Assistant | `sql-database-assistant/` | Query optimization, 4 dialects |
| TC Tracker | `tc-tracker/` | Task context lifecycle + handoffs |
| Tech Debt Tracker | `tech-debt-tracker/` | Debt scan → prioritize → dashboard |

Note: release management merged into `changelog-generator/` (version bumper + hotfix/rollback procedures live there now).

## Rules

- Load only the specific skill SKILL.md you need
- These are advanced skills — combine with engineering-team/ core skills as needed
