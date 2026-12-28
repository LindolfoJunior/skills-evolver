---
name: lpbc_ai-governance-workflow
description: Govern changes to skills, agents, prompts, multi-agent workflows, evaluations, plugins, automation policies, and shared AI knowledge with scoped design, reproducible validation, forward tests, risk controls, learning capture, and selective versioning. Use when creating, modifying, consolidating, evaluating, routing, or operating reusable AI capabilities in the shared hub.
---

# AI Governance Workflow

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

Coordinate reusable AI capability changes without turning every request into a multi-agent system.

## Workflow

1. Identify the capability type, owner, users, trigger conditions, expected outputs, authority, and failure impact.
2. Inspect global and repository instructions, existing skills, plugins, workflows, evaluations, and active learnings before creating anything.
3. Classify the change using `references/change-types.md` and prefer reuse or a bounded update over duplication.
4. Create a plan using `references/governance-plan.schema.json` for material or cross-cutting changes.
5. Apply the relevant specialist skill such as `lpbc_skill-creator`, `lpbc_agent-designer`, `lpbc_agent-workflow-designer`, `eval`, `context-engine`, or `lpbc_plugin-creator`.
6. Validate structure and deterministic contracts through the prescribed reproducible runtime.
7. Forward-test new or materially changed behavior using fresh, minimally informed agents and realistic inputs according to `references/evaluation-gates.md`.
8. Correct failures, record one actionable learning when required, and version only the intended files.
9. Report behavior, evidence, limitations, migration impact, and remaining approvals.

## Governance rules

- Keep routing, domain execution, state control, and evaluation as distinct responsibilities.
- Prefer the smallest workflow pattern that satisfies dependencies and risk.
- Do not create a new skill when an existing skill can own the behavior cleanly.
- Do not promote instructions from a single anecdote without the hub's required learning threshold.
- Do not expose secrets, private records, hidden evaluation answers, or unrelated context to tests or handoffs.
- Do not stage or commit unrelated worktree changes.
- Treat external integrations, recurring automations, production changes, and plugin installation as separately authorized actions.

## Handoffs

Use `operation-router/references/handoff.schema.json`. Include the raw evaluation artifact, not the expected answer or suspected defect, when delegating independent validation.
