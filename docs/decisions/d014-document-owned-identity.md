# D014 — Shared asset identity across catalogs and documents

**Status:** Founder confirmed the unified relational identity model and provisional OKF extension direction; proposed for repository review. The readable identifier syntax is a candidate for confirmation; relocation and resolution remain open.

**Related:** [D004, D006, D011](../02-discovery-and-decisions.md), [D012](d012-okf-adoption.md), [D013](d013-catalog-centered-knowledge-base.md), [O01–O03](../05-roadmap.md).

## Context and alternatives

Formula must preserve logical knowledge identity through moves, renames, ordinary revisions and membership in different bases. Using the path as identity conflates location with the asset. Keeping identity solely in catalog entries risks divergent identities for the same managed document and loses the identity when the document is independently moved or distributed. A single asset identity shared by the canonical catalog record and an embedded document permits relational reference semantics without requiring a relational database or central resolver.

## Decision direction

Establish a Formula knowledge asset identity at intentional adoption into its originating knowledge base. The canonical catalog record maintains that identity and the source locator. For internally maintained OKF documents the same identity is persisted in YAML frontmatter. Referencing catalog records reuse the established identity; collection membership and source location do not constitute separate asset identities. When accessible, validation should detect disagreement between the catalog and embedded document, rather than silently accept a mismatch.

This is one model for embedded and external knowledge. An external source need not implement Formula or be modified. Its canonical catalog record maintains the Formula identity and locator, preserving any useful native source identifier as source metadata rather than treating it as a second Formula identity. Relocation of the canonical catalog record or document preserves asset identity. No global discovery or deduplication guarantee is implied. A URI identifying an underlying resource is not necessarily the identity of an OKF concept describing it.

### Candidate identifier syntax

A readable kebab-case descriptor, a literal period, and a standard hyphenated UUID/GUID (lowercase hexadecimal), e.g. `progressive-extensibility-principle.550e8400-e29b-41d4-a716-446655440000`. The UUID is the logical equality key, independent of base, path, title and revision. Use an independently generated UUID; UUID version and exact grammar remain for review. The recommended convention is to keep the entire serialized identifier stable once assigned, including the original descriptor, and allow the display title to evolve separately. This is a proposed refinement of D011's earlier possibility of descriptor evolution, not an approved final syntax. Distinct serialized identifiers sharing a UUID must not be treated as distinct knowledge assets.

A stable identifier alone cannot resolve a stale locator, prove authenticity, or express independently identifiable nested units. These are separate design questions.

## Upstream alignment

OKF v0.3 does not define an immutable concept identifier in its core frontmatter. Its extension rules permit additional keys and recommend producer-prefixed names. Avoid conflating the standard's `resource` field with concept identity. Provisionally use `x-formula-id` as the embedded OKF field, carrying the same serialized Formula asset identity as the canonical catalog record. This is a local extension, not an upstream standard field. Prefer adoption of a compatible upstream convention when available and evidenced. Do not assume upstream tools have been tested to preserve it.

Relevant discussions (community proposals and implementation experiences, not adopted standard):
- [Original Google Cloud Knowledge Catalog issue #120 — Keeping OKF bundles healthy as they evolve](https://github.com/GoogleCloudPlatform/knowledge-catalog/issues/120): contributors discuss stable frontmatter IDs, including a bundle-scoped identity approach. Formula needs identity that survives a move between bases, rather than requiring a new identifier on a change of bundle.
- [Earlier OKF repository issue #16 — Typed, directed relationships](https://github.com/GoogleCloudPlatform/open-knowledge-format/issues/16): participants discuss stable identifiers for resolving relationship targets independently of file placement.
- [Earlier OKF repository issue #11 — Deletion semantics](https://github.com/GoogleCloudPlatform/open-knowledge-format/issues/11): persistent identity is relevant to distinguishing removed material from unresolved or never-existing material.
- [Current OKF v0.3 specification, especially §4.1](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md#41-frontmatter).

The founder expressed interest in collaborating upstream rather than inventing a duplicate concept. Dogfood the extension and gather practical interoperability evidence before preparing a focused upstream issue discussion or contribution for review. Do not depend on upstream acceptance for Formula's progress. No issue, comment or PR has been submitted upstream by this decision.

## Follow-up

Confirm the candidate descriptor/UUID syntax, stability rules and deterministic validation; establish the final contract through feasibility and specification. Test identity preservation on document updates, catalog/document mismatches, and local or cross-base moves; consider reference maintenance and relocation signaling separately. No mandatory resolver, migration service, new dependency, or implementation is approved by this direction.
