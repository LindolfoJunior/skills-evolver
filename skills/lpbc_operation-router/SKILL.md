---
name: lpbc_operation-router
description: Classify incoming work by domain, intent, artifact, risk, and action authority, then select the smallest suitable workflow and specialist skills. Use for requests that may belong to software engineering, business administration, legal or judicial work, or AI and skill governance; for mixed-domain requests; and whenever routing, approval, or human-review requirements are unclear.
---

# Operation Router

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

Classify and route work without performing the domain specialist's analysis.

## Routing workflow

1. Restate the requested outcome in one sentence.
2. Classify the request using `references/request-classification.schema.json` and return one object that conforms to it exactly.
3. Choose one primary domain and add secondary domains only when they produce a distinct artifact or mandatory review.
4. Determine intent, artifacts, risk, action authority, freshness needs, and human gates.
5. Consult `references/routing-matrix.md` and select the smallest workflow that can complete the request.
6. Produce a bounded handoff using `references/handoff.schema.json`.
7. Route simple single-domain work directly to a specialist skill. Route adaptive or dependent work to the domain workflow.

## Domain rules

- Route code, systems, infrastructure, incidents, and technical maintenance to `lpbc_engineering-workflow`.
- Route business documents, internal communications, procedures, and operational artifacts to `lpbc_administrative-workflow` when coordination, review, or approval is required; route bounded production directly to the relevant document or business-operations skill.
- Route Brazilian litigation records, court documents, procedural analysis, and draft submissions to `lpbc_judicial-workflow-br`. Require qualified human review for legal strategy, deadlines, filings, and consequential conclusions.
- Route creation or maintenance of skills, agents, evaluations, and AI workflows to `lpbc_ai-governance-workflow` when the change is reusable or cross-cutting; route bounded specialist work directly to the relevant governance skill.
- For mixed requests, name one coordinating domain. Do not run multiple complete workflows when a secondary specialist review is enough.

## Risk and authority

Read `references/risk-policy.md` whenever the request involves legal matters, production systems, credentials, personal data, financial consequences, external communication, filing, signing, publishing, or deletion.

Never infer permission for an external or destructive action from permission to analyze or draft. A draft, recommendation, or local file is not authorization to send, publish, deploy, sign, file, or delete.

## Output

Return a single classification object with the routing decision inside its required `route` property. Do not split classification and routing into sibling envelopes. Before delegation, verify that every required schema field is present and no undeclared field was added. Keep the handoff payload limited to the objective, constraints, inputs, expected artifacts, gates, and unresolved questions.
