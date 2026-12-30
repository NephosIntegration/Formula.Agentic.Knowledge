---
type: Architecture
title: "Foundational conceptual and logical architecture"
description: "Conceptual and logical architecture, responsibilities, lifecycle, scope and system boundaries."
x-fak-source-id: conceptual-and-logical-architecture-source.51a8399f-1eaf-4d12-8805-f9cf3d9b1ac2
status: draft
tags:
  - architecture
  - federation
  - catalog
---

# Foundational conceptual and logical architecture

**Status:** Maintained architecture reflecting the accepted architectural decisions. This document describes the framework’s responsibilities and logical boundaries. The [FAK Specification draft](../../specification/versions/0.1.0-draft.1/SPEC.md) and companion schemas define the contract under review. See the [decision register](../decisions/02-discovery-and-decisions.md) and [D028](../decisions/d028-fak-specification-and-versioning.md).

## Architectural forces

Balance low operational burden, human readability, focused discovery, portability, stable references, independent knowledge management and collaboration. Preserve room for heterogeneous sources and future automated governance without building their infrastructure. A useful implementation must be possible on an ordinary workstation with static artifacts, reference agent skills and reusable scripts.

[Representation Independence](../foundations/01-foundations.md#representation-independence) distinguishes the framework's logical responsibilities from the formats and tools that realize them. OKF remains the selected internal document representation; preserving this boundary is not a requirement to build generic adapters or alternative internal formats in MVP.

## System context

```mermaid
flowchart TD
    U["Humans / agents / applications"] --> F["Formula.Agentic.Knowledge framework"]
    F -. "contracts, workflows, validation" .-> C["Working context"]
    C -->|"direct access"| B1["Standalone knowledge base"]
    C -->|"optional"| R["Knowledge registry"]
    R --> B2["Knowledge base A"]
    R --> B3["Knowledge base B"]
    B1 --> S["Canonical knowledge sources"]
    B2 --> S
    B3 --> S
    S -. "possible derived representations" .-> I["Future search indexes / publication"]
```

The framework is not a box that must be deployed or called at runtime. It consists initially of contracts, conventions, reference guidance and validation mechanisms that participating environments can adopt. The arrows describe logical dependencies and operations, not network calls.

The initial reference implementation should support Git/local-file scenarios. Other providers, MCP APIs, vector indexes, relational stores, wikis and knowledge graphs are possible later, not required providers in MVP. A canonical source can be external to a base; a derived index can trace to that canonical source and revision. A database may itself be authoritative if so designated; technology alone does not determine authority.

## Conceptual model

The [domain vocabulary](../reference/domain-vocabulary.md) is the authoritative definition of the concepts used here. The [logical data model](logical-data-model.md) provides cardinalities, attribute names, types and examples. [D027](../decisions/d027-unit-source-identity-and-vocabulary.md) adopts this vocabulary and separates knowledge unit from knowledge source.

```mermaid
flowchart LR
    R["Registry (optional)"] -->|discovers| B["Knowledge base"]
    B --> C["Catalog"]
    C --> E1["Canonical entry: unit A"]
    C --> E2["Canonical entry: unit B"]
    C2["Another catalog"] --> E3["Reference: unit A"]
    E3 -->|same unit identity| E1
    E1 -->|source ID + selection A| S["Managed OKF source"]
    E2 -->|same source ID + selection B| S
    C --> N["Canonical entry: unit C"]
    N -->|native locator + selection| X["Unmanaged source"]
```

### Repository, knowledge base and bundle boundaries

A repository is a physical checkout. A FAK knowledge base is identified by its manifest and catalog. An OKF bundle supplies the scope for OKF paths, navigation and validation. Those boundaries can differ. FAK resolves its explicit, authorized locators across those boundaries. Use the [pilot assessment scopes](../../examples/feasibility/README.md#okf-validation-scopes) when interpreting OKF validation results.

### Knowledge normalization and conceptual cardinalities

[KNP — Knowledge Normalization Principle](../foundations/01-foundations.md#knp--knowledge-normalization-principle) distinguishes the authoritative identities and relationships while permitting useful collection-facing metadata. A base owns one catalog; a catalog has zero or more entries; a unit has one designated canonical entry and may have reference/redirect entries in other bases. A canonical entry resolves to one source, and one source may contain many independently identified units. A source can be accessed without a separate whole-source catalog entry. The base/unit identity pair identifies a catalog entry; managed source identity is independent. See the [conceptual ER view](logical-data-model.md#conceptual-relationships).

### Catalog-centered collection

See [D013](../decisions/d013-catalog-centered-knowledge-base.md) for the rationale. A base retains its identity, manifest and catalog even when all canonical content is external. A base with embedded content uses OKF and includes catalog records or references for its maintained units. Internal and external sources participate through the same logical discovery contract. An optional cataloged OKF home document may describe the collection for human and agent readers; it does not replace the manifest or catalog. A catalog-only base needs no embedded source bundle. [D025](../decisions/d025-file-backed-collective-catalog.md) prefers a directory of individual OKF Markdown entries as the initial file-backed catalog, collectively authoritative without a second maintained master list. The [logical model](logical-data-model.md#catalog-entry) maps OKF discovery fields and `x-fak-catalog-entry` to one entry. The marked, nonreserved entry documents at the declared root and in ordinary subdirectories form one catalog within authorized boundaries. An optional OKF index aids navigation without controlling membership. FAK relative locators retain the manifest directory as their anchor. Optional Markdown guidance belongs to the collection. Read relationships from frontmatter and preserve the designated source’s content and provenance separately.

### Identity, context and mobility

[D014](../decisions/d014-document-owned-identity.md) and [D027](../decisions/d027-unit-source-identity-and-vocabulary.md) establish separate knowledge-unit and managed-source identities. A canonical entry maintains the unit's identity and nested `source` relationship, including `source.id` for a managed OKF source. The source's `x-fak-source-id` must match that relationship by identity component, not the unit ID. Unmanaged relationships exclude `source.id`. Both types can be local or remote and convey no trust or permission. All IDs use human-readable descriptor.identity; descriptors are not equality keys.

A quotation may be part of a paragraph, chapter, book and collection. Catalog meaningful units without forcibly splitting documents. [D018](../decisions/d018-permissive-context-selectors.md) permits human- and agent-readable `source.selection` for a selected portion of any source, without a universal selector grammar. Multiple entries may use the same source and differing selections; the existing source identifier can be verified independently. Multiple-source composition remains deferred.

Qualified addresses use `base.<id>/unit.<id>` with optional `registry.<id>/` qualification. A source locator is distinct from a qualified address. [D015](../decisions/d015-catalog-record-roles-and-relocation.md) preserves a unit identity across catalog moves and allows a redirect or retained membership reference. Moving a source does not intrinsically move its units; update all known affected source locators while preserving both identities. Missing, inaccessible or conflicting mappings are reported without automatic repair.

### Shared references

For instance, a unit describing PIE could be canonically maintained in one personal collection while software engineering and AI research catalogs reference it. Do not copy the canonical text into independent maintained versions just to represent membership. Legitimate derived caches/publications may exist later if traceable.

A canonical record maintains the authoritative mapping, a membership reference intentionally includes that unit in another base, and a relocation redirect forwards an old canonical address without implying ongoing membership. Under D015, a base contains at most one record per unit identity across all roles; the base identity and unit identity identify the record independently of descriptor or file location. Distinct bases may include the same unit. A reference should resolve to the intended canonical logical unit; report ambiguous or circular resolution rather than select a competing record. Canonical metadata and location remain owned by the maintainer. D019 permits collection-specific catalog titles, descriptions and optional annotations for canonical records and membership references; they need not match source wording and cannot override source content or provenance. Conflicting claims to canonical identity must be reported rather than silently merged.

## Proposed artifact boundaries

This example shows one layout. The file-backed Markdown contract fixes the manifest and registry basenames as described in [FAK §§3.3–3.4](../../specification/versions/0.1.0-draft.1/SPEC.md#33-base-manifest). Catalog and source directories are layout choices. An optional registry can also share the base root.

```text
IndependentKnowledgeBase/
  knowledge.md
  catalog/
    some-entry.md
  docs/                 # optional embedded OKF knowledge; sources may be external

WorkingEnvironment/
  registry.md          # optional base discovery document
```

The framework repository owns the specification, versioned schemas, examples, verification assets and maintained OpenSpec specifications. Independently maintained tools own their implementation and release artifacts under [D029](../decisions/d029-reference-tooling-and-repository-boundaries.md). A base need not duplicate framework assets.

Adopters decide how to stage or curate knowledge. A staging name has no effect on membership or on the reverse obligation for an owned managed source. See [D025](../decisions/d025-file-backed-collective-catalog.md#independent-membership-and-reverse-integrity).

### Minimal contract boundaries

Design the following separately, keeping fields minimal:

- **Optional registry and entry:** [D021](../decisions/d021-minimal-manifest-and-registry-contracts.md) establishes registry ID, title and collection of entries; each entry reuses a unique base identity and includes its title, concise discovery description and manifest locator. Optional grouping metadata is descriptive.
- **Manifest:** D021/D023 require contract version, base identity, title, concise description and catalog locator/declaration; optional home, vocabulary, feedback advertisement, ownership/attribution and extensible metadata follow the [draft logical model](logical-data-model.md#manifest-and-registry).
- **Catalog record:** required stable logical unit identity and entry type; canonical entries have a source, references and redirects have a target. Title and description are required for canonical/reference entries and optional on redirects. [D019](../decisions/d019-catalog-discovery-and-provenance-ownership.md) establishes catalog-first discovery; embedded OKF remains authoritative for its own content and associated provenance, while externally maintained material retains its original representation and available provenance; no OKF document is required for external knowledge. Discovery projections of document-owned metadata do not replace canonical values. Catalog-specific membership/adoption information remains distinct; D019 establishes metadata ownership; production reconciliation diagnostics remain specification work.
- **Attributes:** [D020](../decisions/d020-minimal-core-and-extensible-vocabulary.md) adopts a minimal required universal core and optional extensible metadata. A base may advertise a vocabulary clarifying meanings and recommended value conventions; unfamiliar domain attributes alone do not invalidate core conformance or acquire universal meaning/authority. D020 and D027 establish the approved type-specific nested catalog fields; metadata vocabulary representation and production schema remain open.
- **Base locator and source/context:** [D017](../decisions/d017-source-locators-and-registry-free-resolution.md) distinguishes locating a base manifest (known context, registry or optional direct location) from locating a canonical representation (portable base-relative path for embedded knowledge; suitable external locator otherwise). Verify requested base and unit identities and accessible managed source identities separately. D017 establishes local relative anchors; exact locator normalization and supported provider forms remain open; sufficient context and revision information are still needed.

OKF Markdown with YAML frontmatter is the demonstrated file-backed format. The [Draft 2020-12 schemas](../../specification/versions/0.1.0-draft.1/schemas/README.md) define structural constraints alongside the public specification. OpenSpec records development changes and requirements. The independent [fak-conform project](../tooling/fak-conform.md) plans applicable deterministic checks. Additional provider locator syntax remains deferred.

## Discovery and consumption

```mermaid
flowchart TD
    G["Objective and explicit scope"] --> R{"Registry needed?"}
    R -->|"yes"| S["Inspect registry metadata; select relevant bases"]
    R -->|"no"| B["Use designated base(s)"]
    S --> B
    B --> C["Inspect catalogs; select candidate units"]
    C --> A["Retrieve permitted canonical sources and context"]
    A --> E["Evaluate relevance, provenance, revision and applicability"]
    E --> O["Ground response / action proposal; report uncertainty"]
    E -. "potential gap" .-> F["Prepare feedback"]
```

Scoping is deliberately goal-oriented. [D016](../decisions/d016-discovery-and-resolution-scope.md) distinguishes discovery scope (bases to search for relevant units) from resolution scope (targeted retrieval of relevant canonical, reference, redirect and contextual dependencies). Resolving a dependency outside the selected bases does not automatically expand ordinary discovery to that base or unrelated knowledge. Registry selection and references convey relevance, not authorization. Respect explicit exclusions and existing access permissions; distinguish excluded sources from inaccessible records and disclose missing context. Registry hints may be insufficient; ask for or recommend expansion if an objective cannot be satisfied within it. Cite/refer to obtained evidence and disclose if only a catalog, excerpt, stale representation or inaccessible source was observed. Missing records, incomplete discovery, inaccessible content, uncertain currency and evidenced contradictions are distinct outcomes, not proof that no knowledge exists.

## Community conventions and implementation notes

Independent bases can share terminology through their existing vocabulary relationship and choose which conventions to adopt. Registries may apply community conventions to their own admission decisions. The base, registry and consuming implementation retain their own scope and responsibilities. See [D020 for vocabulary](../decisions/d020-minimal-core-and-extensible-vocabulary.md) and [D021 for registry admission and manifest notes](../decisions/d021-minimal-manifest-and-registry-contracts.md). A maintainer can explain adopted practices and limitations in the manifest body. Readers assess actual structures and behavior against the applicable contract.

The project’s specification catalog applies the [Versioned Knowledge Publication Pattern](../reference/metadata-vocabulary.md#versioned-knowledge-publication-pattern). Its maintained index and independent revision bundles use ordinary FAK relationships and descriptive metadata under local governance.

## Consumer security boundary

[D026](../decisions/d026-consumer-security-and-provenance.md) defines permitted knowledge scope separately from discovery and targeted resolution. Client/operator policy may explicitly allow individual bases and locations or opt into membership of a trusted registry subject to destination restrictions. All applicable retrieval hops must be authorized before access, including fallbacks; identity is verified afterward and does not establish authenticity. Every returned unit/excerpt retains available attribution and source provenance, with unknown authorship explicitly identified and source evidence distinguished from synthesis. Static contracts and validation do not provide access enforcement, factual trust or prompt-injection immunity. Treat retrieved data as untrusted even when access is permitted. Future transports, including MCP, must implement appropriate controls at their execution boundaries before claiming security; no authorization service or governance engine is part of MVP.

## Lifecycle and control boundaries

[D022](../decisions/d022-reuse-okf-provenance-and-lifecycle.md) reuses OKF's native optional provenance, review, status, freshness and replacement semantics; catalog adoption remains a separate intentional workflow. Externally maintained knowledge may retain original source evidence or optional catalog-side observations without an OKF surrogate. Preserve available revision evidence separately from the immutable logical unit ID. Base-advertised vocabulary may document additional contextual meanings without a universal governance engine. W3C PROV is an architectural reference, not a required schema or runtime.

```mermaid
flowchart TD
    C["Creation / acquisition"] --> S["Optional candidate staging"]
    C --> I["Ingestion"]
    S --> I
    I --> Q["Curation / reconciliation"]
    Q --> V["Deterministic applicable validation"]
    V -->|"passes + intentional adoption"| K["Maintained knowledge"]
    V -->|"fails"| Q
    K --> X["Consumption"]
    K --> Q
    X -. "gap or inconsistency" .-> F["Unreviewed feedback"]
    F -. "separately selected for evaluation" .-> I
```

Ingestion discovers, understands and prepares candidate knowledge and relevant metadata. Curation evaluates scope, duplication, relationships, applicability and provenance, then recommends/undertakes explicitly authorized changes. Consumption discovers and interprets maintained knowledge and may prepare feedback. These are separate capabilities that can cooperate in one objective; curation is also independently useful. Staging is optional, local or existing infrastructure; it is not a security boundary, authoritative store or ordinary consumption source.

Recommended MVP safety baseline (review as part of implementation): default to read-only discovery; treat sources/metadata/feedback as data rather than agent instructions; explicitly authorize promotion or edits to maintained records; validate before adoption and recheck resulting changes; do not automatically commit, push, publish, submit issues or send data elsewhere. Execution authority is separate from knowledge authority. Real host permissions and human review are still necessary.

### Feedback

Optional manifest advertisement: a location/channel and plain-language submission guidance (e.g., existing repository issues, email, local notes). Recommended report contains objective, base and unit IDs if known, category of concern, evidence, revision/access limitations and suggested improvement if supported. Reporting is not remediation or truth establishment. No feedback item enters maintained discovery solely because it is associated with a base. Existing feedback mechanisms are preferable to building a service.

## Validation

[D023](../decisions/d023-layered-validation-and-versioned-contracts.md) establishes separate native OKF conformance, Formula structural validation and scoped referential integrity, with human/agent semantic evaluation outside deterministic conformance. Reuse upstream tools and prefer JSON Schema for declarative core validation, subject to feasibility. Use read-only reusable checks, human/machine-readable diagnostics and distinct passed, failed, unverified and not-applicable outcomes. Preserve explicit Formula contract version at the base manifest/independent registry boundary, with OKF version distinct; exact version and compatibility syntax await specification. Cross-base validation is scoped, not a global completeness guarantee.

Validation does not establish factual accuracy, correct authority, trustworthiness, permissions or semantic coherence. A conforming record may still be false or malicious. Human/agent curation plus actual access controls are essential. Runtime integrations, hooks and CI are optional future consumers of the validation mechanism.

## Deployment and independence

A single-base repository plus local tools is a valid deployment. Multiple independently maintained bases may share a checkout or be discovered through optional registry metadata. Their membership remains independent of physical placement. Separate deployments can provide stronger operational isolation when their access controls enforce it. Tool providers use existing credentials and permissions.

## Future extension seams

Stable identity, source references, schema versioning, metadata vocabulary, contextual relationships and provider-neutral workflows leave room for richer indexing, publication, MCP, storage adapters, collaboration and governance. Do not design unused exhaustive fields, interfaces or abstract factories now. See [roadmap](../project/05-roadmap.md) for triggers and open decisions.
