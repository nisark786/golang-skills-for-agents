---
name: go-caching
description: "Use for Go Redis or local cache design, TTLs, stampede protection, invalidation and stale reads. Skip authoritative SQL changes and durable job queues."
---
# Bound staleness and load

Check local instructions, go.mod, workspace and CI constraints first. Name the source of truth, maximum tolerated staleness and expected hit rate.

## Workflow

1. If stale data can violate authorization or a hard inventory invariant, consult the authority at decision time. For read-heavy data with tolerable staleness use cache-aside. Choose local caching only if independent process views are acceptable.
2. Authorize before lookup. Namespace keys by environment, tenant, resource, schema version and all result-changing inputs. Do not expose secrets in keys. Copy mutable in-memory values and bound entry count and size.
3. On a miss coalesce identical loads within a process when useful. Limit origin concurrency across keys and set a load deadline. Expire entries with jitter within the freshness budget. Cache definite absence briefly only if safe. Never cache transient errors as absence.
4. Invalidate after commit. A slow old read may repopulate a deleted key. For stronger freshness use a version checked atomically against a retained generation or bypass the cache. Distinguish unavailable from missing. During outages limit fallback traffic to origin capacity.

## Decision example

Avoid using school ID alone for a personalized dashboard.

Prefer keying by trusted tenant, access scope, locale and revision after authorization, or caching only the public fragment.

## Verification

Force read-before-write and fill-after-invalidation, simultaneous misses, eviction, Redis failure, cross-tenant IDs and corrupt values. Measure stale age, hit rate and origin amplification under load. Report commands, outcomes and unverified cases.

## Further reading

- [redis.io/docs/latest/develop/clients/client-side-caching/](https://redis.io/docs/latest/develop/clients/client-side-caching/)
- [pkg.go.dev/golang.org/x/sync/singleflight](https://pkg.go.dev/golang.org/x/sync/singleflight)
