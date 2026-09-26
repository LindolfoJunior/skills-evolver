# 5 Whys, Root-Cause Categories, and SMART Action Items

## 5 Whys execution rules

1. Start from the immediate symptom and ask "why did this happen?" each time.
2. Go at least 5 levels deep, until the answer names an actionable system or process gap — not until you've technically asked "why" five times. Some incidents need 3 levels, some need 8; the level count is a floor for rigor, not a target to hit exactly.
3. Every answer must be grounded in evidence (logs, metrics, configs, code diffs) — not speculation about what probably happened.
4. If a "why" has multiple independent causes, branch and analyze each one separately. Picking the most convenient branch and dropping the others silently under-scopes the resulting action items.
5. The final root cause must point to a **system or process deficiency**, never to an individual's mistake. If the chain bottoms out at "a person made an error," that's not level 5 yet — keep asking why the system let that error reach production.

### Worked example

```
Symptom: Payment service P99 latency spiked to 30s

Why 1: Why did latency spike?
  Database connection pool was exhausted; requests queued waiting for connections

Why 2: Why was the connection pool exhausted?
  The new release introduced a bug that failed to close database connections

Why 3: Why wasn't this bug caught before deployment?
  Unit tests didn't cover database connection release scenarios

Why 4: Why were there no such tests?
  No testing standard or checklist for resource-leak scenarios

Why 5: Why was there no such standard?
  The team lacked a code review checklist and automated detection for resource management

Root cause: Missing automated detection and code review standards for resource leaks
(connection pools, file handles, and similar bounded resources).
```

## Root-cause categories

Classify the root cause once identified — this makes patterns visible across many postmortems over time, which a freeform paragraph doesn't:

| Category | Description | Examples |
|---|---|---|
| **Change-induced** | Caused by a code, config, or infrastructure change | Deployed buggy code, misconfigured setting |
| **Capacity** | Resources exhausted or scaling too slow | Disk full, connection pool exhausted, traffic exceeded projections |
| **Monitoring gap** | Missing alert or an unreasonable threshold | No monitoring for that metric, alert threshold too high to fire |
| **Dependency failure** | Upstream/downstream or third-party outage | CDN failure, DNS issue, cloud provider outage |
| **Process gap** | Missing or unenforced release/approval/on-call procedure | No canary deployment, no rollback plan, on-call didn't respond |
| **Design flaw** | Architectural or design weakness | Single point of failure, no graceful degradation, cache stampede |

## SMART action items

Every action item must satisfy all five:

| Element | Requirement | Weak → Strong |
|---|---|---|
| **Specific** | Clearly defined, not a vague direction | "Improve monitoring" → "Add connection-pool utilization monitoring for payment-service" |
| **Measurable** | Quantifiable success condition | "Improve availability" → "Raise payment success-rate SLO from 99.5% to 99.9%" |
| **Assignable** | Has exactly one owner | "Everyone should be careful" → "Alice owns this, due 3/25" |
| **Realistic** | Achievable in the stated timeframe | "Rewrite the entire payment system" → "Add a connection-leak detection middleware" |
| **Time-bound** | Has a real deadline | "ASAP" → "Ship by 2024-03-25" |

### Action item types and rough priority

| Type | Description | Typical priority |
|---|---|---|
| **Mitigate** | Prevent the exact same failure from recurring | Highest — next sprint |
| **Detect** | Catch the same failure mode faster next time | High — within 2 weeks |
| **Prevent** | Eliminate the underlying risk class entirely | Medium — backlog, prioritized |
| **Process** | Improve workflow, standard, or documentation | Varies, typically within 1 week |

A postmortem with only `process` items ("update the runbook") and no `mitigate`/`detect` items is a signal the root-cause analysis stopped too early — process fixes alone rarely address a systemic gap uncovered by genuine 5-levels-deep analysis.
