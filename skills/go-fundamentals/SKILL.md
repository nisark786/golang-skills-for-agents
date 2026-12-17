---
name: go-fundamentals
description: "Use for idiomatic Go package APIs, receiver choice, interfaces, generics, slice ownership and zero values. Skip module upgrades and service layout."
---
# Design a small Go API

Check local instructions, go.mod, workspace and CI constraints first. Read two callers and identify who owns mutable state.

## Workflow

1. Start with a concrete type or function. Introduce a narrow consumer interface for a real substitution point. Accept functions for single callbacks when that matches the API. Never add a provider interface solely to generate mocks.
2. Use pointer receivers for mutation or non-copyable state. Keep the receiver set consistent and check method sets of both T and *T. Never copy a used mutex. Document whether the zero value works and whether methods are safe concurrently.
3. For slices and maps decide whether results alias internal data. Clone at a trust boundary when necessary, accounting for nested references. Distinguish a nil interface from a typed nil.
4. Use type parameters when operations are identical across types and constraints express those operations. For behavioral variation prefer methods or callbacks. Check language support before using generic methods (Go 1.27+). Interface methods still cannot declare their own type parameters. Keep exported docs and names meaningful at call sites.

## Decision example

Avoid returning the backing slice of a registry after unlocking it.

Prefer returning a snapshot under the lock, copying mutable members too when callers may modify them.

## Verification

Run gofmt on touched Go files, go vet and targeted tests. Test zero values, nil inputs where permitted, mutation after return and downstream compilation for exported changes. Report commands, outcomes and unverified cases.

## Further reading

- [go.dev/wiki/CodeReviewComments](https://go.dev/wiki/CodeReviewComments)
- [google.github.io/styleguide/go/guide.html](https://google.github.io/styleguide/go/guide.html)
- [go.dev/doc/go1.27](https://go.dev/doc/go1.27)
