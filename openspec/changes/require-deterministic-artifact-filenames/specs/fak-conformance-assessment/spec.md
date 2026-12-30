## ADDED Requirements

### Requirement: File-backed filename and placement evidence

A filename and placement assessment SHALL use representation evidence independently of envelope and projected schema checks. A reliably established missing, misnamed or misplaced required file SHALL fail the applicable check. Insufficient evidence SHALL leave it unverified. (D021, D023 and MVP-07)

#### Scenario: Separate filename evidence from schema projection

- **GIVEN** two files with identical valid manifest or registry frontmatter have different basenames
- **WHEN** the projected records and file-backed representations are assessed
- **THEN** the schema result is the same for both records
- **AND** only the artifact at the required location with the exact name can pass the filename check

#### Scenario: Host cannot establish exact filename

- **WHEN** a requested filename check cannot determine the actual spelling of the recorded file
- **THEN** it is reported as unverified, even if the host opens the path and structural checks pass independently
