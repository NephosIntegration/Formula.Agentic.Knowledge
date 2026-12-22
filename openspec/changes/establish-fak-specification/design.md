# Design

## Context

See the [proposal](proposal.md) for motivation. The project and feasibility bases already use OKF Markdown envelopes. Their checks cover the current flat catalogs, UUID-shaped identifiers and local federation fixtures. The pinned OKF runs assess selected documents and bundles. Scope-wide discovery, scheme-neutral identities, YAML 1.2 conformance, mixed versions and consumer authorization remain proposed verification targets. Whole-repository OKF validation produced E004 when the tool interpreted the existing source bundle index at the wrong scope. Preserve that observation.

The [decision register](../../../docs/02-discovery-and-decisions.md) and [roadmap](../../../docs/05-roadmap.md) supply scope. The [logical model](../../../docs/logical-data-model.md), [domain vocabulary](../../../docs/domain-vocabulary.md) and accepted decisions guide the contract. [Candidate MVP scenarios](../../../docs/04-mvp-requirements.md) guide expected outcomes. The [adopter guide](../../../docs/guides/adopting-and-composing-fak.md) and [worked exercises](../../../docs/validation/architectural-scenario-exercises.md) are informative.

## Goals / Non-Goals

**Goals:** Provide a versioned contract that can be read and implemented without a particular runtime. Keep a minimal standalone base useful and optional capabilities composable. Make mandatory constraints traceable to concrete interoperability, integrity, security or ambiguity concerns.

**Non-Goals:** Specify the internals of tools or policy systems, publish a release, or promote advisory conventions into mandatory fields.

## Decisions

### Keep one public contract and separate acceptance evidence

Write `specification/SPEC.md` with a directory introduction and substantive revision notes. Keep the initial prose in one entry point. Pair it with the structural schemas under `schemas/` and small examples with expected outcomes under `examples/`. D028 gives prose authority over meaning and applicability and gives schemas authority over machine-readable structural constraints. Review them together. Resolve discrepancies before publication rather than adopting a precedence rule. OpenSpec records development acceptance and future maintained implementation behavior. D029 keeps the public artifacts usable without Node.js.

Use BCP 14 where requirements apply. Keep each significant MUST or MUST NOT traceable to the problem prevented and the obligated party or scope. Use SHOULD only when departure has substantive consequences. Put preferred filename, descriptor casing and authoring conventions in informative guidance. “FAK should make the simple things simple and the sophisticated things possible” and “FAK provides the building blocks. Communities decide how to assemble them” belong in the introduction. Neither adds a requirement.

### Validate the extracted logical contract with portable schemas

Specify the extraction from YAML 1.2 Core Schema frontmatter to JSON-compatible logical data before schema validation. The base and registry use `x-fak-knowledge-base` and `x-fak-registry`. A catalog entry uses `x-fak-catalog-entry`. Its FAK role is distinct from its OKF type. The extraction rules specify where title and description are read and which fields belong to FAK. Managed OKF sources expose `x-fak-source-id`. Native OKF fields and unfamiliar native extension keys must retain upstream semantics.

Use Draft 2020-12 schemas for the logical manifest, registry and role-specific catalog records with reusable identifier, address and relationship definitions. Cover the managed source extension where structurally applicable without trying to reproduce the OKF specification. Close FAK core mappings, keep designated `attributes` open, and keep unmanaged `source.id` forbidden. Document schema inputs and constraints under ENG-DOC-01. Do not depend on optional format assertions for lexical acceptance. Check OKF syntax and scope independently using pinned v0.3 revision `dfef2d1572aba0f9a1b7d305f6cf02836b62cce1`. A discrepant declaration is disclosed. Independently established compliance with pinned requirements still stands.

An entire-document schema would confuse OKF extension semantics with FAK closure. A schema-only plan would miss duplicate keys before parsing, alias cycles and limits, invalid address UTF-8, identity comparisons, filesystem discovery, authorization and external state. State those rules in prose and attach scoped expected outcomes. Numeric precision or resource limits are implementation limitations where they prevent assessment.

### Retain identity and route separation

Use D014's first-dot split, exact Unicode scalar equality and ASCII-case-insensitive typed prefixes. Bare identity text may include punctuation or mixed case, and descriptors remain non-authoritative. Provide ABNF and compatible schema lexical constraints for the typed route. Explain the UTF-8 percent-encoding of the identity in address segments, structural parsing before decoding, and exactly one decode. UUID guidance is informative. Publish collision and continuity examples alongside invalid escapes, UTF-8 and resolver mismatches. An address is a logical route. A locator is interpreted under D017 and authorized under D026.

### Keep federation local and evaluate scoped evidence

Specify relative local anchors and portable filename handling in the file-backed profile, preserving recursive membership and reserved names under D025. Avoid universal locator grammars for provider-native resources. Where indirection cannot be safely inspected within both boundaries, disclose the unverified scope. Document D017's precedence, authorized fallback and explicit registry qualification. Specify independent support for contract versions and the effect of inaccessible or unsupported targets. Descriptive admission criteria remain with the registry maintainer. Manifest notes and vocabulary labels have no authority over validation or access.

Review architectural invariants with the existing five worked exercises. Use small paired tests or manually reviewed expectations where an existing validator cannot observe a rule. A no-fetch assertion belongs at a future consumer execution boundary. A fixture can state an expected no-fetch outcome for this change without claiming an implementation meets it. Qualitative assessments use representative tasks and criteria rather than a single expected agent answer.

### Trace requirements to their sources

| Delta | Decision basis | Candidate MVP anchors |
|---|---|---|
| [Artifact contract](specs/fak-artifact-contract/spec.md) | D012, D013, D020, D021, D023, D025, D027, D028, D030 | MVP-01 “Read a Markdown base manifest”, MVP-02 “Read a selected Markdown registry”, MVP-07 “Parse portable YAML frontmatter” and “Declare the initial FAK draft version”, MVP-08 “Permit a feedback location without guidance or instructions” |
| [Identity and relationships](specs/fak-identity-and-relationships/spec.md) | D014, D015, D017, D018, D021, D026, D027 | MVP-01 “Discover advertised units through eligible entries”, MVP-04 “Reference existing canonical knowledge”, MVP-05 “Resolve an old canonical address through a relocation redirect”, MVP-07 “Preserve reserved identity characters in a qualified address” and “Reject equal unit and managed-source identity components”, MVP-08 “Resolve optional feedback instructions through the catalog” |
| [Scoped discovery](specs/fak-scoped-discovery/spec.md) | D016–D019, D021–D023, D025, D026, D028, D030 | MVP-01 “Discover marked entries throughout one catalog”, MVP-02 “Resolve across independently supported contract versions” and “Prevent an unauthorized destination from being fetched”, MVP-05 “Detect a circular reference chain”, MVP-06 “Return knowledge when source authorship is unavailable” |
| [Conformance assessment](specs/fak-conformance-assessment/spec.md) | D023, D024, D026, D028–D030 | MVP-01 “Participate in FAK without implementing all conformance roles”, MVP-07 “Distinguish unverified checks from passed checks” and “Distinguish incomplete parsing from a known violation” |

## Risks / Trade-offs

- **Portable lexical rules can drift.** Use the same positive and negative values for the prose grammar, schema patterns and address acceptance examples. Keep scalar comparison and UTF-8 interpretation explicit outside the schema.
- **Examples can overstate evidence.** Record assessment layer, scope, expected outcome, observed result where available and limits. Preserve the historical pilot records and distinguish an authorized test setup from proof of execution-boundary controls.
- **Adoption could become prescriptive.** Review a valid minimal base and independent community choices. Preserve informative vocabulary and registry admission without new governance fields.
- **Cross-platform filesystem behavior differs.** Record the initial portable filename and locator choices during drafting under D017 and D025. Leave traversal implementation and provider support to later work. Treat unassessable paths as scoped limitations.
- **Publication has separate gates.** Review third-party rights and notices under D031 and reconcile any prose–schema defect before release. No release or migration is part of this change.
