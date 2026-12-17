# Boundary checks

## Resource authorization

Test using two tenants with overlapping local resource IDs. Allow one principal to view school A and deny edit. Exercise get, update, list, search, export, cache and queued work. Membership in one tenant grants no access to another. Scope a mutation in the write statement or atomic policy check, avoiding a separate stale authorization read. Do not reveal existence through totals or error details.

## Invitations and credentials

An invitation URL is a bearer capability. Bind purpose, school, allowed action, audience where applicable and expiry. Generate opaque values with crypto/rand, store a digest where feasible and prevent leakage into analytics or logs. Avoid consuming the capability on GET because link scanners may visit it. Require explicit confirmation and an appropriate identity check for ownership changes. Atomically enforce single redemption with the grant. Test simultaneous redemption, expiry and revocation.

For signed tokens, configure trusted issuers, audiences, keys and algorithms independently of input. Verify signature, purpose, validity interval and applicable revocation state. Reject a token for the wrong service even when its signature is valid.

## Files and network

For uploads, cap bytes, expanded archive size and file count. Use safe generated names. On Go 1.24+ consider os.OpenRoot and root-relative methods to resist traversal and symlink races. Path cleaning alone does not confine filesystem access. Check platform limitations, devices and mount boundaries.

For URL fetches prefer an approved destination set, validate redirects and actual connections and enforce network egress policy. Test with controlled local fixtures.

[Authorization guidance](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) · [Rooted files](https://go.dev/blog/osroot)
