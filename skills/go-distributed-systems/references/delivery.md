# Failure matrix

| Interruption | Recovery | Evidence |
| --- | --- | --- |
| Before business commit | Roll back effect and outbox together | Neither record exists |
| Commit succeeds but reply is lost | Read persisted result by scoped key | Same request gets same logical result |
| Publish succeeds but marker fails | Republish with stable event ID | Duplicate delivery produces one durable effect |
| Consumer commits before ack | Verify durable receipt and acknowledge replay | One consumer-scoped receipt |
| Lease expires during work | Compare lease generation on completion | Old worker cannot mark replacement complete |
| External provider times out | Query provider by stable reference or reconcile | Unknown outcome is visible and bounded |

A fencing check on the local row cannot undo a remote call. Require provider-side deduplication or an explicit reconciliation process.

## Request keys

Use a unique constraint on authenticated scope, operation and key. Persist a normalized request fingerprint and status. Reject different payloads under the same key. Decide how clients observe pending work. Do not store secrets in replay bodies. Retain receipts for at least the agreed replay horizon, including manual redelivery.

## Retry budget

Suppose a caller has 900 ms left and needs 100 ms for its response. Three 300 ms attempts already exceed the available time before backoff. Bound each attempt and delay by the remaining deadline. Cap exponential delay before overflow, randomize and use cancelable waits. A client and service each making three attempts can generate nine downstream calls. Select a single retry owner.

[AWS retry guidance](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)
