# Troubleshooting a run

Start with the first failing Maven module. Keep its exit status, the command with secrets removed, and the earliest relevant exception. Save evidence privately before running `clean`. Work through one phase at a time.

## Build and discovery

| Symptom | Check first |
| --- | --- |
| Missing Jakarta Data snapshot | Follow [snapshot setup](TESTING.md#prepare-the-snapshot). Verify both builds use the same Maven settings, local repository and Data version. |
| Unsupported class version | Compare `mvn -version`, `java -version` and the JVM in the server log. The [build inputs](COMPATIBILITY.md#build-inputs) explain why release 17 alone is insufficient. |
| No matching tests or only skips | Check the selected module, exact upstream names, `includedTests` and any method selector. Retry one known class first. Preserve zero tests and skips as separate observations. |
| Windows warning about a different root | Compare checkout and Maven repository drive letters. Try an isolated repository on the checkout drive for both builds. Check discovery and the Surefire dumpstream before changing classloading settings. See [#21](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/21). |
| Signature classpath failure | Liberty references extracted JDK modules under `target/jimage/` and uses colon separators. Check the API JAR, platform separator and extracted modules. Automated extraction is pending in [#7](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/7). |

Inspect the dependency set for the affected module. Keep effective settings and absolute paths private.

```sh
mvn -B -pl runners/runner-glassfish dependency:tree
mvn -B -pl runners/runner-glassfish help:effective-pom
```

## Startup and deployment

- **Port in use** — Compare [module defaults](ARCHITECTURE.md#module-settings) with active listeners. On Windows, use `Get-NetTCPConnection -State Listen` to identify the owning PID. Leave unrelated services alone. Run GlassFish and WildFly sequentially.
- **Liberty bootstrap** — Check `CWWKF0012I` for `data-1.1` and inspect the copied driver JARs. For missing `jakarta.persistence.query` annotations, compare the test's API requirements with the configured `persistence-3.2` feature before attributing a cause.
- **GlassFish injection** — Run `CDITests` then `AsyncTests` with identical inputs. Inspect the exported WAR for repository classes and `WEB-INF/classes/META-INF/persistence.xml`. Compare the effective domain, datasource binding and API versions. A missing descriptor alone does not establish the cause. See [#19](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/19).
- **Existing DerbyPool** — Repeat in a fresh disposable domain, then rerun against the same domain. Compare the first post-boot error in each run. Avoid deleting shared resources.
- **WildFly deployment** — Inspect `target/test-classes/arquillian.xml`, registered protocols, management connectivity and the default datasource. Module compilation alone cannot verify deployment. See [#10](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/10).

## Reading the outcome

The [reporter](TESTING.md#compare-surefire-reports) reads stored XML independently of Maven. If data is missing, check the reactor summary, export directory, current module path and report timestamps. For invalid XML, preserve the original locally and rerun in a fresh workspace. For equal totals, compare individual `testcase` names and outcomes before claiming parity.

Use the [failure checklist](TESTING.md#diagnosing--reporting-failures) to share a minimal reproduction. Keep credentials, raw XML and logs private.
