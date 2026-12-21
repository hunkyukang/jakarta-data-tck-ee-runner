# Contributing

Use the [issue guide](ISSUES.md) to find a task. Check the live issue and open pull requests for work in progress. Follow the [code of conduct](CODE_OF_CONDUCT.md) and report security concerns [privately](SECURITY.md).

## Workflow

Begin with a clean working tree. If you already have a feature branch, keep using it. To start a new branch from an up-to-date `main`, replace the example name below.

```sh
git status
git switch main
git pull --ff-only
git switch -c fix/report-counts
```

Keep shared versions and defaults in the [parent POM](pom.xml). Put adapter dependencies, lifecycle bindings and server configuration in the relevant module. Preserve the original TCK selection and assertions when investigating a failure. See [Architecture](ARCHITECTURE.md) for the current boundaries.

## Verify a change

| Change | Suggested checks |
| --- | --- |
| Markdown | Open the relative links and check the issue forms still point to the right headings. Compare examples with the current POMs. |
| Python reporting | Run `python3 -B -m unittest discover -s scripts -p 'test_tck_report.py'` or use `py -3` on Windows. Use synthetic XML for regressions. |
| PowerShell | In a disposable checkout run `pwsh -NoProfile -File ./scripts/validate-continue-run.ps1`. Check the dry run and known limitations in [Testing](TESTING.md#resuming-interrupted-runs). |
| Maven | Run `mvn -B validate` and compare effective POMs for affected modules. Verify test discovery with a [selected run](TESTING.md#select-tests). |
| Server adapter | Record the server build, database and both Git revisions. Compare the same selection on fresh and repeated starts. Use the [evidence checklist](COMPATIBILITY.md#record-a-result). |

Review `git diff` and `git diff --check` before staging. Use `git diff --cached --check` for staged files. Commit with a short imperative summary, push your branch and open a pull request against `main`. Follow the [PR checklist](.github/PULL_REQUEST_TEMPLATE.md). Include commands, sanitized outcomes and any checks you could not run.

## Adding Support for a New Application Server

1. Discuss the proposed runtime using the [new runner form](.github/ISSUE_TEMPLATE/new-runner.yml). Coordinate the common test selection with [#22](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/22).
2. Create `runners/runner-<server>/pom.xml` inheriting `jakarta.data:data-tck-ee-runner` via `../../pom.xml`. Register the module in the parent.
3. Declare the managed adapter and Surefire scan of `jakarta.data:jakarta.data-tck`. Filter `src/test/resources/arquillian.xml` and check its effective protocol, ports, datasource and export path.
4. Document who starts and stops the server and which files it can change. Test a collision and a second run in a disposable workspace.
5. Update `PROVIDERS` in [the reporter](scripts/tck_report.py) and the [comparison tests](scripts/test_tck_report.py). Check what existing reports show when the new provider is absent.
6. Add commands to [Testing](TESTING.md), settings to [Architecture](ARCHITECTURE.md), and evidence to [Compatibility](COMPATIBILITY.md). Keep the [README](README.md) summary consistent.

## Runtime triage

First isolate configuration, deployment and test execution with the [troubleshooting guide](TROUBLESHOOTING.md). File runner defects here. For a reproducible server defect, share the smallest reviewed example with the server project and link its issue. Keep provider workarounds out of shared test behavior.

## License

By contributing to this repository, you agree that your contributions are provided under the **Eclipse Public License 2.0**.
