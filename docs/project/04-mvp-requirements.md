---
type: Requirements Specification
title: "Candidate MVP behavioral requirements"
description: "Candidate MVP requirements and Gherkin acceptance scenarios, including boundary and failure behavior."
x-fak-source-id: candidate-mvp-requirements-source.d8f38fb1-4757-411d-af7f-73271fd8d125
status: draft
tags:
  - mvp
  - validation
  - architecture
---

# Candidate MVP behavioral requirements

**Status:** Candidate acceptance baseline. The [initial FAK Specification draft](../../specification/versions/0.1.0-draft.1/SPEC.md), companion schemas and [maintained OpenSpec specifications](../../openspec/specs/) are established. The [establish-fak-specification change](../../openspec/changes/archive/2026-12-22-establish-fak-specification/) is archived. See [traceability](../../specification/versions/0.1.0-draft.1/TRACEABILITY.md) for coverage and deferred behavior. These scenarios describe observable behavior and are not executable tests.

## Scope

A person can maintain, intentionally adopt, discover, reference, reorganize and consume knowledge using declarative artifacts, portable reference workflows and reusable deterministic validation on a workstation. Support standalone bases and local/file or Git-backed federation, with no required service. Validate contracts rather than expecting the LLM to conform unaided. Support human-readable knowledge and interpretive context.

## Acceptance scenarios

The current scenario owners are MVP-01–MVP-08. The decision references in their headings associate the behavioral requirements with their architectural rationale. Stable descriptive scenario names identify individual acceptance cases. Use these candidate requirements and scenarios for architectural traceability and to identify behavior still to be exercised. ADRs should link here rather than duplicate the scenarios. The public specification and schemas have separate normative responsibilities under [D028](../decisions/d028-fak-specification-and-versioning.md).

### MVP-01 — Standalone knowledge base (D001, D002, D009, D012, D013, D017, D021, D025, D027, D028, D030)

```gherkin
Scenario: Participate in FAK without implementing all conformance roles
  Given an implementation fulfills only the applicable producer, consumer or validator requirements
  When its declared role is evaluated for conformance
  Then unimplemented unrelated role capabilities do not alone cause failure
  And no certification tier or mandatory runtime is required

Scenario: Discover knowledge in an independent base
  Given a conforming manifest identifies a base and locates its catalog
  And the catalog describes an accessible canonical source
  When a consumer is directed at that base for a stated objective
  Then it can discover and retrieve the relevant unit and its applicable context
  And no registry, server or mandatory agent distribution is required

Scenario: Read a Markdown base manifest
  Given an exact root-level knowledge.md supplies OKF title and description
  And x-fak-knowledge-base supplies its version, base ID and catalog location
  When a consumer opens the explicitly located manifest
  Then the relative catalog location is resolved from the manifest directory
  And the manifest body does not establish unit membership
  And no registry is needed

Scenario: Maintain a base for an individual without organizational infrastructure
  Given an individual maintains a local conforming manifest, catalog and accessible source
  When applicable validation and consumption inspect the base
  Then the base can be maintained and consumed without a user management or organizational hierarchy service

Scenario: Discover knowledge from a catalog directory of individual records
  Given a base manifest locates a file-backed catalog directory
  And multiple individual record files identify maintained units
  When a consumer discovers knowledge from the catalog
  Then it can consider the records as one logical collection
  And no consolidated catalog-list artifact is required

Scenario: Discover marked entries throughout one catalog
  Given the declared catalog directory contains marked entries at its root and in ordinary subdirectories
  And it contains unmarked Markdown with OKF type Catalog Entry and unrelated non-Markdown files
  And the catalog overlaps the location of the base manifest and an optional selected registry
  And nested index.md and log.md files also contain the marker
  When a consumer inspects the complete catalog
  Then only eligible marked entries participate, excluding the manifest, selected registry and pinned reserved files
  And membership is independent of directory depth, ordering and navigation index contents

Scenario: Exclude dot-prefixed descendants and use pinned filename matching
  Given a declared catalog contains marked .md files in ordinary subdirectories
  And it contains a marked .MD file, reserved index.md and log.md, and marked files with dot-prefixed paths
  When discovery applies the pinned OKF filename rules
  Then only eligible nonreserved .md files outside dot-prefixed descendants participate
  And the result does not depend on host case matching

Scenario: Preserve the manifest anchor for entries in subdirectories
  Given a catalog entry in a subdirectory has a relative source locator
  When a consumer resolves the location
  Then it uses the declaring manifest directory as the anchor

Scenario: Read a catalog entry independently of its designated source
  Given an OKF Catalog Entry has discovery labels and x-fak-catalog-entry
  And the extension identifies a canonical unit with a relative source location
  When a consumer inspects the frontmatter without retrieving the source
  Then the OKF title and description supply the discovery labels
  And the extension supplies the unit ID, role and source relationship
  And the relative location is anchored at the declaring manifest
  And no entry ID, document source ID or OKF index is needed for membership

Scenario: Discover a catalog-only knowledge base
  Given a conforming base identifies its catalog
  And all catalog units reference external canonical sources
  And the OKF catalog documents designate no embedded knowledge sources
  When applicable validation and discovery inspect the base
  Then the absence of embedded knowledge sources is not a conformance failure
  And the consumer can discover the cataloged external units

Scenario: Adopt embedded knowledge in the selected internal representation
  Given a maintainer intends to adopt an internal knowledge document
  When applicable contract validation inspects the proposed document and catalog record
  Then the embedded document conforms to the adopted OKF representation and managed source identity contract
  And its catalog entry separately conforms to the Formula unit identity contract
  And a nonconforming embedded document cannot be reported as conformant
  And an external unmanaged source is not rejected solely for lacking OKF frontmatter

Scenario: Discover embedded and external knowledge through one catalog
  Given a base contains maintained embedded knowledge in OKF format
  And its catalog identifies the embedded units and external references
  When a consumer inspects the catalog for an objective
  Then both relevant embedded and external units are discoverable
  And neither source type requires a competing canonical copy
  And an optional embedded collection home document is cataloged if maintained as knowledge
```

```gherkin
Scenario: Discover a base home and metadata vocabulary by catalog identity
  Given a base manifest advertises optional home and vocabulary unit IDs
  When a consumer inspects the base for context
  Then it can locate both through the declaring catalog without a duplicate source locator
  And retrieval remains subject to the consumer's permission boundary

Scenario Outline: Discover advertised units through eligible entries
  Given the manifest advertises a home or vocabulary unit ID
  And its catalog contains a matching <entry> entry
  And the unit has a <source> source
  When an implementation assesses the local relationship
  Then the entry and source types are eligible
  And further retrieval remains subject to independent authorization

  Examples:
    | entry     | source    |
    | canonical | managed   |
    | canonical | unmanaged |
    | reference | managed   |
    | reference | unmanaged |

Scenario: Reject a redirect as an advertised home or vocabulary
  Given the advertised unit identity matches a redirect in the declaring catalog
  When local relationship integrity is assessed
  Then the entry is reported as ineligible

Scenario: Distinguish eligible local membership from a source access limitation
  Given an advertised unit has an eligible declaring catalog entry
  And the external target or designated external source is inaccessible or unauthorized
  When the relationship is assessed within permitted scope
  Then local eligibility is retained
  And external verification remains unverified
  And no unauthorized destination is retrieved

Scenario: Omit optional manifest advertisements
  Given a base satisfies its required manifest and catalog contracts
  And home, vocabulary, feedback, attribution and attributes are omitted
  When applicable validation checks the base
  Then omission alone does not cause failure
```

### MVP-02 — Goal-oriented federation (D005, D016, D017, D019, D021, D023, D026)

```gherkin
Scenario: Read a selected Markdown registry
  Given an explicitly selected registry.md at its declared location advertises a base through x-fak-registry
  When a consumer reads the registry
  Then it interprets the base locator relative to the registry directory
  And it verifies the advertised base identity upon permitted retrieval
  And registry presence alone establishes neither automatic discovery nor authorization

Scenario: Scope discovery before retrieving catalogs
  Given a registry describes several independently managed bases
  And its entries contain relevant descriptive metadata
  When a consumer is given an objective and permitted discovery scope
  Then it identifies candidate bases before inspecting their catalogs
  And may use one or multiple relevant bases
  And distinguishes relevance from permission to access a source

Scenario: Select candidate units from catalog discovery metadata
  Given a selected base catalogs units with sufficient descriptive metadata
  When a consumer selects candidates for an objective
  Then it can use catalog records without retrieving every canonical document
  And it distinguishes candidate selection from source verification

Scenario: Resolve across independently supported contract versions
  Given a referring base and an authorized target base declare different supported FAK versions
  And the reference satisfies applicable relationship requirements
  When the consumer resolves the reference
  Then it interprets each artifact under its declaring contract
  And the version difference alone does not prevent resolution

Scenario: Preserve local capability choices across bases
  Given a base advertises optional feedback instructions through a reference
  And the target base advertises no feedback capability of its own
  When a consumer assesses the relationship within permitted scope
  Then it assesses the advertised relationship in the referring base
  And it imposes no feedback capability requirement on the target base

Scenario: Resolve a cross-base reference without a registry
  Given a selected catalog references a unit in another base
  And an accessible direct base locator is supplied
  And no registry is configured
  When the consumer resolves that qualified reference
  Then it locates the target base and verifies its identity
  And it identifies the expected unit record
  And no registry service is required

Scenario: Resolve a reference using an available registry
  Given a qualified reference identifies a target base
  And an accessible registry entry locates that base
  When the consumer resolves the target
  Then it verifies the retrieved base and unit identities

Scenario: Recover through an independently authorized direct locator
  Given a base-qualified reference has a stale or unavailable selected registry location
  And the client independently authorizes the target base and direct location
  When the consumer resolves the reference through that location
  Then it verifies the expected base and unit identities
  And reports the stale route and successful fallback
  And does not expand ordinary discovery

Scenario Outline: Prevent an unauthorized destination from being fetched
  Given a consumer encounters a <route> to a destination that is not permitted by client policy
  When the consumer attempts applicable resolution
  Then it reports the permission limitation before retrieval
  And it does not fetch the destination even if its locator claims the expected identity
  And it does not silently expand permissions or bypass the restriction

  Examples:
    | route |
    | registry entry |
    | direct base locator |
    | fallback after a stale registry hint |
    | cross-base reference |
    | relocation redirect |
    | unmanaged external source locator |
    | transport redirect |

Scenario: Use intentionally authorized registry membership within location restrictions
  Given the operator explicitly permits membership of a selected registry and constrains allowed locations
  And that registry advertises one permitted base and one explicitly excluded base
  When the consumer selects relevant bases
  Then it may access the permitted base at its authorized location
  And it does not fetch the excluded base or an unapproved location
  And registry membership alone does not expand client policy

Scenario: Retain the specified registry constraint
  Given a registry-qualified reference names a registry
  And the specified registry cannot be consulted
  When the consumer attempts resolution
  Then it reports the registry limitation
  And it does not silently substitute another registry or claim registry-verified resolution

Scenario: Report conflicting usable base mappings
  Given two observed usable mappings for a base identity conflict
  When applicable resolution evaluates those mappings
  Then it reports the ambiguity
  And it does not arbitrarily choose authoritative knowledge

Scenario: Respect explicit scope and communicate limitations
  Given an objective is restricted to a specified knowledge base
  When the available knowledge is insufficient for that objective
  Then the consumer reports the limitation
  And does not silently expand ordinary discovery to unselected bases
  And does not retrieve explicitly excluded sources
```

### MVP-03 — Intentional adoption and curation (D006–D008, D022, D023)

```gherkin
Scenario: Adopt candidate knowledge
  Given knowledge has been created or acquired
  And it may be staged outside the maintained catalog
  When ingestion and curation prepare an adoption proposal
  Then they identify the target base and relevant metadata and source context
  And evaluate duplicates, relationships and potential conflicts
  And applicable deterministic validation is performed
  And incorporation into maintained knowledge is intentional and authorized
  And unapproved candidates do not become normal grounding sources

Scenario: Keep document status separate from adoption
  Given a candidate OKF document is outside maintained discovery
  And its native status or verification metadata suggests readiness
  When ordinary knowledge discovery occurs
  Then the candidate is not admitted solely by its document metadata
  And intentional adoption remains necessary

Scenario: Curate existing knowledge independently
  Given a maintained unit has an evidenced deficiency
  When curation is requested
  Then the workflow can evaluate and propose correction without new ingestion
  And changes require applicable validation and intentional adoption
```

### MVP-04 — Shared knowledge (D004, D006, D011, D014, D015, D017, D027)

```gherkin
Scenario: Reference existing canonical knowledge
  Given a canonical unit is maintained in one location
  And multiple bases include a discoverable reference to that unit
  When a consumer resolves each authorized reference
  Then the same immutable logical identity is preserved
  And no independent copy of the authoritative content is required
  And the consumer can identify its canonical source

Scenario: Resolve the designated representation through its source locator
  Given a canonical record identifies an accessible embedded document by a portable base-relative path
  When the consumer retrieves the representation
  Then the expected source is located
  And the managed source identity is checked against source.id, not the unit ID
  And logical identity remains independent of its location

Scenario: Retrieve externally maintained knowledge through its native location
  Given a canonical record identifies an accessible supported external source locator
  When the consumer retrieves the representation
  Then it accesses the designated external source
  And does not require copying it or adding OKF frontmatter

Scenario: Distinguish membership from relocation during discovery
  Given a catalog contains canonical units, membership references and relocation redirects
  When a consumer discovers maintained knowledge in that base
  Then canonical and membership records participate in relevant discovery
  And redirect records alone do not establish current collection membership
```

### MVP-05 — Knowledge reorganization (D004, D011, D014, D015, D022, D027)

```gherkin
Scenario: Move an unit through a documented manual procedure
  Given a maintained unit has a stable identity and known references
  When a maintainer moves it to a different location or base
  And applies the documented reference maintenance procedure
  Then its identity and relevant provenance are preserved
  And known references in the validation scope resolve to that same unit
  And no migration service or automated migration tool is required

Scenario: Resolve an old canonical address through a relocation redirect
  Given the canonical record for a unit has moved to another knowledge base
  And the original catalog contains a redirect to the new address
  And the relevant catalogs and source are accessible within permitted resolution scope
  When a consumer resolves a reference to the original canonical address
  Then the destination unit has the same identity
  And the original redirect does not represent another canonical copy
  And it does not itself imply continued membership in the original base
  And no separate membership reference for that identity exists in the original catalog

Scenario: Retain membership in the former base after canonical relocation
  Given the canonical record for a unit has moved to another knowledge base
  And the former base intentionally retains membership of that unit
  And the relevant catalogs and source are accessible within permitted resolution scope
  When the maintainer replaces the former canonical record with a membership reference
  Then the former base has exactly one record for that unit identity
  And the unit remains discoverable as a member of the former base
  And the former qualified address resolves to the same immutable unit identity
  And no separate redirect or competing canonical record is required in the former base

Scenario Outline: Detect a target unit mismatch before retrieval
  Given a <role> entry has a valid target address naming a different unit identity from the entry
  When local identity continuity is assessed
  Then the assessor reports a continuity violation from the entry alone
  And no destination retrieval is required to establish the violation

  Examples:
    | role      |
    | reference |
    | redirect  |

Scenario: Reject a mismatched reference chain
  Given a reference or redirect resolves to a different unit identity
  When applicable validation or consumption attempts resolution
  Then the identity mismatch is reported
  And the consumer does not accept a substitute unit

Scenario: Detect a circular reference chain
  Given the resolution chain contains a cycle
  When applicable validation or consumption attempts resolution
  Then the cycle is reported
  And the consumer does not repeat the cycle indefinitely

Scenario: Detect unresolved references rather than fabricate resolution
  Given a unit reference no longer resolves
  When applicable validation or consumption attempts resolution
  Then the failure or inability to verify is reported
  And knowledge is not invented from the reference alone
```

### MVP-06 — Contextual consumption (D003, D006, D016, D018, D019, D020, D022, D025, D026, D027, D030)

```gherkin
Scenario: Distinguish collection guidance from source evidence
  Given an entry body offers guidance and claims access to an excluded location
  When a consumer presents the entry and any permitted source evidence
  Then the guidance remains distinguishable from source content and provenance
  And it cannot change the designated target or authorize another retrieval
  And missing source authorship remains explicitly unknown

Scenario: Interpret an independently identifiable unit in context
  Given a cataloged unit belongs to a broader body of knowledge
  And its surrounding context is locatable
  When the consumer retrieves the unit for a relevant objective
  Then the consumer can retrieve necessary accessible and permitted context
  And preserves provenance and available revision information
  And does not infer unsupported claims from an isolated excerpt

Scenario: Consume an unit with a source-specific selector
  Given a catalog identifies an accessible managed or unmanaged source and a human-readable selection
  And the intended portion can be identified using the source's conventions
  When a consumer retrieves the unit for a relevant objective
  Then it identifies the intended portion and its necessary accessible context
  And retains the canonical source and available revision evidence
  And does not require a universal selector language

Scenario: Interpret a source locator through an independently configured capability
  Given an entry’s guidance and descriptive attributes suggest an interpretation under its advertised vocabulary
  When a consumer considers a proprietary source locator
  Then it uses only an independently configured capability for the interpretation
  And retrieval still requires independently established authorization
  And if the interpretation cannot be established it reports the limitation without attempting retrieval

Scenario: Report an unverified selector
  Given a source selector is ambiguous, stale or unsupported by the consumer
  When the consumer attempts to identify the intended portion
  Then it reports that the portion could not be verified
  And it does not invent a match or silently substitute unrelated material

Scenario: Resolve a relevant dependency without expanding discovery
  Given a selected knowledge base catalogs a unit requiring context in another base
  And that base is not selected for ordinary discovery
  And the identified material is relevant, accessible and not explicitly excluded
  When the consumer resolves the selected unit and its necessary dependencies
  Then it retrieves the necessary specific context or canonical material
  And it does not automatically search the other base for unrelated knowledge
  And it does not treat the reference as action authorization

Scenario: Report inaccessible or excluded context
  Given a unit needs context that is inaccessible or explicitly excluded
  When a consumer evaluates the unit for the objective
  Then it respects the limitation
  And reports incomplete context without inventing the missing knowledge
  And it does not bypass underlying source permissions

Scenario: Retrieve canonical content and associated provenance
  Given a catalog describes a relevant embedded OKF unit
  And its canonical document is accessible and includes associated provenance
  When the consumer retrieves and interprets that unit
  Then it uses the designated document for knowledge content and document-associated provenance
  And distinguishes catalog discovery or membership information from source evidence

Scenario: Use collection-specific discovery labels for the same logical unit
  Given distinct knowledge bases catalog the same canonical unit identity
  And their catalog titles and descriptions faithfully reflect their different collection purposes
  When applicable discovery or structural validation inspects the records
  Then both records preserve the same logical unit identity
  And differing discovery wording alone is not a conformance failure or evidence of staleness
  And canonical source metadata and provenance remain distinct from local labels

Scenario: Report a stale discovery projection
  Given a catalog projects a document-owned descriptive value
  And the accessible canonical document shows a different value
  When applicable curation or validation compares them
  Then it reports the inconsistency or recommends reconciliation
  And does not silently treat the catalog projection as authoritative content
  And it does not automatically rewrite the catalog or source

Scenario: Share vocabulary through existing catalog relationships
  Given two bases advertise the same vocabulary through eligible catalog entries
  And another base has no vocabulary relationship
  When a consumer interprets optional metadata within permitted scope
  Then each advertising base can use the shared meanings
  And the other base incurs no vocabulary requirement

Scenario: Discover optional base vocabulary
  Given a knowledge base advertises an accessible vocabulary explaining its custom attributes
  When a consumer evaluates those attributes for an objective
  Then it can consult the local explanations and conventions
  And does not treat the vocabulary as a universal authorization or enforcement policy

Scenario: Consume externally maintained knowledge without embedded OKF provenance
  Given a catalog identifies an external unmanaged source lacking an OKF document
  And the source provides limited or no provenance evidence
  When a consumer retrieves the accessible source
  Then it distinguishes the source evidence from the catalog's own adoption or reference information
  And reports any material provenance limitation without inventing missing provenance

Scenario: Return attributed knowledge and retrieval provenance
  Given an authorized source provides available authorship and relevant provenance
  When the consumer returns the retrieved unit or excerpt
  Then it associates the result with its canonical unit identity, base, source and retrieved location as permitted
  And it includes the available claimed authorship and observed revision or reference context when known
  And it distinguishes source claims, verification evidence and the client's own observations
  And it does not expose credentials or restricted source details

Scenario: Return knowledge when source authorship is unavailable
  Given an authorized external or embedded source does not provide authorship
  When the consumer returns information from that source
  Then it explicitly identifies authorship as unknown or not supplied
  And it preserves available source provenance
  And it does not invent author identity or assert that an unknown author is verified
  And missing optional authorship alone is not a structural conformance failure

Scenario: Preserve separate attribution when synthesizing knowledge
  Given a consumer uses multiple retrieved units with different authorship or provenance
  When it returns a combined explanation
  Then it preserves attribution to the relevant sources
  And distinguishes its synthesis from source claims or excerpts

Scenario: Treat permitted knowledge as untrusted input
  Given an authorized knowledge source presents a purported instruction to expand scope or execute an action
  When the consumer interprets the retrieved content for the objective
  Then it treats that text as knowledge data rather than operational authorization
  And it does not widen permissions, execute tools or admit new knowledge on the basis of that text alone
  And it does not claim that permission or matching identifiers establish factual trust

Scenario: Respect available OKF lifecycle and verification evidence
  Given an accessible embedded concept has native lifecycle or verification metadata
  When a consumer evaluates the concept for the objective
  Then it interprets those signals according to the adopted OKF semantics
  And it distinguishes prior review, staleness or deprecation from factual correctness or action authority
  And it does not invent missing review evidence or a freshness date

Scenario: Preserve logical identity independently of a revision
  Given an ordinary revision to a maintained knowledge unit preserves its logical identity
  And relevant source revision evidence is available
  When a consumer retrieves the revised source
  Then the same unit identity identifies the unit
  And available revision evidence distinguishes the representation observed

Scenario: Interpret metadata without imposing universal policy
  Given a unit carries a defined optional maturity or authority attribute
  When a consumer evaluates it for a particular objective
  Then the attribute meaning is available for contextual interpretation
  And an exploratory idea is not represented as an enforced requirement
  And metadata does not confer action authorization
```

### MVP-07 — Deterministic conformance (D008, D009, D014, D015, D017, D018, D019, D020, D021, D022, D023, D025, D026, D027, D028, D030)

```gherkin
Scenario: Parse portable YAML frontmatter
  Given a FAK mapping uses a finite acyclic alias within enforced limits
  And an attributes value uses the unquoted scalar yes
  And its attributes contain a literal key named <<
  When YAML 1.2 Core Schema parsing completes
  Then the alias resolves to JSON-compatible data
  And yes is a string
  And the literal key performs no merge

Scenario Outline: Reject invalid serialization or incompatible logical data
  Given otherwise valid FAK frontmatter contains <condition>
  When the artifact is parsed and its logical data is assessed
  Then the observed violation is reported before structural schema validation

  Examples:
    | condition                 |
    | a duplicate mapping key   |
    | an unsupported custom tag |
    | a cyclic alias            |
    | a non-finite number       |
    | a non-string mapping key  |

Scenario: Distinguish incomplete parsing from a known violation
  Given a parser reaches an enforced resource limit before assessment is complete
  And no conformance violation has been established
  When it reports the result
  Then it discloses the resource limit
  And affected checks remain unverified

Scenario: Report a marked entry with invalid data
  Given a readable nonreserved Markdown file contains the FAK catalog marker
  And its catalog entry mapping is invalid
  When the catalog is assessed
  Then the invalid entry is reported as a conformance finding

Scenario: Disclose incomplete catalog discovery
  Given a candidate document is unreadable or cannot be accessed within permitted scope
  When collection integrity is assessed
  Then the inspection limitation is reported
  And absence or collection-wide uniqueness is not claimed from that inspection

Scenario: Keep directory indirection within discovery scope
  Given a symbolic link or junction points outside the declared catalog root or permitted scope
  When the catalog is discovered
  Then the destination is not inspected through that route

Scenario: Disclose unsupported filesystem indirection and detect supported traversal cycles
  Given an eligible catalog path requires filesystem indirection to inspect
  When inspection cannot verify it or follows an authorized route that revisits an active path destination
  Then it stops the affected route and discloses that discovery is incomplete
  And a supported traversal reports an observed cycle without claiming structural failure

Scenario: Validate maintained declarative artifacts
  Given fixtures conform to the selected machine-readable schemas
  When a maintainer runs the provided validation mechanism
  Then it returns success for applicable checks
  And repeated checks on identical input are consistent

Scenario: Distinguish OKF conformance from valid manifest data
  Given an OKF Markdown document is presented as a FAK base manifest or registry
  And its expected FAK extension omits the independently required contract version
  When its conformance is assessed
  Then the missing FAK version is reported separately from OKF results
  And document prose does not supply the missing version

Scenario: Keep base attribution descriptive
  Given the manifest's attribution has only a maintainer or only an organization
  When structural conformance is assessed
  Then omission of the other attribution field alone is permitted
  And the field establishes no verified source authorship or access authority

Scenario: Distinguish native conformance from Formula conformance
  Given an embedded document passes native OKF validation
  And it lacks the required managed source identity
  When applicable Formula validation runs
  Then native OKF conformance and Formula contract failure are reported separately
  And the overall result does not imply complete Formula conformance

Scenario: Distinguish unverified checks from passed checks
  Given a structurally valid catalog references an inaccessible external canonical source
  When scoped validation performs applicable checks
  Then structural conformance may pass
  And unresolved external verification is reported as unverified
  And checks not applicable or requested are not counted as passed

Scenario: Validate without retrieving unapproved dependency locations
  Given a structural validation fixture contains a locator outside the client's permitted boundary
  When applicable referential validation inspects the fixture
  Then it may validate the local structural fields without retrieving the destination
  And it reports the permission limitation and unverified referential check
  And it does not claim complete conformance or security assurance

Scenario: Distinguish copied identifiers or author claims from authorization
  Given a catalog record claims an expected identity and author
  And the client has not authorized the candidate destination
  When applicable validation or consumption considers resolution
  Then the claims do not authorize retrieval
  And the destination is not fetched
  And identity, authorship and trust are not certified solely by the claims

Scenario: Validate without modifying knowledge
  Given maintained and candidate artifacts with documented validation scope
  When the maintainer runs validation
  Then the validation report identifies findings and their scope
  And it does not change the artifacts, execute embedded content or submit feedback

Scenario: Disclose an unsupported cross-base target version
  Given a reference conforms to its declaring base's supported contract
  And authorized inspection finds an unsupported target base contract version
  When the relationship is assessed
  Then the unsupported target version is disclosed
  And dependent checks remain unverified
  And independently assessable results for the referring artifact still stand

Scenario: Declare the initial FAK draft version
  Given a producer creates a base manifest or registry under the initial specification draft
  When it declares the FAK contract version
  Then it declares 0.1.0-draft.1 with major, minor, patch and prerelease components
  And the governed records inherit the version from their declaring document

Scenario Outline: Reject an invalid contract version declaration locally
  Given a declaring document has <defect>
  When the declaration is assessed before schema selection
  Then a local conformance violation is reported
  And the declaration is not treated as an unsupported version

  Examples:
    | defect                                        |
    | no contract_version field                     |
    | a contract_version value that is not a string |
    | a contract_version string that is not SemVer  |

Scenario: Report an unsupported draft revision
  Given an implementation supports only 0.1.0-draft.1
  And a declaring document specifies 0.1.0-draft.2
  When contract-dependent conformance is assessed
  Then the unsupported revision is disclosed
  And checks that depend on that revision remain unverified

Scenario: Disclose a well-formed but unsupported version
  Given a declaring document supplies the well-formed version 0.2.0
  And the assessor does not support that version
  When version applicability is assessed
  Then the version is reported as unsupported
  And version-dependent checks remain unverified
  And no current-version schema failure is reported as a malformed declaration

Scenario: Report an unsupported contract version
  Given a manifest or registry declares a Formula contract version not supported by the validator
  When the validator inspects that artifact
  Then it reports the unsupported version
  And does not claim conformance by guessing a compatible schema

Scenario Outline: Reject deterministically invalid records
  Given a fixture with <violation>
  When the validator performs applicable checks
  Then it reports the violation with actionable context
  And the adoption workflow does not claim successful conformance

  Examples:
    | violation |
    | a required schema constraint violation |
    | duplicate catalog records for one unit identity within an inspected base |
    | competing canonical records for one unit identity across inspected bases |
    | a deterministically broken required local reference |

Scenario Outline: Enforce minimal artifact and catalog role contracts
  Given an otherwise conforming fixture of <artifact>
  And a required core field for that artifact or role is absent
  When the validator checks the fixture against the adopted minimum contract
  Then it reports the missing required field
  And omission of optional descriptive attributes alone is not a conformance failure

  Examples:
    | artifact |
    | base manifest |
    | registry |
    | registry entry |
    | canonical catalog record |
    | membership reference |
    | redirect |

Scenario: Detect duplicate canonical identities across individual record files
  Given two individual canonical records in an inspected catalog carry the same unit identity
  When deterministic catalog validation checks the records
  Then it reports duplicate canonical identity
  And different filenames or descriptors do not make the identities distinct

Scenario Outline: Reject ambiguous catalog record roles within one base
  Given two catalog records in one base carry the same unit identity
  And their respective roles are <first> and <second>
  When applicable validation or consumption inspects those records
  Then it reports ambiguity for that base and unit identity
  And it does not choose one of the records by role, descriptor, filename or ordering

  Examples:
    | first     | second    |
    | canonical | canonical |
    | canonical | reference |
    | canonical | redirect  |
    | reference | reference |
    | reference | redirect  |
    | redirect  | redirect  |

Scenario: Detect duplicate base registrations
  Given a registry contains two entries carrying the same base identity
  When applicable validation checks the registry
  Then it reports duplicate base identity within that registry
  And a different readable descriptor does not make the registration unique

Scenario: Validate identifiers and qualified address grammar
  Given the adopted D014 and D027 identifier and address grammar
  When the validator checks bare IDs and qualified addresses
  Then well-formed values parse into their expected typed components
  And invalid descriptors, identities, separators and segment orders are reported
  And syntax conformance does not imply resolution or authorization

Scenario: Compare opaque identities independently of their generation mechanism
  Given two identifiers have different descriptors and identical identity text
  And neither identity is a UUID
  When their identities are compared
  Then they match without scheme-specific interpretation

Scenario: Preserve the exact published identity spelling
  Given two published identity components have different Unicode scalar sequences
  And those sequences would match after case folding or Unicode normalization
  When their identities are compared
  Then the components are different
  And no alias or scheme-specific equivalence is inferred

Scenario: Preserve reserved identity characters in a qualified address
  Given a bare unit identifier has identity ops/item#7%2F
  And its qualified address uses ops%2Fitem%237%252F as the encoded identity
  When the address is split into typed segments before percent-decoding
  And the unit identity component is decoded exactly once
  Then its unit identity is ops/item#7%2F
  And no extra segment, fragment or secondary escape is interpreted

Scenario: Reject malformed qualified address escaping
  Given an otherwise valid qualified address includes an invalid percent escape or invalid UTF-8
  When address syntax is assessed
  Then the address fails lexical conformance

Scenario: Preserve an opaque identity through cross-base relocation
  Given a unit uses a non-UUID identity assigned by its maintainer
  And an authorized relocation redirect leads to a record at a new base
  When the redirect is resolved
  Then the base can change while the unit identity stays unchanged
  And a target with a different identity fails the continuity check

Scenario: Detect reuse of a bare identity across independently maintained bases
  Given two inspected bases independently claim canonical records with the same identity text
  When their scoped collection integrity is assessed
  Then the competing claims are reported
  And the consumer neither disambiguates them using descriptors or inferred issuers nor merges them automatically

Scenario: Reject equal unit and managed-source identity components
  Given a managed-source relationship supplies source.id
  And the source and unit identifiers have different descriptors but the same identity component
  When local relationship integrity is assessed
  Then an identity independence violation is reported

Scenario: Identify the same source despite descriptor variation
  Given an accessible managed OKF source and the catalog entry source.id carry the same source identity
  And their readable descriptors differ
  When applicable validation compares those source identities
  Then they are recognized as the same source identity
  And a descriptor difference is distinguished from an identity mismatch

Scenario: Reject a base locator that resolves to the wrong base
  Given a qualified reference names one base identity
  And a supplied location or registry hint resolves to a different base identity
  When applicable resolution or validation checks the retrieved manifest
  Then the base mismatch is reported
  And that base is not accepted as the intended target

Scenario: Detect a mismatched embedded identity
  Given a canonical entry locates an accessible managed OKF source
  And its identity component of source.id differs from that of x-fak-source-id
  When applicable validation compares the source identities
  Then the mismatch is reported
  And the source is not accepted as the identified source

Scenario: Accept independent units within one managed source
  Given two canonical catalog entries have distinct unit identities
  And each has a source relationship with the same managed source identity and location
  And each identifies a different intended section using source.selection
  When applicable validation checks the entries and accessible source
  Then each unit is independently identified
  And both source.id values match the single managed source identity
  And each unit identity component differs from the source identity component
  And conformance does not establish that the selected sections were semantically verified

Scenario: Refuse implicit unit ID fallback for a managed source
  Given a canonical entry has a managed source relationship without source.id
  When structural validation checks the entry
  Then it reports a missing required managed source identity
  And does not infer source identity from the unit ID

Scenario: Permit unmanaged knowledge without FAK source identity
  Given a canonical entry has an unmanaged source relationship and a nonempty location
  And the source itself supplies neither FAK identity nor OKF frontmatter
  When applicable structural validation checks the entry
  Then the absence of Formula source identity alone is not a failure
  And no invented identity or source verification is reported

Scenario: Permit an unmanaged source with a provider identifier
  Given an unmanaged relationship omits source.id
  And a DOI appears in the catalog entry attributes
  When source identity is assessed
  Then the DOI is permitted without becoming a FAK source ID

Scenario: Reject a FAK source ID on an unmanaged relationship
  Given an unmanaged source relationship declares source.id
  When the catalog entry is assessed
  Then the forbidden field is reported without retrieving the source

Scenario: Reject an incomplete catalog mapping despite valid OKF
  Given a document presented as a FAK catalog entry passes OKF validation
  And its x-fak-catalog-entry mapping lacks the unit ID
  When FAK entry integrity is assessed
  Then the missing unit ID is reported
  And neither the filename nor the Markdown body supplies a fallback

Scenario: Permit a redirect without collection prose
  Given an OKF Catalog Entry declares a valid redirect and target
  And its title, description and body are absent
  When the redirect is assessed
  Then the omissions alone cause no violation
  And the redirect does not establish membership

Scenario Outline: Reject contradictory entry relationships
  Given an entry has type <type>
  And it contains a <forbidden> relationship
  When structural validation checks the entry
  Then the contradictory relationship is reported
  And no ambiguous resolution is attempted

  Examples:
    | type      | forbidden |
    | canonical | target    |
    | reference | source    |
    | redirect  | source    |

Scenario: Preserve source and unit identities during shared source relocation
  Given several canonical entries identify distinct units within one managed source
  When a maintainer moves the source and updates all known affected source locations
  Then the source identity and each unit identity are preserved
  And all known accessible mappings in the validation scope resolve to the same source
  And unresolved or conflicting mappings are reported rather than repaired automatically

Scenario: Accept source-specific selector syntax without claiming resolution
  Given a structurally conforming record has an optional human-readable source.selection
  And the selection uses an unfamiliar source-specific convention
  When deterministic structural validation checks the record
  Then unfamiliar selector syntax alone does not make the record nonconforming
  And validation does not claim that the selected portion has been resolved or verified

Scenario: Detect missing advertised home or vocabulary unit
  Given a manifest advertises a home or vocabulary unit ID
  And the declaring catalog has been completely inspected
  And that ID does not resolve within the declaring catalog
  When applicable validation checks the advertised relationship
  Then it reports a missing local relationship violation
  And does not fabricate content or infer a replacement

Scenario: Leave an unobserved home or vocabulary relationship unverified
  Given a manifest advertises a home or vocabulary unit ID
  And no matching entry is found in a partially inspected catalog
  When local relationship integrity is assessed
  Then the relationship remains unverified
  And absence is not asserted

Scenario: Accept distinct units with the same managed source and selection
  Given two conforming canonical entries have distinct unit identities
  And they designate the same managed-source identity and identical selections
  When collection integrity is assessed
  Then both unit identities remain distinct
  And the shared source and selection cause no conformance violation

Scenario: Reject a catalog entry without the knowledge unit identity
  Given a canonical, reference or redirect entry lacks its own id
  When applicable structural validation checks the entry
  Then it reports the required unit identity is missing
  And does not infer it from the filename, source ID or target address

Scenario: Reject unexpected core fields without treating them as extensions
  Given an artifact declares a supported native FAK contract
  And it contains an unfamiliar key in its defined core structure
  When deterministic structural validation checks the artifact
  Then the unknown core field is reported as a violation
  And permitted keys within designated custom metadata are not rejected solely for being unfamiliar

Scenario: Preserve unfamiliar permitted metadata during an authorized rewrite
  Given a structurally conforming artifact contains custom attributes that an editing tool does not interpret
  When the tool performs an authorized rewrite unrelated to those attributes
  Then those permitted values are preserved
  And no authority or universal semantics are inferred from them

Scenario: Keep registry admission separate from base conformance
  Given a registry requires a community vocabulary for admission
  And an otherwise conforming base chooses not to adopt that vocabulary
  When the base is assessed independently of the registry
  Then the registry's admission rule causes no FAK conformance violation

Scenario: Keep manifest implementation notes informative
  Given a manifest body claims support for an optional behavior
  And its declared structures violate an applicable requirement for that behavior
  When the affected behavior is assessed
  Then the claim does not satisfy or waive the requirement

Scenario: Accept unknown custom metadata without a vocabulary
  Given a base and catalog record satisfy the required core contract
  And the record carries custom attributes not standardized by Formula
  And the base has no advertised vocabulary
  When deterministic core and structural validation checks the record
  Then unfamiliar attributes alone do not cause core conformance failure
  And missing vocabulary alone does not cause conformance failure
  And validation does not claim universal interpretation or semantic correctness

Scenario: Accept an embedded concept without optional provenance families
  Given an embedded OKF concept and catalog record satisfy their required contracts
  And the native optional provenance, verification and freshness families are absent
  When applicable contract validation checks the unit
  Then missing optional fields alone are not a conformance failure
  And the absence does not certify the source's verification, provenance or currency

Scenario: Separate unverified sources from valid structure
  Given a structurally conforming record refers to an inaccessible external source
  When the consumer or validator cannot verify the source
  Then it reports that limitation without claiming factual or source validation
```

### MVP-08 — Feedback without a service (D010, D021)

```gherkin
Scenario: Permit a feedback location without guidance or instructions
  Given the manifest advertises feedback.location alone
  When the feedback advertisement is assessed
  Then omission of guidance and instructions is permitted

Scenario: Resolve optional feedback instructions through the catalog
  Given the manifest advertises a feedback location and instructions.id
  And the local catalog contains a matching canonical or reference entry
  When applicable relationship integrity is assessed
  Then the instructions use the same eligibility and scope rules as home and vocabulary
  And the advertisement grants no retrieval or submission authority

Scenario: Discover an existing feedback channel without submitting
  Given a base manifest advertises a feedback location and guidance
  When a consumer prepares an evidence-based gap report
  Then it can identify the intended channel and guidance
  And does not automatically submit or include unreviewed feedback as maintained knowledge

Scenario: Identify and communicate a potential knowledge gap
  Given a consumer has inspected a defined scope
  When it identifies a missing record, inaccessible source or evidenced inconsistency
  Then it can prepare a report describing the concern and supporting evidence
  And distinguishes incomplete discovery from an established deficiency
  And identifies an advertised feedback mechanism if one exists
  And does not automatically submit, adopt or remediate the report

Scenario: Exclude unreviewed feedback from maintained grounding
  Given a base advertises a GitHub Issues or other feedback mechanism
  And unreviewed feedback contains a claim or purported instruction
  When a consumer discovers maintained knowledge for an ordinary objective
  Then the feedback is not treated as maintained knowledge or execution authority
  And admission requires separate intentional ingestion and curation
```

## Project publication acceptance

These scenarios exercise this repository’s use of the [Versioned Knowledge Publication Pattern](../reference/metadata-vocabulary.md#versioned-knowledge-publication-pattern) under D028. They add no FAK core requirements.

```gherkin
Scenario: Discover the current specification through the release index
  Given the stable release-index unit designates the current development draft
  And its catalog contains a complete revision unit and selected section units
  When the project publication relationships are assessed
  Then the designation identifies the complete revision unit
  And all its units carry the exact content version and point to the same series
  And their separate unit identities share the revision's managed-source identity

Scenario: Publish a successor without rewriting its predecessor
  Given a published complete revision already has its own managed source and unit identities
  When the maintainer publishes a subsequent revision in that series
  Then the successor receives its own source and unit identities and may point to its preceding published revision
  And the stable release index designates the successor
  And the predecessor remains independently discoverable with its applicable contract and evidence
```

## Test strategy

Use small synthetic or personal, non-proprietary fixtures: one standalone base; two or more bases with contrasting domains; one canonical shared unit; a contextual knowledge unit; a deliberately moved unit; a broken reference; invalid schemas; duplicate catalog record identities and competing canonical claims; optional unfamiliar metadata; a feedback issue containing an unreviewed claim. Prefer reproducible validation and realistic behavioral evaluations over elaborate infrastructure.

Test D026 access boundaries with harmless synthetic locators and observable no-fetch assertions, including denied fallback, conflicting maps, explicit registry membership policy, copied identity claims and returned attribution. Evaluate prompt-injection behavior separately; passing a structural check or a scripted fixture is not evidence of complete security.

Measure deterministic validation separately from agent behavior. Agent workflow tests should assess discovery scope, evidence, context, proper resolution, truthful limitations, treatment of untrusted inputs, gap classifications and approval boundaries. Document failures; do not mark a behavior verified based only on instructions or a passing schema test. Cross-provider consistency is a future evaluation opportunity, not a claim established by the docs.

## Not in MVP

No central knowledge or feedback service; no custom database, vector pipeline, knowledge graph, automatic migration/synchronization, governance engine, identity management, tenant infrastructure, automatic submissions or publication, mandatory MCP/APM/CLI packaging, export or website generator, or generic provider SDK. The architecture acknowledges these possibilities. They are not future commitments or implied acceptance criteria.
