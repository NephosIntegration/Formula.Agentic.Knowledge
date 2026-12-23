---
type: Catalog Entry
title: D025 — Prefer a collective per-record file-backed catalog
description: Prefer individual record files forming a collective catalog without a mandatory aggregate index.
tags:
  - catalog
  - okf
  - architecture
x-fak-catalog-entry:
  id: d025-file-backed-collective-catalog.e4d88fc1-089a-43a2-9645-5fe42a090980
  type: canonical
  source:
    type: managed
    id: d025-file-backed-collective-catalog-source.301e5f3d-c967-4ace-93e7-0c89d2aebeee
    location: docs/decisions/d025-file-backed-collective-catalog.md
  attributes:
    classification: decision
    domain: architecture
---

## When to consult this knowledge

Use this decision when organizing file-backed records. Recursive inspection discovers marked entries within the declared root; OKF index links guide readers and carry no catalog membership authority.

Read [D025 decision record](../../docs/decisions/d025-file-backed-collective-catalog.md).

See also [D013 — A knowledge base is a catalog-centered collection, not an OKF bundle](d013-catalog-centered-knowledge-base.629106b7-93be-48e6-8a80-f27f9b7bf1d3.md), [Knowledge organization and authoring](../engineering/knowledge-organization-and-authoring.1dd0c816-32d9-4a3d-8d28-ac2e986372c0.md).
