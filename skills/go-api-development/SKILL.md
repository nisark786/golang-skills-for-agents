---
name: go-api-development
description: "Use when building Go HTTP REST endpoints, middleware, JSON contracts, pagination or outbound HTTP clients. Skip protobuf RPC and non-HTTP command parsing."
---
# Implement an HTTP contract

Check local instructions, go.mod, workspace and CI constraints first. Read route registration, error schema and existing HTTP tests. For body parsing or outbound calls read [HTTP checks](references/http.md).

## Workflow

1. Write down method, path, success status, response schema and failure mapping. Preserve router conventions in Gin, Chi, Echo or Fiber. For new standard library routes check Go 1.22+ method patterns, wildcard conflicts and HEAD behavior. Never migrate a router just to add an endpoint.
2. Apply request limits, authentication and resource authorization before effects. Validate path, query and body separately. Pass request cancellation through I/O using the framework's documented context lifetime. Do not retain pooled request objects.
3. For lists cap page size, define total order with a unique tie breaker and bind cursor to filters and scope. Reapply access checks on every page. For writes define duplicate handling and conflict semantics.
4. Translate domain failures once. Encode fallible bounded responses before committing headers. For streaming define cancellation, flushing and partial failure separately. Never write a second status after output begins.

## Decision example

Avoid using a client supplied school ID as proof of membership.

Prefer loading the authenticated scope, checking the action and constraining the storage query to authorized schools.

## Verification

Use httptest or the router test harness for success, wrong method, malformed and oversized input, unauthorized access, dependency timeout and duplicate writes. Verify headers, status, serialized body and absence of effects on rejection. Report commands, outcomes and unverified cases.

## Further reading

- [go.dev/blog/routing-enhancements](https://go.dev/blog/routing-enhancements)
- [pkg.go.dev/net/http](https://pkg.go.dev/net/http)
- [go.dev/blog/context](https://go.dev/blog/context)
