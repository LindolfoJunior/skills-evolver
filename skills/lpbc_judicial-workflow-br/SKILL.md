---
name: lpbc_judicial-workflow-br
description: Coordinate high-risk analysis of Brazilian judicial materials with document indexing, procedural chronology, claim-to-source traceability, current primary-law verification, explicit uncertainty, deadline safeguards, and mandatory qualified human review. Use for Brazilian court records, decisions, petitions, evidence, procedural reports, legal research, draft submissions, case comparison, and litigation support; never as autonomous authority to file or determine strategy.
---

# Judicial Workflow BR

Support Brazilian judicial work while keeping facts, allegations, evidence, legal sources, inferences, and professional decisions distinct.

## Workflow

1. Confirm jurisdiction, court, case identifier, parties, procedural stage, requested output, source set, cutoff date, and urgency.
2. Inventory every supplied file before analysis. Record unreadable, duplicated, incomplete, or missing material.
3. Build a procedural chronology and evidence map using `references/evidence-model.schema.json`.
4. Separate party allegations, documentary facts, judicial findings, operative orders, legal propositions, and analyst inferences.
5. Verify current legislation, binding authorities, precedents, court rules, and procedural calendars from primary authoritative sources when the request allows current research.
6. Follow `references/judicial-analysis-workflow.yaml` and apply `references/source-policy.md`.
7. Draft the requested report, memorandum, comparison, or proposed submission with pinpoint references and explicit uncertainty.
8. Apply `references/human-gates.md`. Require qualified human review before relying on deadlines, strategy, legal conclusions, or any external action.

## Non-negotiable controls

- Never invent a case event, document, quotation, precedent, docket identifier, statute, deadline, or outcome.
- Never convert an allegation into a fact merely because it appears in the record.
- Never calculate or confirm a deadline from incomplete inputs; identify the missing event, calendar, rule, or service information.
- Never treat a model-generated draft as legal advice, approval, signature, or filing.
- Never file, send, sign, submit, contact a party, or alter a case system without explicit authorization.
- Preserve confidentiality and minimize personal data in summaries and handoffs.

## Output contract

For material work, build the plan defined in `references/judicial-plan.schema.json`. Include the source cutoff date, missing materials, contested facts, unresolved legal questions, deadline status, human gates, and the exact artifact status.
