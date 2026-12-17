---
name: go-distributed-systems
description: "Use for Go queue consumers, duplicate delivery, idempotency, outbox publication, retries, backoff and partial failures across services. Skip local goroutine synchronization alone."
---
# Design for ambiguous outcomes

Check local instructions, go.mod, workspace and CI constraints first. Map durable writes, external calls and acknowledgment points. For a mutating retry or queue read [Failure matrix](references/delivery.md).

## Workflow

1. Specify the delivery guarantee, ordering key, deduplication scope and replay window. Treat timeouts as unknown outcomes. If a dependency lacks idempotency, reconcile before replaying a potentially successful effect.
2. Keep local state and its outbox record in one transaction when publish must follow commit. Claim with bounded leases, recover expired work and fence stale completions. A relay can publish twice. Deduplicate consumers atomically with the local effect.
3. Assign one retry owner. Retry classified transient errors with capped exponential backoff and jitter, a total deadline and attempt limit. Honor cancellation and server guidance. Bound admission and isolate poison messages with redacted diagnostics and a replay procedure.
4. For sagas record each completed step and make compensation independently repeatable. Document effects that cannot be reversed. Never promise end-to-end exactly-once delivery based solely on broker acknowledgment.

## Decision example

Avoid acknowledging a message before its database transaction commits.

Prefer committing a unique consumer event marker and business update together, then acknowledging even on a verified duplicate.

## Verification

Inject failures before and after commit, after publication and before acknowledgment. Replay concurrently, expire a lease and exhaust retries. Verify final effect counts, eventual recovery and bounded work. Report commands, outcomes and unverified cases.

## Further reading

- [aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)
- [go.dev/doc/database/execute-transactions](https://go.dev/doc/database/execute-transactions)
