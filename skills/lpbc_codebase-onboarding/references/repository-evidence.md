# Repository evidence and context

Read root and applicable nested `AGENTS.md` files before exploring implementation. Inspect existing README, architecture decisions, manifests, lockfiles, CI and scripts. Separate active entry points from examples and abandoned code. Exclude generated files and secrets from the context inventory.

Trace one concrete user or system action from entry point through validation, domain logic, persistence or external calls, and response/error handling. Cite actual `path:line` locations and a relevant test. State whether the trace is static or was exercised. Do not infer an entire architecture from directory names or analyzer counts.

Label important statements `observed in repository`, `confirmed by owner`, or `unknown`. Record the source and revision where useful. Explain architectural rationale only when supported by an ADR, code comment or owner statement; otherwise label it as a hypothesis or question.

Compare documented commands, interfaces and directory maps with current code. Report drift as documented statement, observed evidence, proposed correction and confidence. Preserve useful existing context; do not overwrite documents wholesale to resolve a small mismatch. Discover setup commands from manifests and CI, validate them in the approved environment when practical, and label commands not run.

When context scaffolding is requested, create or update a compact `AGENTS.md` containing essential commands, boundaries and links. Put longer business rules, security constraints, architecture and troubleshooting in focused topic documents loaded only when relevant. Respect nested scope. A host-specific file can link to this source instead of duplicating rules. If documentation is missing but creation was not requested, include a proposed outline in the onboarding report.

Deliver an entry-point map, the traced flow, verified setup guidance, drift findings, and prioritized questions. Missing business intent is a question for the owner, not a fact to invent.
