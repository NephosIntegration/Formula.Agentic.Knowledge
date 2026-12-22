# Spec Delta

## Purpose

Defines discoverable catalog membership and scoped resolution across independently governed bases and registries.

## ADDED Requirements

### Requirement: Recursive catalog participation

Catalog discovery SHALL inspect the declared root and ordinary subdirectories within permitted scope. A nonreserved Markdown document participates through its top-level `x-fak-catalog-entry` marker. Reserved `index.md` and `log.md` SHALL be excluded at every depth. Indexes and paths SHALL NOT establish membership. (D025 and MVP-01, MVP-07)

#### Scenario: Nested entries and navigation

- **WHEN** an authorized tree contains a marked nested entry, an unmarked OKF concept and a reserved index linking to both
- **THEN** only the marked nonreserved entry participates

#### Scenario: Invalid or unreadable candidate

- **WHEN** a nonreserved candidate has a readable marker with invalid data or cannot be inspected
- **THEN** an established violation is reported as such, while inability to inspect is disclosed without claiming complete discovery or absence

### Requirement: Local locator anchors

Relative FAK catalog, source and direct base locators SHALL be interpreted from the declaring base manifest directory. Relative registry base locators SHALL be interpreted from the registry directory. The logical address SHALL NOT serve as a locator by itself. (D017, D021, D025 and MVP-01, MVP-02)

#### Scenario: Relocate an entry file within its catalog

- **WHEN** an entry with an unchanged relative source locator is moved into a catalog subdirectory
- **THEN** the source locator retains its manifest-relative anchor

### Requirement: Independently authorized retrieval

Consumers SHALL establish permitted scope independently of retrieved content and check authority before each traversal or retrieval hop. Indirection, a registry registration, a redirect or a copied identity SHALL NOT expand permission. (D016, D025, D026 and MVP-02, MVP-06, MVP-07)

#### Scenario: Denied hop causes no retrieval

- **WHEN** a discovered reference, redirect, filesystem indirection or alternate locator leads outside its authorized boundary
- **THEN** the consumer does not retrieve the destination or circumvent the denial through another route

### Requirement: Resolution with optional registry context

Consumers resolving a route SHALL respect established permitted base context, then an applicable selected registry, then an independently permitted direct hint as applicable under D017. They SHALL preserve explicit registry qualification and verify expected identities on retrieval. Conflicts and cycles SHALL be reported. (D015–D017, D021, D026 and MVP-02, MVP-05)

#### Scenario: Direct lookup is usable independently

- **WHEN** an authorized base-qualified reference names a destination usable through its direct hint and has no registry requirement
- **THEN** a registry is not needed to resolve it when the base and unit identities match

#### Scenario: A stale route and a denied route differ

- **WHEN** a base-qualified registry route is stale and separately authorized direct fallback can verify the base
- **THEN** the result discloses the stale route and fallback, and a denied destination cannot be treated as merely stale

#### Scenario: Explicit registry and cycle boundaries

- **WHEN** a named registry is unavailable or a reference chain revisits a base and unit identity pair
- **THEN** no registry is silently substituted, and any established cycle is reported

### Requirement: Independent version support

Resolution SHALL assess each artifact under its declaring contract. Different supported versions SHALL interoperate when applicable relationship rules are satisfied. An unsupported target version SHALL be disclosed and shall leave dependent checks unverified without affecting independent established results. (D023, D028, D030 and MVP-02, MVP-07)

#### Scenario: Mixed contract versions

- **WHEN** two linked bases declare distinct versions that the consumer supports
- **THEN** the version difference alone causes no failure and the relationship is checked under the applicable contracts

### Requirement: Attributed contextual consumption

When returning retrieved knowledge, consumers SHALL preserve available source attribution and provenance, disclose unknown authorship and separate catalog guidance and synthesis from source evidence. Unsupported selectors and inaccessible context SHALL be disclosed without claiming verified interpretation. (D018, D019, D022, D026 and MVP-06)

#### Scenario: Unverified context and source attribution

- **WHEN** a permitted selection cannot be verified and its source has no known author
- **THEN** the response discloses both limitations and avoids attributing collection guidance to the source
