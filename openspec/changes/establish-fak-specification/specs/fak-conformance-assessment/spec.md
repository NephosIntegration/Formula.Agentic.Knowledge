# Spec Delta

## Purpose

Separates artifact structure, scoped relationship integrity and role-specific behavior so readers can tell what an assessment establishes.

## ADDED Requirements

### Requirement: Independent role conformance

The public contract SHALL distinguish producer, consumer and validator obligations and require only the behaviors applicable to a claimed role and adopted capabilities. Unadopted optional features and policies SHALL NOT propagate through registries or references. (D023, D028, D030 and MVP-01, MVP-02, MVP-07)

#### Scenario: Standalone producer and limited consumer

- **WHEN** a base omits optional advertisements and an independent consumer lacks a particular optional behavior
- **THEN** the omitted advertisements do not invalidate the base and the consumer discloses the limitation where it affects use or assessment

### Requirement: Layered results and assessment limits

Assessments SHALL distinguish serialization, logical data, structural conformance, applicable OKF document and bundle checks, referential integrity, and semantic or execution-boundary evaluation. Applicable results SHALL distinguish established success, observed violation and unverified checks. Checks outside scope SHALL NOT count as passed. (D023, D026, D028, D030 and MVP-07)

#### Scenario: Resource-limited assessment

- **WHEN** a parsing, traversal or numeric precision limit prevents an applicable check from completing
- **THEN** the reason and scope are disclosed, affected checks remain unverified and independently established findings remain reportable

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

#### Scenario: Review findings before publication

- **WHEN** the normative prose and companion schema disagree about allowed metadata
- **THEN** the discrepancy is treated as a specification defect and publication is blocked until reconciled
