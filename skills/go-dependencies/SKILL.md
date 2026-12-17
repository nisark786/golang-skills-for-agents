---
name: go-dependencies
description: "Use for Go module upgrades, go.mod, go.sum, go.work, vendoring, toolchain selection and dependency evaluation. Skip package design and unrelated formatting."
---
# Control module graph changes

Check local instructions, go.mod, workspace and CI constraints first. Identify module roots and inspect go env GOMOD GOWORK GOVERSION GOTOOLCHAIN where permitted. For upgrades read [Version checks](references/versions.md).

## Workflow

1. Check whether existing packages or the standard library already solve the need. For a new dependency compare API fit, maintenance, license, vulnerabilities, transitive cost and supported Go versions. Verify the module path and major suffix before fetching.
2. Inspect go mod why -m and go mod graph for unexpected changes. Use a targeted go get module@version with a reviewed version. Never perform an unrelated broad upgrade. Keep the go minimum and toolchain preference distinct. Check whether commands may download a toolchain.
3. Run go mod tidy in intended modules and review changes to both go.mod and go.sum. Regenerate vendor only under repository policy. Preserve private module settings and checksum protections. Do not commit local replace directives as a published dependency fix.
4. For workspaces verify the development combination and a standalone consumer when standalone support is promised. Replacements in a dependency do not propagate to consumers. Pin build tools by the project's mechanism.

## Decision example

Avoid assuming a successful workspace build proves a library can be consumed independently.

Prefer testing the library with GOWORK=off and a separate sample consumer using the release candidate.

## Verification

Review selected versions and checksums, run go mod verify for downloaded cache integrity, then build, test and vet affected modules. Run approved vulnerability scans. Distinguish reproducibility, integrity and vulnerability results. Report commands, outcomes and unverified cases.

## Further reading

- [go.dev/ref/mod](https://go.dev/ref/mod)
- [go.dev/doc/toolchain](https://go.dev/doc/toolchain)
- [go.dev/doc/modules/managing-dependencies](https://go.dev/doc/modules/managing-dependencies)
