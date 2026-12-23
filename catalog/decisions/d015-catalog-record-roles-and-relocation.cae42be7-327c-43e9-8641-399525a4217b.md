---
type: Catalog Entry
title: D015 — Distinguish canonical records, membership references and relocation redirects
description: Distinguish canonical, reference and redirect roles, with per-base identity uniqueness and relocation behavior.
tags:
  - catalog
  - identity
  - federation
x-fak-catalog-entry:
  id: d015-catalog-record-roles-and-relocation.cae42be7-327c-43e9-8641-399525a4217b
  type: canonical
  source:
    type: managed
    id: d015-catalog-record-roles-and-relocation-source.e809e582-ce8f-41d5-9dca-af81078ac6f2
    location: docs/decisions/d015-catalog-record-roles-and-relocation.md
  attributes:
    classification: decision
    domain: architecture
---

## When to consult this knowledge

Consult this decision when moving a knowledge unit or including another base's unit in a collection. Canonical entries own the source relationship, references represent membership, and redirects preserve earlier addresses without advertising current membership.

Read [D015 decision record](../../docs/decisions/d015-catalog-record-roles-and-relocation.md).

See also [D014 — Stable identifiers and qualified addresses](d014-document-owned-identity.6fca7dfa-d7a5-4784-ad73-53a268ce8bff.md), [D016 — Distinguish discovery scope from dependency resolution scope](d016-discovery-and-resolution-scope.b81f4ca7-afa5-4be1-8ae1-27f5a72fe6f6.md).
