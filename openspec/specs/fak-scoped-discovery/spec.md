# fak-scoped-discovery Specification

## Purpose

Defines discoverable catalog membership and scoped resolution across independently governed bases and registries.

## Requirements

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

### Requirement: Independent base membership

An assessor SHALL distinguish independent base memberships within the requested and authorized assessment. Physical nesting SHALL NOT by itself establish ownership, inheritance, registration or permission. Established independent artifacts SHALL NOT be attributed to another base by physical overlap. An uncertain boundary SHALL remain unverified where it affects the assessment. A supported explicit dependency retains its separate authorization and relationship checks.

#### Scenario: Independent base inside an overlapping directory hierarchy

- **WHEN** an established independent base's artifacts fall under directories used by the selected base
- **THEN** the selected base's assessment does not attribute those artifacts to its catalog or source membership

#### Scenario: Ambiguous nested boundary

- **WHEN** available evidence cannot establish the ownership of artifacts relevant to the selected assessment
- **THEN** neither parent ownership nor an independent exclusion is deemed established

### Requirement: Local locator anchors

Relative FAK catalog, source and direct base locators SHALL be interpreted from the declaring base manifest directory. Relative registry base locators SHALL be interpreted from the registry directory. The logical address SHALL NOT serve as a locator by itself. (D017, D021, D025 and MVP-01, MVP-02)

#### Scenario: Relocate an entry file within its catalog

- **WHEN** an entry with an unchanged relative source locator is moved into a catalog subdirectory
- **THEN** the source locator retains its manifest-relative anchor

### Requirement: Scoped filesystem discovery and lookup

File-backed traversal SHALL respect both the declared catalog root for discovery and independently authorized location boundaries for retrieval. For supported indirection, implementations SHALL verify its destination before traversal and detect cycles. Indirection support is optional. A destination that cannot be determined or safely accessed SHALL remain unverified without claiming complete discovery. (D017, D025, D026 and MVP-01, MVP-02, MVP-07)

#### Scenario: Apparent in-root path redirects beyond a boundary

- **WHEN** a catalog path appears local but a link or junction leads beyond the catalog root or permitted locations
- **THEN** the path spelling does not authorize descent, the destination is not retrieved as a catalog member, and any affected limits are disclosed

### Requirement: Targeted dependency resolution

Consumers adopting targeted dependency resolution SHALL distinguish it from ordinary discovery. They SHALL resolve supported, relevant identified dependencies outside discovery only within independently authorized scope and SHALL NOT expand ordinary discovery by resolving them. Standalone participation requires no cross-base resolution. (D016, D017, D026 and MVP-02, MVP-06)

#### Scenario: Resolve a permitted dependency outside discovery

- **WHEN** a selected unit requires an identified dependency in a base outside ordinary discovery and the necessary route is independently authorized
- **THEN** the consumer can resolve that dependency without searching or admitting unrelated units from that base

#### Scenario: Interpret a source locator using configured capabilities

- **WHEN** catalog guidance, descriptive attributes and an advertised vocabulary suggest how to interpret a source locator
- **THEN** the consumer can use those hints with an independently configured capability, and it discloses an unsupported or unresolved interpretation without attempting retrieval

### Requirement: Independently authorized retrieval

Consumers SHALL establish permitted scope independently of retrieved content and check authority before each traversal or retrieval hop. Indirection, a registry registration, a redirect or a copied identity SHALL NOT expand permission. (D016, D025, D026 and MVP-02, MVP-06, MVP-07)

#### Scenario: Denied hop causes no retrieval

- **WHEN** a discovered reference, redirect, filesystem indirection or alternate locator leads outside its authorized boundary
- **THEN** the consumer does not retrieve the destination or circumvent the denial through another route

### Requirement: Explicit registry-membership authorization

Consumers SHALL treat registry membership alone as discovery evidence. Authorization may depend on membership only when independently configured for a selected registry. That policy SHALL remain subject to location restrictions, existing permissions and explicit exclusions. (D016, D026 and MVP-02)

#### Scenario: Selected registry policy permits only allowed destinations

- **WHEN** an operator explicitly authorizes membership of a selected registry and two listed destinations differ in location permission
- **THEN** only the separately permitted destination may be retrieved, an excluded destination is not fetched, and without the configured policy neither listing grants access by itself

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

#### Scenario: Well-formed unsupported contract version

- **WHEN** a declaring document supplies a well-formed Semantic Versioning string that the assessor does not support
- **THEN** the assessor reports the unsupported version and leaves dependent checks unverified without treating the declaration as malformed

#### Scenario: Mixed contract versions

- **WHEN** two linked bases declare distinct versions that the consumer supports
- **THEN** the version difference alone causes no failure and the relationship is checked under the applicable contracts

### Requirement: Attributed contextual consumption

Consumers returning a unit or excerpt SHALL associate it, where known and permitted, with its canonical unit identity, originating base, designated source and managed source ID, retrieved location and observed revision, and relevant route or selector. Restricted details SHALL be withheld. No result serialization is prescribed. (D018, D019, D022, D026 and MVP-06)

#### Scenario: Trace an excerpt to the observed source

- **WHEN** an authorized reference and selector lead to an excerpt of a managed source with known unit and source identities, location and revision
- **THEN** the returned excerpt retains those details and its originating base and route or selector where relevant, without exposing restricted location details or credentials

### Requirement: Distinguish provenance and evidence claims

Consumers SHALL preserve available source-claimed authorship, organizational attribution, contributors or generating actor and verification evidence as applicable. They SHALL distinguish author, generator, maintainer, reviewer and retrieving client, indicate unknown authorship, and separate catalog guidance and synthesis from attributed source evidence. Unverified context SHALL be disclosed. (D019, D022, D026 and MVP-06)

#### Scenario: Preserve provenance in synthesis

- **WHEN** a response combines two sources with different authorship and verification evidence and includes collection guidance
- **THEN** source claims stay associated with their respective sources and the response distinguishes synthesis, guidance and observed verification from source authorship

#### Scenario: Unverified context and source attribution

- **WHEN** a permitted selection cannot be verified and its source has no known author
- **THEN** the response discloses both limitations and avoids attributing collection guidance to the source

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
