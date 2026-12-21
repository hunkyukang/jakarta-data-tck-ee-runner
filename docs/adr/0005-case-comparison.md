# ADR 0005 – Compare individual test outcomes

**Status** Proposed · [Decision index](README.md) · [#25](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/25) [#37](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/37) [#38](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/38)

## Context

Two suites can have one failure each even when they fail different methods. Some XML contains only suite counts.

## Proposal

Keep the class summary and add an explicit case comparison keyed by class, test name and stable invocation identity when available. Show absent results separately. Flag ambiguous duplicate names and incomplete XML.

## Trade-off

Identity must survive parameterization and retries. Retaining uncertainty can leave some comparisons unresolved.

## How to evaluate

Reverse the failing method in two identical suites. Verify the summary stays equal while the case view shows both differences. Include skips, duplicate names and missing details.
