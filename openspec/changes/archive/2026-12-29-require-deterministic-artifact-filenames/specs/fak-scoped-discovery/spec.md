## MODIFIED Requirements

### Requirement: Recursive catalog participation

Discovery SHALL inspect the catalog root and ordinary subdirectories within authorized base membership. Require exact lowercase `.md` and top-level `x-fak-catalog-entry`. Exclude exact `index.md` and `log.md` basenames and dot-prefixed descendants. Exclude the base manifest and files with established registry roles and locations regardless of selection or marker. Basenames, indexes and physical containment alone establish no role or membership. (D021, D025, MVP-01, MVP-07)

#### Scenario: Nested entries and navigation

- **WHEN** the authorized catalog root and ordinary subdirectories contain marked entries, an unmarked concept, a dot-prefixed marked descendant, marked `index.md` and `log.md`, and a marked file with an uppercase extension
- **THEN** only the eligible marked entries with the exact lowercase `.md` suffix participate
- **AND** indexes and physical containment alone do not establish membership

#### Scenario: Redirect participates without current membership

- **WHEN** a marked redirect is discovered
- **THEN** it is available for integrity and former-address resolution without appearing as current membership

#### Scenario: Invalid or unreadable candidate

- **WHEN** a candidate has a reliably recognized but invalid record or cannot be inspected
- **THEN** report established violations and disclose missing evidence without inferring absence

#### Scenario: Distinguish artifact roles in a shared directory

- **GIVEN** the catalog overlaps the base manifest and a file whose registry role and location are already established within authorized scope
- **AND** both carry a catalog marker
- **WHEN** discovery assesses the catalog with registry validation requested and again without it
- **THEN** both files are excluded in each run using the established roles
- **AND** otherwise eligible ordinary entries at unrelated paths can use either basename
- **AND** discovery does not locate or retrieve another registry to apply the exclusion

## ADDED Requirements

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

A local manifest or registry file locator SHALL spell the required final component exactly. Verify the recorded entry at its required location. A supported same-directory link MAY lead to a differently named file after per-hop authorization. Validate the retrieved content for the expected role. Relative locators SHALL retain the base root or declared registry directory as their anchor. (D017, D021 and MVP-01, MVP-02)

#### Scenario: Local locator uses a case variant

- **WHEN** a local manifest or registry file locator uses the wrong final-component spelling
- **THEN** it is not accepted as the expected artifact even when the host resolves it case-insensitively

#### Scenario: Resolve an authorized manifest alias

- **GIVEN** exact root-level `knowledge.md` is an independently authorized link to same-directory `manifest.md`
- **WHEN** an implementation that supports the link retrieves content through the required entry
- **THEN** it checks the native OKF type, FAK marker and projected manifest schema
- **AND** relative catalog, source and direct base locators remain anchored at the base root
- **AND** supplying `manifest.md` directly does not satisfy the required entry name

#### Scenario: Resolve an authorized registry alias

- **GIVEN** exact `registry.md` at the declared registry location is an independently authorized link to same-directory `bases.md`
- **WHEN** an implementation that supports the link retrieves content through the required entry
- **THEN** it checks the native OKF type, FAK marker and projected registry schema
- **AND** relative base descriptors remain anchored at the declared registry directory
- **AND** supplying `bases.md` directly does not satisfy the required entry name
