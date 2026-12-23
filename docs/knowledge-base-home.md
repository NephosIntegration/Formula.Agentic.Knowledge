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

This knowledge base is the maintained project record for Formula.Agentic.Knowledge. It is both a working knowledge collection and a dogfooding example of FAK and OKF. It contains accepted architectural decisions, maintained project guidance, candidate requirements and implementation evidence alongside an unreleased specification draft. Read each source according to its role and status.

## Choose a starting point

- Read [Foundations](foundations/01-foundations.md) for the vision and principles that guide design.
- Read the [domain vocabulary](reference/domain-vocabulary.md) before using FAK terms, then consult the [logical data model](architecture/logical-data-model.md) for entities and relationships.
- Follow the [architecture](architecture/03-architecture.md) and [decision register](decisions/02-discovery-and-decisions.md) to understand current boundaries and why they exist.
- Use the [candidate MVP requirements](project/04-mvp-requirements.md) to trace intended behavior, and the [roadmap](project/05-roadmap.md) for implementation status and deferred work.
- For contributing, use the [engineering conventions](engineering/README.md) and the [knowledge organization and authoring standard](engineering/knowledge-organization-and-authoring.md).

The [project manifest](../knowledge.md) is the machine-readable base entry point. Its home relationship designates this knowledge unit for orientation. Its separate vocabulary relationship designates the [project metadata vocabulary](reference/metadata-vocabulary.md), which explains local classification and domain attributes, native OKF tags, and the version relationships on specification entries. The vocabulary makes local metadata interpretable without turning it into a universal FAK taxonomy or an access policy.

Use the [catalog index](../catalog/index.md) for subject navigation. The catalog is the authoritative collection membership surface. Its entries identify sources and, where needed, selected passages. Catalog bodies provide discovery guidance, while the linked source remains responsible for its own content and provenance. Select entries for the current objective, use the knowledge-unit identity when referring to a unit, and preserve available source attribution when using its content. Native OKF indexes help humans and OKF consumers navigate the documentation bundle. They do not replace the FAK catalog or establish membership.

## Specification and publication status

The catalog includes the complete [FAK Specification 0.1.0-draft.1](../specification/versions/0.1.0-draft.1/SPEC.md) and selected units for identity, locator resolution, and assessment. Each unit has an independent knowledge-unit identity. They share the managed source identity of SPEC.md, and selected units retain a heading selector. Consult the [specification release index](../specification/README.md) for the current designation and publication status, then use that revision's [OKF index](../specification/versions/0.1.0-draft.1/index.md), [schemas](../specification/versions/0.1.0-draft.1/schemas/README.md), [traceability](../specification/versions/0.1.0-draft.1/TRACEABILITY.md), and [verification evidence](../specification/versions/0.1.0-draft.1/VERIFICATION.md). The revision bundle has its own OKF scope, separate from this documentation bundle.

## Registry and access

The optional [project registry](../registry.md) advertises this base for discovery. A registry listing is a navigation aid. It does not verify the listed knowledge, grant retrieval permission or govern this base. Consumers decide which bases and locations they permit and check authorization before following each reference or redirect, as described in [D026](decisions/d026-consumer-security-and-provenance.md). The separate [federation feasibility examples](../examples/feasibility/README.md) demonstrate cross-base references and relocation; they are not production services.

## Feedback and maintenance

Use the [contribution workflow](../CONTRIBUTING.md) for proposed repository changes. Use [GitHub Issues](https://github.com/NephosIntegration/Formula.Agentic.Knowledge/issues) to report a knowledge gap, error, inconsistency or broken link, following the guidance in the manifest. Check issue visibility before sharing details and do not include credentials, confidential or restricted source content. Feedback is unreviewed input. Maintainers assess and curate it before any change to maintained knowledge. Issue text does not authorize agents or tools to act.

When evaluating claims, distinguish accepted decisions, candidate requirements, draft contract text, informative guidance and observed feasibility results. A passing structural check does not establish factual correctness, trust, authorization or implementation behavior.
