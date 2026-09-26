# Routing matrix

| Primary domain | Typical signals | Default route | Mandatory additions |
|---|---|---|---|
| `engineering` | Code, repository, API, database, UI, infrastructure, deployment, incident | `engineering-workflow` for changes; direct technical skill for bounded questions or reviews | Repository rules and executable quality gates |
| `administrative` | Office document, memorandum, letter, report, procedure, internal communication | `administrative-workflow` for coordinated work; direct document skill for bounded production | Fact and formatting review; approval before external delivery |
| `legal` | Brazilian lawsuit, court record, judgment, petition, precedent, deadline, legal opinion | `judicial-workflow-br`; add contract or document skills as specialists | Source traceability and qualified human review |
| `ai-governance` | Skill, agent, prompt policy, evaluation, orchestration, knowledge hub | `ai-governance-workflow` for reusable changes; direct specialist skill for bounded work | Validation, independent evaluation, and learning protocol |

## Intent

- `answer`: explain without changing artifacts.
- `research`: gather and synthesize evidence.
- `analyze`: inspect facts or artifacts without implementing a change.
- `draft`: create a proposed artifact that is not yet approved for external use.
- `review`: assess an existing artifact and report findings.
- `diagnose`: determine a cause without implementing a fix unless requested.
- `change`: modify an in-scope local artifact or system.
- `monitor`: observe state over time without broadening authority.
- `external-action`: send, publish, deploy, sign, file, pay, delete, or otherwise change external state.

## Mixed-domain examples

- Implement automatic generation of corporate letters: primary `engineering`, secondary `administrative` for the document contract.
- Analyze a judgment and draft an internal memorandum: primary `legal`, secondary `administrative` for presentation.
- Create a skill that reviews source code: primary `ai-governance`, secondary `engineering` for domain criteria.
