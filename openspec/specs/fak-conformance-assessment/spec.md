# fak-conformance-assessment Specification

## Purpose

Separates artifact structure, scoped relationship integrity and role-specific behavior so readers can tell what an assessment establishes.

## Requirements

### Requirement: Independent role conformance

The public contract SHALL distinguish producer, consumer and validator obligations and require only the behaviors applicable to a claimed role and adopted capabilities. Unadopted optional features and policies SHALL NOT propagate through registries or references. (D023, D028, D030 and MVP-01, MVP-02, MVP-07)

#### Scenario: Standalone producer and limited consumer

- **WHEN** a base omits optional advertisements and an independent consumer lacks a particular optional behavior
- **THEN** the omitted advertisements do not invalidate the base and the consumer discloses the limitation where it affects use or assessment

### Requirement: Layered results and assessment limits

Assessments SHALL distinguish serialization, logical data, structural conformance, applicable OKF document and bundle checks, referential integrity, and semantic or execution-boundary evaluation. Assessments SHALL identify the check, artifact, scope and reason and distinguish Passed, Failed and Unverified. The reason SHALL distinguish Not applicable from Not requested. No serialization is prescribed. (D023, D026, D028, D030 and MVP-07)

#### Scenario: Report independent assessment outcomes

- **WHEN** an applicable check completes and satisfies its rule, an applicable check observes a violation, another cannot complete, and a fourth is inapplicable or was not requested
- **THEN** the corresponding outcomes are Passed, Failed, Unverified and either Not applicable or Not requested, with the subject, scope and reason identifying why the fourth check was omitted

#### Scenario: Resource-limited assessment

- **WHEN** a parsing, traversal or numeric precision limit prevents an applicable check from completing
- **THEN** the reason and scope are disclosed, affected checks remain unverified and independently established findings remain reportable

### Requirement: Read-only validation

Validators SHALL assess within independently authorized scope and SHALL NOT modify assessed knowledge, fetch unapproved destinations, execute embedded content or attestation code, or submit feedback as part of validation. (D023, D026 and MVP-07, MVP-08)

#### Scenario: Assess untrusted material without effects

- **WHEN** an assessed artifact supplies a feedback endpoint, an embedded computation or attester, and a dependency outside permitted scope
- **THEN** the validator leaves artifacts unchanged, performs no submission or embedded execution, does not fetch the denied dependency and reports the affected limitation

### Requirement: Bounded structural claims

The public specification SHALL identify the normative structural constraints covered by Draft 2020-12 schemas and the remaining applicable checks specified in prose. A schema result SHALL NOT establish semantic correctness, global uniqueness, authorization, or successful external retrieval. (D023, D026, D028 and MVP-06, MVP-07)

#### Scenario: Structure passes with unavailable dependency

- **WHEN** a structurally valid entry points to an inaccessible authorized dependency
- **THEN** structural success stands and the dependent resolution remains unverified

#### Scenario: Separate execution evidence

- **WHEN** a locator passes schema validation but the destination is denied by consumer policy
- **THEN** schema success conveys no permission and execution-boundary evidence is required to establish that no retrieval occurred

### Requirement: Reviewable conformance evidence

The draft SHALL include traceable conforming and nonconforming examples with scoped expected outcomes. Normative prose and schemas SHALL agree. Examples and feasibility results SHALL be identified separately from observed executable conformance. (D023, D024, D028, D029 and MVP-01, MVP-07)

#### Scenario: Review a layered example

- **WHEN** a well-shaped reference changes unit identity at the target
- **THEN** its expected outcomes distinguish passing structure from failing identity continuity and identify what was actually evaluated

#### Scenario: Keep evidence with the versioned publication

- **WHEN** the project prepares a revision for publication
- **THEN** its version directory pairs normative prose with the matching schemas and verification for its exact example corpus, and the stable release index advertises the currently designated complete revision without modifying preceding revisions

#### Scenario: Review findings before publication

- **WHEN** the normative prose and companion schema disagree about allowed metadata
- **THEN** the discrepancy is treated as a specification defect and publication is blocked until reconciled

### Requirement: Reverse managed-source reconciliation

Each eligible owned managed source SHALL have at least one eligible canonical managed designation from its own catalog that matches its identity and actual destination. Assessment SHALL distinguish positive evidence, established absence and unverified absence. Independent findings SHALL remain reportable.

#### Scenario: Several units legitimately designate a source

- **WHEN** two canonical managed entries with distinct unit identities designate the same owned source and match its source identity
- **THEN** the reverse requirement is satisfied

#### Scenario: Owned orphan and ordinary Markdown

- **WHEN** complete relevant inspection finds an owned valid marked source without a qualifying designation and also an unmarked Markdown file
- **THEN** only the owned managed source fails reverse reconciliation

#### Scenario: Missing evidence could conceal a designation

- **WHEN** an unreadable eligible candidate could designate an unmatched owned source
- **THEN** absence remains unverified and established violations are retained

### Requirement: File-backed filename and placement evidence

A filename and placement assessment SHALL use representation evidence independently of envelope and projected schema checks. Proven absence, incorrect spelling or incorrect placement of the required entry SHALL fail the applicable check. A present but unresolved or inaccessible link SHALL leave content-dependent checks unverified without implying entry absence. (D021, D023 and MVP-07)

#### Scenario: Separate filename evidence from schema projection

- **GIVEN** two files with identical valid manifest or registry frontmatter have different basenames
- **WHEN** the projected records and file-backed representations are assessed
- **THEN** the schema result is the same for both records
- **AND** only the artifact at the required location with the exact name can pass the filename check

#### Scenario: Host cannot establish exact filename

- **WHEN** a requested filename check cannot determine the actual spelling of the recorded file
- **THEN** it is reported as unverified, even if the host opens the path and structural checks pass independently

#### Scenario: Required entry is absent

- **GIVEN** a selected manifest or registry location can be inspected reliably
- **WHEN** the required entry is absent
- **THEN** the required entry check fails

#### Scenario: Exact entry is a link that cannot be opened

- **GIVEN** a selected manifest or registry has a verified exact directory entry at the required location
- **WHEN** its link is dangling, unsupported or inaccessible
- **THEN** the name and placement result stands and content-dependent checks remain unverified
- **AND** the assessor does not retrieve a denied destination
