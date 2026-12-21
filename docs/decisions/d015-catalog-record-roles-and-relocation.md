# D015 — Distinguish canonical records, membership references and relocation redirects

**Status:** Founder agreed to these record roles and declarative redirects for MVP; effective upon approved merge. Exact serialization and resolution contract remain open.

**Related:** [D004, D006, D011](../02-discovery-and-decisions.md), [D013](d013-catalog-centered-knowledge-base.md), [D014](d014-document-owned-identity.md), [MVP-04 and MVP-05](../04-mvp-requirements.md).

## Context and alternatives

A logical asset has an immutable UUID and may participate in multiple knowledge bases. Its canonical catalog record and physical representation may move independently. Updating every existing reference synchronously is not always practicable, especially when other bases are maintained independently.

| Alternative | Trade-off |
|---|---|
| Update all known references manually; no forwarding record | Simple but leaves stale external references unresolved and assumes all references are known |
| Use indistinguishable references and redirects | Common mechanics but obscures whether the old base still intentionally includes an asset |
| Distinguish canonical, membership-reference and relocation-redirect roles | Preserves the meaning of a collection and supports static forwarding from a former canonical address |
| Introduce a global identity resolver or migration service | May assist later at scale; unnecessary infrastructure and authority assumptions for MVP |

## Decision

A catalog supports three semantic record roles:

- **Canonical:** maintains the identity of a logical asset and locates its designated canonical representation. The representation may be embedded OKF or external native material. This record is the authoritative mapping, not a guarantee of factual truth.
- **Reference:** intentionally includes an already identified asset in a collection, directing consumers to its established canonical record. Participates in normal scoped discovery without duplicating the canonical content.
- **Redirect:** records the movement of a canonical catalog address to a new address for the *same* asset UUID, even when the old base no longer intends to include the asset. It preserves reference resolution and is excluded from ordinary membership discovery unless a separate membership is intentionally maintained.

These are semantic roles, not a committed field name, record schema or implementation class hierarchy. A catalog reference and redirect can share traversal mechanics without sharing membership semantics. A relocation redirect is distinct from deprecation or substantive supersession (which may involve a new asset identity); evaluate the OKF conventions separately for that lifecycle concern.

## Minimal relocation behavior

For a move within the same base, maintain the canonical record and update its source locator; the qualified address may remain unchanged. For a move of the canonical record between bases, preserve its UUID and relevant provenance in the destination. When practicable, the origin retains a declarative redirect to the new canonical address. Known references may be updated directly or continue resolving through the redirect; no automated migration is required. Do not turn the redirect into a second canonical copy.

The UUID identified by a reference or redirect must remain the same along resolution; detect conflicting claims, loops, or unresolved/mismatched targets and report failures or inability to verify. A redirect does not grant access or override scope constraints; [D016](d016-discovery-and-resolution-scope.md) defines the distinction between discovery scope and targeted dependency resolution. No guarantee of resolution is possible if the old catalog/base is unavailable, a redirect has been removed, or the destination cannot be reached. A stable UUID alone is not a locator. No central service, reverse-reference index, automatic repair, or redirect cleanup is required for MVP.

## Follow-up

Demonstrate a small manually maintained same-base move and cross-base relocation, including a stale reference reaching a valid redirect, a UUID mismatch, and a cycle. Define the minimal qualified-address resolution context, scope mechanics consistent with D016, redirect chain policy and behavior of ambiguous or missing targets before freezing the record schema. No implementation or successful resolution is claimed by this decision.
