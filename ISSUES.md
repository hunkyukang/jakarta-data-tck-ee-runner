# Contributor issue guide

[Open issues](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues?q=is%3Aissue+is%3Aopen) have the latest status, owners and acceptance criteria. Check [starter tasks](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/labels/good%20first%20issue) and [help wanted](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/labels/help%20wanted) before choosing a task.

## Where to start

- **Without a server** use synthetic reports for [#25](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/25) and [#37](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/37), a disposable PowerShell checkout for [#8](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/8), or build checks for [#13](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/13).
- **With a server** collect the same smoke selection for [#22](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/22). Focus on injection for [#19](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/19), deployment for [#10](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/10) or listener configuration for [#26](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/26).
- **For a new report** search open and closed issues first. Use the [issue forms](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/new/choose) and [triage checklist](TESTING.md#diagnosing--reporting-failures). Send sensitive findings [privately](SECURITY.md).

## Planned work

P1 covers correctness, isolation and reliable evidence. P2 improves portability and automation. P3 covers optional extensions and publication. Targets are proposals. See the [roadmap](ROADMAP.md) for sequencing and [contribution guide](CONTRIBUTING.md) for checks.

| Issue | Task | Priority | Proposed target |
| --- | --- | --- | --- |
| [#8](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/8) | Resume interrupted runs | P1 | v0.1.0 |
| [#12](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/12) | JDK and dependency alignment | P1 | v0.1.0 |
| [#13](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/13) | Build and tooling CI | P1 | v0.1.0 |
| [#24](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/24) | SigTest isolation | P1 | v0.1.0 |
| [#25](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/25) | Harden XML and CSV handling | P1 | v0.1.0 |
| [#26](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/26) | Local network isolation | P1 | v0.1.0 |
| [#37](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/37) | Test-case comparisons | P1 | v0.1.0 |
| [#20](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/20) | Shared Maven configuration | P2 | v0.1.0 |
| [#10](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/10) | WildFly verification | P1 | v0.2.0 |
| [#19](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/19) | GlassFish injection and Derby setup | P1 | v0.2.0 |
| [#22](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/22) | Common smoke suite | P1 | v0.2.0 |
| [#39](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/39) | Isolated server workspaces | P1 | v0.2.0 |
| [#7](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/7) | Signature tests | P2 | v0.2.0 |
| [#11](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/11) | Test selection and container modes | P2 | v0.2.0 |
| [#18](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/18) | Data version profiles | P2 | v0.2.0 |
| [#21](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/21) | Cross-drive Surefire warnings | P2 | v0.2.0 |
| [#40](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/40) | Fail-at-end execution | P2 | v0.2.0 |
| [#38](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/38) | Execution manifests and history | P1 | v0.3.0 |
| [#42](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/42) | Failure classification | P2 | v0.3.0 |
| [#41](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/41) | Environment diagnostics | P2 | v0.4.0 |
| [#43](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/43) | Cross-platform CLI | P2 | v0.4.0 |
| [#46](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/46) | Run providers concurrently with independent ports and cleanup | P2 | v0.4.0 |
| [#47](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/47) | Check upstream Jakarta Data changes against a pinned TCK baseline | P2 | v0.4.0 |
| [#49](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/49) | Support offline reruns with a prepared local cache | P3 | v0.4.0 |
| [#44](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/44) | HTML and historical regressions | P3 | v0.5.0 |
| [#48](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/48) | Publish sanitized TCK summaries for pull requests and GitHub Pages | P3 | v0.5.0 |
| [#50](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/50) | Prototype an isolated container-based TCK run | P3 | v0.5.0 |
| [#51](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/51) | Evaluate a maintained database alternative for persistence tests | P3 | v0.5.0 |
| [#52](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/52) | Automate release checks and draft release notes | P3 | v1.0.0 |
| [#53](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/53) | Build a documentation site from the repository guides | P3 | v1.0.0 |

When a task closes or moves, update this index and the roadmap together. Keep detailed implementation notes in the issue.
