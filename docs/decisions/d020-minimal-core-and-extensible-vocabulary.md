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

[D027](d027-unit-source-identity-and-vocabulary.md) and the [logical data model](../architecture/logical-data-model.md#catalog-entry) explain the nested source and target relationships. The [versioned specification and schemas](../../specification/README.md) own the required fields and role constraints. Core records allow optional `attributes`; maturity, authority, audience, department and domain classifications are local choices. D021 retains manifest and registry responsibilities.

## Follow-up

Exercise required core validation, unknown permitted metadata, optional vocabulary and missing external provenance. D019 governs collection-facing discovery descriptions. Local annotations and vocabulary may help readers interpret records while preserving source evidence.
