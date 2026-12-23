---
type: Architecture Decision
title: "D028 — FAK naming, public specification and versioning"
description: "Establish the public FAK contract, extension namespace and lightweight versioned release practices."
x-fak-source-id: d028-fak-specification-and-versioning-source.f25a67a4-a66f-4b9d-be75-13346c330a77
status: draft
tags:
  - versioning
  - okf
  - architecture
---

# D028 — FAK naming, public specification and versioning

**Status:** Founder-agreed direction during specification preparation; effective upon maintainer-approved merge.

## Decision and rationale

Formula for Agentic Knowledge (FAK) is the standard/framework name; Formula.Agentic.Knowledge remains the repository and project name. The name emerged collaboratively, with a playful association with FAQ; it is not a claim of a registered mark. The introductory language is an open, technology-independent specification for organizing, identifying, discovering and sharing contextual knowledge between humans and AI agents. The founder selected Apache-2.0 for original project materials (see [D031](d031-licensing-and-contributions.md)); verify rights and notices before publication.

Use `x-fak-*` exclusively for FAK extensions of external standards, including `x-fak-source-id` on managed OKF sources and `x-fak-catalog-entry` on OKF catalog documents, plus `x-fak-knowledge-base` and `x-fak-registry` on their respective Markdown documents; retain native FAK field names (including `contract_version`) and nested relationships.

Maintain each FAK revision as one coherent publication unit under `specification/versions/<version>/`. Its independently scoped OKF bundle contains `SPEC.md`, the companion `schemas/` and verification and traceability for that exact revision. Associate the exact example corpus with the version and preserve it in the publication snapshot. Keep one authoritative copy of each published revision. `specification/README.md` provides stable release navigation and `CHANGELOG.md` records cumulative revisions. There is no enclosing OKF bundle at `specification/`. OpenSpec governs development proposals and maintained tool behavior, not the public specification itself. The founder approved the authority model: FAK normative prose owns semantics, applicability and conformance requirements; the JSON Schemas are normative companions for the machine-readable structural constraints. Publish them together. Disagreement is a specification defect that blocks publication until reconciled; neither examples nor reference implementation behavior overrides the contract. ADRs record rationale. OpenSpec tracks development proposals, implementation behavior and change management. The reference validator implements the applicable deterministic requirements. Update all affected artifacts in the same reviewed contract change. No custom synchronization engine or specification generator is required.

Use Semantic Versioning 2.0.0 for the FAK contract. Tool versions, the supported OKF revision and source revisions are independent. The initial specification draft is `0.1.0-draft.1`. There are no published FAK contracts or external compatibility commitments, so the first specification can start at the initial minor version. Subsequent drafts in this series can increment the numeric prerelease identifier, for example `0.1.0-draft.2`. Use Git history for ordinary edits within an unreleased draft.

The first stable specification will be `1.0.0` once its compatibility commitments are defined and it is ready for publication. After stability, incompatible contract changes require a major increment, compatible additions a minor increment, and compatible fixes a patch increment. Document compatibility for any published 0.x revisions without implying stability. Preserve declared version inheritance and independent upgrade schedules. Report unsupported versions without guessing.

Use Git history, versioned release tags and GitHub Releases for immutable snapshots of prose and schemas together; do not move published tags or silently rewrite released assets. Use a changelog for substantive revisions, not the root README. GitHub Issues advertise feedback; OpenSpec tracks proposed changes. No standards board, website, certification or parallel-version support is required.

Use the project's [Versioned Knowledge Publication Pattern](../reference/metadata-vocabulary.md#versioned-knowledge-publication-pattern) for catalog discovery. The release index owns the mutable current designation. Each independently published revision owns a distinct managed source and independently identified units, with an optional link to a published predecessor. Existing identities survive changes to their locators. Publishing a successor does not rewrite historical artifacts or turn a predecessor into a redirect or deprecated source. This publication organization is project policy under KNP and PEP. It adds no universal contract fields or publication machinery.

## Standards selection for first-change exploration

Adopt [BCP 14 (RFC 2119/8174)](https://www.rfc-editor.org/info/bcp14/) normative terminology; [JSON Schema 2020-12](https://json-schema.org/draft/2020-12/json-schema-core) for portable structure; [YAML 1.2](https://yaml.org/spec/1.2.2/) with Core Schema scalar interpretation and safely parsed JSON-compatible logical data as defined in [D023](d023-layered-validation-and-versioned-contracts.md#safe-yaml-parsing); [URI RFC 3986](https://www.rfc-editor.org/rfc/rfc3986) where appropriate (do not impose URI syntax on native file paths or selectors), and [ABNF RFC 5234](https://www.rfc-editor.org/info/rfc5234/) for exact identifier/address grammar. Pin the supported [OKF](https://github.com/open-knowledge-format/open-knowledge-format) revision rather than adopting upstream changes automatically. Use [SemVer 2.0.0](https://semver.org/) for contract releases. Specify exact applicability, dialect, parsing and compatibility during the first change; not all provisions of each external document become FAK requirements.

Informative references include [UUID RFC 9562](https://www.rfc-editor.org/rfc/rfc9562.html) for the recommended default identity mechanism. Additional precedents: [SKOS](https://www.w3.org/TR/skos-reference/), [PROV-DM](https://www.w3.org/TR/prov-dm/), [W3C Manual of Style](https://www.w3.org/guide/manual-of-style/). No mandatory RDF/OWL stack or external standards governance model.

## Trace and alternatives

D012/D014/D021/D023/D027 remain applicable; D028 replaces the provisional extension name. Candidate MVP-01 and MVP-07 cover managed identity and supported versions. The rename and publication policy are contract/editorial decisions, not evidence of released tooling. Alternatives rejected: coupled tool/contract releases, permanent pre-publication alias, redundant copies of the same revision and specification defined by implementation code.
