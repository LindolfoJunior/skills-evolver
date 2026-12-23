---
name: lpbc_git-comment
description: Write evidence-based Git commit messages and pull request titles or descriptions from diffs, repository conventions, and observed tests. Use for commit-writer requests, commit comments, PR summaries, reviewer handoffs, or drafting a PR. Use code-reviewer or pr-review-expert for defect review.
---

# Git Comment

Generate evidence-based commit and pull request text while preserving the existing skill identifier.
Read repository instructions and LEARNINGS.md, when present.

## Quick start

For PR titles and descriptions, follow [Pull request writing](references/pull-request-writing.md)
instead of the commit workflow below. A PR description is a writing task, not a
defect review or permission to publish.

1. Establish scope. Inspect `git status --short`, `git diff --cached --stat`,
   `git diff --stat`, and recent `git log -5 --format=%s`. Read the relevant full
   diffs; read untracked files separately when in scope.
2. For the next commit message, prefer staged changes. Distinguish them from
   unstaged proposals and identify partial staging. On a new repository inspect
   the index without assuming HEAD exists. Respect any requested path restriction.
3. Propose separate atomic commits for unrelated changes, with file scopes outside
   the messages. Do not invent a commit when the requested scope has no changes.
4. Write a concise imperative title, preferably at most 72 characters. Add an
   optional body explaining behavior and reason, with a blank line after the title.
5. Return copyable messages. Include test claims only with observed output relevant
   to this change.

## Rules

- Follow explicit repository rules, then established history. Default commit text
  to en-US (required in this hub). Use Conventional Commits only where adopted.
- Drafting does not authorize staging or committing. When committing is requested,
  inspect the index again, stage only authorized paths or hunks, and verify the
  staged diff. Preserve unrelated pre-staged work.
- Commit authorization does not imply pushing, resetting, rewriting history, or
  discarding changes.

## Example output

```
fix(onboarding): preserve partially completed setup

Resume from the last saved step when the setup page reloads.
Keep the selected workspace when retrying validation.
```
