---
type: Architecture Decision
title: "D023 — Layered deterministic validation and versioned contracts"
description: "Separate native OKF, Formula structural and referential validation with explicit contract versions."
x-fak-source-id: d023-layered-validation-and-versioned-contracts-source.c8edda7c-4fdf-4fdc-8caf-a4e64fa08785
status: draft
tags:
  - validation
  - versioning
  - okf
---

# D023 — Layered deterministic validation and versioned contracts

**Status:** Current architecture direction under the founder's delegated design authority; proposed for repository review. No validator, schema, runtime or tooling dependency is implemented by this decision.

**Related:** [D008, D009](02-discovery-and-decisions.md), [D012](d012-okf-adoption.md), [D014](d014-document-owned-identity.md), [D015](d015-catalog-record-roles-and-relocation.md), [D016](d016-discovery-and-resolution-scope.md), [D020](d020-minimal-core-and-extensible-vocabulary.md), [D021](d021-minimal-manifest-and-registry-contracts.md), [D022](d022-reuse-okf-provenance-and-lifecycle.md), [MVP-03 and MVP-07](../project/04-mvp-requirements.md).

## Context and alternatives

Formula needs repeatable contract enforcement available to humans and agents rather than relying on model-generated ad hoc validation. Existing OKF conformance and JSON Schema tooling address portions of the problem; neither alone establishes cross-artifact consistency or access/semantic judgment. A centralized validation service, a bespoke schema language and universal semantic policy engine all add unnecessary scope for MVP.

## Decision

Use reusable, portable, read-only validation capabilities with distinct logical layers. Combine them in a convenient invocation when useful, not as separate deployed services.

| Layer | Responsibility | Non-goal |
|---|---|---|
| Native OKF | Validate OKF manifests, registries, catalog documents and embedded OKF sources against the selected upstream version; reuse appropriate upstream validator/tools | Unmanaged sources do not have a FAK-imposed format |
| YAML serialization | Safely parse the YAML 1.2 frontmatter using Core Schema scalar interpretation and enforce the parsing rules below | A parse result does not establish structural or relationship conformance |
| JSON-compatible logical data | Establish that the result is a finite, acyclic tree of JSON-compatible values with string mapping keys | No runtime-specific numeric range or precision requirement |
| FAK structural contract | Apply Draft 2020-12 JSON Schemas to the resulting data for the applicable roles, fields and lexical grammar (D028) | No cross-record equality, semantic judgment or authorization claims |
| Referential integrity | Verify applicable base/unit identities and managed source identities against explicit source relationships, per-base unit identity uniqueness across all roles (D015), competing canonical claims in inspected scope, local paths and reference/redirect resolution, cycles, missing or inaccessible targets | No global reverse-reference index or network-wide identity search |
| Knowledge and evidence evaluation | Human/agent workflows assess meaning, relevance, provenance claims, currency, completeness and adoption decisions, with explicit limits | No claim of deterministic truth, governance enforcement, or model correctness |

Use machine-readable schema artifacts and a shared runnable checker for cross-record rules that cannot usefully be expressed in a schema. For the D025 examples, read OKF discovery fields and the nested FAK mapping together. A valid OKF concept alone cannot establish a valid FAK entry. Check managed source IDs on the designated sources independently of their catalog documents. Keep unknown domain attributes permissible in designated extension areas under D020/D030; do not interpret extension values as executable instructions. No custom DSL, mandatory agent host or runtime packaging selection yet.

### Safe YAML parsing

The selected file-backed representation uses OKF Markdown with YAML 1.2 frontmatter. Use YAML 1.2 Core Schema to interpret scalars. Parsing must not construct arbitrary application objects. Reject unsupported custom tags and duplicate mapping keys before running structural schema checks. The key `<<` has no special merge semantics. Its use as a literal key is subject to the ordinary field rules.

Anchors and aliases are permitted when they safely resolve to finite, acyclic JSON-compatible data within enforced parsing and expansion limits. Reject cycles, non-finite numbers and other values incompatible with the JSON data model. Implementations enforce their own resource limits. If a limit or another interruption prevents full assessment, disclose the reason and leave affected checks unverified. A violation independently established before interruption remains reportable. A runtime precision limit alone does not make a JSON-compatible value invalid. Preserve the value on rewrite or decline the affected edit if the value cannot be preserved.

MVP-07 covers parsing, data compatibility and assessment limits. The feasibility scripts exercise known PyYAML fixtures. They do not establish YAML 1.2 conformance.

### Diagnostics and scope

Distinguish at least:
- **Passed:** an applicable check completed and satisfied its contract.
- **Failed:** an applicable check completed and found a violation (e.g., malformed required field, different identity, deterministically missing required local target).
- **Unverified:** an applicable check could not be completed (e.g., inaccessible external source, unavailable registry/base, unsupported provider, insufficient evidence).
- **Not applicable / not requested:** a check is outside the current artifact or declared validation scope; do not count it as passed.

Warnings/advisory observations may accompany these results (e.g., observed stale descriptive projection or upstream recommendation). Diagnostics identify layer/check, artifact/record where possible, scope and reason; provide human-readable and machine-readable reporting. Fix deterministic failures before claiming conformance or promoting affected candidate material. Do not collapse an inaccessible target into a false claim of invalidity or verified success. A partial structural pass is not a complete reference verification or approval. Existing curation/adoption and permission constraints remain.

Validation must honor [D026](d026-consumer-security-and-provenance.md): establish permission before accessing a candidate location or following a reference/redirect, distinguish an unapproved route from a failed structural check, and never infer security assurance from identity, provenance claims or conformance. A structurally valid artifact can contain untrusted instructions; no execution or automatic permission expansion is justified.

Default validation must not modify knowledge, automatically resolve arbitrary external paths beyond scope, run embedded computation/attester code, or submit feedback. Use existing access and explicit resolution permissions; optional external verification can be scoped. Rule results should be repeatable for identical inputs, scope and relevant as-of time; live external state and freshness can legitimately change. D029 selects TypeScript/Node.js for the reference validator. Exact exit codes, reporting schema, invocation and dependencies remain open for the validator change.

### Versioned contracts

Preserve explicit, independently versioned Formula contracts and upstream OKF compatibility. A base manifest and separately distributed registry must identify the Formula contract version applicable to their records; do not require a version repeated on every catalog entry within the same governed artifact. The current draft uses `contract_version` on the manifest and registry; entries inherit their declaring artifact’s contract. D028 adopts Semantic Versioning; finalize draft version syntax and compatibility specifics during specification design. OKF's declared version and Formula's contract version are distinct, as are knowledge unit identity and source revision.

Each catalog entry inherits the FAK version of its declaring base manifest. Each registry descriptor inherits the version of its declaring registry. When resolving a cross-base relationship, interpret the referring artifact under its own contract and the target under the target base’s declared contract. A version difference alone causes no failure. A relationship can be verified where both contracts are supported and the applicable identity, scope and relationship rules are satisfied. If the target version is unsupported, report it and leave dependent checks unverified. Continue independently assessable checks in the referring scope.

Registry membership, references and advertised relationships do not require matching versions, synchronized upgrades or adoption of another participant’s optional capabilities. Each maintainer retains responsibility for its declared scope. These rules do not require implementations to support multiple versions. See MVP-02 for cross-base resolution and MVP-07 for unsupported-version reporting.

Use a pinned, documented upstream version or revision for feasibility and reproducible validation; do not automatically adopt upstream breaking changes. Unknown/unsupported contract versions must be disclosed rather than treated as conformant under guessed rules. D028 establishes lightweight release and compatibility direction; detailed version transition procedures are to be specified; automatic migrations and parallel-version support are not mandatory for MVP.

## Upstream evidence and follow-up

The reviewed OKF v0.3 repository provides a [native validator](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/skills/okf-generate/scripts/validate.py) with diagnostics/JSON output and optional strict warning behavior, and a [frontmatter scanner](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/skills/okf-consume/scripts/scan.py) with trust/freshness and filtering semantics. The [OKF specification](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md#11-conformance) distinguishes producer/consumer requirements and permits some conditions that Formula may report differently in its own integrity layer; do not turn every upstream warning into an independent Formula error. [JSON Schema object validation](https://json-schema.org/understanding-json-schema/reference/object) supports required properties and extensible objects. These tools and docs were initially inspected on 2026-12-20. The subsequent [dogfood evidence](../validation/manifest-dogfood.md) records actual execution of pinned tools; no production dependency has been selected.

The pinned OKF bundle and Formula fixtures were exercised during feasibility. D029 now selects the runtime; continue exercising relevant fixtures before committing implementation dependencies. Include catalog-only base, unrelated operational Markdown, embedded OKF missing Formula ID, invalid native OKF, valid unknown metadata, same identity with changed descriptor, duplicate records of any role within a base, competing canonical claim, redirect cycle and inaccessible source. Test separation of conformance results and read-only behavior. Defer custom validation service, automated migration, mandatory CI hooks, semantic fact-checking and provider-specific validation packages until justified.
