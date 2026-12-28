# Architectural decisions

## Decision register

* [Discovery review and decision register](discovery-and-decisions.50469de9-57bc-4b3f-8ac9-05d080674ede.md) - Discovery synthesis, original architectural decisions and traceability to later decisions.

## Foundations, identity and source representation

* [D012 — Adopt Open Knowledge Format as the initial internal knowledge representation](d012-okf-adoption.519c4d37-c9b6-41d9-a54d-084d73309abd.md) - Adopt OKF for internal knowledge representations without equating it with the Formula framework.
* [D013 — A knowledge base is a catalog-centered collection, not an OKF bundle](d013-catalog-centered-knowledge-base.629106b7-93be-48e6-8a80-f27f9b7bf1d3.md) - Separate the logical catalog-centered knowledge base from any optional OKF bundle.
* [D014 — Stable identifiers and qualified addresses](d014-document-owned-identity.6fca7dfa-d7a5-4784-ad73-53a268ce8bff.md) - Define stable identity, readable identifiers and qualified addresses with participant-chosen identity mechanisms.
* [D015 — Distinguish canonical records, membership references and relocation redirects](d015-catalog-record-roles-and-relocation.cae42be7-327c-43e9-8641-399525a4217b.md) - Distinguish canonical, reference and redirect roles, with per-base identity uniqueness and relocation behavior.
* [D017 — Source locators and registry-free reference resolution](d017-source-locators-and-registry-free-resolution.7487f794-1b20-4031-9e2e-df0f58bfd2a0.md) - Use native source locators and optional direct base locations without requiring a registry.
* [D018 — Permit source-specific human-readable context selectors](d018-permissive-context-selectors.8fc5f01e-727e-4cbe-b3e8-c6f48cebdc43.md) - Allow human- and agent-readable context selectors without universal selector syntax.
* [D027 — Separate knowledge-unit and source identity; adopt ubiquitous language](d027-unit-source-identity-and-vocabulary.1a24cdb2-189e-452e-bb67-ce83a08dbb40.md) - Disambiguate units and sources, adopt nested attributes and preserve per-base unit identity.

## Discovery, metadata and validation

* [D016 — Distinguish discovery scope from dependency resolution scope](d016-discovery-and-resolution-scope.b81f4ca7-afa5-4be1-8ae1-27f5a72fe6f6.md) - Separate goal-oriented discovery from targeted dependency resolution and access permissions.
* [D019 — Catalog discovery and canonical knowledge/provenance ownership](d019-catalog-discovery-and-provenance-ownership.62e19efe-3f70-4d0a-ab32-425efde9b720.md) - Distinguish catalog discovery metadata from canonical content and associated provenance.
* [D020 — Minimal universal contract and extensible metadata vocabulary](d020-minimal-core-and-extensible-vocabulary.bf93cc51-073e-44e2-afe4-4e31dd9aea15.md) - Define a minimal role-specific field boundary and optional extensible metadata vocabularies.
* [D021 — Minimal knowledge base manifest and optional registry contracts](d021-minimal-manifest-and-registry-contracts.20ea33ce-7314-471a-b98e-afd4bf3f8429.md) - Define minimal standalone base and optional registry responsibilities and fields.
* [D022 — Reuse OKF provenance and lifecycle; defer additional policy machinery](d022-reuse-okf-provenance-and-lifecycle.08ac9155-fde4-4108-9dc2-4a58e0fe2dbd.md) - Reuse native OKF provenance and lifecycle semantics and defer richer governance machinery.
* [D023 — Layered deterministic validation and versioned contracts](d023-layered-validation-and-versioned-contracts.7998b8fc-6029-4f68-b422-79e7389334e6.md) - Separate native OKF, Formula structural and referential validation with explicit contract versions.
* [D025 — Prefer a collective per-record file-backed catalog](d025-file-backed-collective-catalog.e4d88fc1-089a-43a2-9645-5fe42a090980.md) - Prefer individual record files forming a collective catalog without a mandatory aggregate index.
* [D026 — Consumer security responsibilities and returned provenance](d026-consumer-security-and-provenance.d0027d58-b9b5-4818-b625-f64fdc7933cf.md) - Require consumer-controlled access boundaries, authorized reference traversal, and attributed knowledge results without a framework security service.
* [D030 — Conformance roles and necessary determinism](d030-conformance-roles-and-extension-boundaries.f490bb1b-a19a-4df8-b8e8-32b3dc05c000.md) - Distinguish producer, consumer and validator responsibilities; strictly validate shared structure while permitting flexible metadata.

## Engineering and publication

* [D024 — Human-first source documentation and maintainability](d024-human-first-source-documentation.c631aa48-0797-48d2-be80-9211e2b57458.md) - Require human-first code, script and schema documentation and maintainability review.
* [D028 — FAK naming, public specification and versioning](d028-fak-specification-and-versioning.0323f88a-3392-4899-9ac5-e20bec0af1f4.md) - Establish the public FAK contract, extension namespace and lightweight versioned release practices.
* [D029 — Technology-independent contracts and reference tooling boundaries](d029-reference-tooling-and-repository-boundaries.9e729735-43f6-4c24-b0d4-6f8999dada78.md) - Separate the specification from optional tooling and record the governance of independent implementations.
* [D031 — Permissive licensing and community contributions](d031-licensing-and-contributions.fe22bcbc-3fe8-48fd-95c9-7ae2e6bfbd9e.md) - Select Apache 2.0 for original FAK materials while preserving independent knowledge licensing.
