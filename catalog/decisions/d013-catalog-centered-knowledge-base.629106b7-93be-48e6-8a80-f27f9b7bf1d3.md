---
type: Catalog Entry
title: D013 — A knowledge base is a catalog-centered collection, not an OKF bundle
description: Separate the logical catalog-centered knowledge base from any optional OKF bundle.
tags:
  - catalog
  - architecture
  - okf
x-fak-catalog-entry:
  id: d013-catalog-centered-knowledge-base.629106b7-93be-48e6-8a80-f27f9b7bf1d3
  type: canonical
  source:
    type: managed
    id: d013-catalog-centered-knowledge-base-source.cbb4e08f-67d8-4da9-b2b2-44d3542b81ea
    location: docs/decisions/d013-catalog-centered-knowledge-base.md
  attributes:
    classification: decision
    domain: architecture
---

## When to consult this knowledge

Use this decision to reason about base boundaries when repository directories and bundle roots differ. The catalog defines the collection, while the manifest advertises it and the base keeps its own identity.

Read [D013 decision record](../../docs/decisions/d013-catalog-centered-knowledge-base.md).

See also [D021 — Minimal knowledge base manifest and optional registry contracts](d021-minimal-manifest-and-registry-contracts.20ea33ce-7314-471a-b98e-afd4bf3f8429.md), [D025 — Prefer a collective per-record file-backed catalog](d025-file-backed-collective-catalog.e4d88fc1-089a-43a2-9645-5fe42a090980.md).
