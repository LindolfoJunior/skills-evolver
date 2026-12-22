# Evidence-based standup

Establish the reporting window, timezone, contributor/team and repository or project scope. Use available commits, PR state, tickets and the user's stated context. If the window is unspecified, state the chosen window; do not silently combine unrelated projects. Preserve source links or commit IDs and observation time.

Draft in this order:

1. **Blockers and help needed:** issue, impact, known owner and requested help. Say "no blockers reported in the available sources" when none are recorded; absence of evidence does not establish no blockers.
2. **Progress:** concrete changes supported by commits, PRs, ticket events or explicit user statements. Distinguish implemented, under review, merged, tested and deployed. A commit proves a recorded change, not production delivery or acceptance.
3. **Next steps:** stated plans or active assigned work. Label suggested next actions as proposals; do not invent commitments, dates or completion percentages.

Deduplicate commits and PRs describing the same change. Highlight contradictions such as a closed ticket with an open implementation PR rather than silently choosing a status. Mark missing permissions, stale exports and unavailable CI evidence. No activity in the sources is not proof that someone did no work.

Keep the update brief and useful for coordination. Avoid ranking people by commit volume. Draft only; posting to chat, email or a ticket requires explicit authorization. If sources are insufficient, return a partial draft and the specific gaps instead of fabricating progress.
