# ADR 0009 – Separate local comparison from publication

**Status** Proposed · [Decision index](README.md) · [#37](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/37) [#38](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/38) [#44](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/44) [#48](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/48)

## Context

Raw Surefire files can include credentials and output streams. A historical comparison is misleading if selectors differ.

## Proposal

Generate local static HTML from normalized case data with an explicit baseline. Check input compatibility before showing regressions. Build public summaries separately from an allowlist of reviewed fields.

## Trade-off

A smaller public summary limits remote debugging. Keep exact reproduction metadata where safe and retain sensitive evidence locally.

## How to evaluate

Compare compatible and incompatible runs. Seed private fields with fake secrets, inspect every generated file and verify keyboard navigation without a network connection.
