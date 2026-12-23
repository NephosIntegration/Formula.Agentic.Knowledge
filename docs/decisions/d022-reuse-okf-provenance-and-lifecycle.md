---
type: Architecture Decision
title: "D022 — Reuse OKF provenance and lifecycle; defer additional policy machinery"
description: "Reuse native OKF provenance and lifecycle semantics and defer richer governance machinery."
x-fak-source-id: d022-reuse-okf-provenance-and-lifecycle-source.51e57884-9456-4fd3-b096-019707cbf634
status: draft
tags:
  - okf
  - provenance
  - versioning
---

# D022 — Reuse OKF provenance and lifecycle; defer additional policy machinery

**Status:** Current architectural direction under the founder's PEP guidance and delegated design authority; proposed for repository review. Upstream conformance, exact optional catalog evidence field shapes and implementation remain to be exercised.

**Related:** [D007, D008](02-discovery-and-decisions.md), [D012](d012-okf-adoption.md), [D015](d015-catalog-record-roles-and-relocation.md), [D019](d019-catalog-discovery-and-provenance-ownership.md), [D020](d020-minimal-core-and-extensible-vocabulary.md), [MVP-03, MVP-05, MVP-06 and MVP-07](../project/04-mvp-requirements.md).

## Fit-gap review

OKF v0.3 already addresses several document-level needs. Reuse upstream semantics and suitable tooling, without adding parallel Formula-specific mandatory provenance fields:

| Concern | Existing OKF capability | Formula MVP direction |
|---|---|---|
| Origin and derivation | Source entries, source attribution/credibility signals, links and claim-specific footnote references (§5.1, §6) | Preserve and interpret available evidence; no mandatory provenance graph |
| Creation/change and review | `generated` and `verified` (§5.2–5.3) | Distinguish authoring/change from actual verification, use upstream semantics for current review signals; no invented review events or custom trust scoring |
| Status and replacement | `status`, `superseded_by` (§5.4) | Respect native lifecycle, do not confuse replacement with relocation or catalog adoption |
| Freshness | `stale_after` (§5.5) | Respect recorded freshness signals when present; absence is not proof of currency, stale is a prompt to recheck rather than proof of falsehood |
| Detailed derivation, source drift, typed relationships | Limited/deferred in v0.3 (§5.1, §12.2) | Leave extensibility and optional vocabulary; no required implementation of these capabilities now |

W3C PROV-DM distinguishes entities, activities, responsible agents, derivations and revision relationships. This is useful architectural guidance for preserving source, activity and actor evidence separately, and distinguishing evolving logical identity from particular versions. Do not adopt PROV serialization, RDF, ontologies or graph tooling in MVP. Formula's immutable unit identity identifies the evolving logical unit; observed revision evidence (e.g. Git commit or source-provided version) can identify a particular representation when available.

## Decision direction

- Preserve and reuse present native OKF metadata and semantics; optional upstream families remain optional rather than becoming mandatory Formula attributes. Avoid emitting fabricated creation times, actors, review events or freshness dates. Where a consumer claims OKF conformance, honor upstream consumer rules (including current trust-tier derivation); reuse tools where appropriate instead of duplicating the rules. Native metadata claims are not cryptographic proof, factual correctness, authorization or universal policy.
- Keep adoption/curation separate from document lifecycle. OKF's default status or verification tier does not itself admit a candidate to a Formula catalog; a maintained unit may be a thought or draft relevant to an explicitly appropriate objective. Do not present draft, deprecated, stale, unverified or unknown-status content as indisputably current or authoritative. Distinguish absent evidence from evidence of failure.
- Respect D019 for external sources: retain native evidence and allow optional catalog-side observations of adoption, attribution, dates, source version/revision or review, when known and useful. Distinguish what Formula's maintainer observed or did from what the source claims. Do not require an embedded OKF surrogate, standardized provenance record, timestamps or verification on every external unit.
- D015 catalog redirects remain distinct from OKF document-level supersession. OKF §5.4 also suggests deprecated stubs at old document paths for moves; these may preserve native links where useful. Do not declare a forwarding stub another canonical unit or use a change of logical identity as a relocation. No mandatory stub generation or migration service. A replacement may have a distinct identity.
- D020's optional base-advertised metadata vocabulary is the first extension seam for domain-specific maturity, authority, review conventions, applicability and additional provenance descriptions. Advertise meanings and recommended conventions when useful; do not require universal semantic enforcement or redefine existing OKF field semantics. The vocabulary cannot grant access or execution authority.

## Returned attribution

[D026](d026-consumer-security-and-provenance.md) requires that consumption results carry available authorship and retrieval provenance or identify missing authorship as unknown, distinguish claimed from observed evidence, and retain attribution to individual sources in synthesis. Native source-side metadata families remain optional; the result responsibility does not require an author field in every OKF document or external source. Claimed attribution cannot authenticate the source or grant authorization.

## Deferred possibilities and reconsideration triggers

- Rich lineage/typed relationships and cross-source derivation graphs: revisit when source chains cannot be adequately understood with links, attribution and contextual descriptions.
- Content digests, signatures, revision-bound verification and automated source drift detection: revisit when stale/unverified source claims materially threaten real use cases.
- Automated freshness jobs, custom trust/maturity scoring and governance policy engines: revisit only on concrete scale, reliability or governance needs.
- Provenance mappings/exports (e.g. PROV) and external metadata provider adapters: revisit upon a real interchange or retrieval requirement.
- Runtime attested computation execution and attestation infrastructure: separate concern, not required for Formula's initial knowledge catalog, discovery or validation; descriptive material is not code-execution permission.

Maintain the existing portable identities, source locators, optional vocabulary and separable source/catalog metadata as extension seams. No new mandatory provenance service, revision database, or dependency is introduced.

## References

- [OKF v0.3 specification, §5 (provenance/trust/lifecycle), §6 (links), §11 (conformance), §12.2 (deferred items)](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md)
- [W3C PROV-DM](https://www.w3.org/TR/prov-dm/) and [PROV primer](https://www.w3.org/TR/prov-primer/)

Reviewed as architectural references on 2026-12-20. These are not implementation or formal PROV-conformance claims. Test representative examples with pinned upstream version and suitable tooling later.
