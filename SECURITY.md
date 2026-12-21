# Security Policy

## Overview

Security issues should be handled responsibly so that they can be investigated and addressed before details are publicly disclosed.

This repository is primarily a test runner and development tool. Nevertheless, security issues affecting the runner, its build configuration, dependencies, or test infrastructure should be reported privately.

## Reporting a Security Issue

Please do not disclose an unpatched security vulnerability through a public issue.

Report security concerns privately using [GitHub Private Vulnerability Reporting](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/security/advisories/new) (`https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/security/advisories/new`).

The project maintainer aims to acknowledge new reports within **72 hours** and provide an initial triage assessment within **7 days**.

Include as much of the following information as possible:

* Description of the vulnerability
* Affected component or file
* Steps to reproduce
* Affected version or commit
* Potential impact
* Relevant logs or stack traces
* A proposed mitigation, if known

Do not include passwords, access tokens, private keys, personal information, or other sensitive credentials in a report.

## Dependency Vulnerabilities

If a vulnerability originates from a third-party dependency, include:

* Dependency name
* Dependency version
* Relevant Maven coordinates
* Vulnerability identifier, if known
* Evidence showing how the dependency affects this project

Dependency issues should be evaluated separately from defects in the runner itself.

## Public Disclosure

After a vulnerability has been investigated and an appropriate fix or mitigation is available, disclosure can be coordinated with the project maintainers and affected parties.

Please avoid publishing exploit details before a reasonable opportunity has been provided to address the issue.

## Running local tests

Use disposable installations and databases on an isolated test host. Before a run, check port ownership and restrict network access to the test host. After interruption, identify which processes belong to the run before stopping anything.

- Liberty's [server configuration](runners/runner-liberty/src/main/liberty/config/server.xml) sets `host="*"` and `httpsPort="-1"`. The adapter permits connecting to a running server. Use a fresh installation and confirm no other server uses that name or port.
- GlassFish configures a Derby client for `localhost:1527`. Check the actual listener separately. Follow [#26](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/26) for network isolation and [#39](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/39) for writable server directories.
- Leave `TCK_USERNAME` and `TCK_PASSWORD` unset unless required. Use short-lived test credentials. An environment variable can still appear as a Surefire system property.
- Keep raw XML, exported deployments, logs and diagnostic dumps private. For public triage, copy only the minimum reviewed counts and exception excerpt. Inspect properties, standard output, standard error, user directories, hosts and tokens before sharing.
- Use trusted local reports with the comparison script. Treat CSV fields as text when importing into a spreadsheet. XML and CSV hardening is tracked in [#25](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/25).

## Security Best Practices

When running the TCK runner:

* Do not commit credentials to the repository.
* Do not commit private keys or access tokens.
* Do not place production credentials in test configuration.
* Use isolated test databases and runtime installations.
* Keep Maven and runtime dependencies reasonably current.
* Review dependency updates for compatibility and security implications.

## Scope

This policy covers security vulnerabilities affecting this repository and its build or test infrastructure.

It does not replace the security reporting processes of the Jakarta EE specifications, TCKs, or application server projects used by the runner.
