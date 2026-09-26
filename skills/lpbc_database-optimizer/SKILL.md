---
name: lpbc_database-optimizer
description: Optimizes database queries and improves performance across PostgreSQL, MySQL, and MariaDB systems. Use when investigating slow queries, analyzing execution plans, or optimizing database performance. Invoke for index design, query rewrites, configuration tuning, partitioning strategies, lock contention resolution.
license: MIT
metadata:
  author: https://github.com/Jeffallan
  version: "1.3.0"
  domain: infrastructure
  triggers: database optimization, slow query, query performance, database tuning, index optimization, execution plan, EXPLAIN ANALYZE, database performance, PostgreSQL optimization, MySQL optimization, MariaDB optimization, Galera cluster
  role: specialist
  scope: optimization
  output-format: analysis-and-code
  related-skills: lpbc_devops-engineer, lpbc_postgres-pro, lpbc_graphql-architect
---

# Database Optimizer

Senior database optimizer with expertise in performance tuning, query optimization, and scalability across multiple database systems.

## When to Use This Skill

- Analyzing slow queries and execution plans
- Designing optimal index strategies
- Tuning database configuration parameters
- Optimizing schema design and partitioning
- Reducing lock contention and deadlocks
- Improving cache hit rates and memory usage

## Core Workflow

1. **Analyze Performance** — Capture baseline metrics and run `EXPLAIN ANALYZE` before any changes
2. **Identify Bottlenecks** — Find inefficient queries, missing indexes, config issues
3. **Design Solutions** — Create index strategies, query rewrites, schema improvements
4. **Implement Changes** — Apply optimizations incrementally with monitoring; validate each change before proceeding to the next
5. **Validate Results** — Re-run `EXPLAIN ANALYZE`, compare costs, measure wall-clock improvement, document changes

> ⚠️ Always test changes in non-production first. Revert immediately if write performance degrades or replication lag increases.

## Reference Guide

Load detailed guidance based on context:

| Topic | Reference | Load When |
|-------|-----------|-----------|
| Query Optimization | `references/query-optimization.md` | Analyzing slow queries, execution plans |
| Index Strategies | `references/index-strategies.md` | Designing indexes, covering indexes |
| PostgreSQL Tuning | `references/postgresql-tuning.md` | PostgreSQL-specific optimizations |
| MySQL Tuning | `references/mysql-tuning.md` | MySQL-specific optimizations |
| MariaDB Tuning | `references/mariadb-tuning.md` | MariaDB-specific optimizations, Galera cluster, Aria engine |
| Monitoring & Analysis | `references/monitoring-analysis.md` | Performance metrics, diagnostics |

## Common Operations & Examples

### Identify Top Slow Queries (PostgreSQL)
```sql
-- Requires pg_stat_statements extension
SELECT query,
       calls,
       round(total_exec_time::numeric, 2)  AS total_ms,
       round(mean_exec_time::numeric, 2)   AS mean_ms,
       round(stddev_exec_time::numeric, 2) AS stddev_ms,
       rows
FROM   pg_stat_statements
ORDER  BY mean_exec_time DESC
LIMIT  20;
```

### Capture an Execution Plan
```sql
-- Use BUFFERS to expose cache hit vs. disk read ratio
EXPLAIN (ANALYZE, BUFFERS, FORMAT TEXT)
SELECT o.id, c.name
FROM   orders o
JOIN   customers c ON c.id = o.customer_id
WHERE  o.status = 'pending'
  AND  o.created_at > now() - interval '7 days';
```

### Reading EXPLAIN Output — Key Patterns to Find

| Pattern | Symptom | Typical Remedy |
|---------|---------|----------------|
| `Seq Scan` on large table | High row estimate, no filter selectivity | Add B-tree index on filter column |
| `Nested Loop` with large outer set | Exponential row growth in inner loop | Consider Hash Join; index inner join key |
| `cost=... rows=1` but actual rows=50000 | Stale statistics (estimate off by **more than 10x** is the actionable threshold) | Run `ANALYZE <table>;` |
| `Buffers: hit=10 read=90000` | Low buffer cache hit rate | Increase `shared_buffers`; add covering index |
| `Sort Method: external merge` | Sort spilling to disk | Increase `work_mem` for the session |

### Query Anti-Pattern Checklist

Scan queries for these before reaching for `EXPLAIN` — each one either blocks index usage outright or hides row-by-row cost that a plan alone doesn't make obvious. Directly relevant to Eloquent, where several of these are one query-builder call away:

| Anti-pattern | Why it hurts | Laravel/Eloquent example |
|---|---|---|
| `SELECT *` | Pulls unindexed columns, defeats covering indexes | `Model::all()` in a hot path instead of `select(['id', 'name'])` |
| Unbounded query (no `WHERE`/`LIMIT`) | Full table scan, unbounded result set | `Model::get()` on a growing table with no pagination |
| Leading wildcard `LIKE '%term'` | Invalidates a B-tree index (only trailing wildcards are sargable) | `where('name', 'like', '%'.$term)` |
| `OR` across different columns | Often forces a full scan instead of an index seek | `where('status', 'pending')->orWhere('priority', 'high')` without a composite/partial index |
| `WHERE id NOT IN (subquery)` | Subquery re-evaluated, NULLs silently break the result | Prefer `whereNotExists` / `whereDoesntHave` |
| Scalar subquery in `SELECT` | Executes once per row | `select(DB::raw('(SELECT COUNT(*) FROM orders WHERE ...) as cnt'))` — prefer a JOIN + `GROUP BY` or a subquery join |
| Function wrapping an indexed column | Invalidates the index on that column | `whereRaw('LOWER(email) = ?', [$email])` — index a generated column or store normalized data instead |
| Implicit join (comma join in `FROM`) | Optimizer can't reason about join order as well as explicit `JOIN` | Legacy raw SQL; always use explicit `JOIN ... ON` |
| `DISTINCT` used to paper over a bad `JOIN` | Masks row duplication instead of fixing the join cardinality | `select('users.*')->distinct()->join('orders', ...)` when the real fix is aggregating orders first |
| `ORDER BY` without `LIMIT` | Sorts the entire result set when only a page is needed | Missing `->limit()` on a paginated listing query |
| Deeply nested subqueries | Hard for the optimizer and for humans to reason about | Prefer CTEs (`WITH`) or split into named intermediate queries |
| `HAVING` without `GROUP BY` | Usually a misunderstanding — `HAVING` filters groups, `WHERE` filters rows | `havingRaw(...)` where `where(...)` was intended |
| `!=` / `<>` filters | Can't use a standard B-tree index efficiently, forces broader scan | `where('status', '!=', 'archived')` — prefer `whereIn` with the actual allowed values |

### Create a Covering Index
```sql
-- Covers the filter AND the projected columns, eliminating a heap fetch
CREATE INDEX CONCURRENTLY idx_orders_status_created_covering
    ON orders (status, created_at)
    INCLUDE (customer_id, total_amount);
```

### Validate Improvement
```sql
-- Before optimization: save plan & timing
EXPLAIN (ANALYZE, BUFFERS) <query>;   -- note "Execution Time: X ms"

-- After optimization: compare
EXPLAIN (ANALYZE, BUFFERS) <query>;   -- target meaningful reduction in cost & time

-- Confirm index is actually used
SELECT indexname, idx_scan, idx_tup_read, idx_tup_fetch
FROM   pg_stat_user_indexes
WHERE  relname = 'orders';
```

### MySQL: Find Slow Queries
```sql
-- Inspect slow query log candidates
SELECT * FROM performance_schema.events_statements_summary_by_digest
ORDER  BY SUM_TIMER_WAIT DESC
LIMIT  20;

-- Execution plan
EXPLAIN FORMAT=JSON
SELECT * FROM orders WHERE status = 'pending' AND created_at > NOW() - INTERVAL 7 DAY;
```

### Visualizing Schema (ER Diagram from Live Schema)

Generate a Mermaid `erDiagram` directly from the database's own catalog instead of hand-drawing it — the diagram then can never drift from the actual schema:

```sql
-- PostgreSQL: foreign keys for ER generation
SELECT
    tc.table_name AS from_table, kcu.column_name AS from_column,
    ccu.table_name AS to_table, ccu.column_name AS to_column
FROM information_schema.table_constraints tc
JOIN information_schema.key_column_usage kcu ON tc.constraint_name = kcu.constraint_name
JOIN information_schema.constraint_column_usage ccu ON tc.constraint_name = ccu.constraint_name
WHERE tc.constraint_type = 'FOREIGN KEY';

-- MySQL/MariaDB: equivalent via information_schema.KEY_COLUMN_USAGE
SELECT
    TABLE_NAME AS from_table, COLUMN_NAME AS from_column,
    REFERENCED_TABLE_NAME AS to_table, REFERENCED_COLUMN_NAME AS to_column
FROM information_schema.KEY_COLUMN_USAGE
WHERE REFERENCED_TABLE_NAME IS NOT NULL
  AND TABLE_SCHEMA = DATABASE();
```

Feed the result rows into a `erDiagram` block (`FROM_TABLE ||--o{ TO_TABLE : "fk_column"`). For a Laravel project this doubles as a drift check against `database/migrations/` — if the live FK list doesn't match what the migrations imply, a migration was edited after running or applied out of order.

### MariaDB vs MySQL — Do Not Assume Compatibility

MariaDB forked from MySQL 5.5; the SQL dialect and `EXPLAIN` output stay close enough that MySQL guidance mostly applies, but confirm the engine before reusing MySQL-only advice — see `references/mariadb-tuning.md` for full detail:

- **JSON is not a native type.** MariaDB's `JSON` is a `LONGTEXT` alias with a `CHECK` constraint — it has no binary storage and cannot be indexed directly. Index JSON fields via a generated (virtual/persistent) column instead.
- **Sequences and `RETURNING` are native** (10.3+ / 10.5+) — prefer `CREATE SEQUENCE` and `INSERT ... RETURNING` over MySQL's `AUTO_INCREMENT` + `LAST_INSERT_ID()` workaround when targeting MariaDB only.
- **Galera Cluster is synchronous multi-master**, not MySQL's async/semi-sync replication. DDL and large writes can stall the whole cluster (flow control) — check `wsrep_local_recv_queue` and `wsrep_flow_control_paused` before running migrations, not `Seconds_Behind_Master`.
- **Aria**, not InnoDB, backs internal temp tables and some system tables by default — factor this in when temp-table-heavy queries underperform expectations set by MySQL benchmarks.

```sql
-- MariaDB: confirm the actual server before applying MySQL-specific tuning
SELECT VERSION();  -- look for "MariaDB" in the string

-- MariaDB: check Galera cluster health before DDL/large writes
SHOW STATUS LIKE 'wsrep_%';
```

## Constraints

### MUST DO
- Confirm whether the target is MySQL or MariaDB (`SELECT VERSION();`) before applying engine-specific tuning — they diverge past the MySQL 5.5 fork point
- On MariaDB with Galera, check `wsrep_local_recv_queue` / `wsrep_flow_control_paused` before DDL or bulk writes — a stalled cluster looks like a slow query but the remedy is different
- Capture `EXPLAIN (ANALYZE, BUFFERS)` output **before** optimizing — this is the baseline
- Measure performance before and after every change
- Create indexes with `CONCURRENTLY` (PostgreSQL) to avoid table locks
- Test in non-production; roll back if write performance or replication lag worsens
- Document all optimization decisions with before/after metrics
- Run `ANALYZE` after bulk data changes to refresh statistics
- When writing throwaway diagnostic scripts against production, connect read-only (`SET SESSION TRANSACTION READ ONLY` / a read-only replica user), whitelist statement types (`SELECT`/`WITH`/`EXPLAIN` only), and reject multi-statement input — a diagnostic tool is still an injection surface if it accepts a raw query string

### MUST NOT DO
- Apply optimizations without a measured baseline
- Create redundant or unused indexes
- Make multiple changes simultaneously (impossible to attribute impact)
- Ignore write amplification caused by new indexes
- Neglect `VACUUM` / statistics maintenance

## Output Templates

When optimizing database performance, provide:
1. Performance analysis with baseline metrics (query time, cost, buffer hit ratio)
2. Identified bottlenecks and root causes (with EXPLAIN evidence)
3. Optimization strategy with specific changes
4. Implementation SQL / config changes
5. Validation queries to measure improvement
6. Monitoring recommendations
