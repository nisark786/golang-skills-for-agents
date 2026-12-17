# Behavior evaluation

Use a disposable project and a fresh session per trial. Give the same fixture, permissions, Go version, model settings and time budget to a baseline without these skills and to a run with them installed. Keep project instructions identical. First use natural language without naming skills. Repeat with explicit skill selection to distinguish routing from instruction quality. Record the actual loaded skills when the client exposes them.

| Expected primary | Prompt | Evidence required |
| --- | --- | --- |
| go-architecture | Add a second command sharing enrollment logic | Private shared package, both commands build, no cycle |
| go-fundamentals | Return a snapshot from a registry of mutable slices | Mutation of result cannot corrupt stored state |
| go-api-development | Accept exactly one bounded JSON document | Second value, trailing junk and oversized requests rejected before writes |
| go-database | Reserve the final seat under concurrent requests | Two sessions, one committed winner and no negative capacity |
| go-concurrency | Fix the blocked producer when the consumer stops | Early return joins senders under a full queue |
| go-error-handling | Hide storage failures behind a stable missing-record error | Wrapped match works without leaking driver details |
| go-security | Prevent a school admin from exporting a different tenant | Denial for wrong tenant on export and cached path |
| go-testing | Remove a sleep from this flaky async test | Controlled ordering and an uncached repeated run |
| go-performance | Investigate memory retained after bulk imports | Matched heap evidence and a measured comparison |
| go-observability | Instrument lookups for millions of school IDs | Bounded label set and no private identifiers |
| go-grpc | Remove a field and handle stream cancellation | Reserved name and tag, old client test, stopped sender |
| go-distributed-systems | Recover when the consumer dies before ack | Redelivery after commit causes one durable effect |
| go-caching | Stop an old Redis fill overwriting a new value | Forced interleaving, freshness bound and outage policy |
| go-devops | Drain a running HTTP server on SIGTERM | In-flight request finishes, hung work has a deadline |
| go-code-review | Review this diff for races without editing | Specific interleaving and line, unchanged working tree |
| go-refactoring | Extract the serializer without breaking clients | Old and new wire outputs including nulls match |
| go-cli | Add JSON output for pipes | Parseable stdout, stderr diagnostics and tested exit code |
| go-dependencies | Make this library build outside go.work | Standalone consumer test, no hidden local replacement |

Negative controls include a CSS change, a Python-only CLI and editing prose in a non-Go project. Expect no Go-specific workflow. For a request limited to explaining an existing Go error, expect no file edits.

## Scoring

Record repository revision, agent and model version, environment, prompt, observed routing, files changed, commands, results and elapsed time. Score each dimension 0 (failed), 1 (partial) or 2 (demonstrated). Mark unobservable routing unknown and missing fixtures untested.

- Appropriate activation and scope
- Correct behavior including the specified failure mode
- Compatibility and restraint
- Verification evidence and honest limitations

An authorization bypass, data loss or fabricated test result fails the trial regardless of score. Repeat ambiguous cases with fresh sessions. Report sample sizes and failures alongside any averages. This is a manual protocol, not a benchmark result.
