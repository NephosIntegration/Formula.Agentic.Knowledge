# Formula.Agentic engineering conventions

**Status:** Proposed for maintainer review; intended as ecosystem-wide guidance, with Formula.Agentic.Knowledge as the first adopter. The existing project discovery artifacts and requirements remain intact. These conventions govern developing Formula projects, not the interchange format or governance of knowledge assets.

## Purpose

Use enough architectural and documentation discipline to preserve reasoning and enable reliable human/agent collaboration, without turning the process into an enterprise bureaucracy.

## Architectural principles

The canonical explanations of PEP, PIE and knowledge-specific maxims currently live in [01-foundations.md](../01-foundations.md). The following applies them to project engineering. Statements describe our preferred practice; rationale and implications make the principles actionable.

| Principle | Statement | Rationale | Implications |
|---|---|---|---|
| PEP — Progressive Extensibility | Design for evolution; implement demonstrated needs. | Avoid expensive lock-in and speculative complexity. | Record meaningful extension seams and non-goals; defer unused infrastructure and abstractions. |
| PIE — Intellectual Elevation | AI augments human thought and implementation rather than replacing judgment. | Goal-setting and knowledge development are human intellectual work. | Make trade-offs, uncertainty, proposed changes and validation visible for review. |
| Evidence and traceability | Preserve the chain from objective to requirement, decision, behavior and evidence. | Decisions and claims must remain understandable beyond a conversation. | Link stable IDs and sources; distinguish observed behavior from assumptions. |
| Single authoritative responsibility | Each maintained documentation type has a clear purpose. | Duplicated normative content drifts. | Link to its owner instead of restating it; reconcile conflicts deliberately. |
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
| Principles / vision | Stable motivations and design values; currently `docs/01-foundations.md`. |
| Requirements | Objectives, constraints and acceptance intent; currently `docs/04-mvp-requirements.md` for candidate MVP behavior. Future maintained behavioral requirements belong in OpenSpec. |
| Architecture | Reviewed structural and logical design; currently `docs/03-architecture.md`. Future focused views under `docs/architecture/` as needed. |
| Decisions | Why a consequential choice was made; currently `docs/02-discovery-and-decisions.md`. Future individual ADRs under `docs/decisions/` when useful. |
| Specifications | Once initialized, `openspec/specs/` owns maintained behavior; `openspec/changes/` owns proposed deltas until reviewed/implemented and archived according to the adopted workflow. |
| Research | Evidence, references, fit-gaps and recommendations under `docs/research/`; does not automatically set policy. |
| Roadmap | Planned sequencing, deferred work and open issues; currently `docs/05-roadmap.md`. |
| Validation | Actual results, context/revisions, evidence and known limitations under `docs/validation/` when useful. |
| Guides | How to use and contribute; root CONTRIBUTING or `docs/guides/` when needed. |

The existing numbered documents remain authoritative for their current scope. Avoid migrating them just to match a directory convention. Create future directories on demand, link to new owners and explicitly retire duplicated normative sections when transitioning. Git and PR history are change history; do not duplicate every commit in prose.

## Requirements, decisions and specifications

- Use stable, human-readable identifiers (suggested `REQ-001`, `ADR-001`, `SCN-001`), allocated within the project and not reused. Preserve existing D001–D011, O01–O13 and MVP-01–MVP-08; reference them directly rather than retroactively renumbering. Scenario IDs or stable scenario names can be used when useful; do not require an ID for every sentence.
- Requirements describe outcomes/constraints and measurable acceptance; separate design decisions and implementation tasks. Quality attributes should name a measurable target or an explicit unknown.
- ADRs describe context, drivers, alternatives, decision, rationale, consequences, scope and status. Proposed decisions are not accepted until reviewed. Preserve superseded decisions with links to replacements; do not silently rewrite history.
- Use Gherkin-style Given/When/Then scenarios for observable behavior, including relevant failure paths. They are not automatically executable tests. Use OpenSpec's native Markdown requirement and scenario form once initialized (including the installed version's syntax and validation). Do not maintain duplicate normative specs in Markdown and OpenSpec.
- Traceability is simple references, not a separate requirements-management tool: requirement → decision (when applicable) → architecture/specification → validation evidence. Allow many-to-many associations; avoid artificial links for trivial edits.
- Use one authoritative source per decision/requirement. Retain exploratory notes as historical, clearly labeled evidence. Keep planned, accepted, implemented and verified statuses distinct.

Templates: [ADR](templates/adr.md) and [requirement/spec](templates/requirement-spec.md).

## Review and maintenance

The [contribution workflow](../../CONTRIBUTING.md) and [agent guidance](../../AGENTS.md) implement these conventions. Test changed artifacts and verify cross-references; record scope, commands, results and limitations. Prefer ordinary Markdown and Git review over custom documentation infrastructure or elaborate templates.

These conventions can evolve through reviewed changes in this repository. A separate ecosystem standards repository, packaged skills and automated policy enforcement are deliberately deferred until justified.

## Reference methodologies

- [TOGAF — The Open Group](https://www.opengroup.org/togaf)
- [C4 model — diagrams](https://c4model.com/diagrams)
- [Graphviz DOT language](https://graphviz.org/doc/info/lang)
- [Mermaid documentation](https://mermaid.js.org/)
- [Gherkin reference](https://cucumber.io/docs/gherkin/reference/)
- [OpenSpec](https://github.com/Fission-AI/OpenSpec)

Our practices are tailored conventions inspired by these resources, not claims of certification or conformance.
