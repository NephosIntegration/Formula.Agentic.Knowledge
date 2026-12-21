---
type: Architecture Decision
title: "D021 — Minimal knowledge base manifest and optional registry contracts"
description: "Define minimal standalone base and optional registry responsibilities and fields."
x-formula-source-id: d021-minimal-manifest-and-registry-contracts-source.1b36ac02-1cf5-47a0-9426-da4ad707b036
status: draft
---

# D021 — Minimal knowledge base manifest and optional registry contracts

**Status:** Architectural minimum established under the founder's delegated direction; proposed for repository review and effective upon approved merge. The core and demonstrated optional fields follow the approved draft logical model, not a final production schema.

**Related:** [D005, D009](../02-discovery-and-decisions.md), [D013](d013-catalog-centered-knowledge-base.md), [D014](d014-document-owned-identity.md), [D017](d017-source-locators-and-registry-free-resolution.md), [D019](d019-catalog-discovery-and-provenance-ownership.md), [D020](d020-minimal-core-and-extensible-vocabulary.md), [MVP-01, MVP-02 and MVP-07](../04-mvp-requirements.md).

## Context and rationale

A standalone base has its own identity and discoverable catalog. A registry is optional and supports first-pass discovery of multiple independently maintained bases, not a central unit catalog. Use a common minimal identity and description convention to help humans and agents discover relevant collections. Avoid mandatory membership hierarchies, duplicated detailed metadata, or requirements for a running service.

## Decision

### Knowledge base manifest

| Responsibility | Required? | Purpose |
|---|---|---|
| Base identity | Yes | Stable descriptor.UUID identifier, independent of location, display title and registry membership |
| Human-readable title | Yes | Present the collection to humans and agents |
| Concise description | Yes | Explain the collection purpose/scope for discovery |
| Catalog locator/declaration | Yes | Identify its authoritative Formula catalog, including a catalog-only base |
| Home knowledge document reference | No | Optional OKF document describing the collection in more detail; cataloged if maintained as knowledge |
| Vocabulary advertisement | No | Locate optional local metadata vocabulary or explanatory document |
| Feedback advertisement | No | Describe an existing feedback mechanism and submission guidance |
| Ownership/attribution and extensible attributes | No | Descriptive local information without universal authorization or governance meaning |

The manifest need not include an OKF bundle, registry association, organizational hierarchy, user permissions, or rich policies. A manifest and catalog have different logical responsibilities; their physical separation or combination is not fixed by this decision.

### Optional registry

If a registry is established, it has an independent descriptor.UUID identity (required for the registry artifact, not required for an environment or base), a human-readable title, and a collection of base discovery entries. Its own description and extensible attributes are optional. An empty explicitly represented collection is permitted during setup. Registry identity is not a prefix of base or unit identity.

Each registry entry requires:

| Responsibility | Required? | Purpose |
|---|---|---|
| Referenced base identity | Yes | Reuse the base UUID from the manifest; no separate membership ID |
| Base title | Yes | Human-readable discovery projection |
| Concise base description | Yes | Preliminary relevance and scope selection without opening every manifest/catalog |
| Base location/access locator | Yes | Identify the target manifest using a supported locator |
| Grouping, tags and extensible attributes | No | Optional registry-specific discovery context; not governance or source truth |

Base UUIDs are unique within an individual registry's entries; the same base can be independently registered in different registries without changing its identity. An entry describes and locates a base, not its units. Registry title/description projections of base metadata may become stale; verify the requested base UUID on retrieval, do not silently accept another base, and surface observed stale hints. A registry must not be required to discover a standalone base or to resolve a cross-base reference that has usable direct context (D017).

### Illustrative shapes, not yet schema

Base manifest:

```yaml
contract_version: "0.2-draft"
id: general-principles.23b6bc6e-16fd-4d7c-8613-6b22372b6601
title: General Principles
description: Reusable principles for purposeful human and AI collaboration.
catalog: catalog/
# Optional: explicit relationships to local cataloged knowledge units
home:
  id: collection-home.550e8400-e29b-41d4-a716-446655440001
vocabulary:
  id: collection-vocabulary.550e8400-e29b-41d4-a716-446655440002
feedback:
  location: https://example.org/issues
  guidance: Describe the concern, evidence and limitations; do not include secrets.
attribution:
  organization: Example maintainer
attributes:
  purpose: project-knowledge
```

Registry:

```yaml
contract_version: "0.2-draft"
id: personal-knowledge.670e8400-e29b-41d4-a716-446655440000
title: Personal Knowledge
bases:
  - id: general-principles.23b6bc6e-16fd-4d7c-8613-6b22372b6601
    title: General Principles
    description: Reusable principles for purposeful human and AI collaboration.
    location: ../general-principles/knowledge.yml
```

The [logical data model](../logical-data-model.md#manifest-and-registry) describes the optional draft fields now exercised in the project manifest, with concrete unit IDs. MVP-01, MVP-07 and MVP-08 describe their acceptance boundaries. The minimal catalog-only example intentionally omits them.

## Registry and client permission boundary

Registry membership describes discovery, not permission. [D026](d026-consumer-security-and-provenance.md) permits a client to explicitly opt into registry-wide membership authorization subject to independently configured location restrictions and exclusions, or to authorize individual bases instead. Retrieved registrations cannot themselves expand client permissions; permission at each destination precedes retrieval. No registry ACL or authorization service is required by the manifest contract.

## Consequences and follow-up

These are semantic minimums for structural validation. The logical model establishes the draft names, shapes and version field; D017 establishes local anchors. Exact production constraints, locator normalization and compatibility policy remain contract specification work. Validate required fields, UUID identity and registry uniqueness; permit optional/unknown descriptive attributes. Rich registry hierarchies, registry chaining, mandatory object ownership/governance and automated synchronization are deferred. Test standalone discovery, registry entry relevance without retrieving all catalogs, base identity verification and duplicate registration. No machine-readable schema, validation runtime or registry service has been implemented.
