# Scheduled & Recurring Job Reliability

Monitoring a scheduled job (cron, queue worker, Laravel `schedule()` entry) needs a different checklist than monitoring a request-driven service — the failure modes are different: silent skips, duplicate execution, and unbounded retries instead of request-latency spikes.

## Safety & Operations Checklist

- **Track incremental state explicitly**: last-run timestamp, last-processed ID/cursor, and a short output history. Without this, "did the job actually run and do something?" is unanswerable from logs alone.
- **Idempotency is mandatory, not optional**: re-triggering the same run (retry, manual re-run, duplicate scheduler tick) must never duplicate the side effect — a duplicate email sent, a duplicate charge, a duplicate post. Design the handler so replaying the same trigger is a no-op past the first successful execution.
- **Decide retry policy explicitly per failure class**: which failures retry, how many times, with what backoff, and at what point a human gets paged instead of the job retrying silently forever.
- **Require human approval before any externally-visible or destructive action** (posting, emailing, purchasing, deleting, modifying external data) unless full automation for that specific action was explicitly approved — a scheduled job that silently gained the ability to do something irreversible is a common source of incidents.

## Idempotent, Retry-Safe Handlers

For any HTTP-triggered scheduled job (webhook-style cron, queue callback), the handler's response status **is** the retry contract, not an implementation detail:

```typescript
// The status code returned decides whether the trigger source retries —
// treat it as part of the API contract, not just an HTTP formality
app.post('/scheduled/sync-inventory', async (req, res) => {
  try {
    await syncInventory();
    return res.status(200).send('ok');
  } catch (err) {
    if (isTransientError(err)) {
      // 5xx / 429 → safe to retry; caller backs off (e.g. 3s → 1m, up to 3 attempts)
      return res.status(503).send('transient failure, retry');
    }
    // Other 4xx → business-logic failure, NOT retried — retrying won't fix bad input
    return res.status(422).send('business rule violation, will not retry');
  }
});
```

Two rules that matter beyond the retry contract itself:

1. **Never identify the business record to act on from `req.body` alone** — a webhook/cron payload is attacker-controllable if the endpoint is externally reachable at all. Identify the target record from a signed, system-issued identifier (a token or job ID minted by your own scheduler when it created the trigger), never from a raw ID the caller supplied.
2. **Bound the handler's execution time and offload heavy work to a queue** — a scheduled HTTP handler with a short timeout (seconds, not minutes) should enqueue a job and return immediately, not do the actual work synchronously. In Laravel: `schedule()->call(fn () => ProcessInventorySync::dispatch())`, not the sync logic inline in the scheduled closure — a slow scheduled task blocking the scheduler's own process is a common source of missed subsequent runs.
