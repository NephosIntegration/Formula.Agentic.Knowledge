---
type: Architecture Decision
title: D027 — Separate knowledge-unit and source identity; adopt ubiquitous language
description: Disambiguate units and sources, adopt nested attributes and preserve
  per-base unit identity.
x-fak-source-id: d027-unit-source-identity-and-vocabulary-source.ad5f65ca-5757-4c5e-a0da-3635f968f0ff
status: draft
---

# D027 — Separate knowledge-unit and source identity; adopt ubiquitous language

**Status:** Founder approved this direction and authorized branch refactoring; effective on approved merge.

**Related:** D004/D006/D011, [D014](d014-document-owned-identity.md), [D015](d015-catalog-record-roles-and-relocation.md), [D018](d018-permissive-context-selectors.md), [D019](d019-catalog-discovery-and-provenance-ownership.md), [D020](d020-minimal-core-and-extensible-vocabulary.md), [D026](d026-consumer-security-and-provenance.md), [MVP-01 and MVP-04–MVP-07](../04-mvp-requirements.md).

## Context and alternatives

The earlier draft treated a whole OKF document and a cataloged unit as a single identity. This worked in the whole-document pilot but not for two independently identifiable units in one document. Ambiguous use of “asset” obscured the difference. The founder specifically prefers entity-owned generic field names and explicitly named foreign relationships.

| Alternative | Trade-off |
|---|---|
| Force one unit per source or split every selected passage | Artificially constrains natural organization and duplicates material. |
| Use optional implicit same-ID fallback or containing-unit reference | Conditional identity semantics and unnecessary dependence on a whole-document catalog entry; hard for humans to interpret. |
| Add globally unique membership ID as well as unit and source IDs | Adds identity without an established need, complicates D015 addressing. |
| Explicit separate unit and source IDs, nested source/target relationships | Clear cardinality and comparison rules; repeated source locators may require maintenance. |
| Separate source descriptors/manifests now | Normalizes locators but adds a second discovery artifact and lookup stage before a demonstrated need. |
| Treat short discovery descriptions as authoritative content | Ambiguous evidence and provenance; defer explicit inline content representation instead. |

## Decision

Adopt the [domain vocabulary](../domain-vocabulary.md) and [logical data model](../logical-data-model.md). Retire “knowledge asset” as a normative domain term. A catalog entry identifies a knowledge unit by its own `id`, not a surrogate membership identifier. Managed sources have separately generated immutable identity, persisted as `x-fak-source-id` in OKF. Unmanaged source relationships prohibit `source.id`. Source identity is compared against the explicit `source.id`, never inferred from the unit ID. Preserve existing unit UUIDs; assign new source UUIDs in this unreleased pilot. A unit may select a portion of any source; no mandatory parent unit or split document.

Keep canonical/reference/redirect as entry types, managed/unmanaged as source types. Adopt nested `source` and `target` mappings and `type` for entry classification. Adopt `base.<id>/unit.<id>` (optionally registry-qualified) instead of the old asset segment to match the domain vocabulary; preserve D014's lexical UUID/descriptor grammar. Bump draft example version to 0.2-draft; no released compatibility obligation or automatic migration tool.

D015 membership, redirects, same-unit traversal, uniqueness and conflict rules remain in force. D019's collection-specific titles/descriptions remain discovery metadata, and D026 applies independently to all source and reference access. Selection describes context and does not imply deterministic interpretation. No extra source catalog, universal provider type enumeration, inline source, service, export, authorization or governance engine.

### Source terminology refinement

Earlier drafts and historical reports called unmanaged sources “native”. That word also describes formats and provider capabilities, so the active draft uses `unmanaged` instead. The alternative of classifying sources as internal or external would confuse location with identity. A managed source may be remote and an unmanaged source may be local. Neither label conveys ownership, lifecycle, authority, trust, security or permission.

Managed relationships require `source.id` with a UUID distinct from the unit UUID. Unmanaged relationships exclude it even when a source carries an ISBN, DOI or provider key. Preserve such identifiers in their existing representation, locator or descriptive metadata. No universal identifier field, compatibility alias or reconciliation service is needed. See MVP-07 and the [catalog representation decision](d025-file-backed-collective-catalog.md).

## Consequences and acceptance

Source identity survives physical moves; unit identity survives locator or selection changes that do not alter the intended meaning. Maintainers must update known source mappings if a shared source moves; no UUID alone resolves a path. Consider separate locator descriptors when repeated-locator maintenance becomes burdensome. Keep provenance on actual sources, not merely on the catalog.

Update MVP-01, MVP-04–MVP-07 with separate identity, same-source selected units and failure boundaries. The refactored dogfood and federation scripts are narrow feasibility evidence, not general conformance. Exact production schema, locator adapters, chain traversal, authorization enforcement, semantic interpretation and lifecycle policy remain OpenSpec work. This supersedes D014's shared UUID and extension/asset-address portions, D018's embedded-subunit deferral, and D020's illustrative flat field matrix; other requirements remain unchanged.
