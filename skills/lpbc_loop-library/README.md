# lpbc_loop-library (vendored skill)

Vendored into this hub from
[`alirezarezvani/claude-skills`](https://github.com/alirezarezvani/claude-skills)
(`loop-library/`, v2.14.1), which in turn vendors it **verbatim** from
[`Forward-Future/loop-library`](https://github.com/Forward-Future/loop-library)
(`skills/loop-library/`).

Licensed under the [MIT License](LICENSE) © 2026 Forward Future.

## Deviations from upstream

`references/discover.md`, `references/audit.md`, `agents/openai.yaml` and
`LICENSE` are byte-for-byte upstream. `SKILL.md` carries exactly **two** hub
edits — re-apply both on any re-vendor:

1. `name: loop-library` → `name: lpbc_loop-library` (hub prefix convention).
2. The hub's `LEARNINGS.md` protocol notice inserted after the `# Loop Library`
   heading.

Nothing else was touched. Do not "improve" this skill in place: fix it upstream
or keep the patch list here current.

## What this skill is

An installable guide that helps an agent **discover, find, audit, repair, adapt
or design repeatable agent loops** through conversation. A loop is a bounded
feedback system — what to do, how to check it, what to try next and when to
stop — not permission for endless autonomy.

The six-step contract it defines is what this hub's domain orchestrators bind
to: **Observe → Choose → Act → Verify → Record → Repeat-or-stop**, with named
terminal states (success, clean no-op, blocked, approval-required, exhausted,
stagnated) and the rule that an error or an exhausted budget is never reported
as success.

## About the published loops

The individual published loops are **not** in this folder and are not in either
upstream Git tree — upstream states they are "intentionally not committed to
GitHub". They live in a live, database-backed catalog fetched at runtime:

- Catalog (Markdown): <https://signals.forwardfuture.ai/loop-library/catalog.md>
- Catalog (JSON): <https://signals.forwardfuture.ai/loop-library/catalog.json>

If that catalog is unreachable the skill reports published-loop discovery as
temporarily unavailable rather than substituting memorized content. That is
deliberate — the catalog is never forked out of date. It also means this skill
reaches an external service when asked to *find* a published loop; discovering,
auditing and designing loops work entirely offline.

## Updating

```bash
npx skills add Forward-Future/loop-library --skill loop-library --agent claude-code -g -y
```

Then re-apply the two deviations listed above.
