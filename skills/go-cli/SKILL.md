---
name: go-cli
description: "Use for Go command-line tools, subcommands, flag parsing, exit status, pipes and terminal UX. Skip HTTP handlers and service deployment."
---
# Design a scriptable command

Check local instructions, go.mod, workspace and CI constraints first. Read the existing help output and identify humans, scripts and supported platforms.

## Workflow

1. Preserve command conventions. For simple tools consider flag.NewFlagSet with ContinueOnError. Define positional arguments, -- behavior, repeated options and precedence between flags, environment, config and defaults. Distinguish explicitly supplied zero values from absence.
2. Keep main thin. Pass context, arguments and streams to a testable run function. Send machine output to stdout and diagnostics to stderr. Check buffered flush and write failures. Keep progress and color out of noninteractive output. Never prompt in unattended mode.
3. Use stable documented exit statuses. Distinguish help from invalid usage. Return after cleanup before main calls os.Exit. Handle interrupt cancellation in long operations. Never require secrets on the command line.
4. For destructive operations describe scope, validate paths and support preview where useful. For file replacement use a temporary sibling, check writes and close, then use platform-appropriate replacement. State durability and permission guarantees.

## Decision example

Avoid printing a debug banner to stdout before a JSON array.

Prefer sending diagnostics to stderr and making stdout parseable as one complete JSON document on success.

## Verification

Test run with buffers and a failing writer. Use a subprocess for exit status and signals. Check help, unknown flags, missing input, empty stdin, a closed pipe and paths containing spaces on supported systems. Report commands, outcomes and unverified cases.

## Further reading

- [pkg.go.dev/flag](https://pkg.go.dev/flag)
- [pkg.go.dev/os/signal](https://pkg.go.dev/os/signal)
- [go.dev/blog/osroot](https://go.dev/blog/osroot)
