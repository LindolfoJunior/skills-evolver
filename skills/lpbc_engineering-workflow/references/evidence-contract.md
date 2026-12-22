# Completion evidence contract

Before reporting completion, compare each material claim with evidence from the current revision. Use the smallest record that makes the result reviewable:

| Claim | Command or artifact | Observed result and scope | Verdict | Remaining limit |
|---|---|---|---|---|
| The changed parser accepts empty input | Targeted test output, revision, executor | Named case passed | verified | Other parser inputs not covered |

Use `verified` when the observation supports the exact claim, `unconfirmed` when evidence is missing or insufficient, and `contradicted` when observations conflict with it. Report contradicted claims first and correct the implementation or narrow the claim. A failed gate remains failed until a relevant rerun passes; never convert a skipped or blocked check into a pass.

Record commands, exit status, relevant test counts, executor, and artifact paths where available. Distinguish static inspection from execution, targeted tests from a full suite, and local behavior from deployed behavior. Evidence from an earlier revision is stale when the affected code changes. Avoid rerunning unaffected checks without a reason.

"The targeted parser tests passed" is supported by that suite; "there are no regressions" is not. Likewise, an implementation file alone does not establish that a migration ran or a deployment succeeded. List environment limitations and missing credentials without exposing secret values. Keep the final response proportional; the full matrix may live in a task report.
