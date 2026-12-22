---
type: Architecture Decision
title: "D028 — FAK naming, public specification and versioning"
description: "Establish the public FAK contract, extension namespace and lightweight versioned release practices."
x-fak-source-id: d028-fak-specification-and-versioning-source.f25a67a4-a66f-4b9d-be75-13346c330a77
status: draft
---

# D028 — FAK naming, public specification and versioning

**Status:** Founder-agreed direction during specification preparation; effective upon maintainer-approved merge.

## Decision and rationale

Formula for Agentic Knowledge (FAK) is the standard/framework name; Formula.Agentic.Knowledge remains the repository and project name. The name emerged collaboratively, with a playful association with FAQ; it is not a claim of a registered mark. The introductory language is an open, technology-independent specification for organizing, identifying, discovering and sharing contextual knowledge between humans and AI agents. The founder selected Apache-2.0 for original project materials (see [D031](d031-licensing-and-contributions.md)); verify rights and notices before publication.

Use `x-fak-*` exclusively for FAK extensions of external standards, including `x-fak-source-id` on managed OKF sources and `x-fak-catalog-entry` on OKF catalog documents, plus `x-fak-knowledge-base` and `x-fak-registry` on their respective Markdown documents; retain native FAK field names (including `contract_version`) and nested relationships. Rename the active draft extension now, preserving all existing unit/source UUIDs and keeping historical evidence unchanged. No alias or migration engine is required for this unpublished draft. The existing mutable `0.2-draft` fixtures remain an architectural baseline until the formal change establishes its versioned contract.

Maintain one public normative specification initially at `specification/SPEC.md`, with a directory introduction and released revision changelog, and machine-readable JSON Schemas at `schemas/`. Do not create competing behavior specifications or copies of historical releases. OpenSpec governs development proposals and maintained tool behavior, not the public specification itself. The founder approved the authority model: FAK normative prose owns semantics, applicability and conformance requirements; the JSON Schemas are normative companions for the machine-readable structural constraints. Publish them together. Disagreement is a specification defect that blocks publication until reconciled; neither examples nor reference implementation behavior overrides the contract. ADRs record rationale, and OpenSpec describes development and tool behavior. Update all affected artifacts in the same reviewed contract change. No custom synchronization engine or specification generator is required.

Adopt Semantic Versioning 2.0 for the FAK contract (separate from tool versions, supported OKF version and source revisions). Proposed first formal draft: `0.3.0-draft.1`, followed by reviewed experimental `0.3.0` and eventually stable `1.0.0` after implementation evidence. These numbers are planning choices, not released versions. After stability, incompatible contract changes require a major increment; compatible additions minor; compatible fixes/clarifications patch. During 0.x, explicitly document compatibility and breaking changes; no implied stability. Preserve declared version inheritance; unknown versions must be reported, never guessed.

Use Git history, versioned release tags (e.g. `fak-v0.3.0`) and GitHub Releases for immutable snapshots of prose and schemas together; do not move published tags or silently rewrite released assets. Use a changelog for substantive revisions, not the root README. GitHub Issues advertise feedback; OpenSpec tracks proposed changes. No standards board, website, certification or parallel-version support is required.

## Standards selection for first-change exploration

Adopt [BCP 14 (RFC 2119/8174)](https://www.rfc-editor.org/info/bcp14/) normative terminology; [JSON Schema 2020-12](https://json-schema.org/draft/2020-12/json-schema-core) for portable structure; [YAML 1.2](https://yaml.org/spec/1.2.2/) restricted to safely parsed contract data; [UUID RFC 9562](https://www.rfc-editor.org/rfc/rfc9562.html), [URI RFC 3986](https://www.rfc-editor.org/rfc/rfc3986) where appropriate (do not impose URI syntax on native file paths or selectors), and [ABNF RFC 5234](https://www.rfc-editor.org/info/rfc5234/) for exact identifier/address grammar. Pin the supported [OKF](https://github.com/open-knowledge-format/open-knowledge-format) revision rather than adopting upstream changes automatically. Use [SemVer 2.0](https://semver.org/) for contract releases. Specify exact applicability, dialect, parsing and compatibility during the first change; not all provisions of each external document become FAK requirements.

Informative precedents: [SKOS](https://www.w3.org/TR/skos-reference/), [PROV-DM](https://www.w3.org/TR/prov-dm/), [W3C Manual of Style](https://www.w3.org/guide/manual-of-style/). No mandatory RDF/OWL stack or external standards governance model.

## Trace and alternatives

D012/D014/D021/D023/D027 remain applicable; D028 replaces the provisional extension name. Candidate MVP-01 and MVP-07 cover managed identity and supported versions. The rename and publication policy are contract/editorial decisions, not evidence of released tooling. Alternatives rejected: coupled tool/contract releases, permanent pre-publication alias, duplicated version folders and specification defined by implementation code.
