---
type: Catalog Entry
title: D016 — Distinguish discovery scope from dependency resolution scope
description: Separate goal-oriented discovery from targeted dependency resolution and access permissions.
tags:
  - federation
  - catalog
  - security
x-fak-catalog-entry:
  id: d016-discovery-and-resolution-scope.b81f4ca7-afa5-4be1-8ae1-27f5a72fe6f6
  type: canonical
  source:
    type: managed
    id: d016-discovery-and-resolution-scope-source.3d70ac15-5fed-43f9-a01c-560018c755e2
    location: docs/decisions/d016-discovery-and-resolution-scope.md
  attributes:
    classification: decision
    domain: architecture
---

## When to consult this knowledge

Use this distinction when a selected unit depends on material in a base outside the ordinary search set. Targeted, independently authorized resolution can follow that dependency without adding its base to ordinary discovery.

Read [D016 decision record](../../docs/decisions/d016-discovery-and-resolution-scope.md).

See also [D026 — Consumer security responsibilities and returned provenance](d026-consumer-security-and-provenance.d0027d58-b9b5-4818-b625-f64fdc7933cf.md), [FAK discovery and source lookup](../specification/fak-scoped-locator-resolution.a57e922b-1ccb-4a32-941a-95429dd43bd8.md).
