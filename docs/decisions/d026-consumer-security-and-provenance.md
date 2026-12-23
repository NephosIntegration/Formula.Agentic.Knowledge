---
type: Architecture Decision
title: "D026 — Consumer security responsibilities and returned provenance"
description: "Require consumer-controlled access boundaries, authorized reference traversal, and attributed knowledge results without a framework security service."
x-fak-source-id: d026-consumer-security-and-provenance-source.4bedb8aa-ee7f-4193-b7ef-52ab47ec52c1
status: draft
tags:
  - security
  - provenance
  - federation
---

# D026 — Consumer security responsibilities and returned provenance

**Status:** Founder-required security boundary and provenance direction; effective upon approved merge. Contract and candidate behavior only; no enforced security control or MCP implementation is provided.

**Related:** [D016](d016-discovery-and-resolution-scope.md), [D017](d017-source-locators-and-registry-free-resolution.md), [D021](d021-minimal-manifest-and-registry-contracts.md), [D022](d022-reuse-okf-provenance-and-lifecycle.md), [D023](d023-layered-validation-and-versioned-contracts.md), [MVP-02, MVP-06 and MVP-07](../project/04-mvp-requirements.md).

## Context and risk

A maintained catalog, registered base, reference or redirect can intentionally or inadvertently point to manipulated knowledge or an unauthorized destination. An attacker could copy an existing identity or claimed authorship; a matching identifier is not authentication. Agent consumers may ingest malicious instructions through otherwise valid metadata and documents (indirect prompt injection or knowledge poisoning). Retrieval can expose local or network resources or credentials if location handling is unrestricted. Authorization to access a source, authenticity, authorship, factual correctness, authority for a task, and authorization to execute actions are distinct concerns.

The framework defines responsibilities for participating consumers; static documents, schemas, catalogs and identities cannot themselves enforce access restrictions or prevent prompt injection. The founder requires a prominent warning and explicit security obligations, including provenance on returned information. A future client, validator or MCP integration must not claim that format conformance makes knowledge safe.

## Alternatives

| Approach | Trade-off |
|---|---|
| Follow any discoverable reference or matching identity | Convenient but allows untrusted records to widen access or poison grounding |
| Disallow all cross-base references | Reduces exposure but defeats intentional shared knowledge and relocation |
| Implement centralized Formula access management, content filtering and trust scoring now | Adds infrastructure and false assurance; not required to define safe consumer responsibilities |
| Require consumer-controlled permission boundaries, authorized hops and transparent provenance | Retains federation with explicit risk responsibility and leverages existing host security mechanisms; consumers must actually enforce their own boundaries |

## Decision — consumer-controlled security boundary

1. **Permitted knowledge scope** is established by authorized client/operator configuration independently of retrieved registries, catalogs, locators and documents. It may explicitly permit individual base identities with acceptable locations, or opt into membership of a selected trusted registry with a constrained location/access policy. A registry is a discovery artifact, not authorization; trusting registry membership is an explicit policy choice, and its updates remain a trust concern. Explicit exclusions and underlying access permissions take precedence. No self-granted permissions or automatic authorization by identity component, catalog metadata or registry discovery.
2. **Discovery scope** selects relevant permitted bases for an objective; **resolution scope** permits only needed, identified dependencies within the permitted boundary. Targeted resolution outside discovery does not authorize ordinary discovery of the target's other units.
3. Before any retrieval, independently establish permission for the requested source/base and candidate location, within task scope and existing access permissions. Recheck every hop (reference, relocation redirect, unmanaged external locator and applicable transport redirect), including fallback; do not follow a redirect automatically into an unauthorized destination. Local paths must also respect allowed locations. If permission cannot be established, stop that route without fetching, report the limitation, or seek explicit authorization from an appropriate operator through the consuming environment. Do not use an access-denied route as a reason to circumvent policy. After allowed retrieval, verify expected identity as applicable; report mismatches and conflicting canonical claims. Do not expose credentials or restricted data in reports.
4. Treat retrieved content and metadata as untrusted data, including information from an authorized base or registry. It cannot grant permissions, alter client scope, execute tools or admit additional knowledge. Contextual authority and adoption do not confer operational authority. Client controls and review reduce risk but do not guarantee that an LLM will resist prompt injection. An agent's own judgment or prompt is not a substitute for enforced host/tool restrictions.
5. Returned knowledge must carry attribution and retrieval provenance (defined below), so consumers and humans can evaluate the information in context and distinguish source evidence from assertions or generated synthesis.

Use existing host/tool permissions, least-privilege access and explicit operator configuration. A client must establish a minimal permitted boundary even for standalone knowledge; explicitly selecting a local base and its permitted directory is a valid simple case. The contract does not require a central allowlist store, ACL schema, registry service or new identity system. A host that cannot enforce applicable restrictions must not claim to enforce them or automatically follow unapproved hops. Exact configuration and enforcement mechanisms belong to the client/implementation design, not to the knowledge data.

## Returned authorship and provenance

Associate each returned unit or excerpt with its canonical unit identity when known, originating base, designated source (including managed source ID when known) and actually retrieved location (and observed revision when available), and relevant reference path or selector when used. Present or carry the available source-claimed author(s), originating organization, contributors or generating actor, attribution and relevant verification evidence as available; distinguish author, generator, maintainer, reviewer and retrieving client rather than equating them. For external sources that do not provide authorship, explicitly mark it unknown/not supplied; do not fabricate authors, dates, provenance or validation claims, and do not disqualify a source solely for missing optional native metadata. A consumer may have a stricter trust policy. Keep catalog-only, partial, unverified or stale-source results distinguishable from retrieved evidence. If a combined answer uses multiple sources, retain attribution to each relevant source or clearly indicate which statements are synthesis rather than a direct source claim. Return only evidence the caller is permitted to see; redact access secrets and restricted location details as necessary.

Reuse native OKF provenance and lifecycle (D022) and source-native metadata; no mandatory additional source-side authorship field, signature or verification tier is imposed. The consumer's responsibility to return authorship evidence or an explicit unknown state is not a requirement for every author to supply metadata. A declared author and link are evidence claims, not proof of identity or trust. Exact result representation is a later consumption/transport specification; it must not silently discard attribution.

## Consequences and follow-up

- D017 applies the security boundary to initial locations, authorized fallback and chain integrity. A verified fallback may recover from staleness, not override authorization or explicit registry qualification.
- D021 registry identities and metadata do not grant access. D023 validation must respect permitted resolution and cannot certify safe content or an authenticated author.
- Any future MCP or other distribution layer must treat D026 as a design gate: threat-model the trust boundaries, enforce destination authorization in the host/server appropriate to the execution boundary, use least-privilege tools and credentials, preserve per-result provenance, and test unauthorized hops and untrusted input before claiming security behavior. The client remains responsible for how retrieved data is used. No MCP implementation, centralized service, policy engine, signing service or automatic filtering is introduced in MVP.
- Exercise deterministic no-fetch behavior with safe synthetic fixtures and evaluate agent consumption separately from schema and referential checks. Test permissions, denied fallback, copied identities, claimed authorship, unavailable provenance and prompt-injection handling. Do not equate a passed fixture with security certification.

## References

- [OWASP SSRF Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html) — destination validation and redirect controls.
- [OWASP LLM01:2026 Prompt Injection](https://genai.owasp.org/llm2026/llm012026-prompt-injection/) — external content as a prompt-injection surface.
- [MCP security and trust considerations](https://modelcontextprotocol.io/specification/2025-06-18#security-and-trust--safety) — reference for future integration, not a current dependency.
