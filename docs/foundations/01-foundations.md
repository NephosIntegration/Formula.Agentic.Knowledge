---
type: Project Foundations
title: "Foundations: vision, philosophy and design principles"
description: "The project's vision, ecosystem, PEP, PIE, KNP, PND and supporting principles."
x-fak-source-id: project-foundations-source.b012f22e-5a18-4c34-a70d-7345b5509c42
status: draft
tags:
  - architectural-principles
  - architecture
  - agentic-engineering
---

# Foundations: vision, philosophy and design principles

**Status:** Discovery baseline; terminology and wording may be refined through review.

## Vision

**FAK should make the simple things simple and the sophisticated things possible.**

A standalone knowledge base should be straightforward to create, maintain and consume. The same small, dependable interoperability foundation should let independently governed participants build a sophisticated federation as their needs grow. Carry this objective into the public specification introduction. PEP and PND limit required machinery, PIE keeps people in charge of adoption, KNP preserves authoritative relationships, and Representation Independence gives implementations room to differ.

Formula for Agentic Knowledge (FAK), developed in the Formula.Agentic.Knowledge repository, is a domain-neutral framework for organizing, governing, discovering, managing and consuming knowledge in human and agentic environments. Here "governing" means providing conventions and information that support governance; it does not imply a mandatory governance engine or centralized authority.

Engineering is the founder's primary initial application. As Joshua Williams put it during discovery, "I am an engineer and I engineer my way through the world." The project applies engineering discipline to agentic assistance rather than restricting the knowledge itself to engineering.

Knowledge should remain intelligible and useful to both humans and agents, independent of how it is physically maintained or presented. A future website, publication, MCP endpoint or semantic index can present or retrieve the same knowledge without defining what that knowledge is.

## Broader ecosystem

The Formula brand belongs to the founder's personal Nephos Integration work (with Formula.SimpleRepo as an existing example). The Formula.Agentic.* namespace is for the independent agentic ecosystem, not a fork of an employer's implementation.

Potential ecosystem boundaries (illustrative, not commitments to create repositories):

| Component | Role |
|---|---|
| Formula.Agentic | Umbrella initiative and shared architectural philosophy |
| Formula.Agentic.Knowledge | Knowledge framework, contracts, reference workflows and validation |
| Formula.Agentic.CLI.EngAI | Potential engineering environment and developer tooling; a consumer or integrator |
| Formula.Agentic.Knowledge.MCP or Formula.Agentic.MCP.Knowledge | Potential MCP exposure; naming and architecture deferred |
| Formula.Agentic.* | Other future skills, agents, tooling, runtime or experiments as justified |

Knowledge is independently useful; adoption must not require EngAI, a particular agent platform, APM, MCP or other Formula components. Existing systems and future third-party tools may participate. The independent initiative shares general engineering lessons with other work, not private code, knowledge, credentials or policies.

## Founder's reflection — AI and intellectual engagement

The following is a faithful editorial synthesis of Joshua Williams's original reflection in the discovery conversation, not a claim of world-first invention or a verbatim quotation.

As AI becomes increasingly capable, some people are tempted to stop thinking and become subservient to technology, delegating their intellectual engagement along with their implementation work. The better opportunity is to elevate our own thinking: to concentrate on creativity, problem-solving, establishing goals, developing and organizing understanding, and directing intelligent assistance.

The very breadth of AI's intelligence and available information creates a need for focus. We need disciplined ways to capture what we have learned, clarify what matters for a particular objective, and bring the relevant context back into the collaborative process. AI can be a partner in exploration and focused rubber-ducking, helping us articulate ideas, question assumptions, refine our reasoning and accelerate implementation. It should not remove the human from that work.

A knowledge framework makes this collaboration durable beyond a single conversation. It lets individuals develop knowledge and share it with other individuals, teams, organizations and agents. Organizing knowledge is itself a form of intellectual work.

Perhaps paradoxically, the extraordinary breadth of intelligence and information available through AI creates a greater need for specificity. As we pursue particular goals, we need intentional mechanisms for capturing, organizing and selectively introducing relevant knowledge, narrowing the context of AI's vast capabilities toward the details that matter to our objectives. The opportunity is not simply to give AI access to more knowledge, but to thoughtfully direct its intelligence through focused, curated knowledge.

This need for intellectual focus is a fundamental motivation for Formula.Agentic.Knowledge and extends across disciplines wherever humans seek to accomplish meaningful objectives through partnership with AI.

One technical clarification: focusing or grounding an agent through retrieved context is distinct from retraining model weights. The framework does not require model training.

## Foundational principles

### PEP — Progressive Extensibility Principle

> Understand broader architectural possibilities, establish boundaries that permit evolution, and implement only the complexity justified by current requirements.

Anticipate possibilities, not implementations. Protect useful architectural boundaries, prefer simple and reversible decisions, and introduce complexity in response to evidence. The future possibility of a vector store, website or service is not a requirement to build one today. Equally, a simplistic implementation that makes identity dependent on storage or prevents reorganization would fail the spirit of PEP.

When evaluating a new abstraction, ask: what present problem does it solve; what future constraint does it avoid; what is the simplest useful implementation; what is the cost of adding it later; what maintenance burden would it introduce; and can we defer it safely?

### PIE — Principle of Intellectual Elevation

> Artificial intelligence should elevate human thought, creativity and problem-solving rather than replace human intellectual engagement. Humans remain active participants in establishing purpose, developing understanding, organizing knowledge and directing intelligent systems toward meaningful objectives.

The founder's reflection is the origin of this named principle in our project. The terminology was proposed collaboratively during discovery. PIE motivates focused retrieval, explicit provenance, intentional knowledge adoption, transparent uncertainty and human-agent feedback loops. An engineering application of PIE is [ENG-DOC-01 — human-first source documentation](../engineering/source-documentation.md): AI-assisted source and scripts must teach human maintainers rather than leave them dependent on the agent that produced them.

### PND — Principle of Necessary Determinism

> Enforce determinism where it is necessary to establish interoperability, integrity, security and predictable cooperation, while preserving interpretive flexibility where humans and intelligent agents can effectively reason through ambiguity. Constraints should solve demonstrated problems rather than merely eliminate variability.

**Founder's reflection — editorial synthesis of Joshua Williams's discussion, not a verbatim quotation or a claim of world-first invention.** Traditional deterministic software often needs rigid contracts because it cannot reliably interpret variation or ambiguity. Humans and probabilistic AI agents can work with context, variation and incomplete information, creating freedom to use fewer constraints. Organization still matters: we need enough shared structure and tooling to cooperate predictably and prevent chaos, while distinguishing incompatibility from harmless diversity. Overly restrictive rules may actively discourage adoption. The opportunity is to constrain what must be interoperable, rather than every detail an intelligent participant could reasonably interpret.

**The objective is interoperability, not uniformity for its own sake.** Before making a rule mandatory, ask what could go wrong if two participants made different choices. Distinguish three cases.

- **Mandatory interoperability requirements** address a specific ambiguity, incompatibility, integrity problem or security risk. Before using `MUST` or `MUST NOT`, explain the failure the rule prevents and why a recommendation would be insufficient.
- **Recommended authoring practices** help people read, write and maintain knowledge. Use normative `SHOULD` when departing from a recommendation has meaningful consequences that authors need to weigh. Give purely aesthetic preferences as informative guidance.
- **Permitted representational variation** leaves participants free to express the same information in different ways. Consumers and validators must accept permitted variations, even when their own authoring conventions differ.

For example, lowercase can make descriptors visually consistent. Descriptor spelling has no effect on identity. Producers choose a stable spelling for the opaque identity component, and exact comparisons avoid disagreements between readers. Structural field names serve a different purpose. A mapping can contain both `id` and `ID` with different values. Exact field names prevent readers from disagreeing about which value governs.

PND complements PEP: PEP limits speculative capabilities; PND limits unnecessary constraints. KNP governs authoritative relationships and redundancy; Representation Independence preserves freedom of representation. Neither human nor AI interpretation is infallible; report uncertainty rather than fabricating resolution.

Participants choose which optional capabilities, relationships and mechanisms to adopt. The adopter assumes applicable conformance, maintenance and operational responsibilities within its declared scope. Within that scope, behavior needs to be predictable wherever participants rely on it to cooperate.

Each knowledge base and registry governs its own resources, identities, policies, contract version and maintenance. References, registry membership and advertised relationships transfer no governance and create no transitive adoption or operational obligations. Consumers choose which contract versions, relationships and optional behaviors to support within their claimed roles. Unsupported behavior can limit specific operations or assessments. Unrelated checks retain their own results. Disclose any resulting assessment limits.

#### Justifying mandatory constraints

For a significant `MUST` or `MUST NOT`, record the concrete failure it prevents and the interoperability, integrity, security or ambiguity concern at stake. Explain why guidance would be insufficient and why the proposed constraint is the least restrictive practical choice. Compare realistic alternatives, including whether they preserve the same guarantee, and state available workarounds and the consequences of omitting the requirement. Identify who is obligated and when. A rule may govern every conforming artifact, a particular relationship, an adopted capability or a specific role claim. Scale the rationale to the consequence of the decision.

When an implementation departs from the proposed approach, distinguish three outcomes.

- An alternative allowed by the contract preserves equivalent interoperability.
- The participant can still cooperate with reduced functionality or assurance and disclose that limit.
- The participant cannot claim the affected conformance behavior.

The [identity assessment](../decisions/d014-document-owned-identity.md#identity-requirement-assessment) illustrates this discipline. Stable local record lookup and continuity across an explicitly claimed move prevent different failures. The justification must show which identities each behavior needs and assess the cost of imposing them on standalone participants.

Apply strict required fields, identity grammar, role relationships and applicable referential checks. Keep domain metadata, selectors, relevance, descriptions and categorization flexible; preserve unknown permitted attributes. Security and permissions remain explicit consumer responsibilities, not fuzzy judgments delegated to untrusted content. See [D030](../decisions/d030-conformance-roles-and-extension-boundaries.md) and existing D018/D020/D023/D026. PND is a design principle, not a separate executable capability.

## Supporting principles and design maxims

These arise from the discussion; not all were explicitly adopted as formal named principles. Representation Independence, the Principle of Necessary Determinism (PND) and the Knowledge Normalization Principle (KNP) were explicitly endorsed by the founder following the OKF adoption and identity/cardinality reviews. Other names and concise formulations below are synthesis proposals reflecting agreed architectural directions.

| Principle | Meaning |
|---|---|
| Contextual Integrity | Knowledge may be independently discoverable without being independently interpretable. Preserve its meaningful surrounding context. |
| Strategic Knowledge Boundaries | Partition knowledge intentionally for focus, ownership, maintenance or reuse; prescribe no universal partitioning strategy. |
| Knowledge Mobility | Allow reorganizing, relocating and reclassifying knowledge without losing stable identity, provenance or meaningful relationships. |
| Goal-Oriented Focus | Scope discovery to the knowledge bases relevant to an objective; progressively narrow from base metadata to catalog to actual knowledge. |
| Descriptive Metadata, Contextual Interpretation | Make characteristics and vocabulary available without universally prescribing decision policy; authority is contextual, not execution permission. |
| Canonical Integrity | Reference one maintained logical unit from multiple contexts instead of maintaining competing copies of its authoritative content. |
| [KNP — Knowledge Normalization Principle](#knp--knowledge-normalization-principle) | Normalize authoritative knowledge and relationships; permit intentional, traceable descriptive redundancy and derived representations for discovery and consumption. |
| Intentional Adoption | Creation, discovery or feedback is not automatic admission into maintained knowledge; curation and validation precede adoption. |
| [Representation Independence](#representation-independence) | Preserve architectural independence when adopting external standards; keep knowledge identity and interpretation independent of storage, retrieval and publication media. |
| Deterministic Conformance | Reuse executable structural validation rather than trusting the LLM to invent or consistently apply checks. |
| Individual-first, Collaboration-ready | Individuals are fundamental contributors; design to accommodate collaboration through existing tools before adding organizational infrastructure. |

These reinforce other working design values: simplicity, human readability, provider independence, independent evolution, portability, evidence-driven development and progressive complexity.

### Representation Independence

> Adopt standards without surrendering architectural independence. Reuse their capabilities without unnecessarily coupling the fundamental responsibilities of our framework to their internal representations.

This founder-endorsed supporting principle applies PEP to standards adoption and extends the earlier Presentation and Storage Independence maxim. A suitable standard should reduce invention and maintenance effort, not become the definition of the problem our framework solves. Respect the standard's native semantics where it is used; keep our own logical responsibilities and identity contracts distinct from its representation-specific details.

**Rationale:** Standards, formats and tooling can evolve independently of the knowledge and responsibilities they help represent. Preserve the ability to adapt deliberately without requiring a wholesale redesign of the framework or needless duplication of an external specification.

**Implications:**

- Use OKF as the preferred internal knowledge representation, not as the definition of a knowledge base, catalog, registry, immutable identity or discovery scope. External canonical material may remain native to its own source ([D012](../decisions/d012-okf-adoption.md), [D013](../decisions/d013-catalog-centered-knowledge-base.md)).
- Reuse applicable native tooling and document conventions rather than duplicating them; keep Formula-specific conformance checks distinct from native format checks ([D023](../decisions/d023-layered-validation-and-versioned-contracts.md)).
- Keep logical identity, membership, relationships and provenance meaningful across changes in format, storage, retrieval or presentation. A representation migration may still require deliberate conversion, link repair and validation; independence is not a guarantee of lossless conversion or automatic compatibility.
- Under PEP, do not build speculative adapters, generalized provider layers or support for multiple internal formats until a concrete need warrants them. The selected representation can be an explicit MVP requirement without being an inseparable architectural dependency.

This principle clarifies existing design boundaries rather than adding new MVP behavior. Existing candidate acceptance coverage includes MVP-01's *Discover a catalog-only knowledge base*, *Adopt embedded knowledge in the selected internal representation* and *Discover embedded and external knowledge through one catalog*, and MVP-05's relocation behavior. See [candidate MVP requirements](../project/04-mvp-requirements.md).

### KNP — Knowledge Normalization Principle

> Maintain knowledge and its authoritative relationships without unnecessary duplication. Allow intentional descriptive redundancy and derived representations where they improve discovery, accessibility or consumption, provided their relationship to canonical knowledge remains identifiable.

This founder-endorsed supporting principle draws on relational data modeling and normalization as architectural reasoning, not a requirement to build a relational database or satisfy a named database normal form. It extends Canonical Integrity and complements PEP and Representation Independence.

**Rationale:** Separate independently meaningful knowledge identities, their memberships, their authoritative source mappings and their physical representations. Holding the same source claim or locator in several independently maintained places creates avoidable inconsistency and maintenance burdens. Conversely, catalog and registry descriptions exist to enable progressive discovery without retrieving every source. Deliberate descriptive redundancy is useful when its ownership and relationship to canonical knowledge are clear.

**Implications:**

- Maintain a designated canonical unit and source mapping; reuse the unit identity across catalogs instead of minting duplicate logical identities simply for membership.
- Treat a base identity plus unit identity as the unique catalog-record identity (D015); separate source identity, location and contextual selection from membership and immutable identity. Reuse resolvable relationships rather than duplicating canonical content or physical locators where doing so is practical.
- Preserve referential integrity and expose conflicting claims rather than silently merging them. Authorization and attribution remain independent responsibilities (D026); a matching identifier or valid relationship establishes neither trust nor access.
- Permit catalog/registry discovery descriptions, local annotations and traceable future caches, indexes and publications to differ appropriately from source content (D019/D020). Do not equate a collection-facing summary with a competing canonical claim; reconcile known stale source projections without automatic rewriting.
- Use the simplest useful cardinalities and integrity constraints. Do not introduce surrogate record IDs, a normalized physical database schema, mandatory joins, a synchronization service, or an exhaustive metadata ontology merely to emulate relational design.

See the [conceptual cardinality model](../architecture/03-architecture.md#knowledge-normalization-and-conceptual-cardinalities) for the relational analogy. KNP explains existing D014/D015/D019 and MVP-01/MVP-04/MVP-05/MVP-06/MVP-07 boundaries, and informs D027’s adopted unit/source identity distinction, explicit relationships and independently cataloged source selections.

## Scenario-driven architectural validation

An architectural principle earns its place by helping us make decisions. A realistic scenario can show where a principle protects interoperability, where a constraint goes too far, or where two design choices conflict. Scenario-driven architectural validation is a design and evaluation method.

1. **Identify the principle.** State the behavior it is meant to influence.
2. **Construct a realistic scenario.** Describe the participants, their objective and the tension they encounter.
3. **Identify the problem.** Explain what could fail or impose unnecessary work.
4. **Explore alternatives.** Include simpler choices and challenge the current design.
5. **Establish invariants.** Identify what must hold under every viable choice.
6. **Identify permitted variation.** Determine what participants can choose independently while preserving interoperability.
7. **Evaluate the result.** Walk through the scenario, including failure paths, and examine what each alternative asks of participants.
8. **Record evidence and consequences.** Capture the rationale, trade-offs, limitations, relevant acceptance scenarios and open questions. Distinguish proposed evidence from observations.

A scenario can reveal an interoperability failure, a contradiction, a missing extension point or a principle that offers little practical guidance. A useful outcome may be to relax a constraint, clarify a boundary, document a limitation or leave the choice with participants.

| Form of evaluation | What to examine |
|---|---|
| Deterministic conformance | Check static artifact and relationship conformance, including required structures, identity comparisons, relationship integrity and address syntax. Separately, test deterministic consumer behavior at the execution boundary. Verify authorization before retrieval and verify that an unauthorized reference or redirect hop causes no retrieval. Static JSON Schema validation cannot establish that enforcement. |
| Invariant-based interoperability | Vary identity generation, metadata vocabularies, optional capabilities or permitted representations. Check that participants preserve the same shared guarantees despite those differences. |
| Interpretive and qualitative evaluation | Use representative tasks, evidence and human review to assess relevance, context, uncertainty and whether an agent distinguishes recommendations from requirements and respects local conventions. Multiple responses can meet the same criteria. |

Architectural exercises compare designs and identify evidence worth gathering. Formal specification conformance tests check applicable requirements against the versioned contract. Executable software tests observe a particular implementation. Human or agent evaluations examine judgment and behavior against stated criteria. These forms of evidence complement one another. Each supports a claim within its own scope, and none proves the architecture universally correct.

See the [worked architectural scenario exercises](../validation/architectural-scenario-exercises.md) and the separate [candidate MVP acceptance scenarios](../project/04-mvp-requirements.md).

## Explicit non-claims

The framework does not make knowledge necessarily correct or complete; does not confer authority, credentials or access; does not guarantee an LLM will obey instructions; does not imply that every fact requires cataloging; and does not solve every possible domain's knowledge modeling needs in its first release.
