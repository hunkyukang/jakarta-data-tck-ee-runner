# ADR 0007 – Retain test outcomes alongside diagnostic categories

**Status** Proposed · [Decision index](README.md) · [#19](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/19) [#38](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/38) [#42](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/42)

## Context

Provisioning errors can occur before a test exists. A test error can have several plausible causes.

## Proposal

Record the observed phase and original outcome independently. Add an optional category for provisioning, deployment, discovery, timeout or assertion. Use unknown when evidence is ambiguous. Keep private evidence references local.

## Trade-off

Rules need ongoing fixture coverage. Avoid turning an inferred category into a specification verdict.

## How to evaluate

Use examples of a startup error with no XML, a failed assertion, an injection error and an unfamiliar exception. Verify reporting preserves the original evidence and status.
