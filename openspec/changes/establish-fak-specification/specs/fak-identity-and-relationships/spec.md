# Spec Delta

## Purpose

Preserves identity independently of names and placement and defines the integrity of declared catalog and source relationships.

## ADDED Requirements

### Requirement: Scheme-neutral durable identity

Applicable entity identifiers SHALL have a readable descriptor and a nonempty opaque identity, split at the first period. Producers SHALL assign and preserve identity across moves, revisions and ownership changes. Readers SHALL compare exact Unicode scalar sequences, ignoring the descriptor and performing no trimming, case folding, normalization or alias resolution. (D014, D027 and MVP-05, MVP-07)

#### Scenario: Mixed case and non-UUID values

- **WHEN** two valid identifiers carry different descriptors and the same non-UUID identity text
- **THEN** they compare equal, while a case change in the identity text itself yields a different identity

### Requirement: Qualified address syntax

Consumers interpreting qualified addresses SHALL recognize the typed base and unit segments and optional registry segment. They SHALL parse structure before decoding each identity once from escaped UTF-8 and reject malformed escapes or invalid UTF-8. Typed prefixes accept ASCII case variants. (D014 and MVP-07)

#### Scenario: Escaped delimiters stay in identity

- **WHEN** a qualified address encodes a slash, a fragment character or a literal percent escape in an identity component
- **THEN** no decoded character becomes address structure or starts another decoding pass

### Requirement: Identity conflict handling

Assessors SHALL detect duplicate unit identities within a base across all roles and report competing canonical claims within inspected scope. Conflicts SHALL NOT be resolved by merging records, comparing descriptors or inferring the issuer. (D014, D015, D023 and MVP-07)

#### Scenario: Competing claims after catalog aggregation

- **WHEN** different canonical claims use the same opaque unit identity in the inspected federation
- **THEN** the conflict is disclosed and neither canonical claim is chosen automatically

### Requirement: Catalog roles and continuity

A canonical entry SHALL designate a source. A reference SHALL represent intentional membership and a redirect SHALL preserve a relocated address without membership. Both SHALL designate a target and preserve the same unit identity through every verified hop. (D015, D017, D027 and MVP-04, MVP-05, MVP-07)

#### Scenario: Move a unit across bases

- **WHEN** an authorized redirect leads to a new base and a target entry with the original opaque identity
- **THEN** the identity is preserved while the route changes, and a different target identity fails continuity

### Requirement: Managed and unmanaged sources

A managed source relationship SHALL identify its source explicitly with an identity distinct from the unit. An assessed managed OKF source SHALL match the relationship by identity component. An unmanaged relationship SHALL omit FAK source identity. The selection SHALL remain separate from identity. (D018, D027 and MVP-06, MVP-07)

#### Scenario: Share one source and selection

- **WHEN** two distinct units designate the same managed source and the same selection
- **THEN** they remain distinct, and both relationships can verify the same managed source identity

#### Scenario: Unmanaged source without an internal identifier

- **WHEN** a canonical entry designates an unmanaged source through a locator and omits source.id
- **THEN** absence of a FAK source identifier or OKF source representation alone is permitted, while a supplied source.id violates the contract

### Requirement: Advertised catalog relationships

When advertised, home, vocabulary and feedback instructions SHALL identify canonical or reference entries through the declaring catalog. Managed and unmanaged sources are eligible. Redirects SHALL NOT satisfy the relationship. Local eligibility SHALL be assessed separately from external verification. (D015, D021, D026 and MVP-01, MVP-07, MVP-08)

#### Scenario: Local eligibility and remote limits

- **WHEN** an advertised vocabulary matches an eligible local reference whose external target cannot be accessed
- **THEN** local eligibility stands and external verification remains unverified

#### Scenario: Missing versus unobserved

- **WHEN** no entry matches an advertised unit
- **THEN** complete inspection establishes a missing relationship, while incomplete inspection leaves it unverified

#### Scenario: Redirect-only match

- **WHEN** an advertised home matches a local redirect
- **THEN** the relationship is reported as ineligible
