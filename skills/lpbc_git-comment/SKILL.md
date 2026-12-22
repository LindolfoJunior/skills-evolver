---
name: lpbc_git-comment
description: Write Git commit titles and bodies from staged or unstaged changes and propose atomic commit groups. Use for commit-writer requests, commit messages, commit comments, or '/create git comment @<path>'.
---

# Git Comment

Generate evidence-based commit messages while preserving the existing skill identifier.
Read repository instructions and LEARNINGS.md, when present.

## Quick start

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
   to this change. Route PR descriptions to `lpbc_pr-writer`.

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
