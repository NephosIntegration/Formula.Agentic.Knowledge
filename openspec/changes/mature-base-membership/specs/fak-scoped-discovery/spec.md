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

### Requirement: File-backed base membership

The selected manifest directory SHALL anchor ownership. An established distinct child at a supported conforming manifest SHALL delimit parent discovery. Probe the exact portable `knowledge.md` name or an independently supplied alternate manifest path. An unresolved boundary SHALL remain unverified. The actual catalog root SHALL belong to its base. An overlapping layout or a resolved route SHALL NOT enlist another base's artifacts.

#### Scenario: Separate nested base below a flat catalog

- **WHEN** a parent catalog at `.` contains a valid distinct nested manifest and the nested base has marked entries and sources
- **THEN** the parent excludes the nested subtree without assessing its catalog or sources

#### Scenario: Ambiguous nested boundary

- **WHEN** an authorized candidate boundary is unreadable, unsupported or reuses the enclosing identity
- **THEN** affected ownership remains unverified and the subtree is not attributed to the parent
