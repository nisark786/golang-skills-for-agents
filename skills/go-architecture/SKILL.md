---
name: go-architecture
description: "Use for designing Go services, package boundaries, multi-binary layouts, dependency direction and application wiring. Skip single function edits and mechanical renames."
---
# Choose package boundaries from use cases

Check local instructions, go.mod, workspace and CI constraints first. Map entry points, data owners, import edges and deployment units.

## Workflow

1. For a small command start with one package. For multiple executables consider cmd/<name> with shared private code under internal. Keep public packages only for intended external consumers. Preserve existing modules unless versioning or distribution requires separation.
2. Trace one request from transport through business rules to storage. Keep wire types at the transport boundary when they differ from domain values. Put a minimal dependency interface beside its consumer when a boundary needs substitution. Break cycles by shifting responsibility before extracting shared types.
3. Construct concrete dependencies in main or an explicit constructor. Validate config before serving, unwind partial startup in reverse order and assign a shutdown owner. Do not use global service locators.
4. Split a process only for a concrete ownership, scaling, isolation or release need. Record the cost of network failure, consistency and migration. For a library, check importing from an external package.

## Decision example

Avoid creating handlers, services and repositories for every struct by default.

Prefer one enrollment package that enforces capacity, with an HTTP adapter and a database operation that atomically reserves a seat.

## Verification

Inspect go list -deps for changed roots, build each command, test the use case without a listener and exercise failed startup. Document proposed boundaries and migration order. Report commands, outcomes and unverified cases.

## Further reading

- [go.dev/doc/modules/layout](https://go.dev/doc/modules/layout)
- [google.github.io/styleguide/go/guide.html](https://google.github.io/styleguide/go/guide.html)
