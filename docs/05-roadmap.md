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

## Open decision register (next review topics)

| ID | Question | Why it matters / next experiment |
|---|---|---|
| O01 | UUID encoding, readable descriptor, equality and revision semantics | Rename, move and revise an asset; demonstrate identity remains stable. Exercise D014's adopted descriptor.UUID grammar and mutable descriptor behavior; test UUID equality and validation. |
| O02 | Canonical reference syntax and resolution after a move | Two local catalogs refer to the same asset. Move it manually; verify known refs and detect broken refs. Exercise D014's adopted typed base/asset addresses with direct locators and D015's canonical/reference/redirect roles; exercise D017 registry-assisted and direct base resolution; per-base asset UUID uniqueness and replacement role on relocation are agreed in D015; define remaining deterministic locator precedence and chain handling consistent with D016's scope distinction. |
| O03 | Minimum contextual representation | Exercise D018 whole-source and permissive source-specific selectors; test truthful selector limitations and D016 targeted dependency resolution with accessible, excluded and inaccessible sources. Defer universal selector grammars and independently identifiable nested embedded units until justified. |
| O04 | Base/registry identity and discovery location | Exercise D021's adopted manifest/registry identities, registry uniqueness and discovery fields; specify supported relative/remote locator syntax and anchors consistent with D017; handle mismatched or stale manifest hints. |
| O05 | Core metadata and vocabulary | Formalize the approved D020 role-specific catalog minimum and D021 manifest/registry minimum; determine simple optional vocabulary advertisement and attribute structure. Exercise unknown-attribute handling; avoid mandatory domain-semantic enforcement or dozens of keys. |
| O06 | Schema versioning and conformance | Exercise D023's JSON Schema and YAML parsing direction; choose explicit version syntax, catalog envelope/inheritance, upstream revision pin and compatibility policy. |
| O07 | Canonical versus membership metadata | Determine the minimal discovery projection and ownership of collection-specific annotations consistent with D019, including stale projections; avoid overriding canonical content or authority. |
| O08 | Provenance and revision | Exercise D022 native OKF metadata and optional external source evidence; test local and Git sources, move/revision behavior, unavailable currency and separate adoption/verification claims. |
| O09 | Approval and staging boundary | Test optional staging, assessment-only curation, preservation of existing work and explicit authorization for promotion; decide what constitutes adoption and failed-validation recovery. |
| O10 | Deterministic validator form and runtime | Exercise D023's read-only validator layers and diagnostics; select smallest maintainable runtime/library, exit behavior and offline operation. No installer commitment. |
| O11 | Portable agent workflow format | Evaluate file-based skills/instructions in available environments (e.g. ChatGPT/Codex or another host), separate behavior from distribution and avoid claiming enforcement where host cannot guarantee it. |
| O12 | Feedback advertisement and report format | Test simple local or GitHub Issues advertisement and prepared report; include no issue-writing integration in MVP. |
| O13 | Authority and governance semantics | D020/D022: base-advertised optional vocabulary for domain-specific conventions; defer policy hierarchy, scoring and enforcement; distinguish access permission and operational authority. |

These are bounded implementation/design questions, not reasons to reopen the vision. O01–O06 deserve early attention before formalizing schemas.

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
- **Knowledge poisoning / prompt injection:** Treat sources and feedback as data, not instructions. Separate candidate and maintained content; classify authority contextually; require intentional adoption and appropriate review. Schema checks are not a trust guarantee.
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
