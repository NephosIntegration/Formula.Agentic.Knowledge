## MODIFIED Requirements

### Requirement: Recursive catalog participation

Catalog discovery SHALL inspect the declared root and ordinary subdirectories within the established base membership boundary and permitted scope. A nonreserved Markdown document participates through its top-level `x-fak-catalog-entry` marker. Only exact lowercase `.md` suffixes are eligible. Reserved `index.md` and `log.md` and dot-prefixed descendants SHALL be excluded. Indexes and physical containment alone SHALL NOT establish membership.

#### Scenario: Nested entries and navigation

- **WHEN** an authorized tree contains a marked nested entry in the same base, an unmarked concept, a dot-excluded marked entry and a reserved index
- **THEN** only the marked nonreserved entry in the same base participates

#### Scenario: Redirect participates without current membership

- **WHEN** a marked redirect is discovered
- **THEN** it is available for integrity and former-address resolution without appearing as current membership

#### Scenario: Invalid or unreadable candidate

- **WHEN** a candidate has a reliably recognized but invalid record or cannot be inspected
- **THEN** report established violations and disclose missing evidence without inferring absence

## ADDED Requirements

### Requirement: Independent base membership

An assessor SHALL distinguish independent base memberships within the requested and authorized assessment. Physical nesting SHALL NOT by itself establish ownership, inheritance, registration or permission. Established independent artifacts SHALL NOT be attributed to another base by physical overlap. An uncertain boundary SHALL remain unverified where it affects the assessment. A supported explicit dependency retains its separate authorization and relationship checks.

#### Scenario: Independent base inside an overlapping directory hierarchy

- **WHEN** an established independent base's artifacts fall under directories used by the selected base
- **THEN** the selected base's assessment does not attribute those artifacts to its catalog or source membership

#### Scenario: Ambiguous nested boundary

- **WHEN** available evidence cannot establish the ownership of artifacts relevant to the selected assessment
- **THEN** neither parent ownership nor an independent exclusion is deemed established
