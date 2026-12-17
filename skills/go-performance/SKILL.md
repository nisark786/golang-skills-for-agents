---
name: go-performance
description: "Use for Go latency, CPU, memory retention, allocation, contention, pprof and benchmark investigations. Skip unmeasured style rewrites and dashboard-only work."
---
# Measure before optimizing

Check local instructions, go.mod, workspace and CI constraints first. Specify the workload, bottleneck hypothesis and target metric including an acceptable regression budget.

## Workflow

1. Capture a baseline with the same toolchain, architecture, CPU limits, data distribution and concurrency. Separate cold starts from steady state. For a hot function use repeated benchmarks. For tail latency measure a request distribution under realistic load.
2. Use CPU profiles for busy execution, heap inuse_space for retained memory, alloc_space for churn and block or mutex profiles for waiting. Trace scheduler or I/O stalls. Collect profiles individually with controlled access and overhead. Never expose diagnostics publicly.
3. On Go 1.24+ consider testing.B.Loop. On older projects reset timers after setup and ensure results are observable. Keep inputs representative and restore mutated data. Do not mix loop styles or include unrelated fixture setup.
4. Change one variable, then repeat samples and compare with benchstat if available. Check correctness and memory tradeoffs. Avoid pools holding large buffers or secrets, unsafe conversions and extra goroutines without evidence.

## Decision example

Avoid claiming a faster endpoint from one nanoseconds-per-operation sample.

Prefer comparing ten matched runs with go test -run='^$' -bench='^BenchmarkLookup$' -benchmem -count=10 in the target package and validating request latency separately.

## Verification

Report baseline, result, variability, allocations and environment. Run correctness tests separately from timed runs. Revert speculative complexity if the benefit is within noise. Report commands, outcomes and unverified cases.

## Further reading

- [go.dev/doc/diagnostics](https://go.dev/doc/diagnostics)
- [go.dev/blog/testing-b-loop](https://go.dev/blog/testing-b-loop)
