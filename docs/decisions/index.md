# Architectural decisions

## Decision register

* [Discovery review and decision register](02-discovery-and-decisions.md) - Discovery synthesis, original architectural decisions and traceability to later decisions.

## Foundations, identity and source representation

* [D012 — Adopt Open Knowledge Format as the initial internal knowledge representation](d012-okf-adoption.md) - Adopt OKF for internal knowledge representations without equating it with the Formula framework.
* [D013 — A knowledge base is a catalog-centered collection, not an OKF bundle](d013-catalog-centered-knowledge-base.md) - Separate the logical catalog-centered knowledge base from any optional OKF bundle.
* [D014 — Stable identifiers and qualified addresses](d014-document-owned-identity.md) - Define stable identity, readable identifiers and qualified addresses with participant-chosen identity mechanisms.
* [D015 — Distinguish canonical records, membership references and relocation redirects](d015-catalog-record-roles-and-relocation.md) - Distinguish canonical, reference and redirect roles, with per-base identity uniqueness and relocation behavior.
* [D017 — Source locators and registry-free reference resolution](d017-source-locators-and-registry-free-resolution.md) - Use native source locators and optional direct base locations without requiring a registry.
* [D018 — Permit source-specific human-readable context selectors](d018-permissive-context-selectors.md) - Allow human- and agent-readable context selectors without universal selector syntax.
* [D027 — Separate knowledge-unit and source identity; adopt ubiquitous language](d027-unit-source-identity-and-vocabulary.md) - Disambiguate units and sources, adopt nested attributes and preserve per-base unit identity.

## Discovery, metadata and validation

* [D016 — Distinguish discovery scope from dependency resolution scope](d016-discovery-and-resolution-scope.md) - Separate goal-oriented discovery from targeted dependency resolution and access permissions.
* [D019 — Catalog discovery and canonical knowledge/provenance ownership](d019-catalog-discovery-and-provenance-ownership.md) - Distinguish catalog discovery metadata from canonical content and associated provenance.
* [D020 — Minimal universal contract and extensible metadata vocabulary](d020-minimal-core-and-extensible-vocabulary.md) - Define a minimal role-specific field boundary and optional extensible metadata vocabularies.
* [D021 — Minimal knowledge base manifest and optional registry contracts](d021-minimal-manifest-and-registry-contracts.md) - Define minimal standalone base and optional registry responsibilities and fields.
* [D022 — Reuse OKF provenance and lifecycle; defer additional policy machinery](d022-reuse-okf-provenance-and-lifecycle.md) - Reuse native OKF provenance and lifecycle semantics and defer richer governance machinery.
* [D023 — Layered deterministic validation and versioned contracts](d023-layered-validation-and-versioned-contracts.md) - Separate native OKF, Formula structural and referential validation with explicit contract versions.
* [D025 — Prefer a collective per-record file-backed catalog](d025-file-backed-collective-catalog.md) - Prefer individual record files forming a collective catalog without a mandatory aggregate index.
* [D026 — Consumer security responsibilities and returned provenance](d026-consumer-security-and-provenance.md) - Require consumer-controlled access boundaries, authorized reference traversal, and attributed knowledge results without a framework security service.
* [D030 — Conformance roles and necessary determinism](d030-conformance-roles-and-extension-boundaries.md) - Distinguish producer, consumer and validator responsibilities; strictly validate shared structure while permitting flexible metadata.

## Engineering and publication

* [D024 — Human-first source documentation and maintainability](d024-human-first-source-documentation.md) - Require human-first code, script and schema documentation and maintainability review.
* [D028 — FAK naming, public specification and versioning](d028-fak-specification-and-versioning.md) - Establish the public FAK contract, extension namespace and lightweight versioned release practices.
* [D029 — Technology-independent contracts and reference tooling boundaries](d029-reference-tooling-and-repository-boundaries.md) - Separate the specification from optional tooling and record the governance of independent implementations.
* [D031 — Permissive licensing and community contributions](d031-licensing-and-contributions.md) - Select Apache 2.0 for original FAK materials while preserving independent knowledge licensing.
