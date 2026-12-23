---
type: Reference
title: Architectural scenario exercises
description: Worked exercises for evaluating FAK principles, trade-offs and interoperability.
x-fak-source-id: architectural-scenario-exercises-source.c00ace3e-392a-4b73-86d8-f9836fa5c77e
status: draft
tags:
  - architecture
  - validation
  - architectural-principles
---

# Architectural scenario exercises

These worked design exercises apply the [scenario-driven architectural validation method](../foundations/01-foundations.md#scenario-driven-architectural-validation). Each starts with a practical tension, compares choices, and identifies evidence worth gathering. The [candidate MVP Gherkin scenarios](../project/04-mvp-requirements.md) separately describe expected observable behavior. Future specification conformance tests will check applicable requirements, and executable software or behavioral evaluations will supply evidence about particular implementations or agents.

## A. Standalone base and sophisticated federation

- **Scenario and tension.** A technician wants to maintain a small set of procedures offline. Several partner teams later want to discover some of those procedures across independently maintained bases. PEP, PND and the FAK vision challenge the assumption that federation requires every participant to set up a registry or service from the start.
- **Alternatives.** Require shared infrastructure for every base, keep each base entirely isolated, or let a standalone base add shared relationships and discovery mechanisms as needed.
- **Invariant and variation.** A reader can identify the base and its catalog and discover a unit through the declared relationships. A base can decide whether to advertise a vocabulary, join a registry or share a unit.
- **Conclusion.** A standalone base is useful on its own. Optional registries, vocabularies and references support more elaborate arrangements while leaving core maintenance with each base. See [D013](../decisions/d013-catalog-centered-knowledge-base.md) and [D021](../decisions/d021-minimal-manifest-and-registry-contracts.md).
- **Evidence and limit.** Open a base directly, then exercise an authorized cross-base reference with and without a registry. The [federation pilot](../../examples/feasibility/README.md) records local exercises. This does not establish remote provider behavior or usability at federation scale.

## B. UUIDs and opaque identity

- **Scenario and tension.** Two teams already issue stable identifiers differently. A shared unit moves to another base while its managed source still serves several units. PND, PEP and Representation Independence ask whether requiring a UUID generator buys interoperability both teams could already provide.
- **Alternatives.** Require UUIDs, use a local name scoped to the current base, or accept a participant-assigned opaque identity under a common comparison rule.
- **Invariant and variation.** A base has unambiguous unit lookup within its catalog. A reference or redirect preserves the exact unit identity across hops. A managed-source relationship verifies a separate identity. Participants may select a durable identity mechanism, use UUIDs as an informative default and change descriptive wording over time.
- **Conclusion.** The opaque identity component of the identifier supplies equality across location changes. The qualified address supplies the route. Scope checks can reveal competing claims, and comparison needs no knowledge of the generator. See [D014](../decisions/d014-document-owned-identity.md) and [D027](../decisions/d027-unit-source-identity-and-vocabulary.md).
- **Evidence and limit.** Try a UUID-shaped identity and a non-UUID identity, move each unit, and verify continuity and rejection of a different target identity. Verify separately that two units can share a managed source without inheriting its identity. The current fixtures exercise UUID-shaped values. A same-identity result cannot establish authenticity, semantic equivalence or global uniqueness.

## C. Metadata vocabulary and community governance

- **Scenario and tension.** Two laboratories want the same meaning for “reviewed.” A third base uses different terms, and a fourth carries no vocabulary. A registry wants to list only bases following its community convention. PND, PEP and [Descriptive Metadata, Contextual Interpretation](../foundations/01-foundations.md) ask where interoperability needs shared meaning and where a community rule should stop.
- **Alternatives.** Put one classification vocabulary in the core, let each base define terms without sharing them, or allow bases to advertise shared meanings and registries to choose local admission criteria.
- **Invariant and variation.** The FAK core and relationship rules hold for each base. Bases can use a shared vocabulary, use another or omit it. A registry can apply a local criterion while authorization stays independently governed.
- **Conclusion.** The same vocabulary can be referenced by both laboratories through their catalogs. Bases outside the registry retain their ability to participate. See [D020](../decisions/d020-minimal-core-and-extensible-vocabulary.md) and [D021](../decisions/d021-minimal-manifest-and-registry-contracts.md).
- **Evidence and limit.** Check the vocabulary relationship in each advertising base, then demonstrate that a base without the vocabulary can be assessed independently after failing a registry’s admission check. Review whether a reader distinguishes the meanings of “reviewed” across sources. This exercise gives no assurance about the quality of a community’s definitions or the reliability of its knowledge.

## D. A manifest advertises the base and its choices

- **Scenario and tension.** A maintainer provides an identity, contract version, catalog and home and vocabulary links. The Markdown body explains local review practices. Another manifest’s prose claims that a home is available, but its declared relationship has no eligible target. PEP, PND and Representation Independence challenge how much a reader can infer from the document.
- **Alternatives.** Infer conformance from prose, introduce an additional capability declaration system, or use declared fields for machine-checkable relationships and prose for human orientation.
- **Invariant and variation.** The applicable structures and relationship checks determine what is established. Maintainers choose how much guidance to write and which optional relationships to publish.
- **Conclusion.** Read declarations for identity, version and relationships. Read the body for orientation and implementation notes. Assess the claims against observable evidence and report what remains unverified. See [D021](../decisions/d021-minimal-manifest-and-registry-contracts.md) and [D028](../decisions/d028-fak-specification-and-versioning.md).
- **Evidence and limit.** Compare a valid manifest and one with a conclusively missing advertised unit while holding the prose constant. The applicable relationship check should distinguish them. A manifest and its validation results establish no assurance of factual accuracy, trust or authorization.

## E. Different implementations, shared interoperability

- **Scenario and tension.** A file-based publisher exposes an OKF source and labels entries by audience. Another team uses a provider-native unmanaged source and labels entries by domain. Their consumers support different optional features. PND and Representation Independence ask for enough shared behavior to exchange and interpret the core.
- **Alternatives.** Require uniform metadata, tooling and source representation, allow every reader to invent relationship semantics, or test invariant behavior while varying permitted implementation choices.
- **Invariant and variation.** Both consumers apply the same rules to shared identities, declared relationships and authorized retrieval. They preserve available source provenance and disclose unsupported or inaccessible checks. Metadata, source choices, tooling and optional behavior can differ.
- **Conclusion.** Compare observable results for supported shared behavior. A reader can leave an unfamiliar attribute uninterpreted without discarding the unit. See [D020](../decisions/d020-minimal-core-and-extensible-vocabulary.md), [D023](../decisions/d023-layered-validation-and-versioned-contracts.md) and [D026](../decisions/d026-consumer-security-and-provenance.md).
- **Evidence and limit.** Give both consumers a valid reference and a wrong-target case. Check equality and resolution results at the same authorized scope. Review separately whether each summary stays relevant and communicates unknowns. A passing pair of cases does not establish parity across every provider, feature or agent response.

## F. Interpreting a proprietary document locator

- **Scenario and tension.** A maintenance catalog refers to `DMS:Manual-7021` in a proprietary document management system. Its collection guidance describes the locator, and its existing descriptive attributes are explained by an advertised vocabulary. Some consumers have a separately configured document-system connector and others do not. PND and Representation Independence ask whether these participants need a universal locator classification to share the catalog.
- **Alternatives.** Require a FAK provider type, guess from the spelling alone, or use the existing guidance as context and let an independently configured capability determine whether it can interpret the locator.
- **Invariant and variation.** The source locator and unit identity keep their existing meanings. Consumers may interpret the locator differently only insofar as their configured capabilities can establish the intended source. If the hints conflict or the capability is absent, source verification remains unverified. Authorization is checked independently before every retrieval hop.
- **Conclusion.** Existing guidance is sufficient to communicate intended interpretation. It cannot install a connector, grant access or require a new field. See [D017](../decisions/d017-source-locators-and-registry-free-resolution.md), [D020](../decisions/d020-minimal-core-and-extensible-vocabulary.md) and [D026](../decisions/d026-consumer-security-and-provenance.md).
- **Evidence and limit.** Review synthetic cases with a configured permitted capability, a denied route and no supported interpretation. Compare independently established findings and expected no-fetch behavior. This exercise does not demonstrate a connector or access to a real proprietary system.

## Scenario evaluation summary

| Exercise | Principles exercised | Required invariants | Permitted variation | Potential evidence |
|---|---|---|---|---|
| A. Standalone and federated use | PEP, PND, FAK vision | Base discovery and unit relationships | Registry, vocabulary and federation participation | Direct and registry-assisted local fixture checks |
| B. Opaque identity | PND, PEP, Representation Independence | Exact equality, continuity, independent source identity | Identity generation and readable descriptors | Mixed identifier cases, relocation and mismatch checks |
| C. Shared vocabulary | PND, PEP, Descriptive Metadata, Contextual Interpretation | Shared core and locally scoped admission | Vocabulary, conventions and enforcement tooling | Independent base and registry admission assessments |
| D. Manifest claims | PND, PEP, Representation Independence | Declared version and applicable structural and relationship checks | Informative prose and optional relationships | Paired manifest assessments with the same prose |
| E. Independent implementations | PND, Representation Independence | Supported shared semantics, authorization and provenance | Metadata, sources, tooling and optional behavior | Cross-implementation checks and human review of summaries |
| F. Proprietary locator interpretation | PND, Representation Independence | Independently configured interpretation and authorization | Provider capabilities and descriptive guidance | Permitted, denied and unsupported cases with synthetic locators |

Suggested evidence remains prospective unless linked to recorded observations. These exercises can expose weaknesses and guide acceptance coverage. Each conclusion is bounded by its scenario and evidence.
