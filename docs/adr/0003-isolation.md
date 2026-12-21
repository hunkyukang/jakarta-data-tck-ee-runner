# ADR 0003 – Separate distribution inputs from writable state

**Status** Proposed · [Decision index](README.md) · [#19](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/19) [#26](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/26) [#39](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/39) [#46](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/46)

## Context

A managed run can alter an external domain, reuse a running server or collide on a port.

## Proposal

Give each invocation a private writable server directory, database and logs. Track process and directory ownership. Reject busy ports before mutating state. Require explicit opt-in for reuse.

## Trade-off

A private copy costs disk space. Permit a shared read-only distribution when the adapter supports it.

## How to evaluate

Interrupt a run during startup. Verify that a second run starts cleanly and unrelated files and processes remain intact.
