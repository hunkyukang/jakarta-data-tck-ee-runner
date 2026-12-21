# ADR 0004 – Identify the run that produced each report

**Status** Proposed · [Decision index](README.md) · [#8](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/8) [#38](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/38) [#40](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/40)

## Context

A repeated snapshot coordinate or leftover XML can silently combine unrelated selections. Maven clean can also erase the evidence.

## Proposal

Store a versioned manifest outside module targets with one run ID and an entry per provider. Record the two revisions, resolved versions, selectors, environment versions, timestamps and status. Write a terminal state only after collecting the expected artifacts.

## Trade-off

History needs retention rules. Allowlist fields and keep raw artifacts private. Unknown schema versions must remain ineligible for automatic resume.

## How to evaluate

Simulate an interrupted collection and a later successful run with different selectors. Verify explicit selection returns evidence from exactly one invocation.
