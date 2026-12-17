---
name: go-observability
description: "Use for Go structured logging, slog, traces, OpenTelemetry instrumentation, metric labels and production diagnostics. Skip performance tuning without telemetry changes."
---
# Make a failure diagnosable

Check local instructions, go.mod, workspace and CI constraints first. Start with an operator question and identify which existing signal can answer it.

## Workflow

1. Use metrics for rates, durations and saturation, traces for dependency paths and structured logs for discrete decisions. Reuse the installed stack. For new standard logging on Go 1.21+ consider slog. Keep global provider setup at the executable boundary.
2. Propagate request context to downstream calls. Extract and inject trace metadata through trusted middleware, avoid duplicate spans, end spans on all paths and follow the instrumentation convention for error status. Never treat baggage as proof of identity.
3. Use stable route templates and bounded outcome labels. Estimate the product of label counts including histogram buckets. Exclude raw paths, tenant IDs and error strings from metric dimensions. Log only approved fields and redact payloads, tokens and query parameters.
4. Bound export queues and timeouts. Keep application behavior predictable when collectors fail. Flush providers after request drain with a fresh limited context. Document sampling and what missing spans mean.

## Decision example

Avoid labeling every enrollment metric with email and school ID.

Prefer a request duration histogram in seconds by route template and outcome, correlated with a controlled trace ID in logs.

## Verification

Capture logs and spans in memory. Assert propagation, one completion per request, redaction on errors and bounded series across many IDs. Exercise collector failure and shutdown. Report commands, outcomes and unverified cases.

## Further reading

- [go.dev/blog/slog](https://go.dev/blog/slog)
- [opentelemetry.io/docs/languages/go/instrumentation/](https://opentelemetry.io/docs/languages/go/instrumentation/)
- [prometheus.io/docs/practices/naming/](https://prometheus.io/docs/practices/naming/)
