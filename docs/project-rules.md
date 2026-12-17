# Optional Go project instructions

Copy the applicable bullets into your existing project instructions after checking for conflicts. The installer leaves policy files alone.

- Inspect the nearest project instructions, go.mod, workspace, build tags, CI commands and relevant callers before editing. Identify the minimum supported Go version and current toolchain. Preserve existing conventions unless the task requires a change.
- Choose the narrowest skill matching the task. For mixed work start at the main risk, then consult another installed skill only when crossing its boundary. Read linked local references when their condition applies. Use repository guidance for missing skills.
- State the behavior to preserve, the new acceptance condition and the failure case that would invalidate the change. Resolve significant ambiguity about public compatibility, data loss or authority before irreversible work.
- Keep scope small. Avoid unsolicited migrations, module upgrades and unrelated formatting. Inspect code generation and test commands before running untrusted code. Keep credentials, real customer data and production systems out of fixtures.
- For code changes run gofmt on touched Go files, focused tests, then appropriate build, vet and test commands per affected module. Honor build tags and CI environments. Run race checks when sharing state. For a documentation-only task validate the documentation directly.
- Check the final diff. Report behavior changed, commands run, outcomes and gaps. Never represent a skipped check as passing or claim performance gains without a baseline.
