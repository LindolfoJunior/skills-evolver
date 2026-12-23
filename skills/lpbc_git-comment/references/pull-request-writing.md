# Pull request writing

1. Inspect repository instructions, PR templates, status, branch, remotes and
   recent commits. Resolve the intended target from the request, existing PR or
   repository configuration. The upstream tracking branch may be the feature
   branch, not the PR target. Do not assume `main`; ask when evidence is insufficient.
2. Resolve `git merge-base <target-ref> HEAD` and read the full relevant
   `git diff <merge-base> HEAD` and `<merge-base>..HEAD` commits. Report unavailable
   or stale refs and histories with no common ancestor. Do not choose an arbitrary
   baseline or imply remote freshness without evidence.
3. Separate committed changes from staged, unstaged and untracked work. Pending
   changes belong in a future PR only when explicitly labeled. With supplied facts
   instead of repository access, provide a provisional draft and state inspection limits.
4. Lead with the concrete problem and resulting behavior. Follow the template and
   language policy; describe final scope and reviewer-relevant tradeoffs rather
   than conversation history. Link actual issues only.
5. Report test command, observed result and limits for the relevant revision.
   Separate planned, blocked and executed tests; prior passing tests may be stale
   after a change. Do not check unsupported template boxes. Include compatibility,
   migration, rollout or rollback details when warranted, marking unknowns.
6. Return a copyable title and body. Drafting text does not authorize publication.
   If creation is requested, verify the committed revision and remote branch and
   create a draft PR by default unless requested otherwise. Preserve unrelated
   work; do not infer push authorization from a text-drafting request. Use structured
   API fields or `gh --body-file` for multiline text. Return the URL only if created.

For defect analysis, route to `lpbc_code-reviewer` or `lpbc_pr-review-expert`.
For a small change, a paragraph plus observed validation may be sufficient.
