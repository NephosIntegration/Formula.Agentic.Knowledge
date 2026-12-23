---
type: Architecture Decision
title: "D015 — Distinguish canonical records, membership references and relocation redirects"
description: "Distinguish canonical, reference and redirect roles, with per-base identity uniqueness and relocation behavior."
x-fak-source-id: d015-catalog-record-roles-and-relocation-source.e809e582-ce8f-41d5-9dca-af81078ac6f2
status: draft
tags:
  - catalog
  - identity
  - federation
---

# D015 — Distinguish canonical records, membership references and relocation redirects

**Status:** Founder agreed to these record roles, declarative redirects and per-base unit identity uniqueness for MVP; effective upon approved merge. D027 establishes the nested draft shape; production resolution contract remains open.

**Related:** [D004, D006, D011](02-discovery-and-decisions.md), [D013](d013-catalog-centered-knowledge-base.md), [D014](d014-document-owned-identity.md), [MVP-04, MVP-05 and MVP-07](../project/04-mvp-requirements.md).

## Context and alternatives

A logical unit has an immutable identity and may participate in multiple knowledge bases. Its canonical catalog record and physical representation may move independently. Updating every existing reference synchronously is not always practicable, especially when other bases are maintained independently.

| Alternative | Trade-off |
|---|---|
| Update all known references manually; no forwarding record | Simple but leaves stale external references unresolved and assumes all references are known |
| Use indistinguishable references and redirects | Common mechanics but obscures whether the old base still intentionally includes a unit |
| Distinguish canonical, membership-reference and relocation-redirect roles | Preserves the meaning of a collection and supports static forwarding from a former canonical address |
| Permit multiple record roles for one unit identity within a base | Requires additional record identity, role-qualified addressing or precedence; makes existing base/unit addresses ambiguous |
| Introduce a global identity resolver or migration service | May assist later at scale; unnecessary infrastructure and authority assumptions for MVP |

## Decision

A catalog supports three semantic record roles:

- **Canonical:** maintains the identity of a logical unit and locates its designated canonical representation. The representation may be embedded OKF or external material in its native representation. This record is the authoritative mapping, not a guarantee of factual truth.
- **Reference:** intentionally includes an already identified unit in a collection, directing consumers to its established canonical record. Participates in normal scoped discovery without duplicating the canonical content.
- **Redirect:** records the movement of a canonical catalog address to a new address for the *same* unit identity, even when the old base no longer intends to include the unit. It preserves reference resolution and is excluded from ordinary membership discovery.

D027 serializes these roles as catalog entry `type` and defines explicit source/target relationships; no implementation class hierarchy is implied. A catalog reference and redirect can share traversal mechanics without sharing membership semantics. A relocation redirect is distinct from deprecation or substantive supersession (which may involve a new unit identity); evaluate the OKF conventions separately for that lifecycle concern.

## One record per base and unit identity

A knowledge base may contain at most one catalog record for a given unit identity, regardless of role, human-readable descriptor, filename or storage representation. The pair of base identity and unit identity uniquely identifies that base's record. A record has exactly one of the three roles. The same unit identity may occur in several distinct bases, with one designated canonical record and any number of references or legitimate relocation redirects. This is not a restriction on multi-base membership.

**Consequences:** A base-qualified address needs no additional record ID or role segment; a change of record role does not change its identity. A redirect and reference must never coexist for the same identity in one base. A redirect preserves the old route without membership; a reference preserves that route while intentionally retaining membership. A retained reference uses the reference role's required discovery fields and may carry legitimate collection metadata, without duplicating canonical content or claiming source authority. A redirect is not discovered as current membership. Consumers must not choose between conflicting records based on filenames, descriptors, role or ordering. Validation reports any duplicate unit identity in an inspected base, independently of checks for competing canonical claims across inspected bases. No global resolver or new governance requirement is introduced.

## Minimal relocation behavior

For a source move, preserve its source identity and update all known affected canonical entries’ `source.location` values; each unit retains its identity and qualified address if its catalog entry stays in the same base. When solely moving a catalog entry, the independently stored source need not move. For a move of the canonical record between bases, preserve its identity and relevant provenance in the destination. When practicable, replace the old canonical record in the origin with a declarative redirect to the new canonical address if the origin no longer includes the unit, or with a membership reference to that address if the origin intentionally retains it. Never retain both roles or a second canonical copy. Known references may be updated directly or continue resolving through the replacement record; no automated migration is required.

The identity identified by a reference or redirect must remain the same along resolution; detect conflicting claims, loops, or unresolved/mismatched targets and report failures or inability to verify. A redirect does not grant access or override scope constraints; [D016](d016-discovery-and-resolution-scope.md) defines the distinction between discovery scope and targeted dependency resolution. No guarantee of resolution is possible if the old catalog/base is unavailable, a redirect has been removed, or the destination cannot be reached. A stable identity alone is not a locator. No central service, reverse-reference index, automatic repair, or redirect cleanup is required for MVP.

## Manual reference maintenance procedure

For an authorized move, use the following human-maintained procedure; no migration service is assumed.

1. Inventory the affected unit IDs, source IDs (where managed), selections, current locations/addresses, and known references, including optional manifest home/vocabulary relationships. Establish the permitted scope and preserve relevant provenance.
2. Move the source, catalog entry or both as intended. Preserve identities for unchanged logical units and managed sources. For a shared source move, update all known affected source locations; for a catalog move, re-anchor relative source or target locations to the new declaring manifest. Maintain applicable native OKF indexes and links.
3. If the canonical entry changes bases, replace the former canonical entry with a same-unit redirect or a membership reference according to whether the origin still includes that unit. Update known references directly where appropriate. Do not retain competing canonical entries.
4. Validate the affected bases and known accessible references, including identity, source mappings, paths, selection context where interpretable, uniqueness and cycles. Record unavailable or out-of-scope references as unverified rather than promising global repair. Review changes together and preserve the prior state in version control until authorized adoption.

The scratch [federation fixtures](../validation/manifest-dogfood.md) demonstrate several of these steps. They do not automatically move real repositories, repair native links, or audit all possible referencing bases.

## Follow-up

The [federation pilot](../validation/federation-pilot.md) exercised cross-base relocation, old-address resolution using either replacement role, identity mismatch, cycles and duplicate-record ambiguity. The founder accepted the one-record-per-base clarification after reviewing this evidence. The later [manifest dogfood](../validation/manifest-dogfood.md) also exercised a shared-source move and a persistent synthetic redirect. D016, D017 and D026 specify the architectural resolution/scope boundaries; production conformance and broader resolution behavior remain to be specified and tested. The pilot is evidence for the exercised fixtures, not a production implementation or general conformance claim.
