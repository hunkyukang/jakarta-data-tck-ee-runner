# How the runner works

The [root Maven project](pom.xml) aggregates three independent modules. It supplies shared version management, tag defaults and plugin versions. Each module declares its own managed Arquillian container adapter and Surefire execution. Keeping adapters separate allows one provider to run with `-pl`.

## From selection to result

1. Maven resolves the API and TCK artifacts. Each child filters `src/test/resources/arquillian.xml` into `target/test-classes/`. Inspect that copy when a property appears to have no effect.
2. During `process-test-resources`, Liberty copies driver JARs and runs `liberty:create`. The optional GlassFish profile unpacks the distribution. WildFly expects an existing installation.
3. Surefire scans the `jakarta.data:jakarta.data-tck` dependency. The selected class or method and JUnit groups determine which tests run.
4. The managed adapter controls startup, deployment and shutdown. A failure before execution can leave an exported archive without a usable test result.
5. Surefire writes under each module's `target/surefire-reports/`. [The reporter](scripts/tck_report.py) groups the XML by suite name and provider. It does not track invocation identity. [The resume helper](scripts/continue-run.ps1) still checks the root report directory. See [resume limitations](TESTING.md#resuming-interrupted-runs).

## Module settings

Paths in the last column are relative to each module. The table shows configured client and adapter defaults. Check actual listeners in the running server.

| Module and adapter settings | Home property | Endpoint defaults | Deployment export |
| --- | --- | --- | --- |
| [Liberty](runners/runner-liberty/pom.xml) · [Arquillian](runners/runner-liberty/src/test/resources/arquillian.xml) | `liberty.installDirectory` feeds `wlp` | HTTP 9080, `defaultServer` | `target/` |
| [GlassFish](runners/runner-glassfish/pom.xml) · [Arquillian](runners/runner-glassfish/src/test/resources/arquillian.xml) | `glassfish.home` | HTTP 8080, admin 4848, Servlet 6.0 | `target/deployments/` |
| [WildFly](runners/runner-wildfly/pom.xml) · [Arquillian](runners/runner-wildfly/src/test/resources/arquillian.xml) | `wildfly.home` | HTTP 8080, management 9990, Servlet 5.0 | `target/deployments/` |

A reactor-wide `-Dtck_port` changes a shared property. It may leave the server's own listener unchanged. GlassFish and WildFly specify protocol names directly in XML. Check both effective Maven properties and the filtered configuration.

## State outside Maven

- **Liberty** uses [server.xml](runners/runner-liberty/src/main/liberty/config/server.xml) to provide `java:comp/DefaultDataSource`. Drivers go under `usr/shared/resources/derby`. The embedded database uses `usr/shared/resources/data/tckdb`.
- **GlassFish** requests Derby startup. Post-boot commands create `DerbyPool`, `jdbc/DataTCK` and `DefaultDataSource`. The database name is built from `glassfish.home` and `domains/domain1/config/derbyDB`. Check the effective domain directory and existing resources on a second run.
- **WildFly** uses `standalone.xml`. The module does not provision a default datasource. Verify the distribution's bindings for [#10](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/10).

A Maven clean can remove module-local evidence and provisioned files while leaving changes in external installations. Use [disposable resources](SECURITY.md#running-local-tests) and save reviewed evidence first. Future designs are listed in [proposed decisions](docs/adr/README.md).
