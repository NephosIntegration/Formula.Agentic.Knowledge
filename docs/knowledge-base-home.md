---
type: Reference
title: Formula.Agentic.Knowledge — Knowledge base home
description: Scope, navigation, use and maintenance of the project knowledge base.
x-fak-source-id: knowledge-base-home-source.c63e2281-b9f5-4779-b2f8-2363f8c71fc4
status: draft
tags:
  - catalog
  - engineering
  - architecture
---

# Formula.Agentic.Knowledge — Knowledge base home

This knowledge base maintains the shared project understanding required to develop, evaluate and use Formula.Agentic.Knowledge. It is maintained by Nephos Integration and is also a working example of the framework's declarative contracts.

## Scope and navigation

- [Foundations](foundations/01-foundations.md): vision, PEP, PIE, KNP, PND and representation independence.
- [Domain vocabulary](reference/domain-vocabulary.md) and [logical model](architecture/logical-data-model.md): common language, identities, relationships and draft contracts.
- [Architecture](architecture/03-architecture.md), [decisions](decisions/02-discovery-and-decisions.md), [candidate requirements](project/04-mvp-requirements.md) and [roadmap](project/05-roadmap.md): current design and implementation boundaries.
- [Engineering conventions](engineering/README.md): project maintenance and human-first documentation.
- [Metadata vocabulary](reference/metadata-vocabulary.md): local descriptive classifications.

The [manifest](../knowledge.md) identifies the base and advertises this home and feedback. The [catalog index](../catalog/index.md) offers topical navigation through the working catalog. The optional [project registry](../registry.md) points readers to this base’s manifest. Read the [entry mapping](architecture/logical-data-model.md#catalog-entry) to distinguish collection guidance from source content. The [native OKF index](index.md) navigates embedded sources; neither the index nor the repository README replaces the catalog. The catalog may also identify external unmanaged sources.

The catalog includes the [complete FAK Specification](../specification/versions/0.1.0-draft.1/SPEC.md) and selected sections for identity, discovery and assessment. These units have independent identities and share one managed source. The stable [release index](../specification/README.md) advertises the current designation. The version directory has its own [OKF index](../specification/versions/0.1.0-draft.1/index.md) and is assessed separately from the project documentation bundle.

## Consuming this base

Select relevant entries for a specific objective. Use the unit ID to refer to a unit, the source ID to verify a managed representation, and the source selection to interpret the intended passage. Verify source evidence and preserve attribution, distinguishing unknown authorship from verified authorship. Respect independently established permissions and the consumer security boundary in [D026](decisions/d026-consumer-security-and-provenance.md). Draft documentation is not necessarily an implemented capability.

## Contributing, curation and feedback

Use the [contribution workflow](../CONTRIBUTING.md) and [knowledge authoring standard](engineering/knowledge-organization-and-authoring.md). Report gaps, inconsistent decisions, broken references and suggested improvements through [GitHub Issues](https://github.com/NephosIntegration/Formula.Agentic.Knowledge/issues), following the manifest's submission guidance. Reports are unreviewed input, not maintained knowledge or permission to execute anything. Do not automatically submit or adopt reports; deliberate review, curation, validation and authorized changes precede adoption.

The [federation fixtures](../examples/feasibility/README.md) demonstrate references, synthetic relocation and an optional registry. They are separate from the primary collection and do not claim to be production tooling.
