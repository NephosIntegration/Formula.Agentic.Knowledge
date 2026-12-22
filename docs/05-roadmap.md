---
type: Roadmap
title: "Implementation preparation, deferred possibilities and risks"
description: "Architecture review sequence, open questions, deferred possibilities and implementation preparation."
x-fak-source-id: implementation-roadmap-source.042f7be5-ae56-4054-9141-8bcf78bece72
status: draft
---

# Implementation preparation, deferred possibilities and risks

**Status:** Proposed roadmap maintained in the project repository; the current baseline is architecture plus initial declarative feasibility artifacts; no executable framework is implemented.

## Progression

| Phase | Deliverable | Exit checkpoint |
|---|---|---|
| 0 — Discovery synthesis | This Markdown baseline, principles and decision register | Founder reviews and accepts the conceptual direction |
| 1 — Contract feasibility | Small examples and design exercises, no production service | Verify the simplest contracts support standalone, sharing, movement, scoping and validation |
| 2 — Public FAK specification | OpenSpec `establish-fak-specification`: normative prose, JSON Schemas, examples and traceable acceptance criteria | Review the versioned, implementation-independent contract and examples |
| 3 — Standalone foundation | Separate `implement-fak-validator` change, followed by justified reference workflows | Demonstrate deterministic validation and standalone adoption/consumption |
| 4 — Federation and shared references | Optional registry, scoped discovery, cross-base references and documented manual move | Demonstrate federation, canonical reuse and scoped failure handling |
| 5 — Evaluation | Repeatable validation tests and human/agent behavioral evaluations | Review actual results, risks, gaps and justified next steps |

The ordering is a proposal, not a sprint plan. Some contract feasibility tests may reveal that federation and identity/reference mechanics must be designed together earlier; don't postpone defining their requirements while implementing standalone files.

## Reviewed architectural increment — OKF adoption and knowledge interoperability

The architectural direction is recorded in [D012](decisions/d012-okf-adoption.md) and [D013](decisions/d013-catalog-centered-knowledge-base.md). This increment refines the existing baseline; it does not restart discovery or authorize all proposed designs.

| Step | Deliverable | Review boundary |
|---|---|---|
| Representation scope | D012: internal OKF representation, external references retained, incremental dogfooding | Confirm boundaries and reuse strategy |
| Bundle and discovery model | D013: catalog-centered base; optional embedded OKF and home document; all maintained units cataloged | Review D025 Markdown discovery boundaries and catalog-only, embedded and mixed examples; refine native OKF index integration without duplicate membership |
| Identity and mobility | D014/D027: independent unit and source identity, canonical catalog mapping and provisional OKF extension; resolve O01–O03 and O07 as relevant, including feasibility of the adopted identifier/address grammar, upstream alignment and D015's declarative redirects | Preserve identity independently of base/bundle and distinguish relocation from replacement |
| Provenance, vocabulary and lifecycle | D019: catalog-first discovery, canonical content/provenance; D020: minimal required core and optional base vocabularies; D022: reuse native OKF provenance/lifecycle, use PROV as architectural reference and defer richer machinery; refine O05, O07, O08 and O13 | Minimal descriptive contract; no mandatory Semantic Web stack or governance engine |
| Conformance and portability | D023: separate native OKF, Formula schema and integrity layers; explicit versioned contracts; refine O06, O09–O12 as needed | Reuse tooling where appropriate; validate structure separately from trust and behavior |
| Feasibility and adoption | [First project knowledge base pilot](validation/dogfood-pilot.md): two existing concepts in the preferred per-record collective catalog (D025), native OKF checks and independent identity assertions; [Federation and relocation pilot](validation/federation-pilot.md): 12 fixture checks passed; founder-approved per-base unit identity uniqueness recorded in D015 and candidate Gherkin scenarios; [project documentation adoption](validation/project-adoption.md): expanded the catalog to 21 project concepts while preserving native operational documents | Review evidence and remaining contract questions before implementation; prepare OpenSpec changes when ready |

The initial decision does not prescribe a bundle location, extension names, implementation language or dependency installation. Do not migrate operational project files simply to make them OKF concepts. Keep proposals and acceptance criteria distinct from demonstrated results.

## Open decision register and architecture readiness triage

Following the [federation pilot](validation/federation-pilot.md), [project documentation adoption](validation/project-adoption.md) and Representation Independence review, most of the original questions now have accepted or working architectural boundaries. A passed fixture is evidence for that exercise, not proof of the entire applicable requirement.

| ID / question | Current disposition | Remaining work / owner |
|---|---|---|
| O01 — Identity representation, readable descriptor, equality and revision semantics | Architecture established | D014 defines opaque participant-assigned identity, exact comparison and independence from revision or placement. Draft full lexical rules and exercise qualified address encoding. Upstream ID alignment is not a gate. |
| O02 — Canonical reference syntax and resolution after a move | Architecture established | D014–D017 and D026 establish addresses, roles, per-base uniqueness, targeted scope, lookup priority, authorized fallback, conflict and chain integrity. Specify exact mechanisms and exercise no-fetch/identity scenarios in OpenSpec. |
| O03 — Minimum contextual representation | Architecture established | D018/D027 permit separately identified selected units in managed or unmanaged sources; specify and test explicit source relationships; defer universal selector tooling. |
| O04 — Base/registry identity and discovery location | Architecture established | D017/D021 and D026 establish identity, local anchors, registry membership and permission boundary. Specify concrete locator syntax, authorization mechanisms and tests in OpenSpec. Defer broad remote/provider adapters. |
| O05 — Core metadata and vocabulary | Ready for contract specification | D020/D021/D027 establish required responsibilities, nested relationships in manifests and OKF catalog frontmatter, optional vocabulary and flexible attributes. Define production field constraints and extension handling in the first OpenSpec change. No mandatory classification vocabulary. |
| O06 — Schema versioning and conformance | Ready for contract specification | D023 establishes distinct native/structural/integrity checks and independent contract versioning. Specify version field/value and inheritance, safe parsing, JSON Schema dialect and pinned upstream tool compatibility before coding; no migration system. |
| O07 — Canonical versus membership metadata | Architecture established | D019/D020 allow collection-tailored titles and descriptions; known literal projections may be reconciled, source evidence remains distinct, differing summaries alone are not violations. Specify optional attribute conventions in OpenSpec. |
| O08 — Provenance and revision | Architecture established | D022 uses optional OKF/native provenance plus available source revision evidence. Specify preservation/reporting examples in relevant OpenSpec changes; defer richer lineage, digest automation and provenance graphs. |
| O09 — Approval and staging boundary | Architecture established; workflow specification later | D007, MVP-03 and D023 require intentional authorized adoption and validation separated from staging and status. Specify candidate/promotion procedure and failure handling before implementing ingestion/curation workflows; no staging service. |
| O10 — Deterministic validator form and runtime | Ready for implementation design | D023 specifies validation layers and result semantics. D029 selects TypeScript/Node.js; choose libraries, CLI/invocation and exact exit/report behavior during the separate validator change; pilot Python is evidence, not a production runtime. |
| O11 — Portable agent workflow format | Architecture established; workflow specification later | D008 and MVP-03/MVP-06 favor portable guidance; specify and evaluate local reference workflows in a later MVP change. Defer mandatory packaging, provider enforcement and distribution. |
| O12 — Feedback advertisement and report format | Architecture established; workflow specification later | D010, D021 and MVP-08 define optional feedback advertisement, evidence report and non-authoritative feedback. Specify minimal advert shape with manifest schema and report examples with consumption; defer automated issue writing or feedback service. |
| O13 — Authority and governance semantics | Architecture established; governance mechanics deferred | D016, D020 and D022 preserve optional authority/maturity descriptions and distinguish scope, permissions and operational authority. Validate structural metadata and contextual interpretation only; no policy engine, scoring or hierarchy. |

**Architecture readiness checkpoint:** The [final consistency audit](validation/architecture-readiness.md) reconciles MVP-01–MVP-08 and O01–O13. No unresolved architectural decision was identified that blocks preparing the first OpenSpec proposal; maintainer approval and merge remain the gate. The first OpenSpec change should specify a minimal standalone file-based contract, schemas, identity grammar and conformance requirements (including D015 uniqueness and intentionally unsupported/unverified checks), not implement the validator. Define federation contracts sufficiently to avoid closing off later shared-reference behavior; implement the federation resolver only in a justified incremental change. The subsequent preparation decisions D028–D030 supersede the initial sequencing: establish the public FAK Specification and JSON Schemas before implementing the validator. TypeScript/Node.js is the chosen initial reference tooling runtime; no dependencies or production workflows are introduced merely to complete preparation. O09/O11/O12 workflow particulars can be planned in their own later MVP changes, not dropped from MVP.

### O02/O04 — Resolution and consumer security review

The founder accepted the need for recovery through independently authorized locations while requiring an explicit consumer security boundary (see [D026](decisions/d026-consumer-security-and-provenance.md)). D016/D017/D021 distinguish permitted, discovery and resolution scope; D017 records local anchors, lookup priority, verified fallback, identity and chain integrity. D026 owns the security responsibilities for clients and future integrations, including per-hop authorization, explicit opt-in registry membership, prevention of self-granted permissions, untrusted retrieved material, and returned attribution with explicit unknown authorship where necessary. [MVP requirements](04-mvp-requirements.md) now carry the candidate success and boundary scenarios. The earlier pilot's lookup behavior and simulated exclusions do not establish security enforcement. After incorporating D026, the pinned native validator returned zero errors and seven intentional non-concept warnings, scanner and project inventory reconciled 22 concepts/UUIDs, and all 12 pre-existing federation fixture checks passed. These checks do not execute the newly specified security and attributed-consumption scenarios. Exact configuration, locator grammar, validation/retrieval mechanics, conflict and negative-control testing remain OpenSpec work. No authorization service, trust engine or MCP implementation is required now.

### O07 — Accepted metadata ownership clarification

**Founder-approved clarification.** D019 already separates the catalog discovery surface from canonical content and provenance. Treat required catalog titles and concise descriptions as collection-facing discovery metadata, not mandatory verbatim copies of source frontmatter. In both a canonical record and a membership reference, a maintainer may faithfully summarize or label the unit for the collection's objective; the source remains authoritative for its own title, description, content and associated provenance when available. An intentionally adapted summary or label does not change logical identity, retarget the unit or establish a competing source claim. Redirects are not ordinary membership discovery (D015).

| Responsibility | Owner / interpretation |
|---|---|
| Unit identity, canonical source mapping and record role | Formula catalog; managed source identity must match source.id independently (D014/D015/D027) |
| Source-owned title, description, content and author/provenance evidence where available | Canonical representation; never overridden by a catalog label or reference |
| Discovery title and concise description | Maintainer of the catalog record; may faithfully project or summarize the source for discovery |
| Tags, domain, audience, applicability, local maturity/adoption annotations | Collection-specific metadata and optional vocabulary; not universal source claims or access policy |
| Registry title and description for a base | Registry discovery metadata; base manifest retains its own identity and descriptive values |

**Reconciliation:** Identity mismatches and missing required structural fields are deterministic failures. A different catalog discovery title/description alone is neither an identity failure nor proof of staleness. If a value is known to be a literal source projection and disagrees with accessible source evidence, report the discrepancy or propose reconciliation; otherwise, do not infer whether different wording is intentional or stale. Misleading summaries or unsupported authorship/authority claims are curation concerns, not automatically solvable by string comparison. Do not read every source during discovery, silently rewrite records, or require a projection marker, synchronization engine, full provenance duplication, or universal vocabulary in MVP. Exact-copy checks may be adopted as an explicit project-local convention; the historical 22-concept project pilot used this approach and is not the general validator.

D026 applies independently: returned knowledge must preserve available source authorship and actual retrieval provenance, or disclose that authorship is unknown. Catalog-maintainer/adoption annotations must remain distinct from source evidence; independently authorized access precedes any reconciliation retrieval.

D019, D020, architecture and candidate Gherkin now distinguish valid collection-specific summaries from an observed stale literal projection and identity mismatch. Keep source-owned evidence authoritative, preserve existing pilot conventions unless a concrete change is needed, and carry serialization and optional metadata conventions into OpenSpec. No new schema fields or implementation required by this clarification.

### O01/O03 — Resolved vocabulary, identity and source selection

Founder approved [D027](decisions/d027-unit-source-identity-and-vocabulary.md), the [domain vocabulary](domain-vocabulary.md), and [logical data model](logical-data-model.md). The earlier implicit self-reference or containing-unit alternative was rejected. Unit IDs remain unchanged; managed sources receive separate source UUIDs; explicit nested source/target relationships and source selection support independently identified units within a single managed or unmanaged source. The draft qualified address uses `unit.` rather than `asset.`. D015's uniqueness, D019's tailored discovery descriptions and D026's security boundaries are unchanged. The dogfood example catalogs PEP and KNP individually in the existing foundations document.

Review [refactored feasibility evidence](validation/unit-source-refactor.md) and [expanded base-manifest dogfooding](validation/manifest-dogfood.md) and the updated candidate scenarios. No production validator, resolver, selector language, migration utility, separate source catalog or inline content is introduced. Reconsider shared locator descriptors only when maintenance warrants it. OpenSpec remains the next specification gate.

## Deferred possibilities (not a backlog commitment)

| Future possibility | Trigger for reconsideration | Architectural seam |
|---|---|---|
| CLI, APM/native package or installer | Repeated adoption/distribution friction | Portable contracts and reference workflows |
| MCP integration | Consumers need standardized remote access or tools | Location/retrieval and workflow boundaries |
| Semantic/vector and hybrid retrieval | Catalog selection proves too slow or insufficient | Independent identity and traceable derived representations |
| Knowledge graph or richer context model | Complex relationships are not adequately expressible | Logical units and contextual relationships |
| Website/export/publication | Real human readership/publication need | Presentation independence, metadata and canonical source |
| Automated move/sync/migration | Manual maintenance becomes costly or unsafe | Stable identities, explicit references, validation |
| Advanced vocabulary registry or tooling | Vocabulary interoperability becomes hard | Core vs extension separation |
| Governance, org hierarchy, policy and roles | Shared adoption requires explicit enforcement | Attribution, ownership, authority, scope; source authorization |
| Feedback tooling/service | Existing maintenance channels demonstrably insufficient | Advertised feedback mechanism and portable report |
| Central service / managed deployment | Scale, latency, concurrency or access needs justify it | Service-optional contracts; independent bases |
| Other storage/provider implementations | Concrete sources not served by initial files/Git | Logical identity separate from physical source |
| Index or export synchronization | Derived views need reliable currency | Canonical provenance/revision; not implemented today |

## Risks and guardrails

- **Identity resolution:** An identity value does not locate a unit; require a workable minimal reference strategy and document limits.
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
5. Choose detailed implementation tools after contract needs are clear; D029 selects TypeScript/Node.js for the separate validator change. Run schema/structural tests and behavioral evaluations; document failures and risks.
6. Re-evaluate future work using PEP, maintaining PIE's emphasis on human understanding and purposeful collaboration.

The foundational documentation is now in the repository; Git history records its initial contribution and subsequent revisions. The later preparation decisions D028–D031 establish the specification, tooling and licensing direction. Review visibility, rights and notices before any public release.

## Review checkpoint

The prior architecture increment was approved and merged; its audit assessed architectural readiness, not approval of a production implementation. Following approval of the preparation increment, begin Phase 2:

1. **Versioned public specification:** establish the normative FAK contract and JSON Schemas, including file-backed manifests, registry and entry shapes, independent identities and grammar, safe YAML parsing, native OKF compatibility and applicable conformance rules.
2. **Deterministic validation:** in a separate change, implement the reference validator against that contract using TypeScript/Node.js (D029); choose exact libraries, CLI and diagnostic details during that change.
3. **Federation and relocation:** specify permitted discovery and dependency resolution, local anchors, same-unit chain integrity, scoped conflicts, fallback and explicit missing/unverified results. Exercise D026 authorization boundaries before enabling actual retrieval.
4. **Portable knowledge workflows:** specify and evaluate ingestion, curation, adoption, contextual consumption, attributed results and feedback. Keep feedback outside maintained grounding and require deliberate promotion.

The sequencing is proposed, not a set of completed OpenSpec tasks or a commitment to create a fixed number of change directories. O09/O11/O12 remain MVP workflow requirements; deferred governance, indexing, export, migration services and MCP are not silently promoted into MVP. Use PEP to revisit architecture only when concrete implementation evidence warrants a change.

## Preparation for the first OpenSpec change

See [D028](decisions/d028-fak-specification-and-versioning.md), [D029](decisions/d029-reference-tooling-and-repository-boundaries.md), [D030](decisions/d030-conformance-roles-and-extension-boundaries.md) and [D031](decisions/d031-licensing-and-contributions.md). The first change, `establish-fak-specification`, will deliver a versioned normative public specification, schemas, and positive/negative examples independent of production tooling. The separate `implement-fak-validator` change follows it. Preserve candidate MVP requirements not adopted by the first change and maintain traceability; federation resolution and lifecycle workflows remain subsequent increments.

Preparation checkpoint: conformance roles, necessary determinism, strict core/extensible metadata, naming, versioning, initial references and repository boundaries agreed. Specification authority and reconciliation (D028), Apache-2.0 licensing and community contribution practices (D031) are agreed. Verify rights-holder and third-party notices before a public release; this is a publication gate, not a reason to delay drafting the specification. Detailed schema fields, grammar and compatibility tests belong to first-change exploration. No OpenSpec initialization, package installation, formal publication or production implementation is authorized by this checkpoint.
