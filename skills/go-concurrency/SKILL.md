---
name: go-concurrency
description: "Use for Go goroutines, channels, mutexes, bounded workers, cancellation, data races, deadlocks and leaks. Skip cross-service retry policy and ordinary sequential code."
---
# Prove each goroutine can stop

Check local instructions, go.mod, workspace and CI constraints first. Identify the owner, maximum in-flight work and exit condition for each goroutine. For fan-out or pipelines read [Lifecycle review](references/lifecycle.md).

## Workflow

1. Keep work sequential unless overlap or independent progress matters. Choose a mutex for coupled state and a channel for transfer or coordination. Protect the full invariant, including reads. Never hold a lock across unbounded I/O or unknown callbacks.
2. Derive cancellation from the caller and release derived contexts. Bound work before launching it. Make blocking sends, receives and I/O interruptible or prove progress. A select with default can spin. Cancellation does not join workers.
3. Give channel closure to the sending side after all sends finish. A receiver stopping early must signal producers. For first-error cancellation consider errgroup.WithContext if already available. Decide whether partial results are legal.
4. Join on every exit. For manual WaitGroup add before launching and defer Done inside. Go 1.25+ WaitGroup.Go requires a function that must not panic. Check loop capture semantics against the module language version.

## Decision example

Avoid launching a goroutine per row and blocking each inside a semaphore.

Prefer a bounded worker set with a cancelable input loop and one coordinator that waits before closing output.

## Verification

Run go test -race on affected packages where supported and repeat cancellation tests. Force early consumer exit, full queue, blocked dependency and one failed worker. Assert all workers return using explicit synchronization. Report commands, outcomes and unverified cases.

## Further reading

- [go.dev/blog/pipelines](https://go.dev/blog/pipelines)
- [go.dev/wiki/CodeReviewComments](https://go.dev/wiki/CodeReviewComments)
- [pkg.go.dev/sync](https://pkg.go.dev/sync)
- [pkg.go.dev/golang.org/x/sync/errgroup](https://pkg.go.dev/golang.org/x/sync/errgroup)
