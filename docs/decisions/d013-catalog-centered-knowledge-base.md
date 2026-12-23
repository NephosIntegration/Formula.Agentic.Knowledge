---
type: Architecture Decision
title: "D013 — A knowledge base is a catalog-centered collection, not an OKF bundle"
description: "Separate the logical catalog-centered knowledge base from any optional OKF bundle."
x-fak-source-id: d013-catalog-centered-knowledge-base-source.cbb4e08f-67d8-4da9-b2b2-44d3542b81ea
status: draft
tags:
  - catalog
  - architecture
  - okf
---

# D013 — A knowledge base is a catalog-centered collection, not an OKF bundle

**Status:** Agreed architectural direction; proposed for repository review. Effective when approved and merged.

**Related:** [D003–D006, D009, D011](02-discovery-and-decisions.md), [D012](d012-okf-adoption.md), [conceptual architecture](../architecture/03-architecture.md), [MVP-01](../project/04-mvp-requirements.md).

## Context

A knowledge base is a strategic scope of maintained knowledge, independent of where the content is stored. Adoption of OKF for internal knowledge representation must not imply mandatory internal documents or equate OKF bundle boundaries with Formula knowledge base boundaries.

## Alternatives

| Option | Benefits | Costs / risks |
|---|---|---|
| Equate a knowledge base with an OKF bundle and use its index as Formula's catalog | Fewer artifacts in a wholly embedded collection | Conflates representation with logical membership; cannot assume external unmanaged sources or catalog-only collections are supported |
| Require a Formula catalog and an embedded OKF bundle in every base | Consistent physical organization | Creates unnecessary documents or directories for external-only collections |
| Use a Formula catalog with optional embedded OKF knowledge | Supports catalog-only, embedded and mixed collections with a common discovery contract | Requires clarity about the relationship between Formula records and OKF's native navigation |

## Decision

The catalog is the defining collection of knowledge units within a base. Preserve the existing logical manifest and independent base identity; physical placement or combination of manifest and catalog remains a serialization decision.

- Every maintained unit in a base is discoverable through its Formula catalog, whether embedded locally or referenced externally.
- Embedded knowledge documents use OKF in accordance with D012. Each intentionally adopted embedded unit has a catalog record or reference identifying that unit and its canonical representation.
- A base may consist entirely of catalog references to externally maintained sources, with its necessary base-identification metadata and no embedded knowledge sources or source bundle. The [D025](d025-file-backed-collective-catalog.md) OKF catalog documents describe relationships and do not count as embedded sources.
- A mixed base can catalog both embedded OKF and external native representations. External units are not copied solely to belong to a base.
- A base may optionally provide an OKF knowledge document describing the collection itself, analogous to a home page. If maintained as embedded knowledge it is cataloged like any other unit. It is not required for base validity, and does not replace the machine-readable base description or catalog. The approved draft manifest demonstrates an optional `home.id` relationship to the local catalog unit; see D021 and the [logical data model](../architecture/logical-data-model.md#manifest-and-registry).
- OKF-native indexes and navigation serve their upstream representation responsibilities. They are not a second authoritative Formula membership catalog. D019 establishes discovery/source metadata ownership; the current dogfood checks reconcile the native indexes separately from Formula membership. Production validation remains specification work.

## Consequences

A catalog-only base must be a first-class valid case. The initial embedded example can use one OKF bundle, without requiring one or establishing a permanent one-to-one cardinality. Multiple bundles remain a possibility if justified by PEP. No migration, service, duplication of canonical content, new governance mechanism or mandatory document generation follows from this decision.

Evaluate catalog-only, embedded-only and mixed examples, with and without the optional collection home page. D014–D027 establish the identity, reference, security and initial file-layout boundaries; production contracts remain specification work. These are design commitments, not evidence of implementation.
