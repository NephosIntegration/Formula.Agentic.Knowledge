---
type: Architecture Decision
title: "D014 — Stable identifiers and qualified addresses"
description: "Preserve independent unit and source UUIDs, readable identifiers and qualified address syntax."
x-fak-source-id: d014-document-owned-identity-source.db2d0be4-06ff-4d3b-a798-10eae23c5f2a
status: draft
---

# D014 — Stable identifiers and qualified addresses

**Status:** Founder approved the identity and addressing convention; refined by D027 during branch review, effective upon approved merge. The OKF extension is provisional relative to upstream standardization. D015–D017 and D026 establish resolution and relocation direction; executable conformance remains open. Revise this contract deliberately if feasibility demonstrates a need.

**Related:** [D004, D006, D011](../02-discovery-and-decisions.md), [D012](d012-okf-adoption.md), [D013](d013-catalog-centered-knowledge-base.md), [O01–O03](../05-roadmap.md).

## Context and alternatives

The original whole-document pilot shared one UUID between the catalog entry and OKF document. It preserved identity through moves but conflated the logical unit with its representation. The founder identified the need to catalog several units in one source. [D027](d027-unit-source-identity-and-vocabulary.md) supersedes that portion of D014; it retains the readable identifier and UUID equality rules and updates the address segment. Git history records the previous design.

## Current decision

Assign a knowledge unit identity on intentional adoption; its canonical catalog entry owns that identity, references and redirects reuse the same UUID. A managed source has an independently generated immutable identity stored in `x-fak-source-id` and referenced explicitly by `source.id`. An unmanaged source relationship excludes `source.id`. Validate accessible managed source UUIDs against the source relationship, not the unit ID. A source can contain multiple independently identified units. Source identity and unit identity are preserved independently through ordinary revisions and movement.

### Readable identifier syntax

A readable kebab-case descriptor, a literal period, and a standard hyphenated UUID/GUID (lowercase hexadecimal), e.g. `progressive-extensibility-principle.550e8400-e29b-41d4-a716-446655440000`. The UUID is the logical equality key, independent of base, path, title and revision. Use independently generated UUIDs; UUID generation version remains for review; the lexical grammar below is adopted. The UUID is immutable; the readable descriptor is non-authoritative and may evolve without minting a new unit identity. A consumer must not treat different descriptors with the same UUID as different units. A descriptor mismatch may be reported as stale metadata, distinct from a UUID mismatch. Descriptor update and reporting policy details remain for specification.

A stable identifier alone cannot resolve a stale locator, prove authenticity, or describe a selected portion of a source. D027 separates source identity and selection from unit identity.

### Adopted identifier and qualified address grammar

The founder identified a separate need for a registry-scoped route to a cataloged unit. A qualified address comprises typed segments that identify a knowledge base and a unit, optionally preceded by a registry segment. The following is the adopted initial grammar:

```text
id              = descriptor "." uuid
base-address    = "base." id "/unit." id
registry-address = "registry." id "/" base-address
qualified-address = base-address | registry-address
```

Lexical constraints: descriptor matches `[a-z0-9]+(?:-[a-z0-9]+)*`; UUID is lowercase, canonical 8-4-4-4-12 hexadecimal text, parsed and validated as a UUID. The literal dot separates the entity kind, descriptor and UUID where applicable; the literal slash separates complete typed address segments. No spaces, empty segments, trailing separators, percent encoding, query strings or fragments in this initial grammar. The convention applies the same identifier construction to base, unit, managed source and registry IDs; a registry remains optional, but an established registry has an independent identifier under [D021](d021-minimal-manifest-and-registry-contracts.md). A base address needs an explicit environment or registry context for resolution; a bare unit ID needs a known catalog context. Neither asserts global network dereferenceability. UUID equality applies to the corresponding entity identity; display descriptors are not equality keys. These are current architecture-level constraints, not a claim that a machine-readable schema, parser or resolver has been implemented.

Illustrative base-qualified address:

```text
base.formula-architecture.23b6bc6e-16fd-4d7c-8613-6b22372b6601/unit.progressive-extensibility-principle.550e8400-e29b-41d4-a716-446655440000
```

This is a logical catalog address, not a physical file path or a newly registered URI scheme. The UUID of the unit remains its logical identity; the base component identifies the catalog to consult, rather than becoming part of the immutable unit ID. A base needs a stable identifier independently of its display name or physical location. A registry can discover the base and locate its manifest/catalog, while direct standalone access remains possible. Uniqueness of a base entry within a registry is required; global uniqueness of identifiers and global dereferenceability are distinct properties. A qualified address is not necessarily a network URL or a universal resolver. A relocation may change the qualified address while preserving the unit UUID; a membership address may refer to a canonical record in another base. Each base/unit UUID pair addresses at most one catalog record, irrespective of role (see [D015](d015-catalog-record-roles-and-relocation.md)). D015–D017, D021 and D026 establish the architectural boundaries for registry discovery, direct locators, membership addresses, relocation and authorized resolution; exact production mechanisms remain specification work. Do not require a registry for standalone use or introduce a service to resolve these references.

### Illustrative parsing and conformance examples

The table uses the illustrative identifier above, with `B`, `A`, and `R` denoting complete conforming base, unit and registry identifiers (not literal characters in the grammar).

| Input form | Expected structural interpretation |
|---|---|
| `A` | Bare identifier, usable in a known catalog context |
| `base.B/unit.A` | Base-qualified unit address |
| `registry.R/base.B/unit.A` | Registry-qualified unit address |
| `base.B/unit.A/` | Reject trailing separator |
| `unit.A/base.B` | Reject reversed segment order |
| `base.B//unit.A` | Reject empty segment |
| `base.B/unit.A?revision=2` | Reject query syntax |
| `base.B/unit.A#section` | Reject fragment syntax; source selection is separate (D018/D027) |

Validate each complete value, not just its prefix. Compare parsed UUIDs for identity; a different descriptor with the same UUID must not create a new unit. Syntax validity does not establish that the base or unit exists, that its location is accessible, that identity claims are authentic, or that access is authorized.

Project-local traceability labels (e.g. `decision.shared-asset-identity.D014`) may improve human navigation without replacing stable D014/MVP identifiers or the Formula UUID contract. Consider them during dogfooding; they are not part of this address grammar.

## Upstream alignment

OKF v0.3 does not define an immutable concept identifier in core frontmatter; the producer-prefixed `x-fak-source-id` extension is local and provisional. It replaces the earlier shared `x-formula-asset-id` proposal under D027; D028 renames the interim `x-formula-source-id` field without changing identity. It identifies the managed source, not an individual selected unit or a catalog entry. Do not conflate OKF's `resource` field with identity. Adopt compatible upstream conventions if evidenced; no dependency on upstream acceptance.

Relevant discussions (community proposals and implementation experiences, not adopted standard):
- [Original Google Cloud Knowledge Catalog issue #120 — Keeping OKF bundles healthy as they evolve](https://github.com/GoogleCloudPlatform/knowledge-catalog/issues/120): contributors discuss stable frontmatter IDs, including a bundle-scoped identity approach. Formula needs identity that survives a move between bases, rather than requiring a new identifier on a change of bundle.
- [Earlier OKF repository issue #16 — Typed, directed relationships](https://github.com/GoogleCloudPlatform/open-knowledge-format/issues/16): participants discuss stable identifiers for resolving relationship targets independently of file placement.
- [Earlier OKF repository issue #11 — Deletion semantics](https://github.com/GoogleCloudPlatform/open-knowledge-format/issues/11): persistent identity is relevant to distinguishing removed material from unresolved or never-existing material.
- [Current OKF v0.3 specification, especially §4.1](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md#41-frontmatter).

The founder expressed interest in collaborating upstream rather than inventing a duplicate concept. Dogfood the extension and gather practical interoperability evidence before preparing a focused upstream issue discussion or contribution for review. Do not depend on upstream acceptance for Formula's progress. No issue, comment or PR has been submitted upstream by this decision.

## Follow-up

Exercise the adopted identifier and address grammar through feasibility and deterministic validation; establish remaining base/registry identity and resolution behavior through specification. Test independent unit/source identity preservation on document updates, source relationship/document mismatches, and local or cross-base moves; consider reference maintenance and relocation signaling separately. No mandatory resolver, migration service, new dependency, or implementation is approved by this direction.
