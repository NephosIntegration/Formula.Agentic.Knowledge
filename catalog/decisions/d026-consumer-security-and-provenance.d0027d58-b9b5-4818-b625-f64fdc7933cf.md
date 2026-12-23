---
type: Catalog Entry
title: D026 — Consumer security responsibilities and returned provenance
description: Require consumer-controlled access boundaries, authorized reference traversal, and attributed knowledge results without a framework security service.
tags:
  - security
  - provenance
  - federation
x-fak-catalog-entry:
  id: d026-consumer-security-and-provenance.d0027d58-b9b5-4818-b625-f64fdc7933cf
  type: canonical
  source:
    type: managed
    id: d026-consumer-security-and-provenance-source.4bedb8aa-ee7f-4193-b7ef-52ab47ec52c1
    location: docs/decisions/d026-consumer-security-and-provenance.md
  attributes:
    classification: decision
    domain: architecture
---

## When to consult this knowledge

Consult this before following any reference or redirect. Establish permitted locations independently, check each hop before retrieval and preserve source attribution when returning knowledge.

Read [D026 decision record](../../docs/decisions/d026-consumer-security-and-provenance.md).

See also [D016 — Distinguish discovery scope from dependency resolution scope](d016-discovery-and-resolution-scope.b81f4ca7-afa5-4be1-8ae1-27f5a72fe6f6.md), [FAK discovery and source lookup](../specification/fak-scoped-locator-resolution.a57e922b-1ccb-4a32-941a-95429dd43bd8.md).
