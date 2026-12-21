---
type: Architecture
title: Logical data model and naming conventions
description: Entity attributes, nested relationships, identity, source types and logical
  cardinalities.
x-fak-source-id: logical-data-model-source.37c1eb5e-a58e-4c9e-a8b5-671948925a05
status: draft
---

# Logical data model and naming conventions

**Status:** Founder-approved draft direction, pending branch review; not a released schema. The pilot uses `0.2-draft`, distinct from native OKF v0.3.

Read the [domain vocabulary](domain-vocabulary.md) first. [D027](decisions/d027-unit-source-identity-and-vocabulary.md) owns the rationale. [MVP-01–MVP-08](04-mvp-requirements.md) own observable acceptance behavior.

## Attribute naming

Use unqualified attributes within their owning entity (`id`, `title`, `type`). References must identify their relationship; prefer nested YAML over flat prefixed keys. E.g. `source.id`, `source.location`, `target.address`, `target.base.location`. A collection of base descriptors in `registry.bases` already establishes base context, so each descriptor retains `id` and `location`. No redundant self-ID, independent membership UUID, or implied foreign key. Native FAK attributes, including `contract_version`, need no prefix. Native OKF keys retain upstream names; FAK extensions to external representations use `x-fak-*` (D028).

## Conceptual relationships

```mermaid
erDiagram
    REGISTRY }o--o{ KNOWLEDGE_BASE : discovers
    KNOWLEDGE_BASE ||--|| CATALOG : owns
    CATALOG ||--o{ CATALOG_ENTRY : contains
    KNOWLEDGE_UNIT ||--o{ CATALOG_ENTRY : identified_by
    KNOWLEDGE_SOURCE o|--o{ CATALOG_ENTRY : designated_by_canonical
    CATALOG_ENTRY o|--o{ CATALOG_ENTRY : target_of
```

A canonical entry has exactly one source relationship; reference/redirect entries have exactly one target relationship and no source. A maintained knowledge unit has one designated canonical mapping across the intended federation; a partial or inaccessible validation scope may not contain it. It can have other entries across bases. A source can contain many independently cataloged units, including a whole-source unit and selections. Selection belongs to the relationship. No SQL schema, global resolver, required parent unit, or graph engine is implied.

## Catalog entry

| Attribute | Type | Canonical | Reference | Redirect |
|---|---|---|---|---|
| `id` | descriptor.UUID | Required | Required | Required |
| `type` | canonical/reference/redirect | Required | Required | Required |
| `title` | Nonempty text | Required | Required | Optional |
| `description` | Nonempty text | Required | Required | Optional |
| `source` | Mapping | Required | Forbidden | Forbidden |
| `target` | Mapping | Forbidden | Required | Required |
| `attributes` | Extensible mapping | Optional | Optional | Optional |

The entry's ID identifies the unit; reference and redirect reuse its UUID. This is required even for native sources: the cataloged unit needs stable identity independent of its locator so consumers can address it, share it, relocate it and detect conflicts. It is not a separately minted catalog-entry/membership UUID. Only the managed source relationship requires a source ID. Within a base the UUID must be unique across types. Descriptors are human-readable, not equality keys. Titles/descriptions are collection-facing discovery information; they do not substitute for source content.

### Source relationship

| Attribute | Type | Managed | Native |
|---|---|---|---|
| `source.type` | managed/native | Required | Required |
| `source.id` | descriptor.UUID | Required | Not required; omit in MVP |
| `source.location` | Nonempty locator text | Required | Required |
| `source.selection` | Nonempty human-readable text | Optional | Optional |

Managed identifies participation in Formula's identity convention, not physical locality. Native includes URLs, SharePoint, local files, books, databases or other provider-specific locators; no arbitrary Formula ID is imposed. The initial managed format is OKF. A permitted local relative location anchors at the declaring base manifest; remote/provider-native locator resolution is subject to consumer capability and authorization. Selection is omitted for a whole-source unit; for an intentionally selected portion specify its intended passage (heading, chapter, line range, fragment, etc.). No universal selector syntax or guaranteed interpreter. Do not treat selection text as commands.

For a managed document, `source.id` matches the document's `x-fak-source-id` by UUID, **not** the catalog entry's own ID. Different units can use the same source ID and locator with distinct selections. The draft retains explicit locators in each relationship rather than introducing a second source catalog. Maintainers update all known affected mappings on source moves; report conflicting identities or unresolved locators within inspected scope, not automatic repair. Same source UUID at different accessible locations is a reconciliation concern; no global uniqueness/deduplication service.

Example (actual dogfood catalog entries are linked below):

```yaml
id: progressive-extensibility.550e8400-e29b-41d4-a716-446655440001
type: canonical
title: Progressive Extensibility Principle
description: Balance immediate requirements with future extensibility.
source:
  type: managed
  id: foundations-source.550e8400-e29b-41d4-a716-446655440002
  location: docs/01-foundations.md
  selection: "Heading: PEP — Progressive Extensibility Principle"
attributes:
  classification: principle
```

### Target relationship

| Attribute | Type | Required |
|---|---|---|
| `target.address` | Qualified address under D014/D027 | Yes |
| `target.base` | Mapping | No |
| `target.base.location` | Nonempty locator text | If base mapping supplied |

Example:

```yaml
id: progressive-extensibility.550e8400-e29b-41d4-a716-446655440001
type: reference
title: Avoiding premature complexity
description: Guidance on incremental architectural growth.
target:
  address: base.architecture.550e8400-e29b-41d4-a716-446655440003/unit.progressive-extensibility.550e8400-e29b-41d4-a716-446655440001
  base:
    location: ../architecture/knowledge.yml
```

A redirect uses the same target shape, with optional title/description. Neither reference nor redirect retargets the selected content: resolve the already cataloged unit; create a distinct unit for a different selection. The target unit UUID must match at every hop. A redirect is not deprecation/supersession by a different unit. D017 and D026 govern lookup and permission before each access.

## Managed knowledge source

Use upstream OKF frontmatter and body. Formula adds only `x-fak-source-id` (descriptor.UUID, required for managed sources). OKF `type` classifies the document content and is distinct from `source.type`. Relevant native fields include `title`, `description`, `resource`, `tags`, `sources`, `generated`, `verified`, `status`, `superseded_by`, `stale_after`; their requiredness, structure and semantics remain owned by OKF, not duplicated here. Available authorship/provenance and revision evidence are preserved; unknown authorship is disclosed. Source location and selection are not document frontmatter fields.

A native source has no Formula-required internal attributes. Record the locator and optional selection; use available native provenance and identity evidence without inventing it.

## Manifest and registry

D021 retains their independent IDs and minimum responsibilities. Base manifest: `contract_version`, `id`, `title`, `description`, `catalog` (locator); optional home, vocabulary, feedback and descriptive metadata as shown below. Registry: `contract_version`, `id`, `title`, `bases` (collection); each base descriptor has `id`, `title`, `description`, `location`; optional collection metadata. The optional draft shapes exercised by the [project manifest](../knowledge.yml) and [registry example](../examples/feasibility/registry.yml) are:

| Attribute | Draft shape and meaning |
|---|---|
| `home.id` | Local catalog unit ID; resolves through its entry rather than a second source locator. |
| `vocabulary.id` | Local catalog unit ID for the advertised metadata vocabulary. |
| `feedback.location` | Existing feedback channel locator; not a grounding source. |
| `feedback.guidance` | Human/agent-readable submission guidance; no submission or execution permission. |
| `attribution.organization`, `attribution.maintainer` | Optional descriptive base maintainership; not source authorship or access control. |
| `attributes` | Optional extensible descriptive map on the base, registry and base descriptors. |

Home and vocabulary are optional relationships; if advertised, their explicit ID must resolve in the declaring catalog or the limitation is reported. The draft uses local catalog IDs for these examples; broader locator forms and precise production schemas remain OpenSpec work. Feedback is optional; a missing optional advertisement is not a failure, and a present advertisement never automatically submits or ingests a report.

## Deferred options

An inline source type could explicitly carry content distinct from discovery description; defer pending actual need. Separate source descriptors/indexes could normalize locator maintenance; no mandatory source catalog now. Also defer multi-source composition, generic provider adapters, governance engines and universal selector syntax. No migration service is required for this unreleased draft.

## Dogfood

Review [catalog](../catalog/), [foundations](01-foundations.md), [catalog-only external and reference examples](../examples/feasibility/catalog-only/catalog/), and [validation evidence](validation/manifest-dogfood.md).
