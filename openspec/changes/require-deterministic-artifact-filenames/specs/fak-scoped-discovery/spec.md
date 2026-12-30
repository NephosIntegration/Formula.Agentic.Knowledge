## ADDED Requirements

### Requirement: Catalog eligibility for manifests and registries

The base manifest and any selected registry in catalog scope SHALL be ineligible as catalog entries. Their basenames SHALL NOT exclude unrelated paths from otherwise applicable discovery. (D021, D025 and MVP-01)

#### Scenario: Distinguish artifact roles in a shared directory

- **GIVEN** the catalog, base manifest and optional selected registry share a directory
- **WHEN** discovery assesses the declared catalog
- **THEN** it excludes those manifest and registry artifacts even if they carry a catalog marker
- **AND** a marked, otherwise eligible ordinary record at an unrelated path can use either basename

### Requirement: Filename evidence at file-backed boundaries

A filename probe relied on at a relevant permitted boundary SHALL use exact `knowledge.md` at that location. The name alone SHALL NOT establish membership, ownership or permission. Inconclusive evidence SHALL NOT establish absence. No recursive base discovery, registry lookup, network retrieval, child assessment or staging convention is required for boundary recognition. (D021, D025 and MVP-07)

#### Scenario: Recognize an independent file-backed child

- **GIVEN** a relevant permitted nested boundary has an exact `knowledge.md` whose identity is reliably established as distinct, together with sufficient evidence of independent membership
- **WHEN** assessing the parent
- **THEN** the child artifacts are not attributed to the parent
- **AND** child conformance and a registry lookup are unnecessary for that exclusion

#### Scenario: Inspect an ordinary directory

- **WHEN** a relevant authorized inspection reliably finds no exact `knowledge.md` in an ordinary directory that was not selected as a base root
- **THEN** the absence alone produces no missing-manifest finding and does not establish ownership

#### Scenario: Boundary evidence cannot be relied on

- **WHEN** relevant boundary evidence is unreadable, changes during inspection, is malformed or leaves identity or membership ambiguous
- **THEN** the evidence does not establish absence or independence
- **AND** affected membership and orphan findings are left unverified wherever the remaining evidence is insufficient, while independently established findings are preserved

### Requirement: Exact file names in local locators

A local file locator for a file-backed manifest or registry SHALL spell the required final component exactly and resolve to the expected file at its applicable location. A successful case-insensitive lookup alone SHALL NOT verify the recorded filename. (D017, D021 and MVP-01, MVP-02)

#### Scenario: Local locator uses a case variant

- **WHEN** a local manifest or registry file locator uses the wrong final-component spelling
- **THEN** it is not accepted as the expected artifact even when the host resolves it case-insensitively
