---
name: go-refactoring
description: "Use for behavior-preserving Go modernization, extracting packages, untangling legacy code and staged API migration. Skip feature additions and standalone dependency bumps."
---
# Change structure without silently changing contracts

Check local instructions, go.mod, workspace and CI constraints first. Define observable behavior including callers outside this repository, errors, serialized forms, ordering and resource lifetime.

## Workflow

1. Characterize current behavior before edits. Separate intended bug fixes from structural changes. Capture representative inputs and deterministic outputs. For nondeterminism compare invariants. Never replay real side effects in a comparison test.
2. Identify the smallest seam. Move one responsibility at a time, keep imports acyclic and preserve compatibility with adapters where needed. Check typed nils, receiver method sets, reflection, JSON tags and nil versus empty collections.
3. For modernization verify language, standard library and toolchain availability against the oldest supported target. Preview automated changes in isolation. Review generated diffs, loop variable semantics and timer behavior when changing Go directives. Avoid blanket rewrites.
4. Migrate callers incrementally. For published packages plan deprecation and semantic versioning before removal. For services keep old and new wire formats interoperable during deployment. Define a rollback point before irreversible changes.

## Decision example

Avoid switching a nil slice to an allocated empty result while extracting a JSON handler.

Prefer capturing the previous null or array contract in a serialization test and preserving it through extraction.

## Verification

Run characterization tests before and after, build all known importers, compare public signatures and check the diff for unrelated edits. Repeat race tests for changed synchronization and benchmarks for hot paths. Report commands, outcomes and unverified cases.

## Further reading

- [go.dev/doc/toolchain](https://go.dev/doc/toolchain)
- [go.dev/doc/devel/release](https://go.dev/doc/devel/release)
- [go.dev/doc/modules/layout](https://go.dev/doc/modules/layout)
