---
name: go-database
description: "Use for Go SQL and PostgreSQL work, pgx, database/sql, migrations, pool sizing, query correctness or transaction isolation. Skip cache-only changes and in-memory maps."
---
# Protect database invariants

Check local instructions, go.mod, workspace and CI constraints first. Identify the driver, schema, engine version and invariant that must survive competing writes. For transactions or migrations read [Storage checks](references/storage.md).

## Workflow

1. Bind values using the driver placeholder syntax. Map dynamic column names and sort directions through fixed allowlists. Include authorized tenant scope in reads, writes, joins and relevant keys. Specify ordering for pagination.
2. Use request deadlines for queries. With database/sql check Scan including ErrNoRows, close Rows on early exit and check Rows.Err after iteration. Handle nullable values and affected-row counts explicitly. Never assume pgx and database/sql have identical cancellation behavior.
3. Prefer a constraint or conditional statement for one invariant. For coupled changes use a transaction and only its handle. Avoid external I/O while holding locks. Measure join cardinality and round trips before adding caches.
4. Reuse the pool. Subtract reserved and other connections from server capacity, then divide across maximum concurrent processes including rolling deployments. Observe wait duration, saturation and query latency before tuning.

## Decision example

Avoid reading seats and later decrementing an unconditional counter.

Prefer UPDATE with a positive remaining count and matching tenant and school in the predicate, checking RETURNING for no match.

## Verification

Run integration tests against the target engine in isolation. Force concurrent writers, constraint violations, canceled queries and rollback. Verify final rows and pool recovery. Use safe query plans on representative data. Report commands, outcomes and unverified cases.

## Further reading

- [go.dev/doc/database/execute-transactions](https://go.dev/doc/database/execute-transactions)
- [go.dev/doc/database/manage-connections](https://go.dev/doc/database/manage-connections)
- [go.dev/doc/database/sql-injection](https://go.dev/doc/database/sql-injection)
- [www.postgresql.org/docs/current/transaction-iso.html](https://www.postgresql.org/docs/current/transaction-iso.html)
