---
type: Engineering Standard
title: "Formula.Agentic engineering conventions"
description: "TOGAF-inspired architecture, C4 views, documentation ownership and engineering collaboration conventions."
x-fak-source-id: engineering-conventions-source.54c706f4-9609-41ea-b4b4-39691b99a1e0
status: draft
tags:
  - engineering
  - architecture
  - agentic-engineering
---

# Formula.Agentic engineering conventions

**Scope:** Maintained engineering conventions for Formula.Agentic.Knowledge. The [knowledge authoring standard](knowledge-organization-and-authoring.md) describes how to apply this guidance to project knowledge sources, catalog entries and navigation.

## Purpose

Use enough architectural and documentation discipline to preserve reasoning and enable reliable human/agent collaboration, without turning the process into an enterprise bureaucracy.

## Architectural principles

The canonical explanations of PEP, PIE and knowledge-specific maxims currently live in [01-foundations.md](../foundations/01-foundations.md). The following applies them to project engineering. Statements describe our preferred practice; rationale and implications make the principles actionable.

| Principle | Statement | Rationale | Implications |
|---|---|---|---|
| PEP — Progressive Extensibility | Design for evolution; implement demonstrated needs. | Avoid expensive lock-in and speculative complexity. | Record meaningful extension seams and non-goals; defer unused infrastructure and abstractions. |
| PIE — Intellectual Elevation | AI augments human thought and implementation rather than replacing judgment. | Goal-setting and knowledge development are human intellectual work. | Make trade-offs, uncertainty, proposed changes and validation visible for review. |
| [PND — Necessary Determinism](../foundations/01-foundations.md#pnd--principle-of-necessary-determinism) | Enforce constraints necessary for compatibility and integrity; leave contextual meaning flexible. | Avoid needless adoption barriers. | Strict shared structure, extensible metadata, explicit uncertainty and security boundaries. |
| Human-first source documentation | Source and scripts must teach a human developer how to understand and maintain them. | AI-generated work must not make human maintainers dependent on an agent. | Apply [ENG-DOC-01](source-documentation.md): substantial inline comments, doc blocks, usage and maintenance explanations, and human review. |
| Evidence and traceability | Preserve the chain from objective to requirement, decision, behavior and evidence. | Decisions and claims must remain understandable beyond a conversation. | Link stable IDs and sources; distinguish observed behavior from assumptions. |
| Single authoritative responsibility | Each maintained documentation type has a clear purpose. | Duplicated normative content drifts. | Link to its owner instead of restating it; reconcile conflicts deliberately. |
| [Representation Independence](../foundations/01-foundations.md#representation-independence) | Reuse standards without coupling the framework's fundamental responsibilities to their internal representations. | Reduce reinvention without surrendering architectural independence. | Preserve clear contract boundaries; reuse native tooling; defer additional adapters until justified by PEP. |
| [KNP — Knowledge Normalization Principle](../foundations/01-foundations.md#knp--knowledge-normalization-principle) | Normalize authoritative identities and relationships; allow traceable descriptive redundancy. | Avoid competing source claims without impeding focused discovery. | Reuse stable identifiers and source mappings; do not mandate relational storage or speculative joins. |
| Portable, readable artifacts | Prefer version-controlled, human-readable source and open conventions. | Humans and agents should both participate; projects should not depend on one host. | Markdown, DOT and Mermaid; provider-neutral rules with tooling only as justified. |
| Deterministic verification | Automate repeatable structural and behavioral checks where practical. | Neither generated prose nor a model's confidence proves correctness. | Maintain reusable checks, disclose coverage and observed failures. |
| Incremental change | Review small, coherent changes with explicit boundaries. | Reduces churn and helps isolate consequences. | Versioned proposals and branch review; no required ceremony for routine edits. |

These principles are not a claim of formal compliance with any external framework.

## Architecture method: TOGAF-inspired and scaled

Borrow TOGAF's disciplined progression from vision through architecture, requirements, implementation planning and change management. Scale artifact detail to the problem. Do not require every ADM phase, enterprise governance board, or business/data/application/technology view to produce a separate document.

- Discover drivers, stakeholders, goals, constraints, quality attributes and non-goals.
- Determine relevant requirements, risks, alternatives and the baseline versus target.
- Describe conceptual and logical boundaries before committing to detailed implementation choices.
- Select architectural views appropriate to the audience; record significant decisions and unresolved assumptions.
- Plan incremental implementation and validation; update decisions and reference architecture as evidence emerges.
- Revisit requirements and the architecture when an actual change warrants it.

Architecture is iterative. An exploratory spike, where justified, can inform design without becoming production code or an approved requirement.

## Visualization: C4, DOT and Mermaid

Use C4 as the main vocabulary for structural views. The scope and audience of each view must be clear.

| View | Intent |
|---|---|
| System context (L1) | People, the system of interest and directly connected external systems. |
| Container (L2) | Runtime/application and data-store boundaries inside a software system, where such boundaries exist. |
| Component (L3) | Responsibilities inside a single container where detail adds value. |
| Code (L4) | Implementation structure only when it materially aids understanding. |

Do not invent applications, databases or services for a service-optional/file-based framework merely to fill C4 levels. Conceptual domain, logical artifact, lifecycle, dynamic/sequence and deployment views can supplement C4 and must be labeled for what they are. Prefer context and a useful logical view during discovery; add real container/component views when justified.

- Graphviz DOT is preferred for maintained structural diagrams needing precise layout; keep `.dot` source next to the relevant architecture or under its diagrams directory.
- Mermaid is preferred for inline Markdown workflows, sequences and simple views. Use ordinary Mermaid flowcharts for C4-style diagrams when renderer support for specialized syntax is uncertain.
- Title each view, state its scope/status, label people/system/container types, explain node responsibilities and directional relationships, and distinguish external elements and boundaries. Provide a legend where visual encoding is meaningful; do not rely on color alone.
- Generated SVG/PNG is a derivative only. If committed for review/readability, regenerate from source in the same change. Do not maintain duplicate independent DOT and Mermaid copies of every diagram.
- Render/check changed views where possible; note if not rendered. Keep labels readable at normal viewing size.

See [architecture template](templates/architecture.md), [C4 context DOT](templates/c4-context.dot) and [C4 container DOT](templates/c4-container.dot). The examples are placeholders, not Formula.Knowledge runtime architecture.

## Documentation ownership and organization

| Artifact | Authority and location |
|---|---|
| README | Durable project purpose, entry points and usage; root `README.md`. No chronological WIP diary. |
| Principles / vision | Stable motivations and design values; currently `docs/foundations/01-foundations.md`. |
| Requirements | Objectives, constraints and acceptance intent; currently `docs/project/04-mvp-requirements.md` for candidate MVP behavior. Maintained development requirements belong in [OpenSpec](../../openspec/specs/). |
| Domain vocabulary | Definitions and consistent terms; `docs/reference/domain-vocabulary.md`. |
| Logical data model | Entity relationships, naming and draft fields; `docs/architecture/logical-data-model.md`. |
| Architecture | Reviewed structural and logical design; currently `docs/architecture/03-architecture.md`. Future focused views under `docs/architecture/` as needed. |
| Decisions | Why a consequential choice was made; currently `docs/decisions/02-discovery-and-decisions.md`. Individual maintained ADRs also live in this directory. |
| Public FAK Specification | Each `specification/versions/<version>/` contains `SPEC.md` for normative meaning and conformance and `schemas/` for structural constraints. The stable release index provides navigation. Publish together; conflicts block release (D028). Examples and code cannot supersede either. |
| Development specifications | Once initialized, `openspec/specs/` owns maintained behavior; `openspec/changes/` owns proposed deltas until reviewed/implemented and archived according to the adopted workflow. |
| Research | Evidence, references, fit-gaps and recommendations under `docs/research/`; does not automatically set policy. |
| Roadmap | Planned sequencing, deferred work and open issues; currently `docs/project/05-roadmap.md`. |
| Validation | Actual results, context/revisions, evidence and known limitations under `docs/validation/` when useful. |
| Guides | How to use and contribute; root CONTRIBUTING or `docs/guides/` when needed. |

The existing numbered documents remain authoritative for their current scope. Avoid migrating them just to match a directory convention. Create future directories on demand, link to new owners and explicitly retire duplicated normative sections when transitioning. Git and PR history are change history; do not duplicate every commit in prose.

## README convention: a durable introduction

The root README is the project's front door. It should provide a concise, durable, reader-oriented introduction to purpose, value, capabilities and adoption, and direct readers to maintained documentation. It is not a chronological record of development.

For specification-first projects, link to the stable release index for the current contract and its status. Use one maintained example to show the smallest useful adoption path and state which tooling is available today. Add more routes as readers need them.

Use the [README template](templates/readme.md) as a guide, not an obligatory section checklist.

| Recommended section | Responsibility |
|---|---|
| Project name and overview | Identify the project and what it does. |
| Motivation | Explain the problem and why the project is useful. |
| Capabilities | Describe what is available; label planned capabilities explicitly. |
| Getting started | Offer the shortest practical adoption path; if not yet usable, direct readers to the appropriate design material. |
| Documentation | Link to authoritative resources instead of reproducing them. |
| Contributing and support | Direct readers to contribution guidance and existing help channels. |
| License | Identify actual licensing terms, when established. Never invent a license. |

Optional additions include a concise example, high-level illustration, meaningful badges, ecosystem relationships and an accurate maturity statement. Omit empty sections, placeholders, misleading feature claims and badges without evidence. Keep installation or usage examples current when applicable.

Update the README when the project's purpose, actual capability, adoption path, relevant documentation navigation or maturity materially changes, not for every commit or task. A concise maturity statement is useful; dated phase journals, daily progress, work queues, research notes, detailed specifications and decision history belong in their respective authoritative artifacts. Use Git/PR history for change history and release notes or a changelog for released changes when justified.

## Technical documentation: Diátaxis-inspired

Use the reader's need to guide documentation content. Diátaxis complements our architecture and specification conventions rather than replacing them.

| Documentation type | Reader need | Example |
|---|---|---|
| Tutorial | Learn through a guided experience. | Create a first knowledge base. |
| How-to guide | Accomplish a specific task. | Validate a catalog or move an unit. |
| Reference | Find precise, authoritative facts. | Contract fields, allowed values or CLI syntax. |
| Explanation | Understand concepts, rationale and trade-offs. | Why federation and stable identity matter. |

Separate these purposes when doing so improves clarity; use links between them and the canonical architecture, ADR and specification artifacts. A README is a navigation and orientation aid, not a replacement for these four forms. A single concise guide can suffice for a small project; do not create empty directories or force existing documentation into four folders. Introduce resources according to demonstrated user needs, consistent with PEP.

## Requirements, decisions and specifications

- Use stable, human-readable identifiers (suggested `REQ-001`, `ADR-001`, `SCN-001`), allocated within the project and not reused. Preserve existing D001–D011, O01–O13 and MVP-01–MVP-08; reference them directly rather than retroactively renumbering. Scenario IDs or stable scenario names can be used when useful; do not require an ID for every sentence.
- Requirements describe outcomes/constraints and measurable acceptance; separate design decisions and implementation tasks. Quality attributes should name a measurable target or an explicit unknown.
- ADRs describe context, drivers, alternatives, decision, rationale, consequences, scope and status. Proposed decisions are not accepted until reviewed. Preserve superseded decisions with links to replacements; do not silently rewrite history.
- Use Gherkin-style Given/When/Then scenarios for observable behavior, including relevant failure paths. For each accepted behavioral ADR, update the authoritative requirements and scenarios in the same reviewed change, or identify existing coverage using stable references. Record intentional deferrals with a review trigger; non-behavioral decisions do not require contrived scenarios. Use separate scenarios or Scenario Outlines for distinct alternatives, not unsupported `Or` step keywords. The MVP requirements hold candidate scenarios until the relevant implementation behavior is established in OpenSpec. Link from ADRs to the current scenario owner. Scenarios are not automatically executable tests. Use OpenSpec’s native Markdown form for development requirements. Preserve the separate authority of the public FAK Specification and schemas under [D028](../decisions/d028-fak-specification-and-versioning.md).
- Traceability is simple references, not a separate requirements-management tool: requirement → decision (when applicable) → architecture/specification → validation evidence. Allow many-to-many associations; avoid artificial links for trivial edits.
- Use one authoritative source per decision/requirement. Retain exploratory notes as historical, clearly labeled evidence. Keep planned, accepted, implemented and verified statuses distinct.

Templates: [ADR](templates/adr.md) and [requirement/spec](templates/requirement-spec.md).

## Human-first source documentation

[ENG-DOC-01 — Human-first source documentation standard](source-documentation.md) is mandatory for all maintained code, scripts, tests, schemas and technical examples. Source itself is a teaching artifact; self-documenting naming and generated API references alone are insufficient. Use detailed language-appropriate doc blocks, explanatory inline comments and practical usage/maintenance instruction, especially where a human may not know the language or runtime. Maintain documentation alongside behavior and review it for human comprehension, not comment density. This is a non-behavioral engineering quality requirement with its own review criteria.

## Review and maintenance

The [contribution workflow](../../CONTRIBUTING.md) and [agent guidance](../../AGENTS.md) implement these conventions. Test changed artifacts and verify cross-references; record scope, commands, results and limitations. Prefer ordinary Markdown and Git review over custom documentation infrastructure or elaborate templates.

These conventions can evolve through reviewed changes in this repository. A separate ecosystem standards repository, packaged skills and automated policy enforcement are deliberately deferred until justified.

## Reference methodologies

- [GitHub — About READMEs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes)
- [Make a README](https://www.makeareadme.com/)
- [Diátaxis](https://diataxis.fr/)
- [TOGAF — The Open Group](https://www.opengroup.org/togaf)
- [C4 model — diagrams](https://c4model.com/diagrams)
- [Graphviz DOT language](https://graphviz.org/doc/info/lang)
- [Mermaid documentation](https://mermaid.js.org/)
- [Gherkin reference](https://cucumber.io/docs/gherkin/reference/)
- [OpenSpec](https://github.com/Fission-AI/OpenSpec)

Our practices are tailored conventions inspired by these resources, not claims of certification or conformance.
