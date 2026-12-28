---
name: lpbc_repo-health-auditor
description: Analyze a Git repository's commit history to find unstable/high-risk files (commit-frequency and line-churn hotspot analysis), identify who actually owns a file or directory for reviewer/SME assignment (contribution and blame analysis), and scan the full commit history — including deleted commits and every branch — for leaked credentials. Trigger on requests like "which files change the most / are the riskiest to touch", "who should review this / who knows this code best", "audit this repo's git history for secrets", "did we ever commit an API key", or "technical debt / refactor candidates based on churn". Distinct from code-reviewer (reviews the correctness of a single diff/PR, not repo-wide history) and from incident-response/ai-security (active incident handling, not proactive repo hygiene). Read-only: reports findings, never rewrites history.
---

# Repo Health Auditor

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

Three git-history forensics techniques, all read-only, all operating on the repository's full commit log rather than a single diff or the current working tree:

1. **Hotspot / churn analysis** — which files change the most, and by how much.
2. **Ownership analysis** — who actually wrote a given file or directory.
3. **Secret history scan** — did a credential ever get committed, anywhere in history, on any branch.

This skill never modifies the repository. It reports what it finds; any remediation (rotating a key, splitting a file, assigning a reviewer) is a decision for the user to act on.

## When to use this vs. adjacent skills

- **code-reviewer** looks at one diff or PR for correctness defects — bugs, style, security issues in the changed lines. It has no notion of history. Use `lpbc_repo-health-auditor` instead when the question is about the repository *over time* — which files are chronically unstable, who owns what, whether a secret ever entered history.
- **incident-response** / **ai-security** handle an active security incident (something bad happened, respond now). `lpbc_repo-health-auditor`'s secret scan is proactive hygiene — it looks for standing risk before there's an incident, run on a schedule or before a release, not as incident triage. If a scan turns up a live, exploitable credential, that finding can trigger an incident response — but this skill itself stops at "here's what I found," not "here's how we're containing the breach."
- Use `lpbc_repo-health-auditor` when the object of study is git history itself: commits, blame, diffs across time. Use it *before* reaching for a linter or static analyzer, not instead of one — hotspot analysis tells you *where* to look harder, it doesn't replace looking.

## 1. Hotspot / churn analysis

Run `scripts/hotspot-churn.sh --repo <path> [--top N] [--since DATE] [--until DATE] [--author PATTERN] [--format table|csv|json]`.

It ranks files by how many commits touched them and how many lines were added/removed across those commits, over the given window.

**How to read the result** — commit count and churn are two different signals, and they combine into different conclusions:

- **High commit count + high churn** — the file keeps getting non-trivially rewritten. Prime refactor candidate: something about its shape (too many responsibilities, unclear boundaries) keeps forcing people back into it. Also prime code-review-scrutiny candidate going forward, since it has the most exposure to future regressions.
- **High commit count + low churn per commit** — frequently touched but each change is small. Often config files, translation strings, or version/changelog files being updated mechanically. Usually not a design problem.
- **Low commit count + high churn** — a small number of large rewrites. Could be healthy (one deliberate redesign) or a red flag (the file was repeatedly gutted and rebuilt because nobody could get it right the first time) — check *when* the big commits happened and whether they cluster.
- **High churn/commits with no corresponding test file, or with a file history that shows repeated "fix" commits** — this is the strongest signal to cross-reference against test coverage. A file that changes constantly and isn't well-tested is where regressions actually happen; a file that changes constantly but is thoroughly tested is just... an actively maintained file. The hotspot list only tells you where the traffic is — pair it with a coverage report or a look at commit messages ("fix", "hotfix", "revert") before concluding a file is risky.

Don't treat the ranking as a verdict on its own. A file at the top of the list because it's the main entry point of the application, or because it's a shared config that legitimately needs to change with every feature, is not automatically bad — the point is to prioritize *where to look*, not to hand out a grade.

## 2. Ownership / blame analysis

Run `scripts/code-ownership.sh --repo <path> [--path SUBPATH] [--top N] [--since DATE] [--format table|csv|json]`.

It reports, per contributor, commit count and share, line churn, and last-active date — for the whole repo or scoped to one file/directory via `--path`.

**How to use this**: route review requests and "who understands this" questions to whoever has the highest share and most recent activity in the relevant scope. A single name with a dominant share on a module is useful information — it usually means faster, better-informed review if that person is looped in, and it's a bus-factor signal (what happens if they're unavailable) worth flagging to the team.

**How not to use this**: this is not a performance metric and not a tool for assigning fault. Commit count is not a measure of code quality, effort, or seniority — someone with few commits in a scope may have written the one commit that matters most, or may be new to the area by design (onboarding). Never present ownership data as "who broke this" or as input to a performance conversation; that's a misuse of what the numbers actually measure (participation over time, not correctness). If a name shows up with no recent activity, read that as "check whether this area is still maintained," not as a comment on the person.

## 3. Secret history scan

Run `scripts/secret-history-scan.sh --repo <path> [--branch NAME] [--since DATE] [--min-confidence low|medium|high] [--format table|csv|json]`.

It walks every added line in every commit's diff — across all branches by default — and flags text shaped like a credential: cloud provider access keys, PEM private key blocks, GitHub/GitLab/Slack tokens and webhooks, Stripe/Twilio/SendGrid keys, JWTs, and generic `api_key=`/`password=`/`secret_key=`/`access_token=` assignments. Matches are reported redacted (a short prefix plus `...REDACTED`), never printed in full. `--min-confidence` narrows the report: `high` is well-known, unambiguous credential formats; `low` (the default) adds generic key=value patterns, which are more prone to false positives (a placeholder, a test fixture, a variable named `password` holding a non-secret) and should be triaged as such.

### Why full-history scanning is a different job than diffing a PR

`lpbc_code-reviewer` (or any single-diff scan) only ever sees the lines that changed in one commit or one PR. Git history does not work that way: every commit is a stored, addressable snapshot, and a later commit that deletes a line does not erase the earlier snapshot — it just adds a new one on top. The secret committed three months ago and "removed" in the next commit is still sitting in the object database, retrievable by anyone with clone access via `git show <old-commit>:<path>`, a checkout of that commit, or literally scrolling `git log -p`. The only way to actually remove it from history is to rewrite the history itself (and every clone that already has the old commits still has the secret regardless). That's why this scan walks the full log rather than just the tip of each branch, and why "we deleted it in a follow-up commit" is not a finding to close out — it's the exact scenario this scan exists to catch.

### What to do with a finding — and what not to do

1. **Report the finding as-is**: which commit, which file, which confidence tier, redacted match. Let the user judge whether it's a real credential or a false positive (test fixture, example/placeholder value, a variable name that happens to match a pattern).
2. **If it's real, the immediate action is rotating the credential at its provider** — revoke/regenerate the key so the leaked value stops being valid. This is true regardless of whether history ever gets cleaned up, and it's the only step that actually closes the exposure; everyone who ever cloned the repo may already have the old value.
3. **Do not propose `git filter-branch`, `git filter-repo`, BFG, or a force-push as the first response.** Rewriting history is a separate, much more disruptive decision: it changes commit hashes for everyone, breaks every other clone and any open branches/PRs based on the old history, and requires coordinating a forced re-sync across the whole team. Only bring it up as an opt-in follow-up if the user explicitly asks how to scrub history — and even then, flag the coordination cost up front rather than just handing over the command.

This tool is read-only by design: it never runs a command that changes repository state, and it should not be used as a justification to run one either.

## Notes on running the scripts

All three scripts are plain Bash using only `git` and standard Unix text tools (`awk`, `sort`, `grep`, `head`) — no network calls, no hosted scanning service, no extra dependencies. They read history in a single pass per script rather than looping a `git log` call per file/author/pattern, which matters most on Windows or any environment where spawning a subprocess is relatively expensive — a per-item loop that's merely slow on Linux can take minutes longer on Windows for a repository with real history.

`--format json` and `--format csv` on all three scripts make the output easy to pipe into further analysis (e.g., cross-referencing hotspot files against a coverage report, or feeding ownership data into a CODEOWNERS-generation step) instead of parsing the table by hand.

The secret scan is the heaviest of the three: it inspects the full patch text of every commit, so a repository with a long history or a few very large commits can take a couple of minutes on `--all`. Narrow with `--since` or `--branch` when a full sweep isn't needed (e.g., auditing just the last quarter, or just `main` before a release) rather than waiting out a full-history run every time.
