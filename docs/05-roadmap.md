---
type: Roadmap
title: "Implementation preparation, deferred possibilities and risks"
description: "Architecture review sequence, open questions, deferred possibilities and implementation preparation."
x-formula-asset-id: implementation-roadmap.7f4c0403-087f-43f2-a24e-61a0b9d5d7f8
status: draft
---

# Implementation preparation, deferred possibilities and risks

**Status:** Proposed roadmap maintained in the project repository; the current baseline is architecture plus initial declarative feasibility artifacts; no executable framework is implemented.

## Progression

| Phase | Deliverable | Exit checkpoint |
|---|---|---|
| 0 — Discovery synthesis | This Markdown baseline, principles and decision register | Founder reviews and accepts the conceptual direction |
| 1 — Contract feasibility | Small examples and design exercises, no production service | Verify the simplest contracts support standalone, sharing, movement, scoping and validation |
| 2 — Specification | OpenSpec proposal(s), design, behavioral specs and tasks | Review requirements, MVP boundaries and acceptance criteria |
| 3 — Standalone foundation | Schemas, shared validation, examples and core reference workflows | Demonstrate standalone conformance and adoption/consumption |
| 4 — Federation and shared references | Optional registry, scoped discovery, cross-base references and documented manual move | Demonstrate federation, canonical reuse and scoped failure handling |
| 5 — Evaluation | Repeatable validation tests and human/agent behavioral evaluations | Review actual results, risks, gaps and justified next steps |

The ordering is a proposal, not a sprint plan. Some contract feasibility tests may reveal that federation and identity/reference mechanics must be designed together earlier; don't postpone defining their requirements while implementing standalone files.

## Next architectural increment — OKF adoption and knowledge interoperability

The architectural direction is recorded in [D012](decisions/d012-okf-adoption.md) and [D013](decisions/d013-catalog-centered-knowledge-base.md). This increment refines the existing baseline; it does not restart discovery or authorize all proposed designs.

| Step | Deliverable | Review boundary |
|---|---|---|
| Representation scope | D012: internal OKF representation, external references retained, incremental dogfooding | Confirm boundaries and reuse strategy |
| Bundle and discovery model | D013: catalog-centered base; optional embedded OKF and home document; all maintained assets cataloged | Verify catalog-only, embedded and mixed examples; refine native OKF index integration without duplicate membership |
| Identity and mobility | D014: shared asset identity, canonical catalog mapping and provisional OKF extension; resolve O01–O03 and O07 as relevant, including feasibility of the adopted identifier/address grammar, upstream alignment and D015's declarative redirects | Preserve identity independently of base/bundle and distinguish relocation from replacement |
| Provenance, vocabulary and lifecycle | D019: catalog-first discovery, canonical content/provenance; D020: minimal required core and optional base vocabularies; D022: reuse native OKF provenance/lifecycle, use PROV as architectural reference and defer richer machinery; refine O05, O07, O08 and O13 | Minimal descriptive contract; no mandatory Semantic Web stack or governance engine |
| Conformance and portability | D023: separate native OKF, Formula schema and integrity layers; explicit versioned contracts; refine O06, O09–O12 as needed | Reuse tooling where appropriate; validate structure separately from trust and behavior |
| Feasibility and adoption | [First project knowledge base pilot](validation/dogfood-pilot.md): two existing concepts in the preferred per-record collective catalog (D025), native OKF checks and independent identity assertions; [Federation and relocation pilot](validation/federation-pilot.md): 12 fixture checks passed; founder-approved per-base asset UUID uniqueness recorded in D015 and candidate Gherkin scenarios; [project documentation adoption](validation/project-adoption.md): expanded the catalog to 21 project concepts while preserving native operational documents | Review evidence and remaining contract questions before implementation; prepare OpenSpec changes when ready |

The initial decision does not prescribe a bundle location, extension names, implementation language or dependency installation. Do not migrate operational project files simply to make them OKF concepts. Keep proposals and acceptance criteria distinct from demonstrated results.

## Open decision register and architecture readiness triage (2026-12-20)

Following the [federation pilot](validation/federation-pilot.md), [project documentation adoption](validation/project-adoption.md) and Representation Independence review, most of the original questions now have accepted or working architectural boundaries. A passed fixture is evidence for that exercise, not proof of the entire applicable requirement.

| ID / question | Current disposition | Remaining work / owner |
|---|---|---|
| O01 — UUID encoding, readable descriptor, equality and revision semantics | Architecture established | D014 fixes readable descriptor.UUID syntax, UUID equality and identity independent of revisions/placement. OpenSpec contract design: generation default, lexical tests and descriptor diagnostics. Upstream ID alignment is not a gate. |
| O02 — Canonical reference syntax and resolution after a move | Architecture established | D014–D017 and D026 establish addresses, roles, per-base uniqueness, targeted scope, lookup priority, authorized fallback, conflict and chain integrity. Specify exact mechanisms and exercise no-fetch/identity scenarios in OpenSpec. |
| O03 — Minimum contextual representation | Focused review reopened | D018 permits source-specific selectors and previously deferred independent embedded subunit IDs. Founder identified a conflict between blanket document-ID equality and multiple independently identified units within one embedded document. Resolve the identity/representation boundary before architecture freeze; defer universal selector tooling. |
| O04 — Base/registry identity and discovery location | Architecture established | D017/D021 and D026 establish identity, local anchors, registry membership and permission boundary. Specify concrete locator syntax, authorization mechanisms and tests in OpenSpec. Defer broad remote/provider adapters. |
| O05 — Core metadata and vocabulary | Ready for contract specification | D020/D021 establish required responsibilities, optional vocabulary and flexible attributes. Define YAML shapes, field types and extension handling in the first OpenSpec change. No mandatory classification vocabulary. |
| O06 — Schema versioning and conformance | Ready for contract specification | D023 establishes distinct native/structural/integrity checks and independent contract versioning. Specify version field/value and inheritance, safe parsing, JSON Schema dialect and pinned upstream tool compatibility before coding; no migration system. |
| O07 — Canonical versus membership metadata | Architecture established | D019/D020 allow collection-tailored titles and descriptions; known literal projections may be reconciled, source evidence remains distinct, differing summaries alone are not violations. Specify optional attribute conventions in OpenSpec. |
| O08 — Provenance and revision | Architecture established | D022 uses optional OKF/native provenance plus available source revision evidence. Specify preservation/reporting examples in relevant OpenSpec changes; defer richer lineage, digest automation and provenance graphs. |
| O09 — Approval and staging boundary | Architecture established; workflow specification later | D007, MVP-03 and D023 require intentional authorized adoption and validation separated from staging and status. Specify candidate/promotion procedure and failure handling before implementing ingestion/curation workflows; no staging service. |
| O10 — Deterministic validator form and runtime | Ready for implementation design | D023 specifies validation layers and result semantics. Choose runtime, libraries, CLI/invocation and exit/report behavior in the first OpenSpec change; pilot Python is evidence, not a runtime commitment. |
| O11 — Portable agent workflow format | Architecture established; workflow specification later | D008 and MVP-03/MVP-06 favor portable guidance; specify and evaluate local reference workflows in a later MVP change. Defer mandatory packaging, provider enforcement and distribution. |
| O12 — Feedback advertisement and report format | Architecture established; workflow specification later | D010, D021 and MVP-08 define optional feedback advertisement, evidence report and non-authoritative feedback. Specify minimal advert shape with manifest schema and report examples with consumption; defer automated issue writing or feedback service. |
| O13 — Authority and governance semantics | Architecture established; governance mechanics deferred | D016, D020 and D022 preserve optional authority/maturity descriptions and distinguish scope, permissions and operational authority. Validate structural metadata and contextual interpretation only; no policy engine, scoring or hierarchy. |

**Gate before implementation planning:** O02/O04 and O07 are architecturally established. Revisit O01/O03 narrowly for the founder's independently cataloged embedded subunit concern below, then review the architecture against MVP-01–MVP-08. The first OpenSpec change should specify a minimal standalone file-based contract, schemas, identity grammar, and deterministic validation (including D015 uniqueness and intentionally unsupported/unverified checks). Define federation contracts sufficiently to avoid closing off later shared-reference behavior; implement the federation resolver only in a justified incremental change. Do not preselect a production language, install tooling, or implement workflows merely to complete this review. O09/O11/O12 workflow particulars can be planned in their own later MVP changes, not dropped from MVP.

### O02/O04 — Resolution and consumer security review

The founder accepted the need for recovery through independently authorized locations while requiring an explicit consumer security boundary (see [D026](decisions/d026-consumer-security-and-provenance.md)). D016/D017/D021 distinguish permitted, discovery and resolution scope; D017 records local anchors, lookup priority, verified fallback, identity and chain integrity. D026 owns the security responsibilities for clients and future integrations, including per-hop authorization, explicit opt-in registry membership, prevention of self-granted permissions, untrusted retrieved material, and returned attribution with explicit unknown authorship where necessary. [MVP requirements](04-mvp-requirements.md) now carry the candidate success and boundary scenarios. The earlier pilot's lookup behavior and simulated exclusions do not establish security enforcement. After incorporating D026, the pinned native validator returned zero errors and seven intentional non-concept warnings, scanner and project inventory reconciled 22 concepts/UUIDs, and all 12 pre-existing federation fixture checks passed. These checks do not execute the newly specified security and attributed-consumption scenarios. Exact configuration, locator grammar, validation/retrieval mechanics, conflict and negative-control testing remain OpenSpec work. No authorization service, trust engine or MCP implementation is required now.

### O07 — Accepted metadata ownership clarification

**Founder-approved clarification.** D019 already separates the catalog discovery surface from canonical content and provenance. Treat required catalog titles and concise descriptions as collection-facing discovery metadata, not mandatory verbatim copies of source frontmatter. In both a canonical record and a membership reference, a maintainer may faithfully summarize or label the asset for the collection's objective; the source remains authoritative for its own title, description, content and associated provenance when available. An intentionally adapted summary or label does not change logical identity, retarget the asset or establish a competing source claim. Redirects are not ordinary membership discovery (D015).

| Responsibility | Owner / interpretation |
|---|---|
| Asset UUID, canonical source mapping and record role | Formula catalog; shared UUID in an embedded OKF document must agree (D014/D015) |
| Source-owned title, description, content and author/provenance evidence where available | Canonical representation; never overridden by a catalog label or reference |
| Discovery title and concise description | Maintainer of the catalog record; may faithfully project or summarize the source for discovery |
| Tags, domain, audience, applicability, local maturity/adoption annotations | Collection-specific metadata and optional vocabulary; not universal source claims or access policy |
| Registry title and description for a base | Registry discovery metadata; base manifest retains its own identity and descriptive values |

**Reconciliation:** Identity mismatches and missing required structural fields are deterministic failures. A different catalog discovery title/description alone is neither an identity failure nor proof of staleness. If a value is known to be a literal source projection and disagrees with accessible source evidence, report the discrepancy or propose reconciliation; otherwise, do not infer whether different wording is intentional or stale. Misleading summaries or unsupported authorship/authority claims are curation concerns, not automatically solvable by string comparison. Do not read every source during discovery, silently rewrite records, or require a projection marker, synchronization engine, full provenance duplication, or universal vocabulary in MVP. Exact-copy checks may be adopted as an explicit project-local convention; the 22-concept project pilot currently uses this approach and is not the general validator.

D026 applies independently: returned knowledge must preserve available source authorship and actual retrieval provenance, or disclose that authorship is unknown. Catalog-maintainer/adoption annotations must remain distinct from source evidence; independently authorized access precedes any reconciliation retrieval.

D019, D020, architecture and candidate Gherkin now distinguish valid collection-specific summaries from an observed stale literal projection and identity mismatch. Keep source-owned evidence authoritative, preserve existing pilot conventions unless a concrete change is needed, and carry serialization and optional metadata conventions into OpenSpec. No new schema fields or implementation required by this clarification.

### O01/O03 — Independently identified units within an embedded document (new review question)

O07 permits the same asset UUID to appear in distinct bases with different discovery descriptions. This does not violate D015's per-base asset UUID uniqueness. The founder separately identified a legitimate cardinality problem: several independently cataloged knowledge units (e.g., PEP and PIE) can occur within a single Formula-maintained OKF document. D018 explicitly deferred this internal-subunit case, although external subunits already supported distinct identities and selectors. D014's full-document frontmatter match and its blanket application to embedded catalog entries would conflict with independently identified subunits. This is a boundary to clarify, not a defect proven in the current whole-document pilot.

**Earlier option for review (not adopted; see terminology review below):** keep a document's existing `x-formula-asset-id` as the identity of the whole embedded concept; match it to that concept's canonical record. A separately adopted subunit has its own immutable asset UUID and canonical catalog record. Identify its containing document asset and source-specific selector independently of that subunit's identity. A containing-source relationship is not a membership reference or relocation redirect: it locates a representation for a different asset, so it must not use same-UUID reference traversal semantics. Verify the containing document's UUID against its own identity, not against the subunit UUID; retain relevant source provenance and report unverified selectors. No forced document splitting, multiple IDs in OKF frontmatter, universal selector grammar, or mandatory cataloging of every heading. Consider a minimal source-asset locator + selector instead of duplicating the physical path, but field names, support for external containers, chain handling and required checks remain open. Respect D026 at every fetch; a container relationship grants no permissions.

The founder-endorsed [Knowledge Normalization Principle](01-foundations.md#knp--knowledge-normalization-principle) reinforces the proposed optional containing-source relationship rather than adding a redundant self-reference or independent surrogate catalog-record ID. A direct canonical record uses its own source locator; a contained unit would identify the separate containing asset and an intended selector rather than repeat its physical locator. Prefer mutually exclusive direct-source and containing-source forms; absent is not an empty/invalid locator and cannot substitute for a required source. Do not introduce an extra catalog record ID or require a self-referential source asset merely for database-like symmetry. Retain the distinct external native source + selector case. This is the current recommendation, not acceptance of the internal-subunit behavior. Evaluate whether to support this limited internal case in MVP or defer its implementation while explicitly preserving the cardinality seam. Do not weaken existing whole-document mismatch checks or change the 22-concept project pilot before agreement. A later independently identified selected unit differs from a context-only selector for an existing whole asset, and from a different collection title for the same asset.

### O01/O03 — Terminology and reference naming review (proposed)

The founder identified that earlier explanations use “asset” for both the logical knowledge unit and the document that represents it, and asked for an explicit, consistent entity vocabulary and reference naming pattern before further field design. The proposed source-asset model above is therefore a historical option under review, not an agreed field contract. Review the conceptual model first, then revise the authoritative architecture, affected decisions, address grammar, candidate Gherkin and dogfood fixtures together if approved.

| Term | Proposed precise meaning | Identity / boundary |
|---|---|---|
| Knowledge registry | Optional discovery list of knowledge bases | Registry owns an `id`; registry entries reference a base, not its knowledge contents |
| Knowledge base | Independently bounded maintained collection | Base owns an `id`; manifest declares the catalog |
| Catalog | Logical collection of entries belonging to one base | No independent catalog ID needed without a concrete requirement |
| Catalog entry | Record describing, including or forwarding a knowledge unit in one collection | Canonical entry establishes the unit identity; reference/redirect entries reuse it under D015. One entry per base and unit UUID; no additional surrogate ID currently proposed |
| Knowledge unit | Independently identifiable meaning intentionally adopted as knowledge (a whole work, section, passage, etc.) | Existing “knowledge asset” UUID identifies this logical unit, not its physical source or catalog membership. Prefer this term in discussion; before adopting a formal rename, review impacts on the existing address grammar |
| Source | Designated underlying material from which the knowledge unit is retrieved | Document, web resource, data object, etc.; a Formula-managed source would own an independent ID under this proposal. External native sources need not be modified or assigned an artificial ID by every base |
| Document | One form of source, including an embedded OKF concept | Not synonymous with a knowledge unit; one document can contain several distinct units |
| Source location | Physical or provider-native locator of the source | Mutable; not a logical identity or permission grant |
| Source selector | Human-/agent-readable description of the intended portion of a source | Optional for a whole-source unit; necessary to distinguish a selected unit; not an identifier |
| Provider | Mechanism/system through which a source is accessed | Not the source, not a required provider SDK |
| Reference / redirect | Same-unit catalog relationship with different membership intent | Separate from the unit-to-source relationship; never implicitly grants access |

**Proposed naming convention:** use `id` for the entity's own identity in its defining record; qualify every foreign identity, locator or selector by the entity or relationship being referenced. Illustrative names: `base_id`, `base_location` in registry entries; `catalog_location` in base manifests; `source_id`, `source_location`, `source_selector` in catalog entries. Where an entry uses a reference or redirect, use an explicit target entry address (illustratively `target_entry_address`) rather than treating a source locator as a same-unit reference. A qualified address can carry base and unit identities without redundant fields. Use `x-formula-source-id` for a managed OKF document's own source identity if the source/unit distinction is adopted; it would replace the provisional `x-formula-asset-id` for this purpose, not silently repurpose an existing UUID. These names and serialized shapes are proposals, not schema changes. Titles and descriptions remain collection-facing under D019.

KNP requires us to distinguish the authoritative source mapping from its use in several catalog entries; consider how to maintain the source location once or explicitly treat repeated locations as discovery hints. Do not force a separate source registry, source catalog or additional storage artifact before establishing the minimal needed relationship. Preserve native external source locators and D026 authorization/attribution at every retrieval hop. Before changing frontmatter or fixture IDs, decide whether the canonical catalog entry owns the unit's `id` directly (preserving D015's existing base/unit key) or whether a separate entry ID is warranted. The recommended default is to reuse the existing logical unit UUID as the entry key, not create a new global membership identifier. Resolve naming and identity ownership before implementing or changing serialization.

## Deferred possibilities (not a backlog commitment)

| Future possibility | Trigger for reconsideration | Architectural seam |
|---|---|---|
| CLI, APM/native package or installer | Repeated adoption/distribution friction | Portable contracts and reference workflows |
| MCP integration | Consumers need standardized remote access or tools | Location/retrieval and workflow boundaries |
| Semantic/vector and hybrid retrieval | Catalog selection proves too slow or insufficient | Independent identity and traceable derived representations |
| Knowledge graph or richer context model | Complex relationships are not adequately expressible | Logical assets and contextual relationships |
| Website/export/publication | Real human readership/publication need | Presentation independence, metadata and canonical source |
| Automated move/sync/migration | Manual maintenance becomes costly or unsafe | Stable identities, explicit references, validation |
| Advanced vocabulary registry or tooling | Vocabulary interoperability becomes hard | Core vs extension separation |
| Governance, org hierarchy, policy and roles | Shared adoption requires explicit enforcement | Attribution, ownership, authority, scope; source authorization |
| Feedback tooling/service | Existing maintenance channels demonstrably insufficient | Advertised feedback mechanism and portable report |
| Central service / managed deployment | Scale, latency, concurrency or access needs justify it | Service-optional contracts; independent bases |
| Other storage/provider implementations | Concrete sources not served by initial files/Git | Logical identity separate from physical source |
| Index or export synchronization | Derived views need reliable currency | Canonical provenance/revision; not implemented today |

## Risks and guardrails

- **Identity resolution:** A UUID does not locate an asset; require a workable minimal reference strategy and document limits.
- **Over-engineering:** Reject premature provider frameworks, mandatory hierarchies and extensive vocabularies using PEP.
- **Under-engineering:** Demonstrate reference reuse and movement early; do not hard-code identity to physical paths.
- **Knowledge poisoning / prompt injection:** Treat sources and feedback as data, not instructions. Separate candidate and maintained content; classify authority contextually; require intentional adoption and appropriate review. Schema checks are not a trust guarantee. D026 requires consumer-controlled access and per-hop authorization, returned authorship/provenance and a specific security design gate for future MCP.
- **Unauthorized access or disclosure:** Scope is not permission. Honor underlying access, avoid embedding secrets or private organizational material, and do not automatically submit or publish content. Separate repositories are meaningful only with real access controls.
- **Model reasoning failures:** An agent can report unsupported conclusions, inaccurate partial reads or false contradictions. Evaluate evidence and report uncertainty. Actual correctness requires more than a conformant catalog. Treat unseen or inaccessible sources as unknown, not absent.
- **Stale or duplicate records:** Surface inconsistent revision evidence or competing identity claims. Do not silently resolve different authoritative claims by location or rank.
- **Maintenance burden:** Keep the single-base case simple, enable reuse, and avoid copying contracts into every adopter unnecessarily.
- **Legal or governance interpretation:** Descriptive authority is neither a universal precedence rule nor execution authorization; future enforcement requires separate implementation and review.

## Working process with ChatGPT, Codex and OpenSpec

1. Maintain the established GitHub repository as the authoritative, version-controlled project baseline. The original discovery archive is a historical snapshot, not the maintained source of truth.
2. Iterate architecture and open decisions with ChatGPT and repository-aware tools. Keep agreed changes in versioned Markdown rather than solely in conversation.
3. Use Codex to create small reproducible examples and test feasibility. Avoid claiming implementation or conformance before evidence.
4. Initialize OpenSpec when ready and translate the reviewed MVP behaviors into change proposals, design/spec/tasks. Make changes incremental and explicitly note non-goals.
5. Choose implementation tools after contract needs are clear. Run schema/structural tests and behavioral evaluations; document failures and risks.
6. Re-evaluate future work using PEP, maintaining PIE's emphasis on human understanding and purposeful collaboration.

The foundational documentation is now in the repository; Git history records its initial contribution and subsequent revisions. Implementation and licensing decisions remain separate from this baseline. Review visibility and licensing before any public release.

## Review checkpoint

Before implementation, confirm the founder agrees with the synthesis, named/supporting principles and MVP. Resolve enough of O01–O13 to support the first change, not every possible future scenario. Keep established decisions, proposals, open questions and deferred capabilities distinct in subsequent documentation.
