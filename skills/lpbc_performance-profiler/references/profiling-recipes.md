# performance-profiler reference

## Node.js Profiling

### CPU Flamegraph

```bash
# Method 1: clinic.js (best for development)
npm install -g clinic

# CPU flamegraph
clinic flame -- node dist/server.js

# Heap profiler
clinic heapprofiler -- node dist/server.js

# Bubble chart (event loop blocking)
clinic bubbles -- node dist/server.js

# Load with autocannon while profiling
autocannon -c 50 -d 30 http://localhost:3000/api/tasks &
clinic flame -- node dist/server.js
```

```bash
# Method 2: Node.js built-in profiler
node --prof dist/server.js
# After running some load:
node --prof-process isolate-*.log | head -100
```

```bash
# Method 3: V8 CPU profiler via inspector
node --inspect dist/server.js
# Open Chrome DevTools → Performance → Record
```

### Heap Snapshot / Memory Leak Detection

```javascript
// Add to your server for on-demand heap snapshots
import v8 from 'v8'
import fs from 'fs'

// Endpoint: POST /debug/heap-snapshot (protect with auth!)
app.post('/debug/heap-snapshot', (req, res) => {
  const filename = `heap-${Date.now()}.heapsnapshot`
  const snapshot = v8.writeHeapSnapshot(filename)
  res.json({ snapshot })
})
```

```bash
# Take snapshots over time and compare in Chrome DevTools
curl -X POST http://localhost:3000/debug/heap-snapshot
# Wait 5 minutes of load
curl -X POST http://localhost:3000/debug/heap-snapshot
# Open both snapshots in Chrome → Memory → Compare
```

### Detect Event Loop Blocking

```javascript
// Add blocked-at to detect synchronous blocking
import blocked from 'blocked-at'

blocked((time, stack) => {
  console.warn(`Event loop blocked for ${time}ms`)
  console.warn(stack.join('\n'))
}, { threshold: 100 }) // Alert if blocked > 100ms
```

### Node.js Memory Profiling Script

```javascript
// scripts/memory-profile.mjs
// Run: node --experimental-vm-modules scripts/memory-profile.mjs

import { createRequire } from 'module'
const require = createRequire(import.meta.url)

function formatBytes(bytes) {
  return (bytes / 1024 / 1024).toFixed(2) + ' MB'
}

function measureMemory(label) {
  const mem = process.memoryUsage()
  console.log(`\n[${label}]`)
  console.log(`  RSS:       ${formatBytes(mem.rss)}`)
  console.log(`  Heap Used: ${formatBytes(mem.heapUsed)}`)
  console.log(`  Heap Total:${formatBytes(mem.heapTotal)}`)
  console.log(`  External:  ${formatBytes(mem.external)}`)
  return mem
}

const baseline = measureMemory('Baseline')

// Simulate your operation
for (let i = 0; i < 1000; i++) {
  // Replace with your actual operation
  const result = await someOperation()
}

const after = measureMemory('After 1000 operations')

console.log(`\n[Delta]`)
console.log(`  Heap Used: +${formatBytes(after.heapUsed - baseline.heapUsed)}`)

// If heap keeps growing across GC cycles, you have a leak
global.gc?.() // Run with --expose-gc flag
const afterGC = measureMemory('After GC')
if (afterGC.heapUsed > baseline.heapUsed * 1.1) {
  console.warn('⚠️  Possible memory leak detected (>10% growth after GC)')
}
```

---

## Python Profiling

### CPU Profiling with py-spy

```bash
# Install
pip install py-spy

# Profile a running process (no code changes needed)
py-spy top --pid $(pgrep -f "uvicorn")

# Generate flamegraph SVG
py-spy record -o flamegraph.svg --pid $(pgrep -f "uvicorn") --duration 30

# Profile from the start
py-spy record -o flamegraph.svg -- python -m uvicorn app.main:app

# Open flamegraph.svg in browser — look for wide bars = hot code paths
```

### cProfile for function-level profiling

```python
# scripts/profile_endpoint.py
import cProfile
import pstats
import io
from app.services.task_service import TaskService

def run():
    service = TaskService()
    for _ in range(100):
        service.list_tasks(user_id="user_1", page=1, limit=20)

profiler = cProfile.Profile()
profiler.enable()
run()
profiler.disable()

# Print top 20 functions by cumulative time
stream = io.StringIO()
stats = pstats.Stats(profiler, stream=stream)
stats.sort_stats('cumulative')
stats.print_stats(20)
print(stream.getvalue())
```

### Combined CPU + Memory Profiling in One Pass

When you need both CPU and memory data, don't run the target twice — a single
execution can feed both a `cProfile` profiler and `tracemalloc` at once. This
matters for anything with side effects (writes, API calls, non-deterministic
data) where a second run won't reproduce the same numbers, and it halves
profiling overhead on slow scripts:

```python
import cProfile
import tracemalloc

tracemalloc.start(25)  # capture up to 25 stack frames per allocation
snapshot_start = tracemalloc.take_snapshot()
profiler = cProfile.Profile()

profiler.enable()
run_target()
profiler.disable()

snapshot_end = tracemalloc.take_snapshot()
current, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()

# cProfile stats from `profiler`, memory stats from the two snapshots below
```

When parsing `pstats` output programmatically, filter out the profiler's own
scaffolding noise before ranking functions — entries for `<built-in method
builtins.exec>` (filename `"~"`) and bare `<module>` frames are profiling
artifacts of how the target was executed, not real hot spots, and they
otherwise pollute the top of a "slowest functions" list.

### tracemalloc Snapshot Diffing (find growth, not just totals)

A single `tracemalloc` snapshot shows where memory is currently allocated,
but it doesn't tell you what's *growing*. Take a snapshot before and after
the operation you care about, then diff them with `compare_to(...,
"lineno")` and keep only the lines where `size_diff > 0`:

```python
diff_stats = snapshot_end.compare_to(snapshot_start, "lineno")
growth = sorted(
    (s for s in diff_stats if s.size_diff > 0),
    key=lambda s: s.size_diff,
    reverse=True,
)
# growth[0].traceback[0] -> (filename, lineno) of the biggest new allocation
```

This "growth hotspots" view is what actually points at a leak or an
unexpectedly large working set — a plain top-N-by-total-size view just
surfaces whatever allocates the most memory overall, leak or not, which is
usually a cache or a big constant, not the bug.

### Auto-Instrumenting line_profiler Without kernprof

`line_profiler` normally requires running the target through the `kernprof`
CLI wrapper with `@profile`-decorated functions already in the source. You
can get the same line-by-line output programmatically — useful when you want
to profile an arbitrary function by name without editing the target file —
by parsing the source with `ast` to find top-level function definitions,
injecting an `@profile` decorator line at the right offset, and exec'ing the
patched source with a `LineProfiler` instance monkey-patched into
`builtins.profile`:

```python
import ast, builtins
from line_profiler import LineProfiler

tree = ast.parse(source)
funcs = [(n.name, n.lineno, n.col_offset) for n in ast.iter_child_nodes(tree)
          if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]

lines = source.split("\n")
for name, lineno, col in sorted(targets, key=lambda t: t[1], reverse=True):
    lines.insert(lineno - 1, " " * col + "@profile")
modified_source = "\n".join(lines)

profiler = LineProfiler()
builtins.__dict__["profile"] = profiler   # exec()'d code refers to `profile`
exec(compile(modified_source, path, "exec"), globals_dict)
```

Insert from the bottom up (`sorted(..., reverse=True)`) so earlier insertions
don't shift the line numbers you still need to use for later ones. This
avoids ever needing `kernprof` on the PATH or rewriting the target file on
disk, which matters when the script is being profiled read-only or from a
sandbox.

### Memory profiling with memory_profiler

```python
# pip install memory-profiler
from memory_profiler import profile

@profile
def my_function():
    # Function to profile
    data = load_large_dataset()
    result = process(data)
    return result
```

```bash
# Run with line-by-line memory tracking
python -m memory_profiler scripts/profile_function.py

# Output:
# Line #    Mem usage    Increment   Line Contents
# ================================================
#     10   45.3 MiB   45.3 MiB   def my_function():
#     11   78.1 MiB   32.8 MiB       data = load_large_dataset()
#     12  156.2 MiB   78.1 MiB       result = process(data)
```

---

## Go Profiling with pprof

```go
// main.go — add pprof endpoints
import _ "net/http/pprof"
import "net/http"

func main() {
    // pprof endpoints at /debug/pprof/
    go func() {
        log.Println(http.ListenAndServe(":6060", nil))
    }()
    // ... rest of your app
}
```

```bash
# CPU profile (30s)
go tool pprof -http=:8080 http://localhost:6060/debug/pprof/profile?seconds=30

# Memory profile
go tool pprof -http=:8080 http://localhost:6060/debug/pprof/heap

# Goroutine leak detection
curl http://localhost:6060/debug/pprof/goroutine?debug=1

# In pprof UI: "Flame Graph" view → find the tallest bars
```

---

## Bundle Size Analysis

### Next.js Bundle Analyzer

```bash
# Install
pnpm add -D @next/bundle-analyzer

# next.config.js
const withBundleAnalyzer = require('@next/bundle-analyzer')({
  enabled: process.env.ANALYZE === 'true',
})
module.exports = withBundleAnalyzer({})

# Run analyzer
ANALYZE=true pnpm build
# Opens browser with treemap of bundle
```

### What to look for

```bash
# Find the largest chunks
pnpm build 2>&1 | grep -E "^\s+(λ|○|●)" | sort -k4 -rh | head -20

# Check if a specific package is too large
# Visit: https://bundlephobia.com/package/moment@2.29.4
# moment: 67.9kB gzipped → replace with date-fns (13.8kB) or dayjs (6.9kB)

# Find duplicate packages
pnpm dedupe --check

# Visualize what's in a chunk
npx source-map-explorer .next/static/chunks/*.js
```

### Common bundle wins

```typescript
// Before: import entire lodash
import _ from 'lodash'  // 71kB

// After: import only what you need
import debounce from 'lodash/debounce'  // 2kB

// Before: moment.js
import moment from 'moment'  // 67kB

// After: dayjs
import dayjs from 'dayjs'  // 7kB

// Before: static import (always in bundle)
import HeavyChart from '@/components/HeavyChart'

// After: dynamic import (loaded on demand)
const HeavyChart = dynamic(() => import('@/components/HeavyChart'), {
  loading: () => <Skeleton />,
})
```

---

## Database Query Optimization

### Find slow queries

```sql
-- PostgreSQL: enable pg_stat_statements
CREATE EXTENSION IF NOT EXISTS pg_stat_statements;

-- Top 20 slowest queries
SELECT
  round(mean_exec_time::numeric, 2) AS mean_ms,
  calls,
  round(total_exec_time::numeric, 2) AS total_ms,
  round(stddev_exec_time::numeric, 2) AS stddev_ms,
  left(query, 80) AS query
FROM pg_stat_statements
WHERE calls > 10
ORDER BY mean_exec_time DESC
LIMIT 20;

-- Reset stats
SELECT pg_stat_statements_reset();
```

```bash
# MySQL slow query log
mysql -e "SET GLOBAL slow_query_log = 'ON'; SET GLOBAL long_query_time = 0.1;"
tail -f /var/log/mysql/slow-query.log
```

### EXPLAIN ANALYZE

```sql
-- Always use EXPLAIN (ANALYZE, BUFFERS) for real timing
EXPLAIN (ANALYZE, BUFFERS, FORMAT TEXT)
SELECT t.*, u.name as assignee_name
FROM tasks t
LEFT JOIN users u ON u.id = t.assignee_id
WHERE t.project_id = 'proj_123'
  AND t.deleted_at IS NULL
ORDER BY t.created_at DESC
LIMIT 20;

-- Look for:
-- Seq Scan on large table → needs index
-- Nested Loop with high rows → N+1, consider JOIN or batch
-- Sort → can index handle the sort?
-- Hash Join → fine for moderate sizes
```

### Detect N+1 Queries

```typescript
// Add query logging in dev
import { db } from './client'

// Drizzle: enable logging
const db = drizzle(pool, { logger: true })

// Or use a query counter middleware
let queryCount = 0
db.$on('query', () => queryCount++)

// In tests:
queryCount = 0
const tasks = await getTasksWithAssignees(projectId)
expect(queryCount).toBe(1)  // Fail if it's 21 (1 + 20 N+1s)
```

```python
# Django: detect N+1 with django-silk or nplusone
from nplusone.ext.django.middleware import NPlusOneMiddleware
MIDDLEWARE = ['nplusone.ext.django.middleware.NPlusOneMiddleware']
NPLUSONE_RAISE = True  # Raise exception on N+1 in tests
```

### Fix N+1 — Before/After

```typescript
// Before: N+1 (1 query for tasks + N queries for assignees)
const tasks = await db.select().from(tasksTable)
for (const task of tasks) {
  task.assignee = await db.select().from(usersTable)
    .where(eq(usersTable.id, task.assigneeId))
    .then(r => r[0])
}

// After: 1 query with JOIN
const tasks = await db
  .select({
    id: tasksTable.id,
    title: tasksTable.title,
    assigneeName: usersTable.name,
    assigneeEmail: usersTable.email,
  })
  .from(tasksTable)
  .leftJoin(usersTable, eq(usersTable.id, tasksTable.assigneeId))
  .where(eq(tasksTable.projectId, projectId))
```

---

## Load Testing Methodology — Stepped Concurrency & Inflection Points

Whatever load-testing tool you drive (k6, wrk, ab, autocannon), a single
fixed-concurrency run only tells you "is it fast at this load" — it doesn't
tell you where the service stops scaling. Ramp through a sequence of
concurrency levels instead (a reasonable default ladder: `1, 10, 50, 100,
200, 500`), hold each level for a fixed duration, and record RPS, avg/p50/p90
latency, p99 latency, and error rate at each step. Give each step at least
10 seconds of sustained load before trusting its percentiles — shorter
windows produce noisy p99 readings that generate false inflection signals.

With per-step metrics in hand, compare each step against the previous one
using four independent heuristics to flag the concurrency level where
scaling breaks down:

1. **p99 acceleration** — the current step's p99 increase is more than 2x
   the previous step's increase (latency growth itself is growing, not just
   latency).
2. **Throughput efficiency collapse** — RPS-per-connection (`rps /
   concurrency`) drops more than 40% versus the previous step (each added
   connection buys much less added throughput).
3. **Saturation** — RPS growth is under 10% while p99 growth exceeds 50%
   (the service has essentially stopped absorbing more load, and the cost is
   showing up entirely as latency).
4. **Error surge** — error rate exceeds 1% *and* at least doubles versus the
   previous step.

Recommended concurrency = the step immediately **before** the first step
where any heuristic fires. If no step ever fires, fall back to the step with
the highest observed RPS. This gives a defensible "safe operating point"
recommendation instead of an eyeballed guess from a latency graph.

Tool notes worth knowing when picking or interpreting a load generator:

- wrk's `--latency` percentiles are computed with an HdrHistogram and are
  materially more accurate than ab's summary output, especially at the
  tails (p99). If ab is your only option and precision matters, export its
  full distribution via its CSV percentile flag rather than reading the
  three printed 50/90/99% lines, and interpolate for percentiles that aren't
  exact CSV rows.
- ab has no native "run for N seconds" mode — it only understands a total
  request count. To approximate a fixed-duration step, estimate the request
  count needed from the target duration × an expected RPS and pass that as
  the request count.
- Socket-level failures (connection refused/reset, read/write errors,
  timeouts) are a distinct error signal from HTTP-level failures (non-2xx/3xx
  responses) — track both, since a service that returns clean 500s behaves
  very differently under load than one whose connections start dropping.

## Load Testing with k6

```javascript
// tests/load/api-load-test.js
import http from 'k6/http'
import { check, sleep } from 'k6'
import { Rate, Trend } from 'k6/metrics'

const errorRate = new Rate('errors')
const taskListDuration = new Trend('task_list_duration')

export const options = {
  stages: [
    { duration: '30s', target: 10 },   // Ramp up to 10 VUs
    { duration: '1m',  target: 50 },   // Ramp to 50 VUs
    { duration: '2m',  target: 50 },   // Sustain 50 VUs
    { duration: '30s', target: 100 },  // Spike to 100 VUs
    { duration: '1m',  target: 50 },   // Back to 50
    { duration: '30s', target: 0 },    // Ramp down
  ],
  thresholds: {
    http_req_duration: ['p(95)<500'],   // 95% of requests < 500ms
    http_req_duration: ['p(99)<1000'],  // 99% < 1s
    errors: ['rate<0.01'],              // Error rate < 1%
    task_list_duration: ['p(95)<200'],  // Task list specifically < 200ms
  },
}

const BASE_URL = __ENV.BASE_URL || 'http://localhost:3000'

export function setup() {
  // Get auth token once
  const loginRes = http.post(`${BASE_URL}/api/auth/login`, JSON.stringify({
    email: 'loadtest@example.com',
    password: 'loadtest123',
  }), { headers: { 'Content-Type': 'application/json' } })
  
  return { token: loginRes.json('token') }
}

export default function(data) {
  const headers = {
    'Authorization': `Bearer ${data.token}`,
    'Content-Type': 'application/json',
  }
  
  // Scenario 1: List tasks
  const start = Date.now()
  const listRes = http.get(`${BASE_URL}/api/tasks?limit=20`, { headers })
  taskListDuration.add(Date.now() - start)
  
  check(listRes, {
    'list tasks: status 200': (r) => r.status === 200,
    'list tasks: has items': (r) => r.json('items') !== undefined,
  }) || errorRate.add(1)
  
  sleep(0.5)
  
  // Scenario 2: Create task
  const createRes = http.post(
    `${BASE_URL}/api/tasks`,
    JSON.stringify({ title: `Load test task ${Date.now()}`, priority: 'medium' }),
    { headers }
  )
  
  check(createRes, {
    'create task: status 201': (r) => r.status === 201,
  }) || errorRate.add(1)
  
  sleep(1)
}

export function teardown(data) {
  // Cleanup: delete load test tasks
}
```

```bash
# Run load test
k6 run tests/load/api-load-test.js \
  --env BASE_URL=https://staging.myapp.com

# With Grafana output
k6 run --out influxdb=http://localhost:8086/k6 tests/load/api-load-test.js
```

---
