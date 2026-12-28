---
name: lpbc_incident-postmortem
description: Write a blameless postmortem / RCA document for a technical incident (production outage, security event, data issue) after it's operationally closed — timeline construction, 5 Whys root cause analysis, SMART action items, and blameless-culture wording. Use when the user asks to write a postmortem, incident report, root-cause analysis, or RCA for a system/production incident, or after incident-response reaches operational closure. Not for business/executive retrospectives (a pricing decision, a launch, a hire) — see post-mortem/postmortem for those; not for triage, classification, or escalation during an active incident — see incident-response for that.
---

# Incident Postmortem

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

Write the post-incident RCA document once an incident is operationally closed (eradication and recovery complete — see `lpbc_incident-response` for everything before this point). Core philosophy: **blameless** — the document exists to improve systems and processes, not to assign blame to a person.

## Workflow

1. **Incident overview** — title, severity, impact window, duration, blast radius, responders. Grade severity with whatever scale the organization already uses (P0–P3 or SEV1–4 both work); if none exists, use `references/severity-and-metrics.md`'s P0–P3 scale.
2. **Timeline** — build it chronologically, to the minute, tagging each entry `TRIGGER` / `DETECT` / `ACTION` / `RESOLVE` / `INFO`. See `references/severity-and-metrics.md` for the tagging convention and how to derive TTD/TTR/TTN from it.
3. **Root cause analysis** — run the 5 Whys per `references/five-whys-and-root-cause.md`; classify the root cause against the category taxonomy there (change-induced, capacity, monitoring gap, dependency failure, process gap, design flaw) instead of leaving it freeform.
4. **Action items** — every item must satisfy SMART (Specific, Measurable, Assignable, Realistic, Time-bound) and carry a type (`mitigate` / `detect` / `prevent` / `process`) — see `references/five-whys-and-root-cause.md`.
5. **Lessons learned** — three angles: what went well (keep doing), what slowed recovery (improve), and luck factors (what coincidence helped or hurt — these expose latent risk even when nothing "went wrong").
6. **Write the document** — apply the blameless wording checklist in `references/blameless-wording.md` throughout, not just in a final pass. Use `scripts/generate_postmortem.py` to render structured data into a consistent Markdown document; skip it and write directly when the incident data doesn't cleanly fit the JSON shape.

## Blameless principles (apply throughout, not just at the end)

1. **Focus on systems, not individuals** — "Alice deployed buggy code" becomes "the deployment pipeline lacks automated regression testing."
2. **Human error is expected** — if one person's mistake can cause a major outage, the system lacks adequate safeguards; that's the finding, not the mistake itself.
3. **Encourage transparency** — the more candidly participants share what happened, the more real the improvement opportunities are. A document that reads as blame-hunting teaches people to hide details next time.
4. **Let data speak** — every timeline entry and root-cause claim should trace to logs, metrics, configs, or another objective source, not recollection alone.
5. **Look forward, not backward** — the question is "how do we do better next time," never "who messed up this time."

## Root-cause depth requirement

5 Whys must reach an actionable **system or process** deficiency, not stop at "someone made a mistake" (that's rarely fewer than 3–4 levels deep). If a "why" branches into multiple independent causes, analyze each branch separately rather than picking one and dropping the rest — a postmortem that silently drops a contributing cause under-scopes the action items.

## References

- `references/severity-and-metrics.md` — severity grading, timeline event-type tags, TTD/TTR/TTN derivation
- `references/five-whys-and-root-cause.md` — 5 Whys execution rules, root-cause category taxonomy, SMART action-item criteria and types
- `references/blameless-wording.md` — the wording checklist (avoid → use instead) and where blameless language most often slips
- `scripts/generate_postmortem.py` — JSON-in, Markdown-out postmortem generator; `--help` for usage. Optional — a well-written document without it is equally valid, the script exists for consistency across many postmortems, not as a required step.
