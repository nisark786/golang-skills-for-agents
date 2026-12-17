# Version checks before modernization

Read go.mod, go.work, build tags, CI images and any toolchain directive. A newer local compiler alone does not change the module language version. Check go env GOTOOLCHAIN for automatic selection. Test the oldest supported environment as well as the current one. Do not silently raise requirements.

| First release | Consider | Compatibility check |
| --- | --- | --- |
| [1.18](https://go.dev/doc/go1.18) | Generics, native fuzzing | Preserve simple non-generic APIs when adequate |
| [1.20](https://go.dev/doc/go1.20) | errors.Join | Consider what multiple matches mean to the caller |
| [1.21](https://go.dev/doc/go1.21) | log/slog, toolchain selection | Check how CI obtains the toolchain |
| [1.22](https://go.dev/doc/go1.22) | Loop variables declared by loops, new ServeMux patterns | Check language version, assignment versus declaration and mux compatibility settings |
| [1.23](https://go.dev/wiki/Go123Timer) | Timer channel semantics | Check main module and GODEBUG before changing reset logic |
| [1.24](https://go.dev/doc/go1.24) | B.Loop, tool directives, os.Root | Keep older test runners and OS constraints in mind |
| [1.25](https://go.dev/doc/go1.25) | WaitGroup.Go, stable testing/synctest | Check panic contract and supported blocking operations |
| [1.26](https://go.dev/doc/go1.26) | errors.AsType | Keep errors.As for older consumers |
| [1.27](https://go.dev/doc/go1.27) | Generic methods | Read current language restrictions before changing an API |

Check [release history](https://go.dev/doc/devel/release) and [toolchain rules](https://go.dev/doc/toolchain) for security updates and compatibility before recommending versions. This table is a feature index, not a support policy.
