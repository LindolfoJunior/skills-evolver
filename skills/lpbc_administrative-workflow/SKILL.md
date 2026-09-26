---
name: lpbc_administrative-workflow
description: Plan, produce, review, approve, and deliver business administrative artifacts with explicit facts, audience, authority, format, source provenance, and external-action gates. Use for letters, memoranda, official correspondence, reports, minutes, internal communications, procedures, proposals, forms, spreadsheets, presentations, and multi-step administrative processes.
---

# Administrative Workflow

Coordinate administrative work from request to approved artifact without inventing organizational facts or inferring permission to send.

## Workflow

1. Identify artifact type, purpose, organization, audience, signatory, deadline, language, and delivery format.
2. Classify the request with `references/task-types.md` and separate confirmed facts, supplied assumptions, and missing inputs.
3. Build a plan using `references/administrative-plan.schema.json` when the work has multiple artifacts, reviewers, sources, or dependencies.
4. Select the smallest relevant content, document, spreadsheet, slide, communication, contract, or process skill.
5. Draft content before applying final presentation unless an existing template governs both.
6. Validate facts, calculations, references, tone, formatting, accessibility, and file integrity with `references/quality-gates.md`.
7. Use the review and approval stages in `references/document-workflow.yaml` for consequential or external artifacts.
8. Report the artifact status as `draft`, `reviewed`, or `approved`; never label a draft as issued or signed.

## Authority rules

- Treat creating a draft and sending it as separate actions.
- Require explicit approval before sending, publishing, signing, filing, paying, or committing the organization.
- Preserve supplied templates, branding, numbering, and document metadata when requested.
- Mark unresolved facts visibly; never fabricate names, dates, titles, amounts, addresses, protocol numbers, or citations.
- Keep personal, confidential, and legally sensitive information limited to the minimum needed.

## Handoffs

Use the common `operation-router/references/handoff.schema.json` contract. Pass content and source facts as bounded artifacts rather than the full conversation. Record who must review, who may approve, and which external action remains unauthorized.
