---
name: go-code-review
description: "Use for reviewing a Go diff, pull request or design for correctness, regressions and missing tests. Skip implementation tasks without a review request."
---
# Review changed behavior with evidence

Check local instructions, go.mod, workspace and CI constraints first. Establish the comparison base, requirements, changed paths and which code predates the diff. Stay read-only unless edits are requested.

## Workflow

1. Trace each changed path from caller through success, failure and cleanup. Inspect adjacent tests, build constraints and supported versions. For generated changes inspect the source schema and generation command.
2. Prioritize unauthorized access, data loss, races, resource leaks and broken compatibility. Check a concrete interleaving for shared state. For database writes identify the atomicity boundary. For API changes check old consumers and retry behavior.
3. Validate suspected issues with a minimal reproduction or precise code trace. Inspect unfamiliar build scripts before running them. Do not run untrusted hooks or use live services for review. Separate introduced regressions from existing debt.
4. Lead with findings in descending impact. Give file and line, trigger, observed consequence, evidence and the smallest correction or regression test. Label assumptions. Avoid style-only blockers and avoid changing the code during review.

## Decision example

Avoid flagging a channel as unsafe because it is unbuffered.

Prefer showing that the consumer returns on error while the producer is blocked on its next send with no cancellation path.

## Verification

Recheck each finding against guards and caller guarantees. List checks and coverage gaps. If no supported defects remain, say so and explain residual risk without certifying perfection. Report commands, outcomes and unverified cases.

## Further reading

- [go.dev/wiki/CodeReviewComments](https://go.dev/wiki/CodeReviewComments)
- [go.dev/doc/articles/race_detector](https://go.dev/doc/articles/race_detector)
- [github.com/uber-go/guide/blob/master/style.md](https://github.com/uber-go/guide/blob/master/style.md)
