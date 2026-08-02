# Engineering task types

| Type | Use when | Minimum flow |
|---|---|---|
| `answer` | Explain stable behavior without modifying files | Inspect, answer, cite local evidence |
| `diagnosis` | Determine the cause without implementing a fix | Reproduce or inspect, isolate cause, report evidence |
| `small-fix` | Bounded defect with limited blast radius | Inspect, implement, targeted test, review |
| `feature` | Add user-visible or system behavior | Acceptance criteria, design, implementation, integration tests, review |
| `refactor` | Change structure while preserving behavior | Characterize behavior, incremental change, regression tests, review |
| `migration` | Change platform, data, API, or architecture | Compatibility plan, reversible stages, validation, rollback plan |
| `new-system` | Establish a new product or service | Discovery, architecture, milestones, iterative implementation |
| `incident` | Restore degraded or unavailable service | Triage, mitigate, verify recovery, root cause, follow-up |
| `review` | Assess existing code or a change | Inspect diff and context, prioritized findings, no edits unless requested |
| `deployment` | Release to an environment | Preflight, approval, deploy, verify, rollback readiness |

Escalate complexity when the change crosses components, modifies data or public contracts, affects authentication or authorization, touches production, or lacks reliable tests.
