---
type: Architecture Decision
title: "D021 — Minimal knowledge base manifest and optional registry contracts"
description: "Define minimal standalone base and optional registry responsibilities and fields."
x-fak-source-id: d021-minimal-manifest-and-registry-contracts-source.1b36ac02-1cf5-47a0-9426-da4ad707b036
status: draft
tags:
  - catalog
  - federation
  - metadata
---

# D021 — Minimal knowledge base manifest and optional registry contracts

**Status:** Architectural minimum established under the founder's delegated direction; proposed for repository review and effective upon approved merge. The core and demonstrated optional fields follow the approved draft logical model, not a final production schema.

**Related:** [D005, D009](02-discovery-and-decisions.md), [D013](d013-catalog-centered-knowledge-base.md), [D014](d014-document-owned-identity.md), [D017](d017-source-locators-and-registry-free-resolution.md), [D019](d019-catalog-discovery-and-provenance-ownership.md), [D020](d020-minimal-core-and-extensible-vocabulary.md), [MVP-01, MVP-02 and MVP-07](../project/04-mvp-requirements.md).

## Context and rationale

A standalone base has its own identity and discoverable catalog. A registry is optional and supports first-pass discovery of multiple independently maintained bases, not a central unit catalog. Use a common minimal identity and description convention to help humans and agents discover relevant collections. Avoid mandatory membership hierarchies, duplicated detailed metadata, or requirements for a running service.

## Decision

### Knowledge base manifest

| Responsibility | Required? | Purpose |
|---|---|---|
| Base identity | Yes | Stable descriptor.identity identifier, independent of location, display title and registry membership |
| Human-readable title | Yes | Present the collection to humans and agents |
| Concise description | Yes | Explain the collection purpose/scope for discovery |
| Catalog locator/declaration | Yes | Identify its authoritative Formula catalog, including a catalog-only base |
| Home knowledge document reference | No | Optional cataloged unit providing collection orientation through a managed or unmanaged source |
| Vocabulary advertisement | No | Locate optional local metadata vocabulary or explanatory document |
| Feedback advertisement | No | Locate an existing feedback mechanism with optional guidance or linked instructions |
| Descriptive attribution and extensible attributes | No | Descriptive local information without universal authorization or governance meaning |

The manifest need not include an OKF bundle, registry association, organizational hierarchy, user permissions, or rich policies. A manifest and catalog have different logical responsibilities; their physical separation or combination is not fixed by this decision.

### Home and vocabulary relationships

When advertised, `home.id` and `vocabulary.id` identify units in the declaring base's catalog. Canonical and membership reference entries are eligible, and relocation redirects are ineligible. Either managed or unmanaged sources can serve these roles. Assess local eligibility separately from target and source resolution. An absent match in a completely inspected catalog is a relationship violation. If inspection is incomplete and existence cannot be established, disclose that the local relationship is unverified. An inaccessible external target or source leaves remote verification unverified while independently established local eligibility still stands. Retrieval requires independent authorization at each hop under D026. See the [logical model](../architecture/logical-data-model.md#manifest-and-registry) and MVP-01.

### Optional registry

If a registry is established, it has an independent descriptor.identity (required for the registry artifact, not required for an environment or base), a human-readable title, and a collection of base discovery entries. Its own description and extensible attributes are optional. An empty explicitly represented collection is permitted during setup. Registry identity is not a prefix of base or unit identity.

Each registry entry requires:

| Responsibility | Required? | Purpose |
|---|---|---|
| Referenced base identity | Yes | Reuse the base identity from the manifest; no separate membership ID |
| Base title | Yes | Human-readable discovery projection |
| Concise base description | Yes | Preliminary relevance and scope selection without opening every manifest/catalog |
| Base location/access locator | Yes | Identify the target manifest using a supported locator |
| Grouping, tags and extensible attributes | No | Optional registry-specific discovery context; not governance or source truth |

Base identities are unique within an individual registry's entries; the same base can be independently registered in different registries without changing its identity. An entry describes and locates a base, not its units. Registry title/description projections of base metadata may become stale; verify the requested base identity on retrieval, do not silently accept another base, and surface observed stale hints. A registry must not be required to discover a standalone base or to resolve a cross-base reference that has usable direct context (D017).

### Initial file-backed representation

Use OKF Markdown for the manifest and optional registry. For this representation, [FAK Issue #20](https://github.com/NephosIntegration/Formula.Agentic.Knowledge/issues/20) proposes requiring the exact basenames at their designated locations under [FAK §§3.3–3.4](../../specification/versions/0.1.0-draft.1/SPEC.md#33-base-manifest). The base root supplies `knowledge.md` with `type: Knowledge Base` and `x-fak-knowledge-base`. An adopted registry uses `registry.md` with `type: Knowledge Base Registry` and `x-fak-registry` in its declared directory. These two files can share a directory. Other placements of registries remain a local choice. Deterministic discovery from a selected root avoids scanning arbitrary Markdown and avoids host-dependent case matching. The filename conveys no identity or authority.

The OKF title and description supply the document’s discovery fields. Put version, identity and FAK relationships in the extension. The body may orient a reader without replacing `home.id` or establishing catalog membership. See the [OpenSpec proposal](../../openspec/changes/require-deterministic-artifact-filenames/proposal.md) for acceptance scenarios and adoption status.

| Representation | Trade-off |
|---|---|
| Keep standalone YAML | Direct mapping for YAML consumers. Human context needs a separate artifact or an embedded text field. |
| Adopt OKF Markdown for both | Reuses the catalog’s frontmatter pattern and puts prose next to the contract. Readers must extract the frontmatter. Generic OKF scanners can surface administrative documents as concepts. |
| Maintain both forms | Supports existing YAML readers during transition, with duplicate mappings and the need for precedence rules. This draft has no demonstrated need for parallel forms. |

Moving from the earlier draft changes explicit manifest paths and requires coordinated updates to registry locators, direct reference hints, examples and fixture readers. IDs and locator anchors stay stable. OKF path conventions apply to native OKF fields. FAK extension fields follow [D017](d017-source-locators-and-registry-free-resolution.md). Neither manifest takes the place of an OKF bundle index. The presence of a registry does not trigger automatic discovery or enrollment.

The [project manifest](../../knowledge.md) and [project registry](../../registry.md) exercise actual adoption. The [experimental registry](../../examples/feasibility/registry.md) serves the separate federation exercise. See the [logical data model](../architecture/logical-data-model.md#manifest-and-registry) for field ownership and MVP-01, MVP-02, MVP-07 and MVP-08 for candidate acceptance behavior.

### Optional implementation notes

The manifest body may explain intended use, adopted practices, unsupported optional behavior, design rationale, known limitations or future plans. The contract supplies the requirements and the actual structures and relationships show declared adoption. Readers determine what they can use. Informative notes neither demonstrate conformance nor waive an applicable requirement. Treat machine-readable capability declarations as a future possibility requiring evidence of need. No additional manifest field, profile or negotiation mechanism is needed for these notes.

## Registry admission and client permission

A registry may apply local admission criteria, such as use of a shared vocabulary or a community convention. The registry maintainer is responsible for those criteria. A base can decline membership or leave and continue to participate independently in FAK. Membership leaves each base's resources, policies, versions and upgrade schedule under its own governance. A registry's admission criteria carry no authority outside that registry.

Registry membership describes discovery, not permission. [D026](d026-consumer-security-and-provenance.md) permits a client to explicitly opt into registry-wide membership authorization subject to independently configured location restrictions and exclusions, or to authorize individual bases instead. Retrieved registrations cannot themselves expand client permissions; permission at each destination precedes retrieval. No registry ACL or authorization service is required by the manifest contract.

## Consequences and follow-up

These are semantic minimums for structural validation. The logical model establishes the draft names, shapes and version field; D017 establishes local anchors. Exact production constraints, locator normalization and compatibility policy remain contract specification work. Validate required fields, identity and registry uniqueness; permit optional/unknown descriptive attributes. Rich registry hierarchies, registry chaining, mandatory object ownership/governance and automated synchronization are deferred. Test standalone discovery, registry entry relevance without retrieving all catalogs, base identity verification and duplicate registration. No machine-readable schema, validation runtime or registry service has been implemented.
