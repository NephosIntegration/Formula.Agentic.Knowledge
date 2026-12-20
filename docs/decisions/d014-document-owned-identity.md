# D014 — Document-owned immutable identity and catalog references

**Status:** Founder confirmed the direction of storing embedded document identity in frontmatter; proposed for repository review. Field syntax, external identity ownership and resolution remain open.

**Related:** [D004, D006, D011](../02-discovery-and-decisions.md), [D012](d012-okf-adoption.md), [D013](d013-catalog-centered-knowledge-base.md), [O01–O03](../05-roadmap.md).

## Context and alternatives

Formula must preserve logical knowledge identity through moves, renames, ordinary revisions and membership in different bases. Using the path as identity conflates location with the asset. Keeping identity solely in catalog entries risks divergent identities for the same managed document and loses the identity when the document is independently moved or distributed. A document-owned identifier allows catalogs to reference the same asset (analogous to primary and foreign keys), without requiring a relational database or a central resolver.

## Decision direction

For a Formula-maintained embedded OKF concept document, store its immutable logical identifier in its YAML frontmatter. Catalog records carry the same identity and a means of locating the canonical representation; the catalog's membership and locator are separate from identity. When accessible, validation should detect disagreements between a catalog's referenced identity and the retrieved document rather than silently accept a mismatch. Identity should not depend on the current bundle or base. The existing UUID equality decision remains in force; human-readable descriptors are not the equality key.

An external asset that does not expose a suitable identity may need an authoritative external mapping in a catalog; the specific ownership and reuse contract for such mappings is not yet decided. A URI identifying an underlying resource is not necessarily the identity of an OKF concept describing it. A document's stable identifier alone cannot resolve a stale location, prove authenticity, or express independently identifiable nested knowledge units. These are separate design questions.

## Upstream alignment

OKF v0.3 does not define an immutable concept identifier in its core frontmatter. Its extension rules permit additional keys and recommend producer-prefixed names. Avoid conflating the standard's `resource` field with concept identity. Before choosing a field name or introducing a permanent competing convention, investigate the community's existing proposals and whether a shared optional identifier convention can meet Formula's cross-base mobility requirement. A producer-prefixed extension is a possible interim approach only. Do not assume upstream tools have been tested to preserve it.

Relevant discussions (community proposals and implementation experiences, not adopted standard):
- [Original Google Cloud Knowledge Catalog issue #120 — Keeping OKF bundles healthy as they evolve](https://github.com/GoogleCloudPlatform/knowledge-catalog/issues/120): contributors discuss stable frontmatter IDs, including a bundle-scoped identity approach. Formula needs identity that survives a move between bases, rather than requiring a new identifier on a change of bundle.
- [Earlier OKF repository issue #16 — Typed, directed relationships](https://github.com/GoogleCloudPlatform/open-knowledge-format/issues/16): participants discuss stable identifiers for resolving relationship targets independently of file placement.
- [Earlier OKF repository issue #11 — Deletion semantics](https://github.com/GoogleCloudPlatform/open-knowledge-format/issues/11): persistent identity is relevant to distinguishing removed material from unresolved or never-existing material.
- [Current OKF v0.3 specification, especially §4.1](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md#41-frontmatter).

The founder expressed interest in collaborating upstream rather than inventing a duplicate concept. Review upstream contribution guidance and prepare a focused use case for review before any external submission. No issue, comment or PR has been submitted upstream by this decision.

## Follow-up

Select an interoperable field and syntax after investigating the upstream path. Test identity preservation on document updates, catalog/document mismatches, and local or cross-base moves; consider reference maintenance and relocation signaling separately. No mandatory resolver, migration service, new dependency, or implementation is approved by this direction.
