---
type: Architecture Decision
title: "D020 — Minimal universal contract and extensible metadata vocabulary"
description: "Define a minimal role-specific field boundary and optional extensible metadata vocabularies."
x-fak-source-id: d020-minimal-core-and-extensible-vocabulary-source.0240f6c0-a701-4a23-95d4-0cd8038a26ec
status: draft
tags:
  - metadata
  - extensibility
  - architecture
---

# D020 — Minimal universal contract and extensible metadata vocabulary

**Status:** Founder agreed to a minimal required core, flexible extensions and optional base-advertised vocabulary; effective upon approved merge. The minimum catalog field matrix was approved by the founder; nested core shape adopted by D027; production schema remains open.

**Related:** [D006, D008, D009](02-discovery-and-decisions.md), [D012](d012-okf-adoption.md), [D019](d019-catalog-discovery-and-provenance-ownership.md), [MVP-06 and MVP-07](../project/04-mvp-requirements.md).

## Context and alternatives

The framework serves humans and agents who can interpret contextual and domain-specific meaning. It needs deterministic contracts to prevent disorder and ensure interoperability, but not a rigid transactional database model or a universal classification/policy engine. A schema should protect shared structure and referential integrity without requiring that all meaningful attributes and value conventions be standardized.

Alternatives: a closed schema of many universal domain fields imposes exceptions and maintenance burdens; completely unconstrained metadata loses consistent discovery and contract integrity; a small universal core with extensible attributes and optional documented vocabularies balances both.

## Decision

Enforce shared structural contracts, required role-specific fields, identifiers and applicable reference integrity checks deterministically. Allow flexibility in descriptive and domain-specific metadata. Unknown or locally customized metadata in designated extension areas such as `attributes` must not by itself invalidate an otherwise conforming record; reject unfamiliar core keys under the declared contract and preserve permitted metadata when rewriting unless explicitly directed otherwise (D030) and do not silently assign unknown attributes a universal meaning. Semantic interpretation, relevance, maturity, authority, applicability and judgment remain contextual responsibilities of human and agent consumers. A schema pass does not prove truth, trust or authorization.

A knowledge base may use its existing `vocabulary.id` relationship to advertise shared terminology, classifications and metadata conventions. Independently maintained bases can reference the same vocabulary and apply it to their extensible metadata. An existing eligible source can serve as the vocabulary. For example, a community can define vocabulary for maturity, authority, domain, audience, evidence and provenance.

FAK defines the common contract. Vocabulary authors define terms and their meanings. A community may choose additional conventions and use its own tooling to check them within its governance. Several communities can maintain different vocabularies. Vocabulary adoption creates no new FAK obligation and conveys no ownership, trust or authorization. Neither an advertised vocabulary nor a registry policy binds unrelated participants. Keep vocabulary structure and enforcement optional under PEP. See [D021](d021-minimal-manifest-and-registry-contracts.md) for local registry admission and MVP-06 and MVP-07 for candidate coverage.

Metadata ownership follows D019. Catalog discovery metadata is distinct from source-owned content/provenance and local classification. An embedded OKF document is the authoritative representation for its own content and associated provenance; an external unmanaged source does not need an OKF representation and may expose little or no provenance. The catalog may establish its own identity mapping and evidence about cataloging/adoption/reference, but never fabricate source provenance. No mandatory external-source conversion.

## Adopted minimum catalog field boundary

[D027](d027-unit-source-identity-and-vocabulary.md) and the [logical data model](../architecture/logical-data-model.md#catalog-entry) supersede the original illustrative field matrix with explicit nested relationships, represented in the [D025 OKF extension](d025-file-backed-collective-catalog.md). All entries require `id` and `type`; canonical/reference require title and description. Canonical requires `source` with type, location, managed-source identity when applicable, and optional selection. Reference and redirect require `target.address` with optional `target.base.location`; neither supplies its own source or selection. All may carry optional `attributes`. No extra maturity, authority, audience, department or domain classification is universally required. The production machine-readable schema remains to be specified. D021 retains manifest/registry responsibilities.

## Follow-up

Formalize the approved field set and simplest representation for attributes/vocabulary advertisement. D019 establishes independent collection-facing discovery labels and descriptions; known literal projections may be checked, without requiring exact copies or mandatory synchronization. Specify optional vocabulary and local annotations without overriding source evidence. Test required core validation, unknown custom metadata, optional vocabulary use and missing external provenance. These are architectural decisions and candidate acceptance behavior, not implemented schema or governance.
