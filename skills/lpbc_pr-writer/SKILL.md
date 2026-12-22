---
name: lpbc_pr-writer
description: Draft pull request titles and descriptions from the actual branch diff, repository templates, commit history, and observed validation. Use for PR summaries, reviewer handoffs, or creating a draft PR when explicitly requested. Use lpbc_git-comment for commit messages and lpbc_code-reviewer for defect review.
---

# Pull Request Writer

Read repository instructions and `LEARNINGS.md`, when present. Write for a
reviewer who has not seen the conversation.

## Establish the change

1. Inspect status, branch, remotes, recent commits, and repository PR templates.
   Identify the intended target from the request, an existing PR, or repository
   configuration. An upstream tracking branch is not necessarily the PR target.
   Do not assume `main`; ask only if available evidence cannot resolve the target.
2. Resolve the target ref and calculate `git merge-base <target-ref> HEAD`.
   Read `git diff <merge-base> HEAD --stat`, the full relevant diff, and the
   commits in `<merge-base>..HEAD`. Report if refs are unavailable or stale; do not
   claim the remote comparison is current without fetching or equivalent evidence.
   If histories have no common ancestor, report that instead of choosing an
   arbitrary baseline. Inspect renames, deletions, generated files and tests.
3. Keep staged, unstaged, and untracked work separate from the committed branch
   diff. They do not appear in a PR until committed and pushed. A proposed future
   PR may describe them only when explicitly labeled as pending work.

## Draft the description

- Lead with the concrete problem and resulting behavior; use a short before/after
  example when helpful. Follow the repository template and language policy.
- Describe the final scope, not the conversation or abandoned approaches.
- Explain implementation details only where they affect review or tradeoffs.
- Report validation command, observed outcome, and material limitations. Separate
  executed tests from planned tests, and do not mark unchecked template items done.
  Prior results apply only when relevant to the current revision and environment.
- Include migration, rollout, compatibility and rollback details when the change
  needs them. Link actual issue IDs only; never invent identifiers or test evidence.

Use a concise title. A small change may need only one paragraph plus validation;
larger changes can use the repository's sections for behavior, validation and risk.

## Publication boundary

Writing a description does not authorize publishing. If PR creation is requested,
verify the committed revision and remote branch, then create a draft PR by default
unless the user requests otherwise. Do not infer push authorization from a request
to draft text. Preserve unrelated work and ask for missing material permissions
only after the title and body are ready for review. Prefer structured API fields;
with `gh`, pass multiline content through `--body-file` using a task workspace file.
Return the PR link if created, or copyable title/body and remaining prerequisites.
