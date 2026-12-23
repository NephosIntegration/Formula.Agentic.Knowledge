---
type: Reference
title: Project knowledge metadata vocabulary
description: Optional project-specific descriptive metadata meanings and examples.
x-fak-source-id: metadata-vocabulary-source.a4dcb0cd-fb2b-4495-9cf7-0cb48b6ece7b
status: draft
tags:
  - metadata
  - catalog
  - versioning
---

# Project knowledge metadata vocabulary

This is the local metadata vocabulary advertised by the project base. It is distinct from the [framework domain vocabulary](domain-vocabulary.md), which defines the framework's entities and terms.

| Attribute | Meaning | Examples |
|---|---|---|
| `classification` | Collection-facing category of the knowledge unit. | `principle`, `reference`, `standard`, `decision` |
| `domain` | Broad topic relevant to scoped discovery. | `formula-knowledge`, `architecture`, `engineering` |
| `purpose` | Descriptive purpose of a base or registry entry. | `project-knowledge`, `feasibility` |

These examples are recommendations, not closed enumerations or required attributes. Only the applicable universal structural contract is deterministic. Unfamiliar domain keys within the designated `attributes` extension area are permitted (D030); do not assume their meaning or authority. A local classification does not authenticate knowledge, establish source authorship, expand access, or override source lifecycle and provenance.

For applied examples, browse the [foundations catalog](../../catalog/foundations/index.md) and the [project catalog](../../catalog/project/index.md). Metadata is maintained for focused discovery.

## Native OKF tags and topical discovery

Use a top-level YAML sequence of native OKF tags. Prefer short lowercase kebab-case terms and select the few that make a unit or source useful for a particular search. Use the same term for the same topic, and qualify a term only when it helps readers distinguish genuinely different subjects. Tag selected units according to their purpose, even when they share a managed source. The [authoring standard](../engineering/knowledge-organization-and-authoring.md) describes how tags complement directory navigation and native type.

| Topic | Useful search tags and meaning |
|---|---|
| Design | `architectural-principles` for foundational reasoning, `architecture` for structure and boundaries, and `extensibility` for deliberate variation or deferred capability. |
| Knowledge organization | `catalog` for collection and discovery, `identity` for identification and continuity, and `metadata` for descriptive meaning. |
| Cooperation | `federation` for cross-base relationships, `governance` for local responsibilities and policy, `security` for access and safe execution boundaries, and `provenance` for origin and evidence. |
| Standards and evidence | `okf` for the upstream representation, `versioning` for contract or knowledge revisions, and `validation` for conformance, evaluation and assessment. |
| Project work | `engineering` for maintenance practices, `agentic-engineering` for human and agent collaboration, and `mvp` for the initial implementation scope and candidate requirements. |

These are local authoring terms for an open topical vocabulary. Native OKF type identifies the kind of concept. FAK entry roles determine relationship semantics, while local `classification` and `domain` attributes carry specific collection meanings. A tag never establishes lifecycle state, source authority or retrieval permission.

## Versioned Knowledge Publication Pattern

This pattern uses ordinary catalog entries and local `attributes` to make independently retrievable versions discoverable. It applies to this project’s specification series. These attributes are descriptive navigation relationships, outside the universal FAK core. Their `id` values are knowledge-unit identifiers using the existing descriptor-and-identity form. They refer to local catalog units in this project. They convey no permission, trust or automatic resolution obligation.

| Attribute | Value and applicability | Maintenance responsibility and example |
|---|---|---|
| `specification_version` | Exact SemVer string for the specification content represented by a complete revision or selected section. | Set on the revision entries when they are created. For example, `0.1.0-draft.1`. This describes the content. The declaring base manifest’s core `contract_version` governs the knowledge base itself. |
| `version_series.id` | Identifier of the stable release-index unit. Use it on complete revisions and selected units for that series. | Set when registering a revision or section. Keep it directed at the same release index as the series grows. See the example below. |
| `previous_version.id` | Identifier of the preceding published complete revision, when one exists. Use on a whole-revision entry. | Set when registering a successor if it has a published predecessor. Omit for the first revision. Omit from selected sections, which get their context from their own version and series. |
| `current_version.id` | Identifier of the complete revision currently designated by this release index. | The series maintainer updates this relationship on the index as the designation changes. It points to the current development draft in this checkout. The index and changelog identify publication status. |

### Current catalog example

The following frontmatter shows the maintained release index, the complete draft and a selected section. The actual entries are linked for comparison.

#### Release index

[Catalog entry](../../catalog/specification/fak-specification-release-index.8699079e-b7d8-4282-ad5f-11c5280c5352.md)

```yaml
---
type: Catalog Entry
title: FAK Specification Release Index
description: Navigation and current revision designation for the Formula for Agentic
  Knowledge Specification.
tags:
  - versioning
  - catalog
  - architecture
x-fak-catalog-entry:
  id: fak-specification-release-index.8699079e-b7d8-4282-ad5f-11c5280c5352
  type: canonical
  source:
    type: managed
    id: fak-specification-release-index-source.16c8458d-1c36-4feb-85a1-727caf24c51c
    location: specification/README.md
  attributes:
    classification: reference
    domain: formula-knowledge
    current_version:
      id: fak-specification.3ea15a9e-41ba-4e1d-a33e-55f04d834377
---
```

#### Complete revision

[Catalog entry](../../catalog/specification/fak-specification.3ea15a9e-41ba-4e1d-a33e-55f04d834377.md)

```yaml
---
type: Catalog Entry
title: Formula for Agentic Knowledge Specification
description: Normative FAK contract for portable artifacts, knowledge identity, discovery
  and conformance.
tags:
  - architecture
  - validation
  - versioning
x-fak-catalog-entry:
  id: fak-specification.3ea15a9e-41ba-4e1d-a33e-55f04d834377
  type: canonical
  source:
    type: managed
    id: fak-specification-source.54391439-55da-422f-9a9d-ab0c1403003e
    location: specification/versions/0.1.0-draft.1/SPEC.md
  attributes:
    classification: reference
    domain: formula-knowledge
    specification_version: 0.1.0-draft.1
    version_series:
      id: fak-specification-release-index.8699079e-b7d8-4282-ad5f-11c5280c5352
---
```

#### Selected section

[Catalog entry](../../catalog/specification/fak-identity-and-addresses.3207072d-c6ee-4aac-a335-ed1601bfa9c7.md)

```yaml
---
type: Catalog Entry
title: FAK identity and address rules
description: Review opaque identity comparison and decoding before interpreting catalog
  routes.
tags:
  - identity
  - federation
  - architecture
x-fak-catalog-entry:
  id: fak-identity-and-addresses.3207072d-c6ee-4aac-a335-ed1601bfa9c7
  type: canonical
  source:
    type: managed
    id: fak-specification-source.54391439-55da-422f-9a9d-ab0c1403003e
    location: specification/versions/0.1.0-draft.1/SPEC.md
    selection: 'Heading: 4. Identity and qualified addresses'
  attributes:
    classification: reference
    domain: formula-knowledge
    specification_version: 0.1.0-draft.1
    version_series:
      id: fak-specification-release-index.8699079e-b7d8-4282-ad5f-11c5280c5352
---
```


```mermaid
flowchart LR
    I["Release index (maintained)"]
    R["Complete draft 0.1.0-draft.1"]
    S["Selected identity section"]
    V["SPEC.md (shared managed source)"]
    I -->|current_version.id| R
    R -->|version_series.id| I
    S -->|version_series.id| I
    R -->|whole source| V
    S -->|source.selection| V
```

### Publish a successor

The following hypothetical sequence assumes a published predecessor exists. The current review draft has no published predecessor and carries no `previous_version`.

1. Add the successor in its own version directory with its specification, schemas and version-specific evidence. Make the exact example corpus retrievable from that directory and preserve it in the tagged snapshot. Give the successor source and cataloged units fresh identities. Use `version_series.id` to point to the existing index, and `previous_version.id` on the complete revision to point to the predecessor.
2. Update `current_version.id` on the stable index entry and update human navigation and the cumulative changelog in the same reviewed change. Publish the coherent revision and its evidence after the applicable gates. Record the repository tag and GitHub release for the snapshot.
3. Leave published predecessor artifacts and catalog entries unchanged. Keep earlier versions independently addressable so a reader can retrieve the contract that governs its artifacts.

```mermaid
flowchart LR
    I["Same stable release index"]
    N["New revision and new identities"]
    P["Predecessor kept intact"]
    I -->|current_version.id updated| N
    N -->|version_series.id| I
    N -->|previous_version.id| P
    P -->|existing version_series.id| I
```

For example, if the current draft had first been formally published and the maintainer then prepared a successor, the successor’s whole-unit attributes could include the following. No such relationship is present in the current catalog.

```yaml
previous_version:
  id: fak-specification.3ea15a9e-41ba-4e1d-a33e-55f04d834377
```

The index owns the mutable designation under KNP. Revision records do not carry duplicated “current” flags or need to be rewritten when another revision takes its place. Moving an existing revision preserves its source and unit identities. Publishing a successor creates a different unit and is not a relocation redirect. Multiple successors could point to the same predecessor. Maintenance branches, release channels and multiple supported versions are possible future uses. They introduce no additional fields or branching machinery here.

OKF provenance and lifecycle metadata keep their native meanings. The index designation and predecessor link describe navigation and succession. They do not duplicate OKF `status` or `superseded_by`. Designating a successor does not by itself deprecate or withdraw any earlier version. Use native lifecycle metadata only when it accurately describes the source. See [D022](../decisions/d022-reuse-okf-provenance-and-lifecycle.md) and [D028](../decisions/d028-fak-specification-and-versioning.md).
