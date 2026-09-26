# MariaDB Tuning

MariaDB forked from MySQL 5.5 and stays wire-compatible for most client drivers, but the two engines have diverged. Apply `mysql-tuning.md` for anything not covered here (InnoDB buffer pool sizing, basic index strategy, `EXPLAIN` reading) — this file only covers what is genuinely different on MariaDB.

## Confirm the Server Before Tuning

```sql
SELECT VERSION();
-- e.g. "10.11.6-MariaDB-1:10.11.6+maria~ubu2204" vs "8.0.35"
SHOW VARIABLES LIKE 'version_comment';
```

Never assume MySQL-specific advice (query cache removal notes, `performance_schema` internals, replication commands) transfers unmodified — verify version and engine first.

## Storage Engines

### Aria vs InnoDB

MariaDB defaults to InnoDB for user tables (same as MySQL), but **Aria** — MariaDB's own crash-safe MyISAM successor — backs internal temporary tables and several system tables by default.

```sql
-- Check which engine is actually in use
SHOW TABLE STATUS WHERE Name = 'my_table' \G

-- Aria-specific cache, analogous to InnoDB buffer pool
SET GLOBAL aria_pagecache_buffer_size = 268435456;  -- 256MB

-- Force InnoDB for internal temp tables (MariaDB 10.4+) when Aria temp I/O dominates a workload
SET GLOBAL internal_tmp_mem_storage_engine = 'InnoDB';
```

If `CREATE TEMPORARY TABLE`-heavy queries underperform relative to MySQL benchmarks, check Aria pagecache hit rate before assuming InnoDB tuning applies.

## MariaDB-Only SQL Features

These have no MySQL equivalent (or a much clunkier one) — prefer them when the target is confirmed MariaDB-only, but avoid them if the codebase must stay portable to MySQL.

### Native Sequences (10.3+)

```sql
CREATE SEQUENCE order_seq START WITH 1000 INCREMENT BY 1;
SELECT NEXTVAL(order_seq);

-- vs. MySQL's AUTO_INCREMENT + LAST_INSERT_ID() workaround, which cannot be
-- shared across tables or pre-fetched independently of a row insert
```

### `RETURNING` Clause (10.5+)

```sql
INSERT INTO orders (customer_id, total) VALUES (42, 199.90)
RETURNING id, created_at;

UPDATE orders SET status = 'shipped' WHERE id = 501
RETURNING status, updated_at;
```

Avoids a follow-up `SELECT` after insert/update — relevant for ORMs (Eloquent) doing a round-trip just to fetch a generated ID or timestamp.

### System-Versioned (Temporal) Tables (10.3+)

```sql
CREATE TABLE accounts (
    id INT PRIMARY KEY,
    balance DECIMAL(10,2),
    valid_from TIMESTAMP(6) GENERATED ALWAYS AS ROW START,
    valid_to   TIMESTAMP(6) GENERATED ALWAYS AS ROW END,
    PERIOD FOR SYSTEM_TIME (valid_from, valid_to)
) WITH SYSTEM VERSIONING;

-- Query historical state without a manual audit table
SELECT * FROM accounts FOR SYSTEM_TIME AS OF '2026-01-01 00:00:00'
WHERE id = 42;
```

Built-in row history — replaces hand-rolled audit/history tables for entities that need point-in-time queries.

## JSON Storage Caveat

MariaDB's `JSON` type is **not** a native binary type like MySQL 5.7+/PostgreSQL `jsonb`. It is a `LONGTEXT` column with an automatic `CHECK (JSON_VALID(...))` constraint — full-text storage, no binary indexing.

```sql
-- Cannot index a JSON path directly; index via a generated column instead
ALTER TABLE events
    ADD COLUMN event_type VARCHAR(50)
        GENERATED ALWAYS AS (JSON_VALUE(payload, '$.type')) VIRTUAL,
    ADD INDEX idx_events_type (event_type);
```

Plan schemas accordingly: a JSON-heavy access pattern that would use a `jsonb` GIN index on PostgreSQL needs explicit generated columns on MariaDB, or the query falls back to a full scan with `JSON_VALUE` filtering row by row.

## Galera Cluster (Synchronous Multi-Master Replication)

Galera is MariaDB's most common HA topology and behaves nothing like MySQL async/semi-sync replication — do not reuse `Seconds_Behind_Master`-style diagnostics.

```sql
-- Cluster health and flow control (the real "replication lag" signal)
SHOW STATUS LIKE 'wsrep_cluster_size';       -- expected node count
SHOW STATUS LIKE 'wsrep_local_state_comment'; -- should read "Synced"
SHOW STATUS LIKE 'wsrep_local_recv_queue';    -- growing queue = node falling behind
SHOW STATUS LIKE 'wsrep_flow_control_paused'; -- >0 means writes are being throttled cluster-wide

-- Certification conflicts (concurrent writes to the same rows on different nodes)
SHOW STATUS LIKE 'wsrep_local_cert_failures';
```

Implications for schema changes:
- Large `ALTER TABLE` statements replicate synchronously by default and can pause writes cluster-wide. Set `wsrep_OSU_method = 'RSU'` for a rolling schema upgrade (apply node-by-node, each node briefly desyncs) instead of the default `'TOI'` (Total Order Isolation, which blocks the whole cluster).
- Hot single-row counters/sequences under heavy concurrent write from multiple nodes are the single most common Galera certification-failure source — expect `Deadlock found` errors on write conflict and design retry logic for them, not just for classic InnoDB deadlocks.

## Backup

`mariabackup` (Percona XtraBackup's MariaDB-maintained fork) is the standard hot-backup tool — `mysqldump` alone does not give a consistent non-blocking snapshot at scale.

```bash
mariabackup --backup --target-dir=/backups/full --user=root --password=...
mariabackup --prepare --target-dir=/backups/full
```

## Thread Pool

MariaDB ships a mature built-in thread pool (MySQL only offers this in Enterprise Edition) — worth enabling under high connection counts instead of scaling `max_connections` alone.

```ini
[mysqld]
thread_handling = pool-of-threads
thread_pool_size = 8   # typically = number of CPU cores
```

## Configuration File Example

```ini
# my.cnf (or /etc/mysql/mariadb.conf.d/*.cnf) — MariaDB-specific additions
# on top of the InnoDB baseline in mysql-tuning.md

[mysqld]
# Aria (internal temp tables / system tables)
aria_pagecache_buffer_size = 256M

# Thread pool (built-in, unlike MySQL Community)
thread_handling = pool-of-threads
thread_pool_size = 8

# Galera (only when running a cluster, not standalone)
wsrep_on = ON
wsrep_provider = /usr/lib/galera/libgalera_smm.so
wsrep_cluster_address = gcomm://node1,node2,node3
wsrep_sst_method = mariabackup
wsrep_OSU_method = TOI   # switch to RSU for rolling schema changes

# Character set (same recommendation as MySQL)
character_set_server = utf8mb4
collation_server = utf8mb4_unicode_ci
```
