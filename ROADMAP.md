# Proposed workbench roadmap

The runner is an independent developer tool. These targets describe proposed work. The [compatibility matrix](COMPATIBILITY.md) lists the evidence available today. No target implies certification or a release date.

| Target | Outcome | Issues |
| --- | --- | --- |
| v0.1.0 | Make resume conservative, check build inputs in CI and expose case differences. | [#8](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/8), [#12](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/12), [#13](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/13), [#24](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/24), [#25](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/25), [#26](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/26), [#37](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/37), [#20](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/20) |
| v0.2.0 | Repeat a common smoke selection in isolated server homes. | [#10](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/10), [#19](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/19), [#22](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/22), [#39](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/39), [#7](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/7), [#11](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/11), [#18](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/18), [#21](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/21), [#40](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/40) |
| v0.3.0 | Keep evidence per run and distinguish execution phases. | [#38](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/38), [#42](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/42) |
| v0.4.0 | Automate diagnostics, independent runs and upstream checks. | [#41](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/41), [#43](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/43), [#46](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/46), [#47](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/47), [#49](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/49) |
| v0.5.0 | Compare histories locally and evaluate optional deployment and database choices. | [#44](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/44), [#48](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/48), [#50](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/50), [#51](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/51) |
| v1.0.0 | Rehearse a release against documented, reproducible configurations. | [#52](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/52), [#53](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/53) |

## Order of work

1. Start build checks and synthetic tests in [#13](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/13). Coordinate XML parsing in [#25](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/25) with case comparison in [#37](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/37). Until run identity is available, [#8](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/8) should rerun uncertain selections.
2. Use [#22](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/22) to fix a common selection before comparing [#10](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/10) and [#19](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/19). Verify port and workspace ownership in [#26](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/26) and [#39](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/39) before adding concurrency in [#46](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/46). Consider Payara or TomEE only after the existing baseline is repeatable.
3. Agree on the run metadata in [#38](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/38) before adding history consumers. Keep the local HTML report in [#44](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/44) separate from the public output in [#48](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/48). Optional experiments and a documentation site need separate review before becoming release requirements.

## Release gates

- Record runner and upstream commits, JDK, server, database, selectors and actual cases for each supported configuration.
- Distinguish passed, failed, errored, skipped and unexecuted cases. Preserve a failing Maven exit status.
- Repeat on a clean workspace and confirm cleanup preserves unrelated files and processes.
- Review public output for private data. Document known gaps, release exclusions and reproduction steps.

See the [issue guide](ISSUES.md) for priorities, [design proposals](docs/adr/README.md) for trade-offs and [changelog](CHANGELOG.md) for implemented changes.
