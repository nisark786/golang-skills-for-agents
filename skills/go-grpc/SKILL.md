---
name: go-grpc
description: "Use for Go gRPC services and clients, protobuf compatibility, streaming RPCs, interceptors and status codes. Skip JSON REST and unrelated generated files."
---
# Evolve an RPC safely

Check local instructions, go.mod, workspace and CI constraints first. Inspect proto ownership, generator versions, compatibility policy and generated Go API mode.

## Workflow

1. Make additive changes where possible. Preserve field numbers, names used by JSON consumers and presence semantics. Reserve removed field numbers and names. Check old clients handling unknown enum values. Regenerate using pinned repository commands and inspect diffs. Never hand-edit generated files.
2. Use generated service contracts and existing embedding conventions. Apply authentication to unary and streaming paths and authorize individual resources. Map domain failures to stable codes with sanitized details. Distinguish caller cancellation from deadline expiry.
3. Reuse client connections with trusted transport configuration. Set realistic call deadlines, propagate remaining budget downstream and stop work on cancellation. Retry only safe operations within the caller budget. A deadline does not prove a write failed.
4. For streams assign a single reader and a single writer per stream, bound buffering and define half-close and terminal status handling. Ensure a stopped reader can release the producer. Bound graceful shutdown with a forced stop fallback.

## Decision example

Avoid reusing a deleted student field number for a different meaning.

Prefer reserving that tag and name, introducing a new tag and exercising both old and new generated clients.

## Verification

Run configured proto compatibility and regeneration checks. Test real serialization through an in-process transport, status mapping, denied access, expired deadline, slow receiver and mid-stream cancellation. Check generated files are current. Report commands, outcomes and unverified cases.

## Further reading

- [grpc.io/docs/guides/deadlines/](https://grpc.io/docs/guides/deadlines/)
- [grpc.io/docs/languages/go/generated-code/](https://grpc.io/docs/languages/go/generated-code/)
- [protobuf.dev/best-practices/dos-donts/](https://protobuf.dev/best-practices/dos-donts/)
