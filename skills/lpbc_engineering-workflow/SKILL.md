---
name: lpbc_engineering-workflow
description: Plan, coordinate, implement, validate, and review software engineering work using the smallest suitable workflow, explicit dependencies, bounded specialist handoffs, repository-aware quality gates, and proportional human approval. Use for software development, maintenance, bug fixes, features, refactors, migrations, incidents, deployments, and other multi-step changes to code, data, infrastructure, or technical documentation.
---

# Engineering Workflow

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> **Portability:** the project instruction file is the client's own: `AGENTS.md` in
> Codex, Kimi and Qwen, `CLAUDE.md` in Claude Code.

Coordinate engineering work while preserving repository rules and user-owned changes.

## Workflow

1. Inspect the repository, its `AGENTS.md` files, current worktree state, runtime, and existing verification commands.
2. Classify the request using `references/task-types.md`.
3. Use a direct workflow for bounded work. Create a dependency-aware plan for complex, cross-component, or high-risk work.
4. Define tasks with `references/engineering-plan.schema.json`. Each task must have an observable output and completion criterion.
5. Select specialist skills by capability. Use subagents only for independently useful work with clear file ownership or read-only analysis.
6. Exchange only bounded artifacts through the common `operation-router/references/handoff.schema.json` contract.
7. Run repository-derived quality gates according to `references/quality-gates.md`.
8. Perform an independent review for material changes. Replan when a gate or review fails.
9. Verify completion claims using `references/evidence-contract.md`; report contradictions first, then changed artifacts, validation evidence, residual risks, and approvals still required.

## Planning rules

- Prefer one agent for small, tightly coupled changes.
- Parallelize only tasks without unresolved dependencies or overlapping edits.
- Treat generated plans as execution state, not prose decoration.
- Do not invent build or test commands; discover them from the repository.
- Do not interpret approval to edit locally as approval to deploy, publish, push, or delete.
- Stop before a production action unless the user explicitly authorized it and required checks passed.

## Pilot workflow

For a new feature, read and follow `references/feature-workflow.yaml`. Adapt steps to the repository; omit a step only with an explicit reason. Use `references/review-contract.md` for the final independent review.
