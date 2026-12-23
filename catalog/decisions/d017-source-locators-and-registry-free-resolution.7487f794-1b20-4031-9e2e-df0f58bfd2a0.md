---
type: Catalog Entry
title: D017 — Source locators and registry-free reference resolution
description: Use native source locators and optional direct base locations without requiring a registry.
tags:
  - federation
  - catalog
  - okf
x-fak-catalog-entry:
  id: d017-source-locators-and-registry-free-resolution.7487f794-1b20-4031-9e2e-df0f58bfd2a0
  type: canonical
  source:
    type: managed
    id: d017-source-locators-and-registry-free-resolution-source.0bfe22d6-a3de-4216-ad9f-3a7467eb0b63
    location: docs/decisions/d017-source-locators-and-registry-free-resolution.md
  attributes:
    classification: decision
    domain: architecture
---

## When to consult this knowledge

Consult this decision when wiring an explicit base location or interpreting a source locator. A consumer can establish a base context directly or through a registry and should verify the intended base identity before following its catalog.

Read [D017 decision record](../../docs/decisions/d017-source-locators-and-registry-free-resolution.md).

See also [D018 — Permit source-specific human-readable context selectors](d018-permissive-context-selectors.8fc5f01e-727e-4cbe-b3e8-c6f48cebdc43.md), [FAK discovery and source lookup](../specification/fak-scoped-locator-resolution.a57e922b-1ccb-4a32-941a-95429dd43bd8.md).
