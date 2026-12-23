---
type: Architecture Decision
title: "D014 — Stable identifiers and qualified addresses"
description: "Define stable identity, readable identifiers and qualified addresses with participant-chosen identity mechanisms."
x-fak-source-id: d014-document-owned-identity-source.db2d0be4-06ff-4d3b-a798-10eae23c5f2a
status: draft
tags:
  - identity
  - federation
  - architecture
---

# D014 — Stable identifiers and qualified addresses

**Status:** Founder-approved identity architecture for specification drafting. The identity guarantees and qualified address model are retained. The earlier UUID-only requirement and UUID-specific comparison rules are superseded.

**Related:** [D004, D006, D011](02-discovery-and-decisions.md), [D012](d012-okf-adoption.md), [D013](d013-catalog-centered-knowledge-base.md), [O01–O03](../project/05-roadmap.md).

## Context and rationale

A record must be identifiable within its base. Membership references and relocation redirects claim continuity of the same unit. A stable identity independent of the current base lets a consumer detect a wrong but otherwise usable target. A local name tied to the current base cannot provide that guarantee on its own. Mandating UUIDs would provide a common representation but would restrict existing identity systems unnecessarily. FAK standardizes the guarantees and the comparison of the published identity text. Participants choose how to assign it.

## Current decision

An identifier has the form `<descriptor>.<identity>`. Split at the first period. Keep the existing descriptor grammar of ASCII letters and digits in groups separated by single hyphens. The descriptor is descriptive, mutable and excluded from equality. The identity is a nonempty string of Unicode scalar values. It may contain periods. A participant may publish a UUID, GUID, URI, URN, organization-specific string or another durable value. UUID is an informative default because implementations can generate it independently with widely available tools. Lowercase UUID text is a useful convention for producers choosing that default.

- Assign an identity that distinguishes independently identified entities in the applicable interoperability scope. A local generator is suitable if its exported values meet that guarantee wherever they are used. If independent issuers can produce the same string for different entities in a shared scope, the producers must choose durable distinct values before making those claims. FAK prescribes no namespace structure or allocation service.
- Preserve the published identity text throughout the entity's lifetime, including changes in ownership, location, representation and catalog organization. Descriptors, locators and selections do not supply identity.
- Compare identity components exactly by Unicode scalar sequence. Do not trim, case-fold, normalize Unicode, resolve aliases or apply scheme-specific equality. Producers whose internal identifiers admit multiple spellings must consistently publish one stable representation. Producers may prefer a canonical, printable spelling for ease of authoring and review. This is informative guidance. Consumers compare the published scalar sequences independently of the artifact’s byte encoding. This replaces the earlier UUID-specific case, version, variant and sentinel rules.
- Participants are responsible for preventing different entities from publishing the same identity in the applicable interoperability scope. Report observed duplicates, collisions and competing canonical mappings within the inspected scope. If distinct entities claim the same identity, consumers must report the conflict. They must not use descriptors or assumptions about issuers to disambiguate the claims, or automatically merge them. A matching value can support a continuity check but provides no proof of global uniqueness, provenance, authenticity or permission. If a participant's chosen mechanism cannot supply durable and unambiguous values in that scope, it cannot claim the affected conformance.

| Entity | What its identity supports |
|---|---|
| Knowledge unit | One record per unit identity in each base. All references and redirects claiming continuity carry the same unit identity through each hop. |
| Knowledge base | Check the base selected by a qualified route, direct locator or registry descriptor. The base can move or join another registry without changing identity. |
| Registry | Identify an adopted registry independently of its location when a route names it. A standalone base needs no registry. |
| Managed source | Match `source.id` against the document's `x-fak-source-id` independently of the unit. The source identity must differ from the unit identity in that relationship. Multiple units can share this source identity. Unmanaged relationships prohibit `source.id`. |

### Qualified addresses

Retain the `base.<id>/unit.<id>` shape with an optional `registry.<id>/` prefix. Prefixes are recognized case-insensitively in ASCII. The base/unit identity pair identifies a record and the optional registry supplies lookup context. A bare ID needs known entity/catalog context. Authorization and retrieval follow D017 and D026.

For address segments, represent the identity as UTF-8 and percent-encode bytes outside the URI unreserved ASCII set. This is an address encoding. Bare `id` fields carry literal identity text. Parse and validate the address structure before percent-decoding any identity. Decode each identity component exactly once. Decoded delimiters remain identity text and never become address structure. Accept either case in escape hex digits. Reject malformed escapes, invalid UTF-8, unescaped reserved characters and unexpected segments. In particular, an encoded slash stays part of the identity, and an encoded percent sign cannot trigger a second decoding pass. The address has no query or fragment syntax. ABNF and schema lexical constraints will be reconciled during specification drafting.

| Form | Interpretation |
|---|---|
| Bare `manual.ops/item#7` | Descriptor `manual` and identity `ops/item#7` |
| `base.operations.base-01/unit.manual.ops%2Fitem%237` | Same unit identity at the addressed base |
| `base.operations.base-01/unit.manual.ops/item#7` | Invalid address with unescaped separators |
| `registry.local.reg-01/base.operations.base-01/unit.manual.ops%252Fitem` | Unit identity `ops%2Fitem`, with the percent sign preserved |

A qualified address identifies a catalog route. Even when an identity resembles a URL, it supplies no retrieval instruction. Existing UUID-shaped IDs and routes can stay as written. MVP-07 in the [candidate requirements](../project/04-mvp-requirements.md) documents scheme-neutral comparison, identity collisions and one-pass address escaping. The local fixture scripts still exercise the UUID-shaped subset. Implementation and executable conformance testing of the broader rules remain future work.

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

## Identity requirement assessment

Exact comparison prevents readers from disagreeing about case, Unicode normalization or provider aliases. Producer-controlled generation preserves integration freedom while placing responsibility for stable spellings and avoiding collisions with the issuer. A UUID remains available when existing identifiers do not meet those guarantees. An organization may expose a stable translation while retaining its internal identifiers. A second federation identity would add lifecycle and comparison rules without improving the single portable identity contract.
