# Go skills for agents

18 portable skills for Claude Code, Antigravity and Codex. Use them to design, implement, debug and review Go software, from a small CLI to a multi-tenant service. Each skill defines when it applies, what to inspect, a decision example and how to verify the result.

## Install in a project

Clone beside your Go project. Use Python 3.10+ with no third-party dependencies. Replace ../my-go-project with the path to your existing project. On Windows use py -3 instead of python3 if needed.

```sh
git clone https://github.com/nisark786/golang-skills-for-agents.git
cd golang-skills-for-agents
python3 install.py ../my-go-project --dry-run
python3 install.py ../my-go-project
```

| Client | Project directory | Install only for this client |
| --- | --- | --- |
| Claude Code | `.claude/skills/` | `--agent claude` |
| Antigravity | `.agents/skills/` | `--agent antigravity` |
| Codex | `.agents/skills/` | `--agent codex` |

The default creates two sets of 18 directories. Codex and Antigravity share one location. Remove duplicate legacy copies from discovery paths after backing them up. For a small installation use:

```sh
python3 install.py ../my-go-project --agent codex --only go-database go-testing
```

**Manual installation** works without Python. Copy the desired go-* directories from skills/ directly under the client directory, including references. The resulting path should look like `.agents/skills/go-database/SKILL.md`. Cloning this collection alone does not activate it in other repositories.

**Updates** • Run git pull --ff-only in this collection, then repeat the dry run. Identical copies are skipped. Different files or an unsafe path stop preflight. Review and move conflicting folders to a backup outside discovery paths before reinstalling. For removal delete only the skill folders you installed. No project rules, client configuration or unrelated skills are replaced.

## Use the skills

Open the target project in a fresh trusted session. Check the client's skills list where available. Try a natural request first, then name the skill if routing is unclear.

- **Claude Code** — `/go-database Review how we reserve the final seat under concurrent requests.`
- **Codex** — `$go-concurrency Find why this worker hangs after cancellation. Add a deterministic regression test.`
- **Antigravity** — `Use go-api-development to add cursor pagination to the school list. Keep tenant filtering on every page.`

For a broader task, specify the acceptance conditions and ask for evidence. For example:

> Use go-security and go-database to review our school invitation flow. Two simultaneous redemptions must produce one ownership grant. Check that an expired invitation grants nothing. Show the tests and any assumptions. Keep the existing router and Go version.

Use [optional project rules](docs/project-rules.md) for persistent preferences. Merge selected bullets into your existing AGENTS.md for Codex, CLAUDE.md for Claude Code or workspace rules for Antigravity. Skills guide decisions. They do not enforce policy or guarantee code correctness.

## Catalog

| Skill | Example request |
| --- | --- |
| [go-architecture](skills/go-architecture/SKILL.md) | Add a second command sharing enrollment logic |
| [go-fundamentals](skills/go-fundamentals/SKILL.md) | Return a snapshot from a registry of mutable slices |
| [go-api-development](skills/go-api-development/SKILL.md) | Accept exactly one bounded JSON document |
| [go-database](skills/go-database/SKILL.md) | Reserve the final seat under concurrent requests |
| [go-concurrency](skills/go-concurrency/SKILL.md) | Fix the blocked producer when the consumer stops |
| [go-error-handling](skills/go-error-handling/SKILL.md) | Hide storage failures behind a stable missing-record error |
| [go-security](skills/go-security/SKILL.md) | Prevent a school admin from exporting a different tenant |
| [go-testing](skills/go-testing/SKILL.md) | Remove a sleep from this flaky async test |
| [go-performance](skills/go-performance/SKILL.md) | Investigate memory retained after bulk imports |
| [go-observability](skills/go-observability/SKILL.md) | Instrument lookups for millions of school IDs |
| [go-grpc](skills/go-grpc/SKILL.md) | Remove a field and handle stream cancellation |
| [go-distributed-systems](skills/go-distributed-systems/SKILL.md) | Recover when the consumer dies before ack |
| [go-caching](skills/go-caching/SKILL.md) | Stop an old Redis fill overwriting a new value |
| [go-devops](skills/go-devops/SKILL.md) | Drain a running HTTP server on SIGTERM |
| [go-code-review](skills/go-code-review/SKILL.md) | Review this diff for races without editing |
| [go-refactoring](skills/go-refactoring/SKILL.md) | Extract the serializer without breaking clients |
| [go-cli](skills/go-cli/SKILL.md) | Add JSON output for pipes |
| [go-dependencies](skills/go-dependencies/SKILL.md) | Make this library build outside go.work |

## Verify and maintain

Run `python3 -m unittest -v test_skills` from this checkout. The offline suite checks the portable header format, local reference integrity, catalog coverage and installer behavior. CI runs the same command. The Go compiler is only needed when working on actual Go projects.

Use the [evaluation protocol](docs/evaluation.md) for live trials with and without skills. See [research notes](docs/research.md) for engineering decisions, sources and update guidance.
