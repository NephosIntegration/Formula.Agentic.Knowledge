# D020 — Minimal universal contract and extensible metadata vocabulary

**Status:** Founder agreed to a minimal required core, flexible extensions and optional base-advertised vocabulary; effective upon approved merge. The candidate field matrix and exact syntax remain open.

**Related:** [D006, D008, D009](../02-discovery-and-decisions.md), [D012](d012-okf-adoption.md), [D019](d019-catalog-discovery-and-provenance-ownership.md), [MVP-06 and MVP-07](../04-mvp-requirements.md).

## Context and alternatives

The framework serves humans and agents who can interpret contextual and domain-specific meaning. It needs deterministic contracts to prevent disorder and ensure interoperability, but not a rigid transactional database model or a universal classification/policy engine. A schema should protect shared structure and referential integrity without requiring that all meaningful attributes and value conventions be standardized.

Alternatives: a closed schema of many universal domain fields imposes exceptions and maintenance burdens; completely unconstrained metadata loses consistent discovery and contract integrity; a small universal core with extensible attributes and optional documented vocabularies balances both.

## Decision

Enforce shared structural contracts, required role-specific fields, identifiers and applicable reference integrity checks deterministically. Allow flexibility in descriptive and domain-specific metadata. Unknown or locally customized metadata must not by itself invalidate an otherwise conforming record; preserve it where supported and do not silently assign unknown attributes a universal meaning. Semantic interpretation, relevance, maturity, authority, applicability and judgment remain contextual responsibilities of human and agent consumers. A schema pass does not prove truth, trust or authorization.

A knowledge base may advertise a vocabulary that describes its custom attributes, their meanings, recommended values or conventions and relevant examples. The vocabulary is optional, and absence of a vocabulary does not prevent a conforming base or asset. Prefer understandable documentation and simple key/value attributes over mandatory per-domain validators, exhaustive enumerations, inheritance graphs or a central vocabulary registry. Later shared or reusable vocabularies and stronger opt-in constraints can be explored under PEP; no mandatory domain-semantic enforcement follows from vocabulary publication in MVP.

Metadata ownership follows D019. Catalog discovery metadata is distinct from source-owned content/provenance and local classification. An embedded OKF document is the authoritative representation for its own content and associated provenance; an external native source does not need an OKF representation and may expose little or no provenance. The catalog may establish its own identity mapping and evidence about cataloging/adoption/reference, but never fabricate source provenance. No mandatory external-source conversion.

## Candidate field boundary for review

The following is a proposed minimum for catalog record roles, **not yet a final schema**:

| Field / responsibility | Canonical | Membership reference | Redirect |
|---|---|---|---|
| Asset identifier | Required | Required | Required |
| Record role | Required | Required | Required |
| Human-readable title and concise discovery description | Required | Required | Optional / not ordinary discovery |
| Canonical source locator | Required | — | — |
| Qualified target (or appropriate local target) | — | Required | Required |
| Context selector / direct base locator, as applicable | Optional | Optional | Optional |
| Extensible descriptive attributes | Optional | Optional | Optional |

Names, types, requirement applicability, local target representation and required discovery description/title are candidates to confirm. Base manifest and registry minimum fields are separate contracts. Do not require optional maturity, authority, audience, department or domain classifications everywhere. Keep Formula extensions clearly distinguished from upstream OKF standard fields, as with the provisional `x-formula-asset-id`.

## Follow-up

Confirm the universal field set per artifact/record role and the simplest representation for attributes/vocabulary advertisement. Determine which source metadata may be projected into the catalog and how it is reconciled. Test required core validation, unknown custom metadata, optional vocabulary use and missing external provenance. These are architectural decisions and candidate acceptance behavior, not implemented schema or governance.
