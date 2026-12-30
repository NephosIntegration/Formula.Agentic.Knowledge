# fak-artifact-contract Specification

## Purpose

Defines the versioned file-backed representations and portable data boundary for independently maintained FAK knowledge bases.

## Requirements

### Requirement: Standalone base manifest

A file-backed Markdown base SHALL supply its manifest through a directory entry named exactly `knowledge.md` at its base root. A base manifest SHALL declare its contract version, stable base identifier, discovery title and description, and catalog location. Registry membership, embedded sources, and optional advertisements SHALL NOT be required. (D013, D021, D023 and MVP-01)

#### Scenario: Minimal manifest

- **WHEN** a file-backed base supplies the required manifest fields in root-level `knowledge.md` and supplies its catalog
- **THEN** it can be assessed independently without a registry, embedded sources, home, vocabulary, feedback or attribution

#### Scenario: Selected root lacks its manifest

- **GIVEN** a selected file-backed base root can be inspected completely
- **WHEN** it has no directory entry named exactly `knowledge.md`, including when only `Knowledge.md` or `manifest.md` contains otherwise valid manifest metadata
- **THEN** the required manifest check fails and neither alternate name is accepted

### Requirement: OKF representation and version pin

The file-backed contract SHALL define the OKF Markdown manifest, registry and catalog envelopes, their expected types and FAK extensions, and managed source identity. The initial FAK version SHALL pin OKF v0.3 revision `dfef2d1572aba0f9a1b7d305f6cf02836b62cce1`. Report OKF document checks separately from checks on an identified OKF bundle. (D012, D021, D023, D025, D027, D028 and MVP-07)

#### Scenario: Native and FAK checks are separate

- **WHEN** a Markdown document satisfies OKF but declares an incomplete FAK manifest mapping
- **THEN** OKF document conformance does not satisfy the missing FAK field

#### Scenario: No applicable OKF version declaration

- **WHEN** a FAK document has no applicable OKF version declaration or bundle index
- **THEN** the pinned document rules apply, and neither omission alone fails the document check

#### Scenario: Different explicit OKF version

- **WHEN** an applicable explicit OKF version differs from the FAK pin
- **THEN** the discrepancy is disclosed, pinned and independently checkable FAK rules can still be assessed, and compatibility remains unverified where it cannot be established

#### Scenario: Document and bundle scope remain distinct

- **WHEN** a valid OKF document is inspected in a FAK repository containing a separate OKF source bundle
- **THEN** a document result is reported independently, and a bundle conformance claim applies only to the assessed bundle scope

### Requirement: Safe YAML and logical data

An assessment SHALL use YAML 1.2 Core Schema and safely establish finite, acyclic JSON-compatible data with string keys before schema evaluation. Duplicate keys, unsupported custom tags, cycles, nonfinite numbers and unsafe construction SHALL be rejected when established. Implementations SHALL enforce resource limits. (D023, D028 and MVP-07)

#### Scenario: Portable scalar and alias behavior

- **WHEN** frontmatter uses a finite acyclic alias within resource limits, a plain scalar yes and a literal key named <<
- **THEN** the alias can resolve, yes is a string and the key receives no merge semantics

#### Scenario: Invalid mapping

- **WHEN** a mapping repeats a key or uses a non-string key
- **THEN** the violation is reported before structural schema validation

### Requirement: Version ownership

A base manifest or registry SHALL declare its FAK contract version. Catalog entries and registry descriptors SHALL inherit the version of their declaring document. The initial draft SHALL be named `0.1.0-draft.1`. (D023, D028 and MVP-07)

#### Scenario: Locally invalid version declaration

- **WHEN** the manifest or registry lacks contract_version or supplies a value that is not a well-formed Semantic Versioning string
- **THEN** declaration conformance fails before version-specific schema selection

#### Scenario: Independent version declarations

- **WHEN** a selected registry and a base manifest use different supported versions
- **THEN** their records inherit their respective versions without repeating or synchronizing them

### Requirement: Defined fields and extension boundaries

A structural assessment SHALL enforce exact role-specific FAK core fields and permit JSON-compatible metadata in designated `attributes` mappings. OKF fields retain upstream semantics. Permitted unfamiliar metadata SHALL be preserved during an authorized rewrite unless explicitly requested otherwise. (D020, D021, D030 and MVP-07)

#### Scenario: Distinguish metadata from core errors

- **WHEN** a record contains an unknown domain key within attributes and a misspelled FAK core field
- **THEN** the attribute is permitted and the core defect is reported

#### Scenario: Preserve unfamiliar metadata

- **WHEN** a writer edits an otherwise conforming artifact and encounters unfamiliar permitted metadata or a number it cannot preserve
- **THEN** it preserves the values or discloses the limitation and declines the affected rewrite

### Requirement: Optional registry and community conventions

An adopted registry SHALL declare its own identifier and title. Each descriptor SHALL supply a base identity, title, description and locator. Base identities SHALL be unique within that registry. Registry admission and vocabulary policies SHALL NOT become FAK structural obligations for independent bases. (D020, D021 and MVP-02, MVP-06, MVP-07)

#### Scenario: Local admission criteria

- **WHEN** a registry lists only bases using a shared vocabulary and another base omits it
- **THEN** the registry may decline to list the other base without changing that base's independent FAK assessment

### Requirement: Informative manifest fields

Optional feedback SHALL identify a channel location when present. Guidance, instructions and descriptive attribution SHALL remain independently optional as applicable. Manifest prose SHALL NOT establish authority, membership or conformance. (D021, D026 and MVP-07, MVP-08)

#### Scenario: Minimal feedback and descriptive notes

- **WHEN** a manifest advertises only a feedback location and its body describes an optional behavior
- **THEN** the missing guidance or instructions alone cause no violation, and the body cannot satisfy the applicable structural fields or authorize submission

### Requirement: Exact file-backed registry name

An adopted file-backed Markdown registry SHALL be supplied through a directory entry named exactly `registry.md` in its declared directory, which MAY be a base root or a separate location. Alternate filenames SHALL NOT satisfy this requirement. (D021 and MVP-02)

#### Scenario: Select an optional registry

- **WHEN** an independently authorized file-backed registry is selected at its declared location as `registry.md`
- **THEN** its envelope and projected data are assessed under the applicable contract, whether the registry is beside `knowledge.md` or in a separate directory
- **AND** an independently assessed base needs neither a registry file nor an entry in that registry

#### Scenario: Reject substitute registry names

- **WHEN** the file supplied as the selected registry is named `Registry.md` or `bases.md`
- **THEN** it does not satisfy the registry filename requirement even if the projected registry metadata would pass its schema

#### Scenario: Selected registry is missing at its declared location

- **WHEN** reliable inspection establishes that an adopted registry has no `registry.md` entry at its declared location
- **THEN** its representation check fails and this does not affect independent base participation
