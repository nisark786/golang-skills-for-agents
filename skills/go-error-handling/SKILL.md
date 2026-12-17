---
name: go-error-handling
description: "Use for Go error contracts, wrapping, sentinel or typed errors, errors.Is, errors.As, joined errors and panic boundaries. Skip pure log formatting and unrelated HTTP routing."
---
# Make failures useful to callers

Check local instructions, go.mod, workspace and CI constraints first. List what a caller can do differently for each failure.

## Workflow

1. For an opaque failure return a descriptive error. Use a sentinel for a stable category, a type for actionable fields. Preserve a cause via %w only when exposing it is part of the contract. Never branch on error text.
2. At storage boundaries map implementation details to domain errors. Preserve cancellation and deadline classification when expected. Match with errors.Is or errors.As using the right pointer type. On Go 1.26+ consider errors.AsType for typed matches.
3. Use errors.Join on Go 1.20+ for independent failures when callers should inspect all of them. Define precedence when several map to different statuses. Check deferred close or flush failures that affect durable success.
4. Return explicit nil on success. Reserve panic for broken invariants or documented conventions. Recover only at a deliberate boundary in the same goroutine with a safe failure path. Log once where action is taken and keep internals out of public payloads.

## Decision example

Avoid returning a wrapped driver error from a public lookup that promises storage independence.

Prefer mapping a missing record to a stable domain category and keeping private diagnostics at the boundary.

## Verification

Test direct and wrapped matches, unrelated errors, typed nil, cancellation, joined failures and transport redaction. Compile a caller that relies on the documented contract. Report commands, outcomes and unverified cases.

## Further reading

- [go.dev/blog/go1.13-errors](https://go.dev/blog/go1.13-errors)
- [pkg.go.dev/errors](https://pkg.go.dev/errors)
