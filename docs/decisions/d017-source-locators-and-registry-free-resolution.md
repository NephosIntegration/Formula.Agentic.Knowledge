---
type: Architecture Decision
title: "D017 — Source locators and registry-free reference resolution"
description: "Use native source locators and optional direct base locations without requiring a registry."
x-fak-source-id: d017-source-locators-and-registry-free-resolution-source.0bfe22d6-a3de-4216-ad9f-3a7467eb0b63
status: draft
tags:
  - federation
  - catalog
  - okf
---

# D017 — Source locators and registry-free reference resolution

**Status:** Founder agreed to optional direct locations and local/external source locator distinction; effective upon approved merge. Founder-required security boundary recorded in D026; local anchors and resolution policy established for specification. D027 adopts nested source/target shapes. Supported locator forms and enforcement mechanisms remain design questions.

**Related:** [D009](02-discovery-and-decisions.md), [D013](d013-catalog-centered-knowledge-base.md), [D014](d014-document-owned-identity.md), [D015](d015-catalog-record-roles-and-relocation.md), [D016](d016-discovery-and-resolution-scope.md), [MVP-01, MVP-02, MVP-04, MVP-07](../project/04-mvp-requirements.md).

## Context and alternatives

A qualified address identifies a base/catalog and logical unit, but does not establish where the base or underlying representation can be retrieved. Requiring a registry for all cross-base references would undermine standalone operation. Using only a location would conflate identity and placement. Embedding mandatory duplicate locators in all cross-base references risks unnecessary maintenance and stale copies.

## Decision

Support optional direct base location information for a qualified reference or redirect. A known base context, a registry entry, or a supplied direct location can provide the physical base/manifest locator; a registry is not required for federation. Verify the identity of the retrieved base against the requested base identity, and the identity of the selected catalog record against the requested unit identity; when a managed OKF source is accessible, compare its `x-fak-source-id` identity to the explicit `source.id` identity, not to the requested unit identity (D014/D027). An unmanaged source relationship prohibits `source.id`. A direct locator or registry hint is not an identity proof, an access grant, or permission to broaden discovery.

Keep two locator responsibilities distinct:

- **Base locator:** identifies how to access the base manifest and locate its catalog. A cross-base reference may include a direct location when the base is not otherwise known.
- **Source locator:** identifies the canonical representation from a canonical catalog record. Embedded material inside its base uses a portable relative path; an external representation uses the location relevant to that source (e.g., an external local path, Git-backed location or URL). No all-provider support or provider SDK is required for MVP.

A relative path must have a documented anchor to be deterministic. The local-first anchors are defined below; final path grammar, supported Git/URL forms and revision selectors remain for specification and testing. An embedded path must not silently traverse outside its intended base/bundle boundary; an intentionally external location must be distinguishable by the locator and permitted context. Managed/unmanaged source type describes identity participation, not locality (D027).

Illustrative fragment inside `x-fak-catalog-entry` using the adopted draft field names (not a production schema):

```yaml
target:
  address: base.general-principles.23b6bc6e-16fd-4d7c-8613-6b22372b6601/unit.pep.550e8400-e29b-41d4-a716-446655440000
  base:
    location: ../general-principles/knowledge.md
```

The target identifies the desired unit and base. The optional direct location identifies the manifest's placement. A local file locator to a manifest or registry uses the exact final component specified by [FAK §§3.3–3.4 and 5.2](../../specification/versions/0.1.0-draft.1/SPEC.md#52-local-relative-locator-rules). A canonical record for embedded knowledge may carry a path such as `docs/principles/pep.md`; an external source might instead carry a URL or a supported local/Git locator. Source identity, logical unit identity, revision and locator remain separate.

## Resolution policy and security boundary

Prefer an already established permitted base context, then the applicable selected registry entry, then an independently permitted direct hint. A base-qualified address may recover from a stale/unavailable registry route through a direct locator only when permitted under [D026](d026-consumer-security-and-provenance.md): authorize the base and destination before retrieval, verify the expected identities afterward, and report the stale route and fallback. Denial or explicit exclusion is not staleness and must not be circumvented. A registry-qualified address respects the specified registry; do not silently substitute another or claim registry verification without that registry. Report demonstrably conflicting usable mappings or competing canonical claims rather than invent authority. Follow reference and redirect chains only for the same unit identity; track visited base/unit identity pairs and report cycles. No arbitrary locator probing or discovery expansion.

For local files, relative source and direct base locations are anchored at the referencing base manifest directory; registry entry locations at the registry document directory. Embedded paths stay within their intended base/bundle; explicitly external locations require separate permitted access. The anchors follow the pilot convention; exact path normalization, transport forms and supported locator grammar remain OpenSpec design topics. Actual authorization for every local or remote hop is the consuming implementation's responsibility; copied identities, hints and source authorship do not authenticate the destination.

## Boundary behavior and follow-up

When none of the permitted location sources can resolve the base, or its identity does not match, report failure or inability to verify rather than inventing a location or accepting a different base. Distinguish conflicting or stale hints from verified resolution. Exercise the agreed precedence, authorized fallback and chain handling using safe feasibility fixtures, respecting D016's scope boundary and D026's independently authorized access.

No centralized locator service, network-wide identity discovery, automatic provider installation, or generalized adapter abstraction is required. Test registry-assisted and registry-free cross-base resolution, portable local paths, external sources, identity mismatches and inaccessible targets. These scenarios are specifications, not implementation evidence.
