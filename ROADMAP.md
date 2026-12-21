# Proposed workbench roadmap

This independent Jakarta Data TCK runner is not an official certification service. Release targets below are proposals, not shipped functionality or verified compatibility claims. See [TESTING.md](TESTING.md) for current instructions and [ISSUES.md](ISSUES.md) for contribution guidance.

| Target | Scope | Issues |
| --- | --- | --- |
| v0.1.0 | Foundation: safe resume, dependency alignment, security, accurate reporting | #8, #12, #24, #25, #26, #37 |
| v0.2.0 | Provider stability and isolated execution | #10, #19, #22 (smoke baseline), #39, #40 |
| v0.3.0 | Reproducible artifacts and diagnostics | #38, #42 |
| v0.4.0 | Automation and developer experience | #13, #41, #43 |
| v0.5.0 | Historical and HTML reporting | #44 |
| v1.0.0 | Stable documented and reproducible provider baseline | All release-blocking issues |

Start CI build and tooling checks (#13) early; do not wait for v0.4.0. Coordinate signature support (#7), profiles (#11, #18), Maven refactoring (#20), and Windows portability (#21) with the relevant foundation and provider work. Expand to additional providers only after the existing smoke baseline is verified (#22).

## Release gates

- Record exact TCK, runner, JDK, runtime, database and test selection identities.
- Distinguish passed, failed, errored, skipped and not-executed cases.
- Verify supported configurations with reproducible evidence; do not infer support from compilation alone.
- Sanitize public reports and isolate managed runtime resources.
- Keep planned features separate from implemented behavior.

Further proposals (container execution, additional databases, offline operation and public report publishing) require scope and compatibility review before implementation.
