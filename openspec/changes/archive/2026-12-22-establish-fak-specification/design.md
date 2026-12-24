# Design

## Context

See the [proposal](proposal.md) for motivation. The project and feasibility bases already use OKF Markdown envelopes. Their checks cover the current flat catalogs, UUID-shaped identifiers and local federation fixtures. The pinned OKF runs assess selected documents and bundles. Scope-wide discovery, scheme-neutral identities, YAML 1.2 conformance, mixed versions and consumer authorization remain proposed verification targets. Whole-repository OKF validation produced E004 when the tool interpreted the existing source bundle index at the wrong scope. Preserve that observation.

The [decision register](../../../../docs/decisions/02-discovery-and-decisions.md) and [roadmap](../../../../docs/project/05-roadmap.md) supply scope. The [logical model](../../../../docs/architecture/logical-data-model.md), [domain vocabulary](../../../../docs/reference/domain-vocabulary.md) and accepted decisions guide the contract. [Candidate MVP scenarios](../../../../docs/project/04-mvp-requirements.md) guide expected outcomes. The [adopter guide](../../../../examples/adopter/adopting-and-composing-fak.md) and [worked exercises](../../../../docs/validation/architectural-scenario-exercises.md) are informative.

## Goals / Non-Goals

**Goals:** Provide a versioned contract that can be read and implemented without a particular runtime. Keep a minimal standalone base useful and optional capabilities composable. Make mandatory constraints traceable to concrete interoperability, integrity, security or ambiguity concerns.

**Non-Goals:** Specify the internals of tools or policy systems, publish a release, or promote advisory conventions into mandatory fields.

## Decisions

### Keep one public contract and separate acceptance evidence

Use `specification/versions/0.1.0-draft.1/` for normative prose, the companion schemas, traceability and verification. Keep one independently scoped OKF bundle per revision and an exact companion corpus at `examples/conformance/0.1.0-draft.1/`. The maintained release index and cumulative changelog live at `specification/`, outside the revision bundles. D028 gives prose authority over meaning and applicability and gives schemas authority over machine-readable structural constraints. Review them together. Resolve discrepancies before publication rather than adopting a precedence rule. OpenSpec records development acceptance and future maintained implementation behavior. D029 keeps the public artifacts usable without Node.js.

Use BCP 14 where requirements apply. Keep each significant MUST or MUST NOT traceable to the problem prevented and the obligated party or scope. Use SHOULD only when departure has substantive consequences. Put preferred filename, descriptor casing and authoring conventions in informative guidance. “FAK should make the simple things simple and the sophisticated things possible” and “FAK provides the building blocks. Communities decide how to assemble them” belong in the introduction. Neither adds a requirement.

### Validate the extracted logical contract with portable schemas

Specify the extraction from YAML 1.2 Core Schema frontmatter to JSON-compatible logical data before schema validation. The base and registry use `x-fak-knowledge-base` and `x-fak-registry`. A catalog entry uses `x-fak-catalog-entry`. Its FAK role is distinct from its OKF type. The extraction rules specify where title and description are read and which fields belong to FAK. Managed OKF sources expose `x-fak-source-id`. Native OKF fields and unfamiliar native extension keys must retain upstream semantics.

Use Draft 2020-12 schemas for the logical manifest, registry and role-specific catalog records with reusable identifier, address and relationship definitions. Cover the managed source extension where structurally applicable without trying to reproduce the OKF specification. Close FAK core mappings, keep designated `attributes` open, and keep unmanaged `source.id` forbidden. Document schema inputs and constraints under ENG-DOC-01. Do not depend on optional format assertions for lexical acceptance. Check OKF syntax and scope independently using pinned v0.3 revision `dfef2d1572aba0f9a1b7d305f6cf02836b62cce1`. A discrepant declaration is disclosed. Independently established compliance with pinned requirements still stands.

An entire-document schema would confuse OKF extension semantics with FAK closure. A schema-only plan would miss duplicate keys before parsing, alias cycles and limits, invalid address UTF-8, identity comparisons, filesystem discovery, authorization and external state. State those rules in prose and attach scoped expected outcomes. Numeric precision or resource limits are implementation limitations where they prevent assessment.

### Retain identity and route separation

Use D014's first-dot split, exact Unicode scalar equality and ASCII-case-insensitive typed prefixes. Bare identity text may include punctuation or mixed case, and descriptors remain non-authoritative. Provide ABNF and compatible schema lexical constraints for the typed route. Explain the UTF-8 percent-encoding of the identity in address segments, structural parsing before decoding, and exactly one decode. UUID guidance is informative. Publish collision and continuity examples alongside invalid escapes, UTF-8 and resolver mismatches. An address is a logical route. A locator is interpreted under D017 and authorized under D026.

### Specify the identifier and address grammar

For bare identifiers, split on the first literal period. Validate the left-hand descriptor using the ABNF below and require at least one Unicode scalar value on the right. Preserve all subsequent periods, whitespace and literal percent characters in the identity. Reject unpaired surrogates. Bare identity text receives no percent decoding. Compare the published scalar sequences exactly. Only the descriptor is omitted from equality.

Use the following RFC 5234 ABNF for the complete qualified address. `ALPHA` and `DIGIT` denote ASCII ranges. The quoted entity-kind strings use RFC 5234 case-insensitive matching. Each descriptor and identity is nonempty.

```abnf
descriptor    = 1*(ALPHA / DIGIT) *("-" 1*(ALPHA / DIGIT))
address       = [registry-part "/"] base-part "/" unit-part
registry-part = "registry." address-id
base-part     = "base." address-id
unit-part     = "unit." address-id
address-id    = descriptor "." 1*(unreserved / pct-encoded)
unreserved    = ALPHA / DIGIT / "-" / "." / "_" / "~"
pct-encoded   = "%" HEXDIG HEXDIG
```

Parse and validate all typed segments before decoding. Produce address identities from UTF-8 bytes, escaping each byte outside the unreserved set as `%HH`. Either hex case is accepted. Decode the identity suffix exactly once as strict UTF-8, rejecting malformed escapes and invalid encodings. A slash between segments is structure. A decoded slash or percent character is identity text. Reject raw query or fragment markers, raw reserved characters within identity suffixes, trailing separators, empty segments, extra segments and unexpected kinds. No URL parsing, alias resolution or provider semantics apply to the opaque identity.

Producers choose stable, distinguishable values within the applicable interoperability scope. It imposes no specific generation algorithm, registered namespace or worldwide uniqueness check. Unit, base, optional registry and managed-source identities each retain their own responsibilities. A validator reports observable collisions and competing claims without inferring issuer names or merging them.

### Keep federation local and evaluate scoped evidence

Specify relative local anchors and portable filename handling for the file-backed artifacts, preserving recursive participation and reserved names under D025. Distinguish integrity and resolution enumeration from ordinary discovery of current members. Redirects participate in the catalog while canonical and reference entries establish current membership. Avoid universal locator grammars for provider-native resources. Where indirection cannot be safely inspected within both boundaries, disclose the unverified scope. Document D017's precedence, authorized fallback and explicit registry qualification. Specify independent support for contract versions and the effect of inaccessible or unsupported targets. D016 allows targeted access to relevant identified dependencies outside ordinary discovery when independently authorized. Only an implementation that adopts targeted resolution assumes those duties. That access does not expand discovery. Report each assessment with check, artifact, scope and reason. Distinguish Not applicable from Not requested in the reason without mandating a report format. D026 permits an operator to authorize membership of a selected registry explicitly, constrained by locations, existing access permissions and exclusions. A registry listing alone grants no access. Descriptive admission criteria remain with the registry maintainer. Manifest notes and vocabulary labels have no authority over validation or access.

Review architectural invariants with the existing five worked exercises. Use small paired tests or manually reviewed expectations where an existing validator cannot observe a rule. A no-fetch assertion belongs at a future consumer execution boundary. A fixture can state an expected no-fetch outcome for this change without claiming an implementation meets it. Qualitative assessments use representative tasks and criteria rather than a single expected agent answer.

### Approved filesystem details

These choices implement the final scope agreed for the draft under D017, D025 and D026.

| Topic | Decision | PND rationale |
|---|---|---|
| Portable filename matching | Match the literal lowercase `.md` suffix and exact reserved basenames `index.md` and `log.md` at every depth, independently of the host's case behavior. Exclude dot-prefixed files and directory subtrees below the declared root, as in the pin. Preserve the rest of the filename's spelling and advise authors to avoid sibling names differing only by case. A host that cannot distinguish paths should disclose the limitation. | Aligns with the pinned OKF concept and reserved-name rules. Avoids blanket casing or UUID naming rules and platform-dependent membership. |
| Local relative locators | Use literal slash-separated relative paths for the interoperable file-backed examples. Interpret dot components using the declaring anchor with filesystem semantics. Allow parent steps where the intended locator and authorized scope permit them, including authorized sibling-base hints. Preserve literal percent text for local paths. Leave provider-native forms outside this path grammar. | One common relative notation covers the fixtures without defining every host path or confusing addresses, URI references and file locators. A lexical collapse across an unresolved link cannot prove the destination is safe. |
| Boundaries and indirection | Recheck actual destination and relevant authorization before descent or opening a source. Catalog enumeration stays under the declared root. Declared embedded sources stay in their intended boundary, and an explicitly external locator needs its own permission. Allow in-bound links when the implementation can establish the destination and detect traversal loops. A reader that cannot do so can skip the route and report incomplete assessment. | Blocks silent scope expansion while allowing safe organizational choices and limited implementations. Avoids blanket link prohibition and dependence on any single filesystem API. |

### Trace requirements to their sources

| Delta | Decision basis | Candidate MVP anchors |
|---|---|---|
| [Artifact contract](specs/fak-artifact-contract/spec.md) | D012, D013, D020, D021, D023, D025, D027, D028, D030 | MVP-01 “Read a Markdown base manifest”, MVP-02 “Read a selected Markdown registry”, MVP-07 “Parse portable YAML frontmatter” and “Declare the initial FAK draft version”, MVP-08 “Permit a feedback location without guidance or instructions” |
| [Identity and relationships](specs/fak-identity-and-relationships/spec.md) | D014, D015, D017, D018, D021, D026, D027 | MVP-01 “Discover advertised units through eligible entries”, MVP-04 “Reference existing canonical knowledge”, MVP-05 “Resolve an old canonical address through a relocation redirect”, MVP-07 “Preserve reserved identity characters in a qualified address” and “Reject equal unit and managed-source identity components”, MVP-08 “Resolve optional feedback instructions through the catalog” |
| [Scoped discovery](specs/fak-scoped-discovery/spec.md) | D016–D019, D021–D023, D025, D026, D028, D030 | MVP-01 “Discover marked entries throughout one catalog”, MVP-02 “Resolve across independently supported contract versions” and “Prevent an unauthorized destination from being fetched”, MVP-05 “Detect a circular reference chain”, MVP-06 “Return knowledge when source authorship is unavailable” |
| [Conformance assessment](specs/fak-conformance-assessment/spec.md) | D023, D024, D026, D028–D030 | MVP-01 “Participate in FAK without implementing all conformance roles”, MVP-07 “Distinguish unverified checks from passed checks” and “Distinguish incomplete parsing from a known violation” |

For the refinement, also use these candidate anchors. All are in [the MVP requirements](../../../../docs/project/04-mvp-requirements.md).

| Review area | Decision basis | Candidate scenario anchors |
|---|---|---|
| Identifier grammar, collision and separate entity identities | D014, D015, D021, D027 | MVP-07 “Validate identifiers and qualified address grammar”, “Reject malformed qualified address escaping”, “Detect reuse of a bare identity across independently maintained bases” and “Detect duplicate base registrations” |
| Catalog participation, relocation and filesystem boundaries | D015, D017, D025, D026 | MVP-04 “Distinguish membership from relocation during discovery”, MVP-05 “Resolve an old canonical address through a relocation redirect”, MVP-07 “Keep directory indirection within discovery scope” |
| Selectors and feedback instructions | D018, D021, D026, D027 | MVP-06 “Report an unverified selector”, MVP-07 “Accept source-specific selector syntax without claiming resolution”, MVP-08 “Resolve optional feedback instructions through the catalog” |
| Discovery, targeted resolution and registry policy | D016, D017, D026 | MVP-06 “Resolve a relevant dependency without expanding discovery”, MVP-02 “Use intentionally authorized registry membership within location restrictions” and “Prevent an unauthorized destination from being fetched” |
| Returned evidence | D019, D022, D026 | MVP-06 “Return attributed knowledge and retrieval provenance”, “Return knowledge when source authorship is unavailable” and “Preserve separate attribution when synthesizing knowledge” |
| Read-only validation, outcomes and OKF scope | D023, D026, D028, D030 | MVP-07 “Validate without modifying knowledge”, “Validate without retrieving unapproved dependency locations”, “Distinguish unverified checks from passed checks” and “Distinguish native conformance from Formula conformance” |

### Founder review refinements

- Use existing catalog guidance, descriptive attributes and vocabulary to inform a configured consumer’s interpretation of a proprietary locator. D017, D020 and D026 retain interpretation and authorization as separate concerns. Use MVP-06 “Interpret a source locator through an independently configured capability” and the proprietary-system exercise.
- Determine an address-unit mismatch from the local entry before retrieval. D014 and D015 govern identity continuity. Use MVP-05 “Detect a target unit mismatch before retrieval” as distinct from downstream mismatch and loop cases.
- Assess declaration syntax before selecting a version schema. D023 and D028 distinguish invalid or absent declarations from unsupported versions and scope dependent checks accordingly. Use MVP-07 “Reject an invalid contract version declaration locally” and “Disclose a well-formed but unsupported version”.
- Adopt the specification as one managed OKF source under D025 and D027, with a whole-source unit and selected heading units. Keep specification navigation separate from the documentation bundle. Reproduce the same AJV and YAML checks using a dedicated temporary installation. The final D028 strategy uses independently scoped version directories and a stable release index, as described below.

### Versioned project publication

Use the [project vocabulary](../../../../docs/reference/metadata-vocabulary.md#versioned-knowledge-publication-pattern) for the release index and revision associations. The index owns the mutable designation. Each published revision retains independently cataloged units, its own managed source and matching verification evidence. Existing identities survive the current relocation. A subsequent publication uses new identities and can link to its predecessor without rewriting historical entries. The catalog's optional metadata is project-local. D028 preserves versioned Git tags and GitHub Releases as complementary ways to identify the exact repository snapshot.

## Risks / Trade-offs

- **Portable lexical rules can drift.** Use the same positive and negative values for the prose grammar, schema patterns and address acceptance examples. Keep scalar comparison and UTF-8 interpretation explicit outside the schema.
- **Examples can overstate evidence.** Record assessment layer, scope, expected outcome, observed result where available and limits. Preserve the historical pilot records and distinguish an authorized test setup from proof of execution-boundary controls.
- **Adoption could become prescriptive.** Review a valid minimal base and independent community choices. Preserve informative vocabulary and registry admission without new governance fields.
- **Cross-platform filesystem behavior differs.** The approved rules define the portable lexical behavior. Host access and indirection limitations are reported explicitly. Leave traversal implementation and provider support to later work. Treat unassessable paths as scoped limitations.
- **Publication has separate gates.** Review third-party rights and notices under D031 and reconcile any prose–schema defect before release. No release or migration is part of this change.
