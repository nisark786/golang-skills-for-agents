---
name: go-testing
description: "Use for writing Go unit, integration, fuzz, race or deterministic time tests and diagnosing flaky tests. Skip benchmark optimization and framework migrations."
---
# Test a behavior at the narrowest reliable layer

Check local instructions, go.mod, workspace and CI constraints first. Find the current test command, build tags, fixture isolation and the smallest observable failure.

## Workflow

1. For pure decisions use named subtests covering boundaries and invariants. For HTTP use httptest. For driver semantics, locks or SQL use a disposable target database. Never use production credentials. Fake the external boundary only if it preserves the property under test.
2. For regressions first show the failure against the old behavior where feasible. Assert outputs and side effects. Use t.Helper and t.Cleanup for reusable resources. Parallelize only isolated cases. Process-wide env changes are incompatible with parallel tests.
3. Replace sleeps with readiness signals, controlled clocks or testing/synctest on Go 1.25+ for supported in-process blocking. Do not rely on real network I/O inside a fake-time bubble. Report worker errors back to the test goroutine before Fatal.
4. For parsers define a property, add valid and malformed seeds and bound expensive inputs. Run one fuzz target in one package with a finite budget. Keep minimized safe regressions. Reproduce shuffle failures with the reported seed.

## Decision example

Avoid sleeping for 50 ms and assuming the queue is empty.

Prefer blocking a fake writer at a barrier, checking no acknowledgment occurred, then releasing it and asserting one acknowledgment.

## Verification

Run the focused test uncached, then affected packages and relevant integration tags. Use go test -shuffle=on -count=10 for order dependence and go test -race where supported. A clean race run covers only executed paths. Report commands, outcomes and unverified cases.

## Further reading

- [go.dev/blog/testing-time](https://go.dev/blog/testing-time)
- [go.dev/doc/security/fuzz/](https://go.dev/doc/security/fuzz/)
- [go.dev/doc/articles/race_detector](https://go.dev/doc/articles/race_detector)
