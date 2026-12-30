---
type: Architecture
title: Logical data model and naming conventions
description: Entity attributes, nested relationships, identity, source types and logical
  cardinalities.
x-fak-source-id: logical-data-model-source.37c1eb5e-a58e-4c9e-a8b5-671948925a05
status: draft
tags:
  - architecture
  - identity
  - metadata
---

# Logical data model and naming conventions

**Status:** Architectural model for FAK `0.1.0-draft.1`. The [specification draft](../../specification/versions/0.1.0-draft.1/SPEC.md) and [companion schemas](../../specification/versions/0.1.0-draft.1/schemas/README.md) contain the contract under review. OKF is versioned independently.

Read the [domain vocabulary](../reference/domain-vocabulary.md) first. [D027](../decisions/d027-unit-source-identity-and-vocabulary.md) owns the rationale. [MVP-01–MVP-08](../project/04-mvp-requirements.md) own observable acceptance behavior.

## Attribute naming

Use unqualified attributes within their owning entity (`id`, `title`, `type`). References must identify their relationship; prefer nested YAML over flat prefixed keys. E.g. `source.id`, `source.location`, `target.address`, `target.base.location`. A collection of base descriptors in `registry.bases` already establishes base context, so each descriptor retains `id` and `location`. No redundant self-ID, independent membership ID, or implied foreign key. Native FAK attributes, including `contract_version`, need no prefix. Native OKF keys retain upstream names; FAK extensions to external representations use `x-fak-*` (D028).

## Logical data and serialization

FAK contract data is JSON-compatible. The file-backed representation uses OKF Markdown with YAML 1.2 Core Schema frontmatter. Parse safely and establish data compatibility before applying JSON Schema structural checks. Referential checks and semantic evaluation have their own assessment scope. See [D023](../decisions/d023-layered-validation-and-versioned-contracts.md#safe-yaml-parsing) for key, tag, alias, numeric and resource-limit rules.

## Identity

All entity identifiers use D014’s `<descriptor>.<identity>` form. Split at the first period. The descriptor may change. The participant assigns the opaque identity text, which is stable and compared exactly. A qualified address encodes the identity component for transport while a bare identifier carries literal text. See [D014](../decisions/d014-document-owned-identity.md#qualified-addresses) for address encoding and entity-specific responsibilities.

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

[D025](../decisions/d025-file-backed-collective-catalog.md#catalog-discovery) defines recursive discovery in the declared catalog directory. The FAK marker establishes participation, subject to OKF reserved filenames and authorized boundaries. Directory placement has no logical meaning and does not change the manifest-relative anchor of FAK locators.

The table describes logical fields. In the [D025 file-backed examples](../decisions/d025-file-backed-collective-catalog.md), OKF `type: Catalog Entry` identifies the document. Its top-level `title` and `description` supply the discovery labels once. Read the remaining fields from `x-fak-catalog-entry`. Its `type` selects the entry role, while `source.type` on a canonical entry describes participation in FAK source identity. No extra entry ID or source identity is assigned to the document.

The optional Markdown body explains collection context or applicability. Neither content nor provenance passes from the entry to the source. Body text cannot change relationships or permissions. FAK locations remain manifest-relative where applicable.

| Attribute | Type | Canonical | Reference | Redirect |
|---|---|---|---|---|
| `id` | descriptor.identity | Required | Required | Required |
| `type` | canonical/reference/redirect | Required | Required | Required |
| `title` | Nonempty text | Required | Required | Optional |
| `description` | Nonempty text | Required | Required | Optional |
| `source` | Mapping | Required | Forbidden | Forbidden |
| `target` | Mapping | Forbidden | Required | Required |
| `attributes` | Extensible mapping | Optional | Optional | Optional |

The entry's ID identifies the unit; reference and redirect reuse its identity. This is required even for unmanaged sources: the cataloged unit needs stable identity independent of its locator so consumers can address it, share it, relocate it and detect conflicts. It is not a separately minted catalog-entry/membership ID. Only the managed source relationship requires a source ID. Within a base the unit identity component must be unique across types. Descriptors are human-readable, not equality keys. Titles/descriptions are collection-facing discovery information; they do not substitute for source content.

### Source relationship

| Attribute | Type | Managed | Unmanaged |
|---|---|---|---|
| `source.type` | managed/unmanaged | Required | Required |
| `source.id` | descriptor.identity | Required | Forbidden |
| `source.location` | Nonempty locator text | Required | Required |
| `source.selection` | Nonempty human-readable text | Optional | Optional |

Managed identifies participation in Formula's identity convention, not physical locality. Unmanaged sources may use URLs, SharePoint, local files, books, databases or other provider-specific locators; external identifiers such as ISBNs may appear in locators or descriptive metadata. The initial managed format is OKF. A permitted local relative location anchors at the declaring base manifest; remote/provider-native locator resolution is subject to consumer capability and authorization. Selection is omitted for a whole-source unit; for an intentionally selected portion specify its intended passage (heading, chapter, line range, fragment, etc.). No universal selector syntax or guaranteed interpreter. Do not treat selection text as commands. [Locator interpretation](../../specification/versions/0.1.0-draft.1/SPEC.md#interpreting-a-source-locator) can use existing descriptive catalog information and independently configured capabilities. Catalog hints convey no authorization.

The managed source identity must differ from the unit identity in that relationship, regardless of descriptor. Multiple units may designate the same source and selection, including the entire source. Location and selection never determine unit identity.

For a managed document, `source.id` matches the document's `x-fak-source-id` by identity component, **not** the catalog entry's own ID. Different units can use the same source ID and locator with distinct selections. The draft retains explicit locators in each relationship rather than introducing a second source catalog. Maintainers update all known affected mappings on source moves; report conflicting identities or unresolved locators within inspected scope, not automatic repair. Same source identity at different accessible locations is a reconciliation concern; no global uniqueness/deduplication service.

The [PEP entry](../../catalog/foundations/progressive-extensibility-principle.f4d3ca45-9c31-4669-a61e-966514b06856.md) illustrates a selected unit. Its `location` starts at the base manifest, even though this entry lives under `catalog/`.

```markdown
---
type: Catalog Entry
title: Progressive Extensibility Principle (PEP)
description: Balance immediate requirements with future extensibility.
x-fak-catalog-entry:
  id: progressive-extensibility-principle.f4d3ca45-9c31-4669-a61e-966514b06856
  type: canonical
  source:
    type: managed
    id: project-foundations-source.b012f22e-5a18-4c34-a70d-7345b5509c42
    location: docs/foundations/01-foundations.md
    selection: 'Heading: PEP — Progressive Extensibility Principle'
  attributes:
    classification: principle
---

# Context and applicability

When reviewing a proposed capability, identify the current need and the cost of deferral. Consult the selected passage before committing to new infrastructure.
```

### Target relationship

| Attribute | Type | Required |
|---|---|---|
| `target.address` | Qualified address under D014/D027 | Yes |
| `target.base` | Mapping | No |
| `target.base.location` | Nonempty locator text | If base mapping supplied |

See the [reference](../../examples/feasibility/catalog-only/catalog/human-first-source-documentation.1b681676-f4aa-43e3-a38a-fa041bbc4fcb.md) and [synthetic redirect](../../examples/feasibility/catalog-only/catalog/progressive-extensibility-principle.f4d3ca45-9c31-4669-a61e-966514b06856.md) in the catalog-only base. Both place `target` inside `x-fak-catalog-entry`. Their optional relative base hints start at that base’s manifest.

A redirect uses the same target shape, with optional title/description. Neither reference nor redirect retargets the selected content: resolve the already cataloged unit; create a distinct unit for a different selection. The target unit identity must match at every hop. If the valid address itself names a different identity than its entry, the local relationship fails without opening the destination. A redirect is not deprecation/supersession by a different unit. D017 and D026 govern lookup and permission before each access.

## Managed knowledge source

Use upstream OKF frontmatter and body. Formula adds only `x-fak-source-id` (descriptor.identity, required for managed sources). OKF `type` classifies the document content and is distinct from `source.type`. Relevant native fields include `title`, `description`, `resource`, `tags`, `sources`, `generated`, `verified`, `status`, `superseded_by`, `stale_after`; their requiredness, structure and semantics remain owned by OKF, not duplicated here. Available authorship/provenance and revision evidence are preserved; unknown authorship is disclosed. Source location and selection are not document frontmatter fields.

An unmanaged source has no Formula-required internal attributes. Record the locator and optional selection; use available native provenance and identity evidence without inventing it.

## Manifest and registry

D021 retains their independent IDs and minimum responsibilities. Base manifest: `contract_version`, `id`, `title`, `description`, `catalog` (locator); optional home, vocabulary, feedback and descriptive metadata as shown below. Registry: `contract_version`, `id`, `title`, `bases` (collection); each base descriptor has `id`, `title`, `description`, `location`; optional collection metadata. The file-backed [project manifest](../../knowledge.md) and [project registry](../../registry.md) use OKF Markdown. [FAK §§3.3–3.4](../../specification/versions/0.1.0-draft.1/SPEC.md#33-base-manifest) specify their exact file-backed names and placement separately from the logical fields. Top-level `title` and `description` carry the document labels. The `x-fak-knowledge-base` and `x-fak-registry` mappings carry the remaining FAK fields, including `contract_version` and `id`. Registry base descriptors retain their own discovery fields. Local relative locators retain the declaring manifest or registry document directory as anchor under [D017](../decisions/d017-source-locators-and-registry-free-resolution.md). Optional Markdown prose can provide orientation or describe implementation choices and limitations. Membership is determined through the catalog. See [D021](../decisions/d021-minimal-manifest-and-registry-contracts.md#optional-implementation-notes).

Optional draft fields include:

| Attribute | Draft shape and meaning |
|---|---|
| `home.id` | Local catalog unit ID; resolves through its entry rather than a second source locator. |
| `vocabulary.id` | Local catalog unit ID for the advertised metadata vocabulary. An eligible reference can point to a vocabulary shared with other bases. |
| `feedback.location` | Existing feedback channel locator, required when `feedback` is present. |
| `feedback.guidance` | Optional brief submission guidance. May coexist with `feedback.instructions`. |
| `feedback.instructions.id` | Optional local catalog unit ID for fuller instructions. Uses the same eligibility and scope rules as `home.id` and `vocabulary.id`. |
| `attribution.organization`, `attribution.maintainer` | Two independently optional descriptive text fields for base maintainership. Additional local roles may be documented through attributes and vocabulary. |
| `attributes` | Optional extensible descriptive map on the base, registry and base descriptors. |

Home, vocabulary and feedback instructions are optional relationships. Their IDs designate canonical or reference entries in the declaring catalog. Managed and unmanaged sources are eligible. A redirect is ineligible. Report a missing local entry if its absence is established in a complete inspection. If inspection is incomplete and no match is established, local relationship integrity remains unverified. An inaccessible external target or source leaves remote checks unverified while independently established local eligibility still stands. Each retrieval requires independent authorization. Base attribution supplies no verified source authorship, authority, trust, rights or access. The draft uses local catalog IDs for these examples; broader provider locator forms are outside the initial portable file-backed contract. Feedback is optional; a missing optional advertisement is not a failure, and a present advertisement never automatically submits or ingests a report.

## Deferred options

An inline source type could explicitly carry content distinct from discovery description; defer pending actual need. Separate source descriptors/indexes could normalize locator maintenance; no mandatory source catalog now. Also defer multi-source composition, generic provider adapters, governance engines and universal selector syntax. No migration service is required for this unreleased draft.

## Dogfood

Review [catalog](../../catalog/), [foundations](../foundations/01-foundations.md), [catalog-only external and reference examples](../../examples/feasibility/catalog-only/catalog/), and [validation evidence](../validation/manifest-dogfood.md).
