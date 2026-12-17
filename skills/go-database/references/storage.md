# Storage checks

## Reserving the last seat

For PostgreSQL, given non-null tenant and school identifiers with a composite unique key, a nonnegative remaining count and an authorized request, the conditional statement can be:

```sql
UPDATE school_capacity
SET remaining = remaining - 1
WHERE tenant_id = $1 AND school_id = $2 AND remaining > 0
RETURNING remaining;
```

Use QueryRowContext and Scan with database/sql. Zero rows can mean absent, out of scope or full. Use the contract's non-disclosing outcome. A successful decrement alone does not deduplicate requests.

For a reservation spanning multiple tables, claim a tenant-scoped idempotency key in the same transaction first. Check its payload fingerprint. Replay a completed result only after authorizing the caller. Save the reservation and result before commit. Enforce uniqueness for the business identity where required. Avoid check-then-insert races.

## Transaction boundary

With database/sql check BeginTx, immediately defer rollback, use tx methods throughout and check Commit before exposing results. After successful commit the deferred rollback has no effect. For native pgx check rollback context and release requirements in the pinned driver. Retry a whole transaction on confirmed retryable aborts within a bounded budget. On lost commit response reconcile by durable key before replay.

Test two distinct applicants on separate connections competing for one seat. Assert one committed reservation, zero remaining and no losing side effects. Repeat with identical requests and expect one logical result. Inject an insert failure to verify rollback.

## Rolling migration

Add compatible schema first. Deploy code tolerant of both shapes. Backfill in bounded resumable batches, compare counts and invariants, then switch reads. Remove old columns only after old writers and rollback versions are retired. Check lock duration and migration runner transaction mode. PostgreSQL CREATE INDEX CONCURRENTLY cannot run in a transaction block and can leave an invalid index after failure.

[PostgreSQL indexes](https://www.postgresql.org/docs/current/sql-createindex.html) · [Go transactions](https://go.dev/doc/database/execute-transactions)
