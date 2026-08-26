# Engineering quality gates

Discover commands from repository configuration and documentation. Record skipped gates with a reason.

## Baseline

- Confirm the requested behavior and scope.
- Preserve unrelated user changes.
- Review the diff for unintended modifications.
- Run the narrowest relevant tests, then broader checks proportional to risk.
- Report commands, results, and limitations.

## Conditional gates

- UI changed: build, relevant tests, responsive inspection, and accessibility checks when applicable.
- API changed: contract compatibility, authentication and authorization checks, and integration tests.
- Database changed: migration review, data safety, backward compatibility, and rollback strategy.
- Dependencies changed: lockfile consistency, vulnerability and license considerations, and build.
- Infrastructure changed: syntax or plan validation, secret hygiene, rollback readiness, and approval before apply.
- Production affected: explicit approval, monitoring plan, health verification, and rollback readiness.

## Commit hygiene

- When a repository uses a structured commit convention, changed-file patterns and diff stats can reliably signal purely structural categories — documentation, tests, CI, build tooling, formatting, dependency bumps. They cannot reliably distinguish a feature from a fix from a refactor; that distinction requires reading what the diff actually does, not just which files or how many lines changed.

Do not claim a gate passed unless its evidence is available.
