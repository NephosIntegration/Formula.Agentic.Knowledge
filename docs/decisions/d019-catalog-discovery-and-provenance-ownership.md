---
type: Architecture Decision
title: "D019 — Catalog discovery and canonical knowledge/provenance ownership"
description: "Distinguish catalog discovery metadata from canonical content and associated provenance."
x-fak-source-id: d019-catalog-discovery-and-provenance-ownership-source.735b0169-7a35-4edd-aeb1-c8ee526d8a5d
status: draft
tags:
  - catalog
  - provenance
  - metadata
---

# D019 — Catalog discovery and canonical knowledge/provenance ownership

**Status:** Founder agreed; effective upon approved merge. Founder approved collection-tailored discovery titles and descriptions. D027 adopts the draft nested field shapes; production schema and optional vocabulary conventions remain specification work.

**Related:** [D005, D006, D008](02-discovery-and-decisions.md), [D012](d012-okf-adoption.md), [D013](d013-catalog-centered-knowledge-base.md), [D014](d014-document-owned-identity.md), [D016](d016-discovery-and-resolution-scope.md), [MVP-02, MVP-06 and MVP-07](../project/04-mvp-requirements.md).

## Context and alternatives

Goal-oriented progressive discovery requires enough information to identify candidates without reading every knowledge document. Embedded OKF documents already provide knowledge content and associated provenance. Repeating complete documents and provenance in a catalog would introduce competing sources of truth; putting every discovery field only in documents would defeat first-pass discovery.

| Alternative | Trade-off |
|---|---|
| Put all metadata and provenance in the catalog | Convenient indexing but duplicates or displaces information in canonical documents |
| Require consumers to read all documents to discover relevance | Avoids a catalog projection but undermines progressive discovery |
| Catalog-centered discovery with canonical document content and associated provenance | Supports focused retrieval, with a need to distinguish discovery projections, catalog-owned relationships and authoritative source claims |

## Decision

The Formula catalog is the primary discovery and indexing surface for its collection. It maintains unit identity, membership/record role, source or reference location and sufficient concise descriptive metadata for candidate selection. An embedded OKF document is the authoritative representation of its content and document-associated provenance. The catalog is not a parallel authoritative copy of that content or detailed provenance.

The title and concise description required for canonical and reference entries (optional on redirects) are collection-facing discovery metadata. A canonical record or membership reference may faithfully summarize or label the unit for its collection's purpose rather than reproduce the source title or description verbatim. Source-owned title, description, content and associated provenance remain authoritative for the source's own claims; catalog wording does not change unit identity, source or authority. A catalog may maintain legitimate local attributes, classification, applicability, membership, adoption or reference provenance, distinct from source evidence. An explicitly known literal projection may be compared with the accessible source; report a discrepancy or propose reconciliation if it differs. Different discovery wording alone is neither a structural violation nor proof of staleness. Misrepresentation is a curation concern. No projection marker, mandatory synchronization, or universal vocabulary is required in MVP. Exact-copy checks may be a documented local maintenance convention; the current project pilot uses one, not a general Formula constraint.

For externally maintained knowledge the external source retains authority over its own content and available source provenance. The canonical Formula catalog can maintain the identity mapping and evidence about its own adoption/reference to that source, without requiring external frontmatter or asserting provenance it cannot establish. Document authority here denotes the designated maintained representation, not factual accuracy, universal precedence, trust certification or execution authorization.

Discovery metadata can be missing or stale; a catalog hit is not evidence that the document was retrieved or that its provenance was verified. When applicable comparison exposes a conflict or stale projection, report or propose reconciliation rather than silently treating catalog summaries as authoritative source content. Respect source permissions and the discovery/resolution scope distinction. No mandatory synchronization service, semantic index, graph store, or implementation is required.

The founder-endorsed [Knowledge Normalization Principle](../foundations/01-foundations.md#knp--knowledge-normalization-principle) explains this balance: normalize authoritative identity and source claims, but deliberately preserve collection-facing descriptions and derived representations with clear ownership.

In the [D025 Markdown representation](d025-file-backed-collective-catalog.md), OKF title and description supply the discovery fields once. Treat optional body text as collection commentary. Attribute it separately from retrieved passages and disclose unknown source authorship. Entry metadata cannot establish source provenance or authorize retrieval.

## Follow-up

D020 establishes minimum discovery fields; the founder approved collection-facing ownership under O07. Specify optional metadata conventions and exercise legitimate differing labels and known stale projections without conflating them with identity mismatches. D026 requires independently authorized retrieval and returned authorship/provenance. Review upstream OKF semantics and relevant provenance precedents before introducing additional fields. Exercise catalog-only discovery, canonical content/provenance retrieval, stale projection reporting and unavailable source evidence in feasibility work. This decision does not claim implemented reconciliation or validation.
