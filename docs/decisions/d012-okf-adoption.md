---
type: Architecture Decision
title: "D012 — Adopt Open Knowledge Format as the initial internal knowledge representation"
description: "Adopt OKF for internal knowledge representations without equating it with the Formula framework."
x-fak-source-id: d012-okf-adoption-source.1cad9af0-976c-4487-b72b-31454d0a9cc5
status: draft
tags:
  - okf
  - architecture
  - extensibility
---

# D012 — Adopt Open Knowledge Format as the initial internal knowledge representation

**Status:** Agreed architectural direction; proposed for repository review. Effective as an adopted decision when approved and merged.

**Related:** [D001, D003–D011](02-discovery-and-decisions.md), [conceptual architecture](../architecture/03-architecture.md), [MVP requirements](../project/04-mvp-requirements.md), [roadmap and open decisions](../project/05-roadmap.md).

## Context and drivers

Independent discovery established a domain-neutral, service-optional knowledge framework with catalogs, optional registries, logical unit identities, provenance, deliberate adoption and deterministic validation. Subsequent research identified substantial overlap with Open Knowledge Format (OKF), an external standard for representing knowledge in human- and agent-readable Markdown with YAML frontmatter.

The founder confirmed that Formula.Agentic.Knowledge should adopt OKF for internally authored or ingested knowledge, while keeping the catalog capable of referencing external canonical knowledge that does not conform to OKF. The founder also agreed to dogfood OKF for suitable knowledge-bearing project documents.

PEP favors reusing an appropriate existing standard instead of creating an unnecessarily competing representation. PIE favors human-readable knowledge, deliberate selection and transparent intent. [Representation Independence](../foundations/01-foundations.md#representation-independence), endorsed by the founder after the dogfooding exercises, reinforces this decision: reuse OKF while keeping Formula's logical responsibilities distinct from the representation, without introducing speculative adapters.

## Alternatives

| Option | Benefits | Costs / risks |
|---|---|---|
| Define a wholly independent knowledge document format | Full design control | Duplicate an existing standard and associated tooling; interoperability burden |
| Adopt OKF as the entire framework and eliminate the independent catalog | Minimal initial conventions | Does not establish Formula's required federated discovery, external canonical references and stable unit identity contracts |
| Adopt OKF as an internal representation within Formula's broader framework | Reuse a portable standard while preserving the established architectural boundaries | Requires careful fit-gap analysis, narrowly justified extensions and validation of their semantics |
| Fork or vendor the OKF specification and tools as the maintained source of truth | Direct control over changes | Divergence and maintenance overhead; unnecessary coupling at this stage |

## Decision

Adopt OKF as the initial preferred internal knowledge-document representation. Treat the upstream specification as authoritative for OKF; reference it rather than reproducing or forking it. Reuse upstream tooling and conventions where suitable, and introduce narrowly justified Formula-specific extensions or complementary contracts where existing requirements are not satisfied.

Retain Formula.Agentic.Knowledge's separate logical responsibilities: knowledge bases, an independently discoverable catalog, optional registry-based goal-oriented discovery, stable identity, canonical references, intentional ingestion/curation/consumption and applicable deterministic validation. External canonical sources may remain in their native representation; catalog participation does not require conversion to OKF.

[D025](d025-file-backed-collective-catalog.md) also adopts OKF Markdown for catalog entries. The entry and its designated source have independent roles. Either can use OKF without requiring the other to do so.

Incrementally dogfood OKF for suitable project knowledge documents (e.g., architecture, principles, decisions and research) in this repository. Do not indiscriminately convert operational Markdown, such as README, AGENTS, CONTRIBUTING or OpenSpec artifacts; their established purposes and native contracts remain valid. Exact document grouping and bundle boundaries remain design questions.

This is an architectural adoption decision, not approval of a final interchange schema, required extension keys, a specific tool installation or an implementation claim.

## Consequences and follow-up

- Reconcile OKF bundles, indexes and concepts with Formula knowledge bases, catalogs and registries. Avoid duplicated discovery metadata or competing sources of truth.
- D014, D015, D017 and D027 establish stable unit/source identity, qualified references and relocation. D022 distinguishes native OKF document supersession from a Formula catalog redirect; both may be relevant to a move. Respect scope and local bundle boundaries.
- Compare OKF provenance, trust, freshness and lifecycle semantics with Formula's requirements. Consider W3C SKOS and PROV as architectural references, not MVP dependencies; distinguish revision and source evidence from stable identity, applicability and execution permission.
- Determine the minimum additional conformance checks. OKF conformance alone is not proof of all Formula requirements, factual truth or authorization.
- Validate the selected approach with small representative fixtures and incremental dogfooding before broad conversion. Record the actual version or revision of OKF used in that work and test interoperability. A particular upstream release has not yet been pinned for implementation.
- Update architecture and candidate MVP scenarios after specific design decisions are reviewed. Preserve D001–D011 and document any changes explicitly rather than silently redefining them.

## References

- [Open Knowledge Format repository](https://github.com/open-knowledge-format/open-knowledge-format)
- [OKF specification](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md), especially sections 4 (extensions), 5 (provenance and lifecycle), 6 (links and paths), 8 (index files), 11 (conformance) and 12 (versioning); section numbering refers to v0.3 reviewed during discovery.
- [W3C SKOS reference](https://www.w3.org/TR/skos-reference/)
- [W3C PROV Data Model](https://www.w3.org/TR/prov-dm/)

No implementation or document conversion is verified by this decision. See the roadmap for the incremental design and feasibility sequence.
