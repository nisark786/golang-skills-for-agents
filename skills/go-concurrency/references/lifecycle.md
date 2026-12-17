# Fan-out and cancellation

For each edge record who starts work, who stops it, who drains results and who waits.

| Blocking point | Failure to simulate | Required release |
| --- | --- | --- |
| Dispatcher sends jobs | All workers stop | Select on cancellation while sending |
| Worker receives | Dispatcher finishes | Close input from dispatcher or signal cancellation |
| Dependency call | Server stops responding | Bound the actual I/O with context or deadline |
| Worker sends output | Caller has enough results | Cancel producers on early return |
| Collector ranges output | One worker fails | Independent coordinator closes after all senders exit |

Do not wait for producers to finish before reading from a bounded output channel. If they need buffer space to finish, the wait creates a cycle. Run the collector while workers produce. Keep the closer outside the group it waits on. Cancel before joining on early return.

## Choosing a limit

Estimate the scarce resource. For 12 available outbound slots across three simultaneous requests, a per-request limit of 12 can still admit 36 calls. A shared limiter can bound total in-flight calls. Bound queued inputs too. If admission must respect cancellation, use an interruptible acquire or explicit queue. An errgroup.Go call blocked at SetLimit does not provide a context-aware admission API. Do not schedule the only consumer behind blocked producers in the same saturated group.

With errgroup.WithContext the derived context is canceled when Wait returns even on success. Use the caller context for later independent work. Decide whether an external cancellation with no worker error should be returned.

[errgroup](https://pkg.go.dev/golang.org/x/sync/errgroup) · [Pipelines](https://go.dev/blog/pipelines)
