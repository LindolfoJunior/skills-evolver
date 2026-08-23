# Severity, Timeline Tags, and Metrics

## Severity grading (use only if the org has no existing scale)

| Level | Definition | Typical scenarios |
|---|---|---|
| **P0** | Full site or core business unavailable, widespread user impact | Main site down, database cluster failure, payment system fully offline |
| **P1** | Severe degradation of core features, significant portion of users affected | Search unavailable, order success rate dropped 50%, API error rate > 10% |
| **P2** | Non-core features impaired, or minor degradation of core features | Recommendation engine latency increase, regional anomaly, admin panel down |
| **P3** | Minor issue, users largely unaffected | Log collection delay, internal dashboard anomaly, non-critical cron failure |

If the incident already went through `incident-response`'s SEV1–SEV4 classification, reuse that grading rather than re-deriving a P0–P3 number — don't make the reader reconcile two severity scales for the same incident.

## Timeline event tags

Tag every timeline entry with exactly one category:

| Tag | Meaning |
|---|---|
| `TRIGGER` | The event that caused the failure |
| `DETECT` | Discovery / alerting event |
| `ACTION` | A response action taken |
| `RESOLVE` | A recovery / fix event |
| `INFO` | Other informational event, kept for context |

Example:

```
14:25  ACTION   Deploy payment-service v2.3.1 to production
14:32  TRIGGER  Payment success rate begins dropping from 99.8%
14:35  DETECT   Monitoring alert: payment success rate < 95%
14:38  DETECT   Customer support receives user reports of failed payments
14:42  ACTION   On-call begins investigation, isolates payment-service
15:10  ACTION   Log analysis reveals database connection pool exhaustion
15:25  ACTION   Roll back payment-service to v2.3.0
15:30  RESOLVE  Payment success rate recovers to 99.5%
16:45  RESOLVE  All backlogged orders processed, full recovery confirmed
```

Precision matters more than completeness — a timeline entry without a real timestamp (even an approximate one, clearly marked as approximate) is close to useless for TTD/TTR analysis later.

## Deriving key metrics from the timeline

- **TTD (Time to Detect)** — from the first `TRIGGER` to the first `DETECT`. A large TTD points at a monitoring gap even when the incident itself was handled well.
- **TTR (Time to Resolve)** — from the first `DETECT` to the first `RESOLVE`. This is what most people mean by "how long did the incident last," but it excludes the undetected window — report both TTD and TTR, never just total duration, or you hide exactly the number that motivates the most valuable action items.
- **TTN (Time to Notify)** — from `DETECT` to stakeholder notification, if notification is tracked as its own timeline entry. Relevant whenever the org has an SLA on telling affected users or a regulator, separate from the SLA on fixing the problem.

Report affected user count, affected request count, or estimated financial/business impact alongside the timing metrics — a fast TTR on a small-blast-radius incident and a fast TTR on a full-outage incident don't carry the same weight, and the raw duration numbers alone don't distinguish them.
