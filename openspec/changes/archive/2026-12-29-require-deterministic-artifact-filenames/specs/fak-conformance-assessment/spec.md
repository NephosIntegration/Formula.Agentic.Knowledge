## ADDED Requirements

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
