# fak-identity-and-relationships Specification

## Purpose

Preserves identity independently of names and placement and defines the integrity of declared catalog and source relationships.

## Requirements

### Requirement: Scheme-neutral durable identity

Identifiers SHALL split at the first period into a descriptor matching `[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*` and a nonempty opaque Unicode scalar sequence. Producers SHALL assign stable, distinguishable identities within applicable interoperability scope and preserve them across moves, revisions and ownership changes. Readers SHALL compare only the identity sequence, with no trimming, normalization, case folding or alias resolution. (D014, D027 and MVP-05, MVP-07)

#### Scenario: Mixed case and non-UUID values

- **WHEN** two valid identifiers carry different descriptors and the same non-UUID identity text
- **THEN** they compare equal, while a case change in the identity text itself yields a different identity

#### Scenario: First period separates the identity

- **WHEN** a reader sees the bare identifier `Lab-2.ops.v1/line#4%2F ` with a terminal space in the published identity
- **THEN** the descriptor is `Lab-2` and all characters after the first period are identity text, with no percent decoding or trimming

#### Scenario: Invalid descriptor or identity

- **WHEN** an identifier has an empty part, a descriptor with adjacent hyphens, or an identity containing an unpaired surrogate
- **THEN** it is rejected as malformed

### Requirement: Entity-specific identity responsibilities

Producers SHALL preserve the unit identity through shared membership and relocation, the base identity across catalog and registry changes, an adopted registry's identity across locator changes, and managed-source identity independently of unit identity. No mandatory namespace, allocation service or global uniqueness guarantee applies. (D014, D015, D021, D027 and MVP-04, MVP-05, MVP-07)

#### Scenario: Independent identities across a move

- **WHEN** a base or selected registry changes location, or one managed document supporting two units moves
- **THEN** the applicable registry or base identity and the managed-source identity remain stable, independently of the unit identities

### Requirement: Qualified address syntax

A qualified address SHALL contain an optional registry segment followed by exactly one base and one unit segment, in that order. Prefixes match case-insensitively in ASCII. Identity segments SHALL use unreserved ASCII and percent-encoded UTF-8. Readers SHALL parse structure before decoding each identity exactly once and reject unescaped reserved characters, query or fragment syntax, unexpected segments, malformed escapes and invalid UTF-8. (D014 and MVP-07)

#### Scenario: Escaped delimiters stay in identity

- **WHEN** a qualified address encodes a slash, a fragment character or a literal percent escape in an identity component
- **THEN** no decoded character becomes address structure or starts another decoding pass

#### Scenario: Reject an invalid route before lookup

- **WHEN** an address has a query, fragment, extra segment, malformed percent escape or encoded invalid UTF-8
- **THEN** address validation fails without interpreting the text as a locator

### Requirement: Identity conflict handling

Assessors SHALL report duplicate unit identities within a base across all roles, duplicate base registrations within a registry, and observed identity collisions or competing canonical claims within inspected scope. They SHALL NOT merge claims automatically, compare descriptors or infer issuers to disambiguate a collision. (D014, D015, D023 and MVP-07)

#### Scenario: Competing claims after catalog aggregation

- **WHEN** different canonical claims use the same opaque unit identity in the inspected federation
- **THEN** the conflict is disclosed and neither canonical claim is chosen automatically

### Requirement: Catalog roles and continuity

A canonical entry SHALL designate a source. A reference SHALL represent intentional membership and a redirect SHALL preserve a relocated address without membership. Both SHALL designate a target and preserve the same unit identity through every verified hop. (D015, D017, D027 and MVP-04, MVP-05, MVP-07)

#### Scenario: Detect a target unit mismatch before retrieval

- **WHEN** a reference or redirect has a valid target address whose decoded unit identity differs from the entry's identity
- **THEN** the assessor reports a local continuity violation without requiring destination retrieval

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

### Requirement: Optional source selection

A canonical entry SHALL permit optional source-specific, human-readable `source.selection`. A whole-source unit needs no selector. The contract SHALL impose no universal selector grammar or interpreter. Structural acceptance SHALL NOT establish that the intended passage was located. (D018, D027 and MVP-06, MVP-07)

#### Scenario: Source-specific selection with limited support

- **WHEN** a unit uses a descriptive selector and the reader cannot verify the intended passage
- **THEN** the selector can satisfy structural checks while passage resolution remains unverified, with no substitute passage presented as a match

### Requirement: Advertised catalog relationships

When advertised, home, vocabulary and feedback instructions SHALL identify canonical or reference entries through the declaring catalog. Managed and unmanaged sources are eligible. Redirects SHALL NOT satisfy the relationship. Local eligibility SHALL be assessed separately from external verification. (D015, D021, D026 and MVP-01, MVP-07, MVP-08)

#### Scenario: Local eligibility and remote limits

- **WHEN** an advertised vocabulary matches an eligible local reference whose external target cannot be accessed
- **THEN** local eligibility stands and external verification remains unverified

#### Scenario: Missing versus unobserved

- **WHEN** no entry matches an advertised unit
- **THEN** complete inspection establishes a missing relationship, while incomplete inspection leaves it unverified

#### Scenario: Feedback instructions are optional and independently scoped

- **WHEN** a feedback advertisement contains a channel locator and instructions ID but no inline guidance
- **THEN** the advertisement can conform, the instructions ID is checked through the declaring catalog for eligibility, and neither the channel nor instructions grant retrieval or submission permission

#### Scenario: Redirect-only match

- **WHEN** an advertised home matches a local redirect
- **THEN** the relationship is reported as ineligible
