# Engineering decisions and sources

Reviewed 17 December 2026. Revisit discovery paths when clients change and feature gates on each Go release. Each skill links to its own sources for deeper reading.

## Packaging

The [Agent Skills specification](https://agentskills.io/specification) defines the portable identity and directory layout. This collection uses only name and description in frontmatter. Descriptions distinguish triggers from neighboring work. Each skill travels with its own optional references, without cross-directory dependencies or automatic shell commands.

[Codex](https://developers.openai.com/codex/skills) and [Antigravity](https://antigravity.google/docs/skills) both discover project skills under .agents/skills. Use this shared location once. Antigravity also documents the older singular path. [Claude Code](https://code.claude.com/docs/en/skills) uses .claude/skills at project scope. Keep broad rules in an optional project-level snippet and procedures in the individual skills to reduce repeated context.

## Go decisions

- [Effective Go](https://go.dev/doc/effective_go) explicitly warns of its age. Use it alongside [review comments](https://go.dev/wiki/CodeReviewComments), [release notes](https://go.dev/doc/devel/release) and [toolchain selection](https://go.dev/doc/toolchain). The research snapshot included Go 1.27.5. The module and target environment determine feature eligibility.
- [Google's guide](https://google.github.io/styleguide/go/guide.html) and [Uber's guide](https://github.com/uber-go/guide/blob/master/style.md) inform readability and review. Treat organizational preferences as context. [Module layout](https://go.dev/doc/modules/layout) supports starting small and adding internal packages when useful.
- [Pipelines](https://go.dev/blog/pipelines) and [testing time](https://go.dev/blog/testing-time) motivate early-exit tests and explicit synchronization. [Race detection](https://go.dev/doc/articles/race_detector) exercises runtime paths. [Benchmark loops](https://go.dev/blog/testing-b-loop) address benchmark setup and compiler optimization pitfalls.
- [Go transactions](https://go.dev/doc/database/execute-transactions), [PostgreSQL isolation](https://www.postgresql.org/docs/current/transaction-iso.html) and [AWS retry guidance](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) support the distinction between a retryable database abort and an unknown remote outcome.
- [Authorization checks](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) and [Go security guidance](https://go.dev/doc/security/best-practices) inform scope checks and dependency review. [Prometheus labels](https://prometheus.io/docs/practices/naming/) and [OpenTelemetry Go](https://opentelemetry.io/docs/languages/go/instrumentation/) guide telemetry design.

## Maintenance

When changing a recommendation, record the relevant version and why it applies, update the corresponding scenario, run verification and try the affected clients. Check upstream sources again for version-sensitive decisions. The offline tests verify local links and packaging only.

## Code examples to compare

Read these implementations for a specific design question. Check the pinned version used by your project before adopting a pattern.

- [Kubernetes client-go](https://github.com/kubernetes/client-go/blob/master/examples/workqueue/main.go) and [Grafana](https://github.com/grafana/grafana/blob/main/pkg/server/server.go) illustrate why stopping queue admission and joining service workers deserve separate checks.
- [Caddy HTTP](https://github.com/caddyserver/caddy/blob/master/modules/caddyhttp/app.go), [embedded etcd](https://github.com/etcd-io/etcd/blob/main/server/embed/etcd.go), [Moby](https://github.com/moby/moby/blob/master/daemon/daemon.go) and [Prometheus](https://github.com/prometheus/prometheus/blob/main/cmd/prometheus/main.go) provide contrasting places to trace listener, process and resource ownership.
- Compare [HashiCorp retryable HTTP](https://github.com/hashicorp/go-retryablehttp/blob/main/client.go) with [CockroachDB transaction helpers](https://github.com/cockroachdb/cockroach-go/blob/master/crdb/tx.go) before deciding what unit can safely be retried. Database-specific retry protocols do not generalize to every SQL engine.
