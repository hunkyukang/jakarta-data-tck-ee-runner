# ADR 0001 – Keep provider adapters in separate Maven modules

**Status** Proposed · [Decision index](README.md) · [#20](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/20) [#22](https://github.com/mhnuk2007/jakarta-data-tck-ee-runner/issues/22)

## Context

Each managed adapter contributes its own container services and classpath. Combining adapters can change discovery.

## Proposal

Retain the parent reactor and one child per server. Share versions and stable defaults in the parent. Keep lifecycle bindings, adapter dependencies and filtered XML with the provider.

## Trade-off

This leaves some repeated XML. Consolidate only settings with identical effective behavior.

## How to evaluate

Compare effective POMs and run one selected class per module. Verify each test classpath contains only its intended adapter.
