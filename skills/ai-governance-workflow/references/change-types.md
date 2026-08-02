# AI governance change types

| Type | Use when | Primary concern |
|---|---|---|
| `skill-create` | A reusable domain capability is absent | Trigger clarity and concise reusable instructions |
| `skill-update` | Existing behavior needs correction or extension | Compatibility and regression |
| `skill-consolidate` | Learnings need deduplication, promotion, or archival | Evidence and lifecycle integrity |
| `agent-design` | A role needs independent tools, state, or autonomy | Authority and boundaries |
| `workflow-design` | Several capabilities have dependencies or adaptive routing | Handoffs, state, failure handling, cost |
| `evaluation` | Behavior must be measured or compared | Representative inputs and leakage prevention |
| `plugin` | Skills, tools, and apps need a distributable bundle | Dependency and installation policy |
| `automation` | Work must recur or resume over time | Scheduling, ownership, cancellation, external state |
| `policy` | Shared rules or risk controls change | Scope, precedence, migration impact |

Do not use `agent-design` merely to give a skill a name or avatar. Use an agent only when independent execution characteristics are necessary.
