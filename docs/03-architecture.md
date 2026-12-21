---
type: Architecture
title: "Foundational conceptual and logical architecture"
description: "Conceptual and logical architecture, responsibilities, lifecycle, scope and system boundaries."
x-formula-asset-id: conceptual-and-logical-architecture.6e2a626e-6c8a-4e95-a8a1-897d6bfbd2bc
status: draft
---

# Foundational conceptual and logical architecture

**Status:** Proposed architecture based on D001–D011, refined by [D012](decisions/d012-okf-adoption.md) and [D013](decisions/d013-catalog-centered-knowledge-base.md). Not an API specification or final serialization contract.

## Architectural forces

Balance low operational burden, human readability, focused discovery, portability, stable references, independent knowledge management and collaboration. Preserve room for heterogeneous sources and future automated governance without building their infrastructure. A useful implementation must be possible on an ordinary workstation with static artifacts, reference agent skills and reusable scripts.

[Representation Independence](01-foundations.md#representation-independence) distinguishes the framework's logical responsibilities from the formats and tools that realize them. OKF remains the selected internal document representation; preserving this boundary is not a requirement to build generic adapters or alternative internal formats in MVP.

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

| Concept | Responsibility | Important boundary |
|---|---|---|
| Framework | Defines interoperable concepts, contracts, workflows and validation | Not the owner of adopters' knowledge |
| Knowledge environment | Working context in which one or several bases are available | Concept only; no mandatory separate profile artifact in MVP |
| Registry | Lightweight discovery information about bases and their locations | Not a universal catalog, permission system or asset index |
| Knowledge base | Strategically bounded, catalog-centered collection of maintained knowledge | Independent identity and organization; neither a content store nor an OKF bundle is required |
| Base manifest | Identifies/describes base and locates its catalog; may advertise feedback | Does not itself grant access |
| Catalog | Discoverable records for embedded and external knowledge assets and references | Defines collection membership; not necessarily the canonical content store |
| OKF bundle | Optional representation of embedded knowledge documents | Neither the base nor its authoritative Formula catalog |
| Knowledge asset | Meaningful independently identified unit, potentially nested in larger context | Distinct from file, path, membership and revision |
| Canonical representation | Designated maintained source of an asset's content | Not automatically true or mandatory |
| Asset reference | Identifies/locates an asset maintained elsewhere | Does not create a new competing canonical asset or grant access |
| Contextual relationship | Makes surrounding or related knowledge locatable | No mandatory graph or exhaustive hierarchy |
| Metadata vocabulary | Defines attribute meanings and, where relevant, allowed values | Not a universal policy engine |
| Knowledge source / provider | Location/system and mechanism by which material is accessed | Separate from logical asset identity; no mandatory provider SDK |
| Feedback mechanism | External or local process advertised by maintainer for unreviewed reports | Not part of maintained grounding by default |

```mermaid
flowchart LR
    R["Registry (optional)"] -->|"describes / locates"| B["Knowledge base"]
    B --> M["Manifest"]
    M -->|"locates"| C["Catalog"]
    C -->|"describes or references"| A["Logical knowledge asset (UUID)"]
    C2["Another base's catalog"] -->|"references same identity"| A
    A -->|"represented by"| S["Canonical source and revision"]
    A -->|"context / related material"| P["Broader or related knowledge"]
    V["Metadata vocabulary"] -. "defines attributes" .-> C
    M -. "advertises" .-> F["Feedback mechanism"]
```

### Knowledge normalization and conceptual cardinalities

[KNP — Knowledge Normalization Principle](01-foundations.md#knp--knowledge-normalization-principle) borrows the reasoning of relational data modeling while remaining independent of storage technology. Normalize authoritative identities and relationships; deliberately retain collection-facing metadata where it supports focused discovery. The following conceptual ER view illustrates the separation of base, catalog record, logical asset and source representation. It is not a physical schema, table design, runtime or mandate for SQL.

```mermaid
erDiagram
    KNOWLEDGE_BASE ||--o{ CATALOG_RECORD : contains
    KNOWLEDGE_ASSET ||--o{ CATALOG_RECORD : represented_by
    KNOWLEDGE_ASSET o|--o{ KNOWLEDGE_ASSET : may_contain_units
    KNOWLEDGE_ASSET }o--o| SOURCE_REPRESENTATION : has_designated_direct_source
```

The base/asset UUID pair identifies a record; repeated asset UUIDs in distinct bases represent membership rather than competing canonical claims. A direct source representation may contain several independently identifiable units (already permitted for native external sources). Each asset has one designated canonical source mapping; a selected unit may instead resolve through a containing-source relationship, which is the **proposed** internal-subunit refinement under O01/O03. The optional containment cardinality is illustrative of that proposal, not an approved requirement for arbitrary nesting or a graph engine. The direct-source edge permits shared physical representations and zero direct sources for a selected unit that would resolve indirectly; it does not imply arbitrary competing canonical representations. Revision history is outside this diagram. Collection-specific metadata is deliberately not normalized into a single global title or description.

### Catalog-centered collection

See [D013](decisions/d013-catalog-centered-knowledge-base.md) for the rationale. A base retains its identity, manifest and catalog even when all canonical content is external. A base with embedded content uses OKF and includes catalog records or references for its maintained assets. Internal and external sources participate through the same logical discovery contract. An optional cataloged OKF home document may describe the collection for human and agent readers; it does not replace the manifest or catalog. No bundle is necessary for a catalog-only base. [D025](decisions/d025-file-backed-collective-catalog.md) prefers a directory of individual YAML records as the initial file-backed catalog, collectively authoritative without a second maintained master list. Bundle location and exact serialization remain subject to feasibility.

### Identity, context and mobility

[D014](decisions/d014-document-owned-identity.md) establishes a single Formula asset identity at intentional adoption, maintained by the canonical catalog record. Embedded OKF documents persist the same identity in the provisional `x-formula-asset-id` frontmatter extension; external sources need not be modified. Other catalog records reuse the asset identity. Relocation and reference resolution remain open.

Use an independently generated immutable UUID as the logical equality key. A readable descriptor accompanies it (illustrative syntax: principle-of-intellectual-elevation.550e8400-e29b-41d4-a716-446655440000). D014 records the descriptor.UUID convention: the UUID is immutable, and the human-readable descriptor may evolve. The grammar is adopted in D014; descriptor update and reporting details remain open. Renaming should not change equality; moving or revising an asset does not inherently create a new identity. A substantively distinct knowledge asset may need a new identifier, with relationships or supersession where appropriate; the exact criteria are open.

A quotation may be part of a paragraph, chapter, book and collection. The surrounding text may be needed for correct interpretation. Do not require a separate entry for every nested unit: catalog those meaningful to the intended use. [D018](decisions/d018-permissive-context-selectors.md) adopts whole-source references and optional human-readable, source-specific contextual selectors (heading, fragment, page, chapter, line range, etc.). Do not require a universal selector grammar or parser. An embedded OKF concept is the default internal unit; external subunits may have their own asset IDs. Independently identified nested internal assets, multiple-source composition and relationship vocabularies remain design questions.

A qualified address may identify the base/catalog to consult and the asset within it; this is distinct from the asset's UUID identity. A registry may support base discovery and location, but standalone use must remain possible. See D014 for adopted typed segments `base.<id>/asset.<id>` with optional `registry.<id>/` qualification; resolution remains open.

A move must update or preserve resolvable references. UUID alone is insufficient. [D015](decisions/d015-catalog-record-roles-and-relocation.md) adopts a declarative redirect role to preserve an old canonical catalog address on cross-base relocation. If the former base intentionally retains membership, its old canonical record becomes a reference instead of a redirect. Same-base source moves may require only a locator update. No promised universal resolver or migration utility. A move with unknown/unreachable referencing bases cannot guarantee all external references have been repaired.

### Shared references

For instance, an asset describing PIE could be canonically maintained in one personal collection while software engineering and AI research catalogs reference it. Do not copy the canonical text into independent maintained versions just to represent membership. Legitimate derived caches/publications may exist later if traceable.

A canonical record maintains the authoritative mapping, a membership reference intentionally includes that asset in another base, and a relocation redirect forwards an old canonical address without implying ongoing membership. Under D015, a base contains at most one record per asset UUID across all roles; the base UUID and asset UUID identify the record independently of descriptor or file location. Distinct bases may include the same asset. A reference should resolve to the intended canonical logical asset; report ambiguous or circular resolution rather than select a competing record. Canonical metadata and location remain owned by the maintainer. D019 permits collection-specific catalog titles, descriptions and optional annotations for canonical records and membership references; they need not match source wording and cannot override source content or provenance. Conflicting claims to canonical identity must be reported rather than silently merged.

## Proposed artifact boundaries

The following is deliberately illustrative. The names and field shapes are not schemas.

```text
IndependentKnowledgeBase/
  knowledge.yml
  catalog/
    some-entry.yml
  docs/                 # optional embedded OKF knowledge; sources may be external
  _staging/             # optional candidate work area, excluded from maintained discovery

WorkingEnvironment/
  registry.yml          # optional; alternatively access a single base directly
```

Framework repository: specification documentation, versioned schemas, reference skills, examples, validation scripts/tests and OpenSpec artifacts when implemented. It need not contain production knowledge. A base need not duplicate these framework artifacts.

### Minimal contract questions

Design the following separately, keeping fields minimal:

- **Optional registry and entry:** [D021](decisions/d021-minimal-manifest-and-registry-contracts.md) establishes registry ID, title and collection of entries; each entry reuses a unique base UUID and includes its title, concise discovery description and manifest locator. Optional grouping metadata is descriptive.
- **Manifest:** D021 requires base identity, title, concise description and catalog locator/declaration; optional home document, vocabulary, feedback advertisement, ownership/attribution and extensible metadata.
- **Catalog record:** stable logical asset identity, readable title/descriptor, relevant discovery description, canonical source or reference target, and sufficient context to identify the intended knowledge. [D019](decisions/d019-catalog-discovery-and-provenance-ownership.md) establishes catalog-first discovery; embedded OKF remains authoritative for its own content and associated provenance, while externally maintained material retains its native source representation and available provenance; no OKF document is required for external knowledge. Discovery projections of document-owned metadata do not replace canonical values. Catalog-specific membership/adoption information remains distinct; exact metadata ownership and reconciliation rules await design.
- **Attributes:** [D020](decisions/d020-minimal-core-and-extensible-vocabulary.md) adopts a minimal required universal core and optional extensible metadata. A base may advertise a vocabulary clarifying meanings and recommended value conventions; unfamiliar domain attributes alone do not invalidate core conformance or acquire universal meaning/authority. D020 establishes the approved role-specific catalog minimum; vocabulary representation and exact schema remain open.
- **Base locator and source/context:** [D017](decisions/d017-source-locators-and-registry-free-resolution.md) distinguishes locating a base manifest (known context, registry or optional direct location) from locating a canonical representation (portable base-relative path for embedded knowledge; suitable external locator otherwise). Verify requested base and asset identities. Exact relative anchors, locator serialization and supported forms remain open; sufficient context and revision information are still needed.

Exact required fields, namespaces, extension handling, schema version compatibility, selector field serialization and data serialization remain open. YAML/Markdown and JSON Schema are candidate initial technologies, not mandatory universal storage formats.

## Discovery and consumption

```mermaid
flowchart TD
    G["Objective and explicit scope"] --> R{"Registry needed?"}
    R -->|"yes"| S["Inspect registry metadata; select relevant bases"]
    R -->|"no"| B["Use designated base(s)"]
    S --> B
    B --> C["Inspect catalogs; select candidate assets"]
    C --> A["Retrieve permitted canonical sources and context"]
    A --> E["Evaluate relevance, provenance, revision and applicability"]
    E --> O["Ground response / action proposal; report uncertainty"]
    E -. "potential gap" .-> F["Prepare feedback"]
```

Scoping is deliberately goal-oriented. [D016](decisions/d016-discovery-and-resolution-scope.md) distinguishes discovery scope (bases to search for relevant assets) from resolution scope (targeted retrieval of relevant canonical, reference, redirect and contextual dependencies). Resolving a dependency outside the selected bases does not automatically expand ordinary discovery to that base or unrelated knowledge. Registry selection and references convey relevance, not authorization. Respect explicit exclusions and existing access permissions; distinguish excluded sources from inaccessible records and disclose missing context. Registry hints may be insufficient; ask for or recommend expansion if an objective cannot be satisfied within it. Cite/refer to obtained evidence and disclose if only a catalog, excerpt, stale representation or inaccessible source was observed. Missing records, incomplete discovery, inaccessible content, uncertain currency and evidenced contradictions are distinct outcomes, not proof that no knowledge exists.

## Consumer security boundary

[D026](decisions/d026-consumer-security-and-provenance.md) defines permitted knowledge scope separately from discovery and targeted resolution. Client/operator policy may explicitly allow individual bases and locations or opt into membership of a trusted registry subject to destination restrictions. All applicable retrieval hops must be authorized before access, including fallbacks; identity is verified afterward and does not establish authenticity. Every returned asset/excerpt retains available attribution and source provenance, with unknown authorship explicitly identified and source evidence distinguished from synthesis. Static contracts and validation do not provide access enforcement, factual trust or prompt-injection immunity. Treat retrieved data as untrusted even when access is permitted. Future transports, including MCP, must implement appropriate controls at their execution boundaries before claiming security; no authorization service or governance engine is part of MVP.

## Lifecycle and control boundaries

[D022](decisions/d022-reuse-okf-provenance-and-lifecycle.md) reuses OKF's native optional provenance, review, status, freshness and replacement semantics; catalog adoption remains a separate intentional workflow. Externally maintained knowledge may retain native source evidence or optional catalog-side observations without an OKF surrogate. Preserve available revision evidence separately from the immutable logical asset ID. Base-advertised vocabulary may document additional contextual meanings without a universal governance engine. W3C PROV is an architectural reference, not a required schema or runtime.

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

Optional manifest advertisement: a location/channel and plain-language submission guidance (e.g., existing repository issues, email, local notes). Recommended report contains objective, base and asset IDs if known, category of concern, evidence, revision/access limitations and suggested improvement if supported. Reporting is not remediation or truth establishment. No feedback item enters maintained discovery solely because it is associated with a base. Existing feedback mechanisms are preferable to building a service.

## Validation

[D023](decisions/d023-layered-validation-and-versioned-contracts.md) establishes separate native OKF conformance, Formula structural validation and scoped referential integrity, with human/agent semantic evaluation outside deterministic conformance. Reuse upstream tools and prefer JSON Schema for declarative core validation, subject to feasibility. Use read-only reusable checks, human/machine-readable diagnostics and distinct passed, failed, unverified and not-applicable outcomes. Preserve explicit Formula contract version at the base manifest/independent registry boundary, with OKF version distinct; exact version and compatibility syntax await specification. Cross-base validation is scoped, not a global completeness guarantee.

Validation does not establish factual accuracy, correct authority, trustworthiness, permissions or semantic coherence. A conforming record may still be false or malicious. Human/agent curation plus actual access controls are essential. Runtime integrations, hooks and CI are optional future consumers of the validation mechanism.

## Deployment and independence

A single-base repository plus local tools is a valid deployment. Multiple separately maintained bases can be discovered through optional registry metadata. Separate repositories or deployments can provide stronger operational isolation when their actual access settings enforce it. Metadata labels, scoped discovery and gitignored staging are not isolation guarantees. Tool providers use existing credentials and permissions; no required identity service, network service, packaged agent distribution or infrastructure component is introduced.

## Future extension seams

Stable identity, source references, schema versioning, metadata vocabulary, contextual relationships and provider-neutral workflows leave room for richer indexing, publication, MCP, storage adapters, collaboration and governance. Do not design unused exhaustive fields, interfaces or abstract factories now. See [roadmap](05-roadmap.md) for triggers and open decisions.
