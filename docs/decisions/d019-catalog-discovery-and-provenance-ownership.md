---
type: Architecture Decision
title: "D019 — Catalog discovery and canonical knowledge/provenance ownership"
description: "Distinguish catalog discovery metadata from canonical content and associated provenance."
x-formula-asset-id: d019-catalog-discovery-and-provenance-ownership.62e19efe-3f70-4d0a-ab32-425efde9b720
status: draft
---

# D019 — Catalog discovery and canonical knowledge/provenance ownership

**Status:** Founder agreed; effective upon approved merge. The minimal field set, metadata vocabulary and reconciliation mechanics remain open.

**Related:** [D005, D006, D008](../02-discovery-and-decisions.md), [D012](d012-okf-adoption.md), [D013](d013-catalog-centered-knowledge-base.md), [D014](d014-document-owned-identity.md), [D016](d016-discovery-and-resolution-scope.md), [MVP-02, MVP-06 and MVP-07](../04-mvp-requirements.md).

## Context and alternatives

Goal-oriented progressive discovery requires enough information to identify candidates without reading every knowledge document. Embedded OKF documents already provide knowledge content and associated provenance. Repeating complete documents and provenance in a catalog would introduce competing sources of truth; putting every discovery field only in documents would defeat first-pass discovery.

| Alternative | Trade-off |
|---|---|
| Put all metadata and provenance in the catalog | Convenient indexing but duplicates or displaces information in canonical documents |
| Require consumers to read all documents to discover relevance | Avoids a catalog projection but undermines progressive discovery |
| Catalog-centered discovery with canonical document content and associated provenance | Supports focused retrieval, with a need to distinguish discovery projections, catalog-owned relationships and authoritative source claims |

## Decision

The Formula catalog is the primary discovery and indexing surface for its collection. It maintains asset identity, membership/record role, source or reference location and sufficient concise descriptive metadata for candidate selection. An embedded OKF document is the authoritative representation of its content and document-associated provenance. The catalog is not a parallel authoritative copy of that content or detailed provenance.

Where useful discovery fields overlap with embedded OKF metadata, treat the catalog's representation of document-owned values as discovery projections rather than independently maintained competing source claims. A catalog may also maintain its own legitimate collection-specific information, such as membership, adoption or reference provenance, distinct from document provenance. The exact fields, which are projected, how those projections are maintained or compared, and the vocabulary of collection-specific attributes are follow-up decisions.

For externally maintained knowledge the external source retains authority over its own content and available source provenance. The canonical Formula catalog can maintain the identity mapping and evidence about its own adoption/reference to that source, without requiring external frontmatter or asserting provenance it cannot establish. Document authority here denotes the designated maintained representation, not factual accuracy, universal precedence, trust certification or execution authorization.

Discovery metadata can be missing or stale; a catalog hit is not evidence that the document was retrieved or that its provenance was verified. When applicable comparison exposes a conflict or stale projection, report or propose reconciliation rather than silently treating catalog summaries as authoritative source content. Respect source permissions and the discovery/resolution scope distinction. No mandatory synchronization service, semantic index, graph store, or implementation is required.

## Follow-up

Identify the minimum discovery fields and source/projection ownership for embedded and external assets, distinguishing metadata from provenance and policy. Review upstream OKF semantics and relevant provenance precedents before introducing additional fields. Exercise catalog-only discovery, canonical content/provenance retrieval, stale projection reporting and unavailable source evidence in feasibility work. This decision does not claim implemented reconciliation or validation.
