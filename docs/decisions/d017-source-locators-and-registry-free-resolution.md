---
type: Architecture Decision
title: "D017 — Source locators and registry-free reference resolution"
description: "Use native source locators and optional direct base locations without requiring a registry."
x-formula-asset-id: d017-source-locators-and-registry-free-resolution.7487f794-1b20-4031-9e2e-df0f58bfd2a0
status: draft
---

# D017 — Source locators and registry-free reference resolution

**Status:** Founder agreed to optional direct locations and local/external source locator distinction; effective upon approved merge. Exact field shapes, supported locator forms, relative anchor and resolution precedence remain design/feasibility questions.

**Related:** [D009](../02-discovery-and-decisions.md), [D013](d013-catalog-centered-knowledge-base.md), [D014](d014-document-owned-identity.md), [D015](d015-catalog-record-roles-and-relocation.md), [D016](d016-discovery-and-resolution-scope.md), [MVP-01, MVP-02, MVP-04, MVP-07](../04-mvp-requirements.md).

## Context and alternatives

A qualified address identifies a base/catalog and logical asset, but does not establish where the base or underlying representation can be retrieved. Requiring a registry for all cross-base references would undermine standalone operation. Using only a location would conflate identity and placement. Embedding mandatory duplicate locators in all cross-base references risks unnecessary maintenance and stale copies.

## Decision

Support optional direct base location information for a qualified reference or redirect. A known base context, a registry entry, or a supplied direct location can provide the physical base/manifest locator; a registry is not required for federation. Verify the identity of the retrieved base against the requested base UUID, and the identity of the selected catalog record against the requested asset UUID; when an embedded OKF representation is accessible, compare its asset UUID too. A direct locator or registry hint is not an identity proof, an access grant, or permission to broaden discovery.

Keep two locator responsibilities distinct:

- **Base locator:** identifies how to access the base manifest and locate its catalog. A cross-base reference may include a direct location when the base is not otherwise known.
- **Source locator:** identifies the canonical representation from a canonical catalog record. Embedded material inside its base uses a portable relative path; an external representation uses the location relevant to that source (e.g., an external local path, Git-backed location or URL). No all-provider support or provider SDK is required for MVP.

A relative path must have a documented anchor to be deterministic. The current design candidate is the directory containing the referencing base manifest for base-relative locations; final path grammar, relative anchor conventions, supported Git/URL forms and revision selectors will be reviewed with fixtures. An embedded path must not silently traverse outside its intended base/bundle boundary; an intentionally external source is represented explicitly rather than masquerading as embedded knowledge.

Illustrative cross-base reference (field names are not yet schema):

```yaml
target: base.general-principles.23b6bc6e-16fd-4d7c-8613-6b22372b6601/asset.pep.550e8400-e29b-41d4-a716-446655440000
base_location: ../general-principles/knowledge.yml
```

The target identifies the desired asset and base. The optional direct location identifies the manifest's placement. A canonical record for embedded knowledge may carry a path such as `docs/principles/pep.md`; an external source might instead carry a URL or a supported local/Git locator. Source identity, logical asset identity, revision and locator remain separate.

## Boundary behavior and follow-up

When none of the permitted location sources can resolve the base, or its identity does not match, report failure or inability to verify rather than inventing a location or accepting a different base. Distinguish conflicting or stale hints from verified resolution. Decide deterministic precedence/fallback and chain handling using feasibility fixtures, respecting D016's discovery and resolution boundary and existing access permissions.

No centralized locator service, network-wide UUID discovery, automatic provider installation, or generalized adapter abstraction is required. Test registry-assisted and registry-free cross-base resolution, portable local paths, external sources, identity mismatches and inaccessible targets. These scenarios are specifications, not implementation evidence.
