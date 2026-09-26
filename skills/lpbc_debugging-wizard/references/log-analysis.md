# Log Analysis — Bulk Error Triage

When the bug isn't reproducible on demand and the only evidence is a pile of
production log lines, the job shifts from "trace one stack trace" to "find
the needle in thousands of lines." These techniques turn raw logs into a
short list of root causes and a time window to investigate, without ML or
external tooling.

## Format Auto-Detection

Don't ask the user which log format they have — sample the first ~20
non-empty lines and test them against known shapes in order:

- Starts with `{` and parses as JSON → structured JSON logging (look for
  `timestamp`/`time`/`@timestamp`/`ts` and `level`/`severity`/`loglevel`
  fields — real apps are inconsistent about the field name, so check a list
  of aliases rather than assuming one schema).
- Starts with a three-letter month name (`Jan  1 12:00:00 host proc[pid]:
  msg`) → classic syslog (RFC 3164).
- Starts with an IP or a `[date:time]` bracket → Nginx/Apache-style access
  or error log.

Fall back to the most permissive parser (JSON) if nothing matches in the
sample. This lets one analysis pass handle mixed log sources without the
user pre-declaring the format.

## Error Clustering by Normalization

Thousands of log lines usually collapse into a handful of *distinct*
problems — the trick is stripping the parts of each message that vary per
occurrence (IPs, IDs, timestamps) before grouping by exact string match, so
"Connection refused to database at 10.0.1.5:5432" and "...at 10.0.2.9:5432"
land in the same cluster instead of 500 different ones.

Apply an ordered list of regex substitutions, **most-specific pattern
first**, before clustering:

1. IPv4 addresses (with optional `:port`) → `<IP>`
2. UUIDs → `<UUID>`
3. Hex literals (`0x...`) → `<HEX>`
4. Numeric path segments (`/orders/482910/`) → `<ID>`
5. ISO-8601 timestamps → `<TIMESTAMP>`
6. Epoch millis/seconds (10-13 digit runs) → `<EPOCH>`
7. Durations with units (`123.4ms`, `2.0s`) → `<DURATION>`
8. Any remaining long number run (4+ digits) → `<NUM>` (generic catch-all)
9. Quoted paths (`"/data/uploads/..."`) → `"<PATH>"`

**Order matters and is not arbitrary.** The generic catch-all (`<NUM>`, step
8) must run *last*. If it ran first, it would eat the digit runs inside IPs,
UUIDs, and timestamps before those more specific patterns ever got a chance
to match, destroying exactly the structure you need to tell "this is an IP"
from "this is a request ID." Whenever you add a new normalization pattern,
insert it before the generic-number fallback, not after.

Group by the normalized string, count occurrences per group, and sort by
count descending — the top cluster is usually the dominant root cause, and
clusters with count 1 are worth ignoring as noise.

## Severity Normalization Across Sources

Different log sources spell severity differently (`ERR` vs `ERROR` vs
`error`, `WARN` vs `WARNING`, `CRIT` vs `FATAL`), and some formats have no
explicit level at all. Normalize with a priority-ranked map rather than
string-matching each source's vocabulary:

```
EMERGENCY/EMERG=0, ALERT=1, CRITICAL/CRIT/FATAL=2, ERROR/ERR=3,
WARNING/WARN=4, NOTICE=5, INFO=6, DEBUG=7, TRACE=8
```

Treat priority ≤ 3 as "error-level" for clustering and counting purposes.
This single ordinal scale is what lets you compare severity across JSON app
logs, syslog, and web-server logs in one pass.

When a line has no usable level field (common in syslog and free-text
logs), fall back to a keyword regex over the message body — `error`, `fail`,
`fatal`, `crit`, `panic`, `exception`, `traceback`, `refus(ed)`, `timeout`,
`deni(ed)`, `reject(ed)`, `abort`, `crash`, `segfault`, `oom`, `kill` — to
flag likely error lines even when nothing declares severity explicitly.

Nginx access logs have no level field by construction — infer severity from
the HTTP status code instead: 5xx → ERROR, 4xx → WARN, everything else →
INFO.

## Timestamp Parsing: Try Multiple Formats, Don't Assume One

Real-world logs mix timestamp formats even within a single application
(different libraries, different log lines), so parse timestamps by trying a
list of candidate formats in order rather than committing to one:

```
%Y-%m-%dT%H:%M:%S.%fZ    %Y-%m-%dT%H:%M:%SZ
%Y-%m-%dT%H:%M:%S.%f%z   %Y-%m-%dT%H:%M:%S%z
%Y-%m-%dT%H:%M:%S.%f     %Y-%m-%dT%H:%M:%S
%Y-%m-%d %H:%M:%S.%f     %Y-%m-%d %H:%M:%S
```

Syslog's `Jan  1 12:00:00` format has no year — assume the current year
unless there's contrary evidence (e.g. the entry would be in the future).

## Time-Distribution Histograms Find *When*, Clustering Finds *What*

Clustering tells you what's failing; a simple histogram of error counts by
hour-of-day and by calendar date tells you when it's failing — and that's
often the faster path to root cause, because it lets you correlate a spike
against a deploy timestamp, a cron schedule, or a traffic pattern you
already know about. Build both views from the same parsed entries: bucket
error-level entries by `hour` (0-23) and by `date`, and look for a
concentration rather than a uniform spread. A cluster that's evenly spread
across 24 hours is a chronic issue; a cluster concentrated in one or two
hours is an event worth cross-referencing against deploys or batch jobs.

## Putting It Together

A practical bulk-log-triage pass looks like: auto-detect format → parse
every line, tolerating parse failures rather than aborting → filter to
error-level entries (explicit level, or keyword/status-code fallback) →
normalize and cluster messages → sort clusters by count → cross-reference
the top clusters' first/last-seen timestamps against the hour/date
histogram to find the triggering event. Report parse-failure and
match-rate counts alongside the results — a low match rate silently
undermines the whole analysis and is worth surfacing rather than hiding.
