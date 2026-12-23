---
type: Reference
title: Domain vocabulary and ubiquitous language
description: Authoritative framework terminology, entity definitions and retired terms.
x-fak-source-id: domain-vocabulary-source.73586321-ac4a-4c70-b7ba-5c36b2d74718
status: draft
tags:
  - architecture
  - metadata
  - identity
---

# Domain vocabulary and ubiquitous language

**Status:** Founder-approved architectural direction, subject to branch review. This is the maintained vocabulary for Formula.Agentic.Knowledge, not a base's optional metadata vocabulary.

Use these terms in contracts, architecture, specifications, examples, code and discussion. Do not introduce an alias for an existing concept without explaining the distinction and updating this document.

| Term | Definition |
|---|---|
| FAK (Formula for Agentic Knowledge) | The technology-independent knowledge framework and its public specification; Formula.Agentic.Knowledge is the repository/project name. |
| Producer | Creates or maintains FAK artifacts. |
| Consumer | Discovers, resolves or interprets knowledge within permitted scope. |
| Validator | Evaluates applicable conformance constraints and reports evidence and limits. |
| Knowledge | Information, understanding, observations, facts, principles, decisions, requirements or other intellectual material. |
| Knowledge Unit | An independently identifiable and discoverable unit of knowledge, at a granularity intentionally chosen by its maintainer. Not necessarily an entire source or an atomic fact. |
| Knowledge Source | A document, resource or other representation containing one or more knowledge units. |
| Source Location | Physical or logical address at which a knowledge source can be accessed. |
| Source Selection | Human- and agent-readable description of the portion of a source relevant to a unit. Belongs to the entry-to-source relationship, not the source itself. |
| Catalog Entry | Record identifying a knowledge unit for discovery or resolution. Redirect entries participate in the catalog without establishing current membership. Its optional collection guidance and OKF envelope do not make it the designated knowledge source. |
| Catalog | Collective set of entries belonging to a knowledge base. No separate catalog ID or master index is required. |
| Knowledge Base | Strategically organized collection of knowledge, primarily represented by a catalog and optionally containing its own sources. |
| Base Manifest | Identifies and describes a base, locates its catalog and advertises optional context or feedback. The current file-backed form uses OKF Markdown. |
| Registry | Optional collection of base descriptors for discovery and scope selection. The current file-backed form uses OKF Markdown. |
| Metadata Vocabulary | Documented meanings and possible values of metadata attributes, potentially advertised by a base. Distinct from this framework domain vocabulary. |
| Provenance | Information about the origin, authorship, derivation and history of knowledge or its source. |
| Resolution | Process of following a catalog entry to its intended knowledge unit. |
| Canonical Entry | Designated catalog mapping to a unit's source; not a claim of truth, authority, trust or local storage. |
| Reference Entry | Intentional collection membership pointing to an already cataloged unit elsewhere, with the same unit identity. |
| Redirect Entry | Forwarding entry preserving a former catalog address for the same relocated unit; not ordinary membership or supersession. |
| Managed Source | Knowledge source participating in the FAK source identity contract. Its relationship requires `source.id`, matched to `x-fak-source-id` in managed OKF. |
| Unmanaged Source | Knowledge source outside the FAK source identity contract. Its relationship prohibits `source.id`. External identifiers such as DOIs remain usable in locators, source content or descriptive metadata. |
| Source Type | Participation in FAK source identity only. Neither type implies ownership, location, lifecycle, authority, trust, security or permission. |
| Qualified Address | Logical typed base/unit route (optionally registry-qualified), distinct from a source location or a global URL. |
| Knowledge Environment | Working context in which one or more bases are available; no mandatory profile artifact. |
| OKF Bundle | Optional native representation of maintained sources and navigation; not synonymous with a base or catalog. |
| Contextual Relationship | Information helping locate relevant surrounding or related knowledge, without a mandatory graph. |
| Feedback Mechanism | Maintainer-advertised means to report unreviewed gaps or inconsistencies, not maintained grounding by default. |

## Retired or restricted terms

- **Knowledge asset**: retired from the active domain model because it ambiguously meant unit and source. Historical decision labels, URLs, filenames and evidence may retain it.
- **Document**: ordinary language for one representation of a knowledge source, not an independent universal domain entity.
- **Selector**: ordinary technical synonym; the contract field is `source.selection`.
- **Canonical** describes the entry's designated mapping, not provider, locality, factual reliability or lifecycle status.
- **Managed** does not imply trusted or authorized. D026 applies to every retrieval.

See [logical data model](../architecture/logical-data-model.md), [architecture](../architecture/03-architecture.md), and [D027](../decisions/d027-unit-source-identity-and-vocabulary.md).
