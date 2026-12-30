---
type: Reference
title: Adopting and composing FAK
description: Practical adoption patterns for standalone bases, communities and federated knowledge.
x-fak-source-id: adopting-and-composing-fak-source.e9ab7f6c-ddff-41b2-bb93-fd40b38d606d
status: draft
tags:
  - engineering
  - federation
  - governance
---

# Adopting and composing FAK

**FAK provides the building blocks. Communities decide how to assemble them.**

FAK gives independently maintained collections a common way to identify, describe and share knowledge. You decide what to maintain, who governs it, where it lives and which other collections to work with. This guide describes the established draft architecture. The project catalog and federation fixtures illustrate parts of it. See the [specification entry](catalog/specification.md) for the draft contract. A production validator is planned. For the hands-on path, start with the [quickstart](quickstart.md).

## The building blocks

| Building block | What you use it for |
|---|---|
| Base manifest | Identify and describe the knowledge base, declare its contract version and locate its catalog. You can also advertise optional context such as a home or metadata vocabulary. |
| Catalog and knowledge-unit identities | Choose the units you want people to discover. Stable identities let readers refer to those units as names and locations change. A unit can be a whole document or a selected passage. |
| Canonical, reference and redirect entries | A canonical entry designates the unit’s source. A reference includes an existing unit in another collection. A redirect keeps a former address usable after relocation. Reference and redirect entries preserve the unit’s identity. |
| Managed and unmanaged sources | A managed source participates in FAK source identity, independently of unit identity. An unmanaged source retains its existing representation and locator. It has no FAK source ID. Native identifiers and provenance may be available. |
| Optional attributes and metadata vocabulary | Add local discovery context. Advertise a vocabulary when readers would benefit from definitions or examples of how to interpret it. |
| Optional registry | Advertise bases for initial discovery. Each base continues to maintain its own manifest and catalog. |
| Consumer policies | Establish permitted scope independently, select relevant bases, and resolve references and sources within that scope. Check authorization before each retrieval hop and retain available provenance. |
| Optional tooling | Use validation or integration tooling as useful for your objectives. Automated checks can assess structural and relationship rules within scope. People and agents still assess relevance, meaning and evidence. |

See the [logical data model](https://github.com/NephosIntegration/Formula.Agentic.Knowledge/blob/main/docs/architecture/logical-data-model.md) for the draft artifacts and relationships, and the [architecture](https://github.com/NephosIntegration/Formula.Agentic.Knowledge/blob/main/docs/architecture/03-architecture.md) for discovery, resolution and policy boundaries.

The project’s [Versioned Knowledge Publication Pattern](https://github.com/NephosIntegration/Formula.Agentic.Knowledge/blob/main/docs/reference/metadata-vocabulary.md#versioned-knowledge-publication-pattern) is another example of composition. A stable index can point to the current revision while each historical revision remains independently retrievable.

## Six ways to compose a knowledge environment

### 1. Keep one standalone knowledge base

A maintenance team creates a manifest and a catalog of procedures and useful passages. It designates each unit’s source, which can be a managed document or an existing unmanaged manual. A reader starts from the base and follows a relevant catalog entry. A registry, shared vocabulary and service are all optional. The [adopter manifest](knowledge.md) and [catalog](catalog/index.md) show what picking up a base directly looks like.

### 2. Describe local metadata conventions

The team adds a local vocabulary explaining how it describes maturity, audience and available evidence. A reader can tell whether “reviewed” means a peer read a procedure or a team tested it in the field. The base and its tooling decide how to use those terms. Other bases need no corresponding fields, and labels alone confer no trust or authority. See the [adopter vocabulary](vocabulary.md) for a local offline-copy convention, the [project metadata vocabulary](https://github.com/NephosIntegration/Formula.Agentic.Knowledge/blob/main/docs/reference/metadata-vocabulary.md) for a working example and [D020](https://github.com/NephosIntegration/Formula.Agentic.Knowledge/blob/main/docs/decisions/d020-minimal-core-and-extensible-vocabulary.md) for the extension boundary.

### 3. Share vocabulary across a community

Several maintenance teams agree on terminology for maturity and evidence. Each base can include the shared vocabulary through an eligible catalog entry and advertise the unit through its manifest. The teams can interpret comparable metadata while retaining their own identities, resources, ownership and maintenance responsibilities. Another team can continue using a different vocabulary or omit the advertisement.

### 4. Use a registry with local admission criteria

If you adopt a file-backed Markdown registry, use exactly `registry.md` in its declared directory. It can sit beside a base’s `knowledge.md` or in a separate location. Registry maintainers may set their own criteria for which bases they list, including adoption of a shared metadata vocabulary. These choices belong to local governance and curation. FAK leaves the choice and enforcement of admission policy to the registry. Structural conformance checks do not enforce that policy. A base that does not meet a particular registry’s criteria remains eligible to participate independently in FAK. A consumer uses its own permission policy to decide whether to open a listed base or follow its references. See [D021](https://github.com/NephosIntegration/Formula.Agentic.Knowledge/blob/main/docs/decisions/d021-minimal-manifest-and-registry-contracts.md) and [D026](https://github.com/NephosIntegration/Formula.Agentic.Knowledge/blob/main/docs/decisions/d026-consumer-security-and-provenance.md).

### 5. Share knowledge across independent bases

An engineering base includes a supplier’s existing calibration unit through a reference. The supplier retains its canonical mapping and source. The engineering base can add collection-specific guidance while preserving the target unit’s identity and provenance. An optional registry can help a consumer find candidate bases. An independently authorized direct locator can also provide the necessary context. A relocation redirect can preserve an older route if the unit moves. The [federation fixtures](https://github.com/NephosIntegration/Formula.Agentic.Knowledge/blob/main/examples/feasibility/README.md) exercise these relationships using local copies.

### 6. Support an agent working across selected collections

An operations assistant could start with selected bases or a registry, use available vocabularies to narrow results, and resolve only the sources permitted for the user’s task. It could retain attribution and disclose gaps when sources are unavailable. An implementation might add semantic search, a vector database, an MCP integration or a website when those choices help. These are optional implementation possibilities. The project fixtures establish only the local behavior documented in their results.

Pick the smallest arrangement that serves the objective. A standalone base can stay standalone, adopt local conventions, or join one or more communities as the need arises. A community can share a vocabulary without running a registry. A consumer can use a registry without deploying search infrastructure. The [architectural scenario exercises](https://github.com/NephosIntegration/Formula.Agentic.Knowledge/blob/main/docs/validation/architectural-scenario-exercises.md) show how these choices were evaluated.
