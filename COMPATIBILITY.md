# Compatibility and evidence

Use this page to choose an experiment. Historical checks come from the [earlier runner notes](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/blob/4ab06bea93f7370fe3b0acbad1de23948e23fa12/README.md), [GlassFish provisioning PR](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/pull/32) and linked issues. The exact upstream revision and server build were not recorded together for every result. Rerun the selection before relying on it for another build.

| Provider | Configured setup | Historical evidence | Next check |
| --- | --- | --- | --- |
| Open Liberty | `data-1.1`, `persistence-3.2` and embedded Derby | Three `AsyncTests` passed. A stateful persistence scenario was verified. | Record the exact build and case list. Identify any tests requiring Persistence 4.0 query annotations. |
| GlassFish | External installation or optional `glassfish-auto-provision` using 8.0.1 by default | Two `CDITests` passed. Three `AsyncTests` ended in injection errors in [#19](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/19). | Reproduce in a fresh domain and inspect the exported deployment and JDBC resources. |
| WildFly | External installation using `standalone.xml` | The module compiled. Runtime results are unknown. | Verify the adapter protocol and default datasource, then run the common selection in [#10](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/10). |

No complete cross-provider run has been established. The profile's distribution version alone cannot identify the server used in earlier runs. A capability gap, an adapter error and a failing assertion need different follow-up.

## Build inputs

- The [parent](pom.xml) targets Java 17 bytecode. Start with **JDK 21** for this setup. The Liberty module uses [Derby 10.17.1.0](https://db.apache.org/derby/releases/release-10_17_1_0.cgi), which requires Java 21 or newer. Check the server JVM as well as the Maven JVM. JDK alignment is tracked in [#12](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/12).
- The parent imports JUnit BOM `6.1.3` and manages Surefire `3.5.6`. The Arquillian adapter name references JUnit 5. Inspect the resolved dependency tree and actual discovery before concluding which combinations work.
- The shared `jakarta.data.version` selects both the API and TCK. Follow the [pinned snapshot example](TESTING.md#prepare-the-snapshot). An override such as `-Djakarta.data.version=1.0.2` only changes coordinates. Check that both artifacts, tag filters and adapter extensions work for that revision. Version profiles remain proposed in [#18](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/18).
- [Apache Derby has been retired](https://db.apache.org/derby/derby_downloads.html). The current configurations use it for reproduction. An alternative is under consideration in [#51](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/51).

## Record a result

For [#22](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/22), use one row per provider and selection. Include the following details in a [triage report](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/new/choose).

| Input or observation | What to record |
| --- | --- |
| Source | Runner SHA, upstream SHA and resolved API and TCK versions |
| Environment | OS, Maven, Maven JDK, server JVM, distribution build and database version |
| Execution | Sanitized command, module, tags, class or method selector, fresh or reused workspace |
| Evidence | Reactor status, exit code, discovered case names, pass, failure, error and skip counts |
| Coverage gaps | Cases without results, earliest failing phase and a reviewed exception excerpt |

Repeat with the same inputs in a fresh workspace. Keep unrelated historical results separate. See [Testing](TESTING.md) for commands and [Security](SECURITY.md) before sharing evidence.
