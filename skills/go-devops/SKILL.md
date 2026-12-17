---
name: go-devops
description: "Use for Go build pipelines, Docker images, service startup, signal handling, graceful shutdown, deployment and rollback. Skip module-only edits and CLI flag design."
---
# Ship a Go binary with a tested exit path

Check local instructions, go.mod, workspace and CI constraints first. Identify target OS and architecture, runtime dependencies, deployment controller and process deadline.

## Workflow

1. Build with the project toolchain and locked inputs. For containers use a build stage and a minimal runtime matching cgo, libc, certificates, time zones and file needs. Avoid embedding credentials in layers or build args. Run unprivileged with an executable entrypoint that receives signals.
2. Validate configuration before accepting traffic. Separate startup, readiness and liveness. Avoid restarting healthy processes on transient downstream outages. Give background workers explicit owners and expose startup failures.
3. For shutdown read [Drain sequence](references/drain.md). Budget readiness propagation, request drain, worker joins and telemetry flush inside the orchestrator grace period. Define forced-stop behavior. Never hand an already canceled signal context to Shutdown.
4. For CI preserve existing build matrices, run tests and vet before packaging and minimize workflow permissions. Promote the tested artifact by digest. Check database compatibility during rolling upgrades and document rollback triggers. Never deploy just to validate a local change.

## Decision example

Avoid calling os.Exit inside a worker on the first listener error.

Prefer returning a failure to the lifecycle owner, joining active work and choosing the exit status after cleanup.

## Verification

Build and smoke-test the target artifact, check non-root startup, invalid config, occupied port, termination during a live request and stuck work. Verify bounded exit, readiness transition and compatible rollback. Report commands, outcomes and unverified cases.

## Further reading

- [docs.docker.com/build/building/multi-stage/](https://docs.docker.com/build/building/multi-stage/)
- [kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/](https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/)
- [pkg.go.dev/os/signal](https://pkg.go.dev/os/signal)
- [pkg.go.dev/net/http](https://pkg.go.dev/net/http)
