## MODIFIED Requirements

### Requirement: Standalone base manifest

A file-backed Markdown base SHALL supply its manifest through a directory entry named exactly `knowledge.md` at its base root. A base manifest SHALL declare its contract version, stable base identifier, discovery title and description, and catalog location. Registry membership, embedded sources, and optional advertisements SHALL NOT be required. (D013, D021, D023 and MVP-01)

#### Scenario: Minimal manifest

- **WHEN** a file-backed base supplies the required manifest fields in root-level `knowledge.md` and supplies its catalog
- **THEN** it can be assessed independently without a registry, embedded sources, home, vocabulary, feedback or attribution

#### Scenario: Selected root lacks its manifest

- **GIVEN** a selected file-backed base root can be inspected completely
- **WHEN** it has no directory entry named exactly `knowledge.md`, including when only `Knowledge.md` or `manifest.md` contains otherwise valid manifest metadata
- **THEN** the required manifest check fails and neither alternate name is accepted

## ADDED Requirements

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
