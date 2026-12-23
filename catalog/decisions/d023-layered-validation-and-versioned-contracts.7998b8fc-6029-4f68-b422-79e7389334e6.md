---
type: Catalog Entry
title: D023 — Layered deterministic validation and versioned contracts
description: Separate native OKF, Formula structural and referential validation with explicit contract versions.
tags:
  - validation
  - versioning
  - okf
x-fak-catalog-entry:
  id: d023-layered-validation-and-versioned-contracts.7998b8fc-6029-4f68-b422-79e7389334e6
  type: canonical
  source:
    type: managed
    id: d023-layered-validation-and-versioned-contracts-source.c8edda7c-4fdf-4fdc-8caf-a4e64fa08785
    location: docs/decisions/d023-layered-validation-and-versioned-contracts.md
  attributes:
    classification: decision
    domain: architecture
---

## When to consult this knowledge

Use this decision to locate the failing layer when a document parses but fails a structural or cross-record check. Limit conclusions to checks actually completed and keep native OKF assessment distinct from FAK assessment.

Read [D023 decision record](../../docs/decisions/d023-layered-validation-and-versioned-contracts.md).

See also [FAK assessment outcomes](../specification/fak-assessment-outcomes.77954bf9-e69e-42d3-a407-e169ca84b1ba.md), [D030 — Conformance roles and necessary determinism](d030-conformance-roles-and-extension-boundaries.f490bb1b-a19a-4df8-b8e8-32b3dc05c000.md).
