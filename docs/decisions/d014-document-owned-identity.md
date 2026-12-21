---
type: Architecture Decision
title: "D014 — Shared asset identity across catalogs and documents"
description: "Preserve logical asset UUID identity, readable identifiers and qualified address syntax."
x-formula-asset-id: d014-document-owned-identity.6fca7dfa-d7a5-4784-ad73-53a268ce8bff
status: draft
---

# D014 — Shared asset identity across catalogs and documents

**Status:** Founder approved the identity and addressing convention as the current architectural direction (2026-12-20); effective upon approved merge. The OKF extension is provisional relative to upstream standardization. Resolution, relocation and executable conformance remain open. Revise this contract deliberately if feasibility demonstrates a need.

**Related:** [D004, D006, D011](../02-discovery-and-decisions.md), [D012](d012-okf-adoption.md), [D013](d013-catalog-centered-knowledge-base.md), [O01–O03](../05-roadmap.md).

## Context and alternatives

Formula must preserve logical knowledge identity through moves, renames, ordinary revisions and membership in different bases. Using the path as identity conflates location with the asset. Keeping identity solely in catalog entries risks divergent identities for the same managed document and loses the identity when the document is independently moved or distributed. A single asset identity shared by the canonical catalog record and an embedded document permits relational reference semantics without requiring a relational database or central resolver.

## Decision direction

Establish a Formula knowledge asset identity at intentional adoption into its originating knowledge base. The canonical catalog record maintains that identity and the source locator. For internally maintained OKF documents the same identity is persisted in YAML frontmatter. Referencing catalog records reuse the established identity; collection membership and source location do not constitute separate asset identities. When accessible, validation should detect disagreement between the catalog and embedded document, rather than silently accept a mismatch.

This is one model for embedded and external knowledge. An external source need not implement Formula or be modified. Its canonical catalog record maintains the Formula identity and locator, preserving any useful native source identifier as source metadata rather than treating it as a second Formula identity. Relocation of the canonical catalog record or document preserves asset identity. No global discovery or deduplication guarantee is implied. A URI identifying an underlying resource is not necessarily the identity of an OKF concept describing it.

### Readable identifier syntax

A readable kebab-case descriptor, a literal period, and a standard hyphenated UUID/GUID (lowercase hexadecimal), e.g. `progressive-extensibility-principle.550e8400-e29b-41d4-a716-446655440000`. The UUID is the logical equality key, independent of base, path, title and revision. Use an independently generated UUID; UUID generation version remains for review; the lexical grammar below is adopted. The UUID is immutable; the readable descriptor is non-authoritative and may evolve without minting a new asset identity. A consumer must not treat different descriptors with the same UUID as different assets. A descriptor mismatch may be reported as stale metadata, distinct from a UUID mismatch. Descriptor update and reporting policy details remain for specification.

A stable identifier alone cannot resolve a stale locator, prove authenticity, or express independently identifiable nested units. These are separate design questions.

### Adopted identifier and qualified address grammar

The founder identified a separate need for a registry-scoped route to a cataloged asset. A qualified address comprises typed segments that identify a knowledge base and an asset, optionally preceded by a registry segment. The following is the adopted initial grammar:

```text
id              = descriptor "." uuid
base-address    = "base." id "/asset." id
registry-address = "registry." id "/" base-address
qualified-address = base-address | registry-address
```

Lexical constraints: descriptor matches `[a-z0-9]+(?:-[a-z0-9]+)*`; UUID is lowercase, canonical 8-4-4-4-12 hexadecimal text, parsed and validated as a UUID. The literal dot separates the entity kind, descriptor and UUID where applicable; the literal slash separates complete typed address segments. No spaces, empty segments, trailing separators, percent encoding, query strings or fragments in this initial grammar. The convention applies the same identifier construction to base and asset IDs; a registry remains optional, but an established registry has an independent identifier under [D021](d021-minimal-manifest-and-registry-contracts.md). A base address needs an explicit environment or registry context for resolution; a bare asset ID needs a known catalog context. Neither asserts global network dereferenceability. UUID equality applies to the corresponding entity identity; display descriptors are not equality keys. These are current architecture-level constraints, not a claim that a machine-readable schema, parser or resolver has been implemented.

Illustrative base-qualified address:

```text
base.formula-architecture.23b6bc6e-16fd-4d7c-8613-6b22372b6601/asset.progressive-extensibility-principle.550e8400-e29b-41d4-a716-446655440000
```

This is a logical catalog address, not a physical file path or a newly registered URI scheme. The UUID of the asset remains its logical identity; the base component identifies the catalog to consult, rather than becoming part of the immutable asset ID. A base needs a stable identifier independently of its display name or physical location. A registry can discover the base and locate its manifest/catalog, while direct standalone access remains possible. Uniqueness of a base entry within a registry is required; global uniqueness of identifiers and global dereferenceability are distinct properties. A qualified address is not necessarily a network URL or a universal resolver. A relocation may change the qualified address while preserving the asset UUID; a membership address may refer to a canonical record in another base. Each base/asset UUID pair addresses at most one catalog record, irrespective of role (see [D015](d015-catalog-record-roles-and-relocation.md)). Registry discovery and identity details, canonical versus membership addresses, direct locators, and relocation/redirect semantics remain design questions. Do not require a registry for standalone use or introduce a service to resolve these references.

### Illustrative parsing and conformance examples

The table uses the illustrative identifier above, with `B`, `A`, and `R` denoting complete conforming base, asset and registry identifiers (not literal characters in the grammar).

| Input form | Expected structural interpretation |
|---|---|
| `A` | Bare identifier, usable in a known catalog context |
| `base.B/asset.A` | Base-qualified asset address |
| `registry.R/base.B/asset.A` | Registry-qualified asset address |
| `base.B/asset.A/` | Reject trailing separator |
| `asset.A/base.B` | Reject reversed segment order |
| `base.B//asset.A` | Reject empty segment |
| `base.B/asset.A?revision=2` | Reject query syntax |
| `base.B/asset.A#section` | Reject fragment syntax; context selectors are a separate future decision |

Validate each complete value, not just its prefix. Compare parsed UUIDs for identity; a different descriptor with the same UUID must not create a new asset. Syntax validity does not establish that the base or asset exists, that its location is accessible, that identity claims are authentic, or that access is authorized.

Project-local traceability labels (e.g. `decision.shared-asset-identity.D014`) may improve human navigation without replacing stable D014/MVP identifiers or the Formula UUID contract. Consider them during dogfooding; they are not part of this address grammar.

## Upstream alignment

OKF v0.3 does not define an immutable concept identifier in its core frontmatter. Its extension rules permit additional keys and recommend producer-prefixed names. Avoid conflating the standard's `resource` field with concept identity. Use `x-formula-asset-id` as the agreed provisional embedded OKF field, carrying the same serialized Formula asset identity as the canonical catalog record. The founder suggested `x-formula-catalog-id` by analogy with a relational foreign key to the originating catalog table. That is a valid design alternative; the selected name emphasizes the referenced logical asset rather than a catalog or membership record that may change on relocation. `x-formula-id` was another plausible generic alternative. The catalog's own asset ID field name remains a catalog schema question (illustratively `id`). This is a local extension, not an upstream standard field. Prefer adoption of a compatible upstream convention when available and evidenced. Do not assume upstream tools have been tested to preserve it.

Relevant discussions (community proposals and implementation experiences, not adopted standard):
- [Original Google Cloud Knowledge Catalog issue #120 — Keeping OKF bundles healthy as they evolve](https://github.com/GoogleCloudPlatform/knowledge-catalog/issues/120): contributors discuss stable frontmatter IDs, including a bundle-scoped identity approach. Formula needs identity that survives a move between bases, rather than requiring a new identifier on a change of bundle.
- [Earlier OKF repository issue #16 — Typed, directed relationships](https://github.com/GoogleCloudPlatform/open-knowledge-format/issues/16): participants discuss stable identifiers for resolving relationship targets independently of file placement.
- [Earlier OKF repository issue #11 — Deletion semantics](https://github.com/GoogleCloudPlatform/open-knowledge-format/issues/11): persistent identity is relevant to distinguishing removed material from unresolved or never-existing material.
- [Current OKF v0.3 specification, especially §4.1](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md#41-frontmatter).

The founder expressed interest in collaborating upstream rather than inventing a duplicate concept. Dogfood the extension and gather practical interoperability evidence before preparing a focused upstream issue discussion or contribution for review. Do not depend on upstream acceptance for Formula's progress. No issue, comment or PR has been submitted upstream by this decision.

## Follow-up

Exercise the adopted identifier and address grammar through feasibility and deterministic validation; establish remaining base/registry identity and resolution behavior through specification. Test identity preservation on document updates, catalog/document mismatches, and local or cross-base moves; consider reference maintenance and relocation signaling separately. No mandatory resolver, migration service, new dependency, or implementation is approved by this direction.
