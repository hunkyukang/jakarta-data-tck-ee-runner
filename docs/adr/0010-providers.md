# ADR 0010 – Set entry criteria for additional providers

**Status** Proposed · [Decision index](README.md) · [#10](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/10) [#22](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/22) [#39](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/39) [#50](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/50)

## Context

New runners introduce adapter, protocol, database and test coverage differences. A missing provider also changes the meaning of the default comparison.

## Proposal

Document a provider contract covering home, startup ownership, endpoints, datasource, selectors, exported artifacts and cleanup. Verify an initial common selection before proposing another module. Register report handling explicitly.

## Trade-off

A smoke baseline delays expansion but gives reviewers a consistent way to evaluate a new module. Leave dynamic plugin loading for a demonstrated need.

## How to evaluate

Follow the [new server guide](../../CONTRIBUTING.md#adding-support-for-a-new-application-server) from a clean checkout. Repeat a run, simulate missing evidence and confirm established modules still run independently.
