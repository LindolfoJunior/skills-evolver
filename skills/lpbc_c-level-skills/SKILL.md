---
name: "lpbc_c-level-skills"
description: "Index and router for the C-level advisory bundle: 33 skills covering 14 C-suite roles, orchestration, cross-cutting capabilities, and culture. Use when exploring what the c-level-advisor bundle contains, deciding which advisor skill fits a question, or finding the entry points (cs-onboard interview, chief-of-staff routing, board-meeting protocol)."
license: MIT
metadata:
  version: 2.1.0
  author: Alireza Rezvani
  category: c-level
  domain: executive-advisory
  updated: 2026-06-11
  skills_count: 33
  scripts_count: 37
  references_count: 68
context: fork
---

# C-Level Advisory Bundle — Index

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**
> **Portability:** the `~/.claude/...` paths below belong to the C-suite suite's
> shared store, whose layout [`lpbc_agent-protocol`](../lpbc_agent-protocol/SKILL.md)
> defines. Take the root from the client in use:
> `~/.claude/` (Claude Code), `~/.codex/` (Codex),
> `~/.agents/` (Kimi), `~/.qwen/` (Qwen).
> Keep every file name as written, so each skill of the suite reads what the
> others wrote.


## Route the request (deterministic)

Classify the goal with this skill's own router before answering. Do not eyeball
the map further down — that map is the fallback, not the first move.

```bash
python3 scripts/clevel_goal_router.py --text "<the user's goal>" --output json
```

| Exit | `decision` | What to do |
|------|------------|------------|
| 0 | `ROUTE` | `route_to` names the sub-skill. Load its `SKILL.md` and follow its workflow. |
| 2 | `ASK` | Ask ONE clarifying question naming the listed candidates, with a recommended answer. Never guess silently. |
| 3 | `NO_SIGNAL` | The table has nothing to go on. Fall back to the map below; if that is also unclear, ask the user to restate the goal with the deliverable named. |

Two things the router is not. It is not an oracle: an explicit request ("use
`lpbc_<skill>`") wins over any score. And it is not a gate on scope — a goal
that belongs to another area goes to that area's orchestrator, not to a
C-Level Advisory lane that happens to score.

`python3 scripts/clevel_goal_router.py --list-lanes` prints the table it decides on;
`--sample` runs the built-in smoke case. Regenerate the table after editing a
target skill's `description`:

```powershell
pwsh tools/area-routers/regen-area-routers.ps1 -Apply
```

## Delivery loop

Once routed, run the work as a bounded loop, per the contract in
[`lpbc_loop-library`](../lpbc_loop-library/SKILL.md):

**Observe → Choose → Act → Verify → Record → Repeat-or-stop.**

What that demands of a C-Level Advisory deliverable:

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
This is the bundle index, not an advisor. It tells you what exists and where to start; the skills below do the work.

## Start Here

1. **Onboard** — the `lpbc_cs-onboard` skill runs the founder interview (`/cs:setup`, 7 dimensions, ~45 min) and writes `~/.claude/company-context.md`. Refresh quarterly with `/cs:update`. This is the canonical context schema every advisor reads.
2. **Ask** — the `lpbc_chief-of-staff` skill routes any question to the right advisor(s). See its routing matrix for all 14 roles.
3. **Big decisions** — the `lpbc_board-meeting` skill runs a **6-phase** deliberation: (1) context gathering → (2) independent contributions (isolated) → (3) critic analysis → (4) synthesis → (5) founder review (full stop) → (6) decision extraction. Invoked via `/cs:boardroom` in the c-level-agents plugin.
4. **Memory** — decisions land in the canonical two-layer layout `~/.claude/decisions/{raw,approved}/` (see `../lpbc_agent-protocol/SKILL.md` → "Decision Memory (Canonical Layout)").

## What's in the Bundle (33 skills)

**14 C-suite roles + critic (15):** ceo-advisor, cfo-advisor, cto-advisor, coo-advisor, cpo-advisor, cmo-advisor, cro-advisor, ciso-advisor, chro-advisor, general-counsel-advisor, chief-data-officer-advisor, chief-ai-officer-advisor, chief-customer-officer-advisor, vpe-advisor — plus the executive-mentor critic (sibling plugin).

**Orchestration (6):** cs-onboard, chief-of-staff, board-meeting, decision-logger, agent-protocol, context-engine.

**Cross-cutting (6):** board-deck-builder, scenario-war-room, competitive-intel, org-health-diagnostic, ma-playbook, intl-expansion.

**Culture & collaboration (6):** culture-architect, company-os, founder-coach, strategic-alignment, change-management, internal-narrative.

Plus this index (1). 37 stdlib-only Python tools and 68 reference docs across the bundle.

## Routing Quick Reference

Full matrix in `../lpbc_chief-of-staff/SKILL.md` and `../lpbc_chief-of-staff/references/routing-matrix.md`. Primary roles: CFO (capital/burn), CRO (pipeline/sales), CMO (positioning), CPO (roadmap/PMF), CTO (architecture), COO (ops/OKRs), CHRO (people), CISO (security), GC (contracts/term sheets), CDO (data strategy/training-data rights), CAIO (AI strategy/evals), CCO (retention/GRR), VPE (delivery/DORA), CEO (direction). Multi-domain or irreversible → board meeting.

## Related Layers

- `../lpbc_c-level-agents/` — 13 cs-* persona agents + 21 `/cs:*` slash commands on top of these skills
- `../lpbc_executive-mentor/` — adversarial `/em:*` critic commands
- `../../CLAUDE.md` — full architecture diagram and integration guide
