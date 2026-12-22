---
type: Decision Register
title: "Discovery review and decision register"
description: "Discovery synthesis, original architectural decisions and traceability to later decisions."
x-fak-source-id: discovery-and-decisions-source.4e935475-217b-4b3e-a010-59a4c645fc1c
status: draft
---

# Discovery review and decision register

**Source:** Formula.Agentic.Knowledge discovery conversation, December 2026. This document is a reviewed synthesis, not a raw transcript. Decisions marked established reflect the agreed direction; illustrative schema examples, names and realization details remain proposals.

## Review notes in conversational order

1. Separate the personal Formula.Agentic initiative from other business or organization initiatives. Reuse general lessons, not proprietary material; retain freedom to explore alternative technologies and agent providers. Adopt the Formula.Agentic.* namespace under Nephos Integration.
2. Reconsider the earlier single organizational repository. Distinguish the framework from maintained knowledge collections; independent knowledge bases can federate without consolidating physically.
3. Explore heterogeneous sources and representations (Git, files, vector indexes, other systems), canonical versus derived knowledge, governance semantics versus enforcement, and optional services. The top-level discovery list is a registry, not another catalog of units.
4. Balance possible futures with demonstrated needs: establish PEP. Distinguish conceptual/logical architecture, solution design and implementation; defer concrete schemas and tool selection.
5. Establish domain-neutral scope, human and agent consumption, potential publication/export channels, and the founder's reflection on AI/human intellectual engagement (PIE).
6. Prioritize individuals while making future collaboration and organization possible through metadata and existing tools.
7. Define logical knowledge units independent of files; use the quote → paragraph → chapter → book → collection analogy to preserve context without exhaustively cataloging everything.
8. Use strategic boundaries analogous to domain-driven design; accommodate consolidated and partitioned structures. Preserve mobility when boundaries change.
9. Treat registry discovery as a first-pass goal-oriented scoping mechanism, using descriptive metadata to avoid unnecessarily retrieving every catalog. Authorization remains separate.
10. Resolve the tension between shared membership and single canonical maintenance: references rather than filesystem symbolic links, duplicated content or a formal many-to-many ownership system. Distinguish ownership, membership, location and identity.
11. Prefer minimal foundational metadata plus extensible attributes and shared vocabulary. Authority/maturity are useful optional dimensions, not universal policies. Defer governance engines and elaborate vocabulary infrastructure.
12. Confirm ingestion, curation, consumption; creation/acquisition may occur outside the framework, with optional staging before intentional adoption. Curation is independently useful for existing knowledge.
13. Defer packaged delivery; provide portable contracts and reference skills. Include reusable deterministic validation scripts and machine-readable schemas from MVP to avoid relying on LLM conformance or repeatedly generated validator scripts.
14. Agree on manifest, discoverable catalog and resolvable sources as minimum conformance; registry optional for standalone use.
15. Define MVP through acceptance scenarios with specification/Gherkin-style requirements. Identify gaps without providing a feedback service: advertise the maintainer's preferred mechanism (e.g., GitHub Issues) and recommended reporting conventions. Treat feedback as unreviewed input; do not automatically incorporate it into maintained knowledge.
16. Agree to UUID-based immutable identity with meaningful human-readable wording. Exact serialized syntax and addressing conventions remain design decisions. Conclude discovery and archive the synthesis as the initial documentation contribution before implementation.

## Decision register

### D001 — Domain-neutral scope and purpose (established)
**Decision:** Domain-neutral, human- and agent-consumable knowledge; engineering is the initial application. Preserve independence of consumption medium. Document PEP and PIE.
**Alternatives:** Engineering-specific framework; full general-purpose publishing platform.
**Rationale:** Focused assistance benefits many domains. Publishing engines, MCP and semantic indexing are deferred; no need to prove all domains today.

### D002 — Individual-first, collaboration-ready (established)
**Decision:** Prioritize personal use and individual contribution. Permit shared knowledge and collaboration via existing tools; consider lightweight attribution/ownership metadata.
**Alternatives:** Individual-only system; immediate enterprise multi-tenancy, identity management, RBAC and organizational hierarchy.
**Rationale:** Individuals create knowledge; sharing makes it more useful. Existing repositories and authorization mechanisms provide an initial collaboration path. Metadata is not an access boundary.

### D003 — Logical unit and contextual integrity (established)
**Decision:** Units are meaningful identifiable units, not necessarily physical documents. Preserve their context and potential relationships; not all paragraphs need independent entries.
**Alternatives:** One file per unit forever; exhaustive document/chunk hierarchy or mandatory knowledge graph.
**Rationale:** The necessary granularity varies with purpose. MVP can support whole-document references and a minimal contextual reference mechanism; finer selectors/compound units require feasibility review.

### D004 — Strategic boundaries and mobility (established)
**Decision:** Knowledge owners choose knowledge base boundaries based on focus, domain, governance, audience, maintenance and other relevant concerns. Allow reorganizing later while retaining identity/provenance.
**Alternatives:** Single monolith; rigid base-per-domain or base-per-owner mandate.
**Rationale:** Partitioning is a strategy, not a framework rule; premature fragmentation and excessive breadth both have costs. Manual migration scenario belongs in MVP; migration tooling does not.

### D005 — Registry and goal-oriented federation (established)
**Decision:** Optional registry references bases and carries sufficient metadata for first-stage relevance/scoping; subsequently inspect catalogs and retrieve actual knowledge. Scope can be one or several bases.
**Alternatives:** Global registry plus environment-profile service; fetch every base for every objective; mandatory registry for standalone use.
**Rationale:** Progressive discovery provides focus without a service. Explicit scope is distinct from permission. Registry metadata freshness and duplicate identities need design review.

### D006 — Shared knowledge and descriptive metadata (established)
**Decision:** One canonical maintained unit may be referenced from several bases. Separate identity, membership, maintenance responsibility and location. Minimal core metadata plus extensible attributes with a shared vocabulary; optional maturity/authority. No universal decision policy or governance engine.
**Alternatives:** Duplicated documents; filesystem symbolic links; mandatory many-to-many ownership database; rigid enumerations for every attribute; unstructured arbitrary attributes without shared semantics.
**Rationale:** Reliable references and understandable metadata maintain consistency while allowing local context. Ingestion should be able to consult vocabulary; consumption interprets descriptors within its objective. Final vocabulary/schema/versioning and reference semantics remain open.

### D007 — Knowledge lifecycle and adoption (established)
**Decision:** Ingestion, curation, consumption are core workflows. Creation/acquisition are origins; optional candidate staging precedes adoption. Curation may be independent. Consumption may surface gaps.
**Alternatives:** Formal mandatory creation workflow; automatically promote everything discovered; service-backed staging.
**Rationale:** Creativity happens naturally outside the framework. Maintained knowledge is an intentional choice; retain an explicit approval boundary for promotion as a proposed MVP safeguard, to be reviewed.

### D008 — Portability and deterministic validation (established)
**Decision:** Portable file-based contracts and reference skills; machine-readable schemas and reusable validation scripts in MVP. Use existing standards/libraries where practical.
**Alternatives:** Rely on an LLM alone or per-run generated scripts; mandatory APM or other packaged installation; central validation service.
**Rationale:** Consistent conformance checks protect maintained records and reduce repeated agent work. JSON Schema was originally proposed; D028 subsequently adopts Draft 2020-12 for the formal contract. Semantic truth and authorization cannot be validated by schema.

### D009 — Minimum conformance (established)
**Decision:** Base manifest, discoverable catalog and resolvable knowledge references. Internal or external sources allowed. Registry not required for standalone operation.
**Alternatives:** Require registry, bundled agents, custom tools, dedicated service or fixed docs layout in every base.
**Rationale:** Simple independently portable bases are valuable. Validate local references where deterministically verifiable; remote inaccessibility is a discovery outcome rather than evidence of false content.

### D010 — Feedback loop and MVP scope (established)
**Decision:** Consumers can identify potential gaps; bases may advertise their preferred feedback mechanism and recommended reporting conventions. Feedback is outside maintained discovery until curated/adopted; no feedback or staging service, automated submission or remediation required. Use Given/When/Then scenarios.
**Alternatives:** Build a centralized feedback queue; automatically treat issues as knowledge; omit any feedback capability.
**Rationale:** Existing maintenance mechanisms (e.g., GitHub Issues) suffice. Feedback must not poison grounding or self-assert authority. The consumer may prepare reports; any submission is explicit, authorized and subject to host permissions.

### D011 — Stable identity (established)
**Decision:** Independently generated immutable UUID with human-readable wording, separated appropriately; identity independent of location, classification and membership. No central registration.
**Alternatives:** Path-based ID; base-qualified slug as permanent identity; UUID only without readable name; central allocator.
**Rationale:** Mobility and references survive changes in organization or naming. Proposed interpretation: UUID is equality key; descriptor is non-authoritative and may evolve. Final formatting, collision handling, move-resolution and revision semantics remain to be tested.

### Subsequent architectural decisions

Behavioral decisions are traced to the authoritative [candidate MVP requirements and Gherkin scenarios](04-mvp-requirements.md) through requirement heading decision references and this review crosswalk. This is a navigation aid, not a second normative specification.

| Decision | Behavioral coverage |
|---|---|
| D012 | MVP-01: adopt embedded OKF and discover external unmanaged sources |
| D013 | MVP-01: catalog-only, embedded and mixed bases |
| D014 | MVP-04 and MVP-07: canonical identity reuse, identifier grammar and identity consistency |
| D015 | MVP-04, MVP-05 and MVP-07: membership versus redirects, relocation, per-base unit UUID uniqueness, mismatches and cycles |
| D016 | MVP-02 and MVP-06: scoped discovery, context resolution and access limitations |
| D017 | MVP-01, MVP-02, MVP-04 and MVP-07: local/external locators, registry-free resolution and identity checks |
| D018 | MVP-06 and MVP-07: whole-source and source-specific selectors, contextual limitations and permissive validation |
| D019 | MVP-02, MVP-06 and MVP-07: catalog-first discovery, canonical provenance and stale metadata limitations |
| D020 | MVP-06 and MVP-07: approved catalog minimum, optional base vocabulary, flexible attributes and strict core conformance |
| D021 | MVP-01, MVP-02, MVP-07 and MVP-08: OKF Markdown manifests and optional registries, identity, uniqueness and feedback advertisement |
| D022 | MVP-03, MVP-05, MVP-06 and MVP-07: adoption boundary, provenance/lifecycle signals, revision evidence and optional metadata |
| D023 | MVP-03 and MVP-07: distinct conformance layers, scoped diagnostics, read-only and versioned contracts |
| D024 | ENG-DOC-01: cross-cutting human-first engineering standard; human review, not a runtime scenario |
| D025 | MVP-01, MVP-06 and MVP-07: collective OKF Markdown catalog, collection guidance and cross-record integrity |
| D026 | MVP-02, MVP-06 and MVP-07: permitted knowledge scope, authorized hops, untrusted input and returned attribution/provenance |
| D027 | MVP-01, MVP-04–MVP-07: managed and unmanaged participation, separate unit and source identities, nested typed relationships, shared-source selection, and relocation |
| D028 | Public FAK specification, extension namespace and versioning; MVP-01/MVP-07. |
| D029 | Reference implementation technology and repository boundaries; no new behavioral requirement. |
| D030 | MVP-01/MVP-06/MVP-07: independent roles, strict core and flexible metadata. |
| D031 | License and contribution governance; no new behavioral requirement. |


- [D012 — Adopt Open Knowledge Format as the initial internal knowledge representation](decisions/d012-okf-adoption.md). The decision is maintained separately to preserve the original discovery baseline.
- [D013 — A knowledge base is a catalog-centered collection, not an OKF bundle](decisions/d013-catalog-centered-knowledge-base.md).
- [D014 — Stable identifiers and qualified addresses](decisions/d014-document-owned-identity.md) (descriptor.UUID convention and UUID-only immutability; D027 establishes separate source identity and unit-address grammar; resolution under review).
- [D015 — Distinguish canonical records, membership references and relocation redirects](decisions/d015-catalog-record-roles-and-relocation.md).
- [D016 — Distinguish discovery scope from dependency resolution scope](decisions/d016-discovery-and-resolution-scope.md).
- [D017 — Source locators and registry-free reference resolution](decisions/d017-source-locators-and-registry-free-resolution.md).
- [D018 — Permit source-specific human-readable context selectors](decisions/d018-permissive-context-selectors.md).
- [D019 — Catalog discovery and canonical knowledge/provenance ownership](decisions/d019-catalog-discovery-and-provenance-ownership.md).
- [D020 — Minimal universal contract and extensible metadata vocabulary](decisions/d020-minimal-core-and-extensible-vocabulary.md).
- [D021 — Minimal knowledge base manifest and optional registry contracts](decisions/d021-minimal-manifest-and-registry-contracts.md).
- [D022 — Reuse OKF provenance and lifecycle; defer additional policy machinery](decisions/d022-reuse-okf-provenance-and-lifecycle.md).
- [D023 — Layered deterministic validation and versioned contracts](decisions/d023-layered-validation-and-versioned-contracts.md).
- [D024 — Human-first source documentation and maintainability](decisions/d024-human-first-source-documentation.md) (cross-cutting engineering quality standard [ENG-DOC-01](engineering/source-documentation.md), not runtime behavior).
- [D025 — Prefer a collective per-record file-backed catalog](decisions/d025-file-backed-collective-catalog.md).
- [D026 — Consumer security responsibilities and returned provenance](decisions/d026-consumer-security-and-provenance.md).

- [D027 — Separate knowledge-unit and source identity; adopt ubiquitous language](decisions/d027-unit-source-identity-and-vocabulary.md) (MVP-01, MVP-04–MVP-07; identity, nested contracts and source selection).

## Architecture review findings

- The earlier qualified ID example (base:slug) would couple identity to a partition. D011 supersedes it as permanent unit identity; base-qualified paths may still assist locating units.
- Canonical uniqueness is an intended maintenance convention, not a guarantee enforced across every independent repository without a global registry.
- An immutable identifier alone does not resolve a moved unit. MVP needs an explicit manual procedure or minimal reference-resolution convention with tested behavior when references break.
- Registry metadata can be stale or overly broad. Scoping should not be mistaken for exhaustive discovery or authorization.
- A vocabulary can preserve extensibility without an enterprise policy engine; see D020 for optional base-advertised descriptive vocabularies and the separation of universal structure from contextual metadata interpretation.
- Future governance is deliberately deferred, but present access permissions, explicit adoption and separation of unreviewed inputs remain important safeguards.
- These original discovery decisions did not approve detailed schemas, grammar, language, CLI interfaces, agent packages or enforcement across hosts. D028–D031 record subsequent specification and technology decisions, without claiming implementation.

See the [architecture](03-architecture.md) and [roadmap](05-roadmap.md) for proposed realizations and remaining questions.

## FAK specification preparation decisions

- [D028 — FAK naming, public specification and versioning](decisions/d028-fak-specification-and-versioning.md).
- [D029 — Technology-independent contracts and reference tooling boundaries](decisions/d029-reference-tooling-and-repository-boundaries.md).
- [D030 — Conformance roles and necessary determinism](decisions/d030-conformance-roles-and-extension-boundaries.md).

- [D031 — Permissive licensing and community contributions](decisions/d031-licensing-and-contributions.md).

The preparation decisions do not publish the standard or initialize OpenSpec.
