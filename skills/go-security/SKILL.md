---
name: go-security
description: "Use for Go authentication, authorization, tenant isolation, secrets, untrusted files, SSRF defenses and security fixes. Skip ordinary dependency updates without a security issue."
---
# Enforce the trust boundary

Check local instructions, go.mod, workspace and CI constraints first. Identify protected assets, trusted identities, attacker-controlled fields and every path to the effect. For tenancy, tokens or external input read [Boundary checks](references/boundaries.md).

## Workflow

1. Separate identity verification from action and resource authorization. Deny by default. Resolve tenant membership from trusted state. Scope retrieval and mutation at the storage boundary even for previously validated IDs. Include background jobs, exports and cache hits.
2. Use maintained libraries and platform-managed keys. Validate inputs before expensive processing and limit bytes, time, concurrency and outbound destinations. Never invent cryptography, weaken certificate checks or print credentials to debug.
3. For cookie sessions check secure attributes and CSRF defenses. Restrict credentialed origins explicitly. Treat logs, diagnostics and error responses as separate disclosure surfaces. Redact by allowlisting fields.
4. For dependency findings establish affected versions, reachable symbols and build targets. Prefer a supported patched release. Record residual exposure and remediation separately from test results.

## Decision example

Avoid taking an admin role from a request header sent by an arbitrary client.

Prefer deriving capabilities from a verified principal and testing the exact action on the selected resource.

## Verification

Test unauthenticated, expired, wrong-role, cross-tenant, revoked and valid requests in isolated fixtures. Assert denied requests cause no writes or leaks. Run the approved govulncheck version when available and distinguish scan gaps from clean results. Report commands, outcomes and unverified cases.

## Further reading

- [go.dev/doc/security/best-practices](https://go.dev/doc/security/best-practices)
- [cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- [go.dev/blog/osroot](https://go.dev/blog/osroot)
