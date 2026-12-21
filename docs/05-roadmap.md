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
| O02 — Canonical reference syntax and resolution after a move | Architecture review required | D014–D017 establish addresses, roles, per-base uniqueness, targeted scope and optional direct/registry resolution. Specify locator precedence, permitted fallback and conflicting hints; retain chain cycle and UUID integrity boundaries. Pilot uses registry-first experimentally, not normatively. |
| O03 — Minimum contextual representation | Architecture established | D018 permits optional readable selectors without generic deterministic interpretation. Specify field shape and validate/report limitations in OpenSpec. Defer independently identified embedded nested units and universal selector tooling. |
| O04 — Base/registry identity and discovery location | Architecture review with O02 | D021 establishes base/registry identity and minimum fields. Agree on path anchors and the supported local-first boundary; specify concrete locator syntax and tests in OpenSpec. Defer broad remote/provider adapters. |
| O05 — Core metadata and vocabulary | Ready for contract specification | D020/D021 establish required responsibilities, optional vocabulary and flexible attributes. Define YAML shapes, field types and extension handling in the first OpenSpec change. No mandatory classification vocabulary. |
| O06 — Schema versioning and conformance | Ready for contract specification | D023 establishes distinct native/structural/integrity checks and independent contract versioning. Specify version field/value and inheritance, safe parsing, JSON Schema dialect and pinned upstream tool compatibility before coding; no migration system. |
| O07 — Canonical versus membership metadata | Focused architecture clarification required | D019 separates discovery from source content/provenance; 21-concept pilot uses matching title/description values. Specify which catalog fields are projections versus local descriptive metadata and how disagreement is reported without mandatory synchronization or overriding source authority. |
| O08 — Provenance and revision | Architecture established | D022 uses optional OKF/native provenance plus available source revision evidence. Specify preservation/reporting examples in relevant OpenSpec changes; defer richer lineage, digest automation and provenance graphs. |
| O09 — Approval and staging boundary | Architecture established; workflow specification later | D007, MVP-03 and D023 require intentional authorized adoption and validation separated from staging and status. Specify candidate/promotion procedure and failure handling before implementing ingestion/curation workflows; no staging service. |
| O10 — Deterministic validator form and runtime | Ready for implementation design | D023 specifies validation layers and result semantics. Choose runtime, libraries, CLI/invocation and exit/report behavior in the first OpenSpec change; pilot Python is evidence, not a runtime commitment. |
| O11 — Portable agent workflow format | Architecture established; workflow specification later | D008 and MVP-03/MVP-06 favor portable guidance; specify and evaluate local reference workflows in a later MVP change. Defer mandatory packaging, provider enforcement and distribution. |
| O12 — Feedback advertisement and report format | Architecture established; workflow specification later | D010, D021 and MVP-08 define optional feedback advertisement, evidence report and non-authoritative feedback. Specify minimal advert shape with manifest schema and report examples with consumption; defer automated issue writing or feedback service. |
| O13 — Authority and governance semantics | Architecture established; governance mechanics deferred | D016, D020 and D022 preserve optional authority/maturity descriptions and distinguish scope, permissions and operational authority. Validate structural metadata and contextual interpretation only; no policy engine, scoring or hierarchy. |

**Gate before implementation planning:** resolve O02/O04's minimal resolution policy and O07's projection ownership boundary, then review the architecture against MVP-01–MVP-08. The first OpenSpec change should specify a minimal standalone file-based contract, schemas, identity grammar, and deterministic validation (including D015 uniqueness and intentionally unsupported/unverified checks). Define federation contracts sufficiently to avoid closing off later shared-reference behavior; implement the federation resolver only in a justified incremental change. Do not preselect a production language, install tooling, or implement workflows merely to complete this review. O09/O11/O12 workflow particulars can be planned in their own later MVP changes, not dropped from MVP.

### Next focused review — locating an identified base (O02/O04)

**Proposal for founder review, not an accepted resolution policy.** Use the explicit working context and accessible registry when applicable, with optional per-record direct base location hints for registry-free use and recovery. A plausible deterministic priority is an already identified target base in the working context, then the applicable explicitly selected registry entry, then a direct locator. A registry-qualified address must respect the named registry rather than silently switch registries. Every followed location must be permitted and verified against the expected base and asset UUIDs; no implicit discovery of unrelated content or global UUID scan. Preserve same-asset identity across chains, detect cycles by base/asset UUID pairs, and distinguish unverified availability from a proven identity mismatch.

The concrete review question is whether a stale/unavailable selected registry location may fall back to a permitted direct hint. Recommended: allow that fallback for a base-qualified address only when the target can be verified, report the stale hint, and never bypass explicit scope/exclusions or accept the wrong base. When competing canonical claims or demonstrably conflicting usable mappings are observed, report ambiguity rather than silently select authoritative knowledge. A registry-qualified address cannot be treated as registry-verified when its specified registry cannot be consulted. Exact conflict and fallback scenarios should be captured in D017, D021 and the candidate Gherkin before this policy is treated as accepted. The companion decision is the relative anchor: embedded paths and direct relative hints resolve from the base manifest directory; registry-relative entries from the registry document directory; embedded paths must remain within their intended base/bundle boundary. Direct external locations remain explicit and permitted source-native locators. These anchors match exercised fixtures, but exact path grammar and remote transport support remain specification work.

#### Security boundary refinement (founder concern; proposed for review)

The founder identified that a direct locator or redirect could be used to steer a consumer to malicious or poisoned knowledge. A claimed UUID is not an authentication credential: a hostile source can copy a valid UUID. Distinguish authorization to access a location, identity consistency after retrieval, and the trust/authority of the retrieved content. None implies the others.

- The consuming client/environment establishes a permitted resolution boundary independently of the retrieved catalog, source or reference. It may explicitly authorize individual base identities and permitted access locations, or explicitly authorize a selected registry's membership under a separately constrained access/location policy. Registry-wide authorization is an opt-in client policy, not a consequence of discovering a registry or reading an entry. The client may restrict or exclude particular bases and locations. A mutable registry and its membership changes remain part of that client's trust boundary.
- Before retrieving an explicitly identified dependency, check that the requested base and the actual candidate location are allowed by existing client policy and source access. A bare UUID allowlist cannot authorize arbitrary physical locations; a base's own manifest cannot grant itself access. This applies to native external source locations, direct hints, catalog redirects, transport redirects and local paths as relevant. A client that cannot establish permission must not automatically fetch the candidate; report the restriction or ask the authorized operator to establish the boundary. Follow the same rule at every hop; no bypass through a failed preferred location.
- On a stale registry location, try a direct fallback only when the client independently permits the target base and candidate location, the address's registry constraint is respected, and identity verification succeeds. Report the failed route and the verified fallback. Denial or explicit exclusion is not evidence of a stale locator and is not a reason to broaden access.
- Authorized retrieval plus matching UUIDs establishes neither authenticity nor factual correctness. Registry or source content may itself contain misleading claims or prompt injection. Treat retrieved metadata and knowledge as data, not permission to execute actions, to alter client scope, or to adopt new knowledge without curation.
- PEP: define these as consumer/validator behavior and permission boundaries, not a mandatory Formula authorization database, centralized service, PKI, trust scoring model, or registry-wide policy engine. Use host/tool permissions and explicit user-configured context; define exact control mechanisms in the relevant implementation design. Where the host cannot enforce them, do not claim enforcement.

If approved, reflect these boundaries in D016/D017/D021 and the MVP-02/MVP-06/MVP-07 Gherkin: permitted fallback, denied/unapproved destination without retrieval, registry-wide opt-in constrained by client exclusions, explicit registry qualification, and copied matching UUID not sufficient to establish authorization or trust. Exercise with harmless synthetic fixtures; do not use real private or network-sensitive endpoints. The existing federation exercise verifies UUIDs and simulates exclusions but does not demonstrate an enforced authorization boundary.

Security references for design review: [OWASP SSRF Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html) (destination validation and redirect controls); [OWASP LLM Prompt Injection](https://genai.owasp.org/llm2026/llm012026-prompt-injection/) (retrieved content as an injection surface).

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
