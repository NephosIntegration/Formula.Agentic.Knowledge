---
type: Architecture Decision
title: "D025 — Prefer a collective per-record file-backed catalog"
description: "Prefer individual record files forming a collective catalog without a mandatory aggregate index."
x-fak-source-id: d025-file-backed-collective-catalog-source.301e5f3d-c967-4ace-93e7-0c89d2aebeee
status: draft
tags:
  - catalog
  - okf
  - architecture
---

# D025 — Prefer a collective per-record file-backed catalog

**Status.** Founder-approved for the unreleased draft in [FAK PR #18](https://github.com/NephosIntegration/Formula.Agentic.Knowledge/pull/18).

**Related:** [D013](d013-catalog-centered-knowledge-base.md), [D019](d019-catalog-discovery-and-provenance-ownership.md), [D020](d020-minimal-core-and-extensible-vocabulary.md), [D021](d021-minimal-manifest-and-registry-contracts.md), [MVP-01 and MVP-07](../project/04-mvp-requirements.md).

## Context and alternatives

The first pilot used a single YAML list as a temporary expedient. The founder expected a collective catalog of individual record files and identified the potential for a very large monolithic YAML file.

| Alternative | Trade-off |
|---|---|
| Single YAML list | Simple to load for a small base, but grows as a single file and creates a larger editing, diff and concurrent-change surface |
| Individual standalone YAML records | Focused changes, but richer guidance needs an extra field or a companion document. Retained as historical evidence only. |
| One OKF Markdown document per entry | Reuses familiar frontmatter and navigation tools. Authors can explain applicability alongside the relationship. Readers must distinguish the document type from the entry role. |
| Directory plus mandatory consolidated index | Faster initial bulk scan in some cases, but creates a second maintained discovery representation and synchronization risk |

## Decision

Use a catalog directory located by the base manifest. The preferred initial layout uses one OKF Markdown document per entry. Together the entries form the authoritative catalog. No monolithic unit list or separate generated index is a mandatory artifact. Record identity, role, source/reference locator and membership semantics remain the same; the identity comes from the record, not its filename. The pilot uses descriptor-plus-UUID filenames as a convention. This carries no identity semantics. Source paths retain the documented base-relative anchor.

Use OKF `type: Catalog Entry` and keep discovery title and description at the top level. Put the logical role, unit ID and relationships in `x-fak-catalog-entry` as shown in the [logical model](../architecture/logical-data-model.md#catalog-entry). The mapping avoids a second type field with conflicting meaning at the same level. No catalog-entry ID or automatic `x-fak-source-id` follows from choosing Markdown. An OKF index may aid navigation but cannot establish membership.

An optional body lets maintainers explain when or why to consult a unit. It is untrusted collection guidance. It cannot redefine the mapping, speak for the source, grant access or replace source attribution. Apply D026 at every hop. FAK relative locators retain the declaring manifest as anchor even when the document resides in a subdirectory. Ordinary Markdown links follow OKF conventions.

### Catalog discovery

The declared catalog directory and its ordinary subdirectories supply file-backed discovery scope, subject to established membership and independently authorized access. Apply the exact filename, reserved-name and dot-descendant rules in [FAK §5.1](../../specification/versions/0.1.0-draft.1/SPEC.md#51-catalog-discovery-and-filesystem-boundaries). An eligible document participates through its top-level `x-fak-catalog-entry` marker. Assess a reliably marked invalid entry. Navigation indexes support browsing. Directory placement and enumeration order carry no identity semantics.

Apply [FAK §5.2](../../specification/versions/0.1.0-draft.1/SPEC.md#52-local-relative-locator-rules) and [D026](d026-consumer-security-and-provenance.md) for locator anchors, supported indirection and access checks. A repository, an OKF bundle and a FAK base can have different boundaries. Report inspection limits when access or reliable classification is unavailable.

Validate required fields and per-base unit identity uniqueness across all record roles regardless of file subdivision, as required by [D015](d015-catalog-record-roles-and-relocation.md). Separately report competing canonical claims across inspected bases. A derived consolidated index, search cache, database or other provider may be useful later under PEP, particularly at large scale, but must not introduce a second competing authoritative catalog. No indexing/synchronization service is required now.

### Independent membership and reverse integrity

Independent bases govern their own membership even within a shared directory hierarchy. Physical nesting cannot establish ownership, a governance relationship or retrieval authorization. Keep established independent artifacts out of the assessed base's membership. An explicit dependency follows its separately applicable forward relationship and access rules.

The existing managed-source marker and canonical designation support reverse integrity under [FAK §5.5](../../specification/versions/0.1.0-draft.1/SPEC.md#55-base-membership-and-reverse-integrity) and [issue #13](https://github.com/NephosIntegration/Formula.Agentic.Knowledge/issues/13). Require a qualifying designation in the owning catalog that matches both destination and source identity. Several units can designate the same source. An orphan finding requires sufficient evidence of ownership and absence. Disclose uncertainty and preserve any independent findings. Ordinary uncataloged Markdown and unmanaged artifacts have no reverse obligation.

Keep storage and authoring choices flexible. The [Issue #20 refinement](https://github.com/NephosIntegration/Formula.Agentic.Knowledge/issues/20) constrains filename evidence when an assessor relies on a local manifest probe under §5.5. A universal boundary probe, staging path or additional ownership metadata would add adoption work without resolving uncertain evidence or authorization. Adopters choose their own staging and archival workflows. An owned managed source remains subject to reverse integrity in any such workflow.

## Evidence and validation

The [first project base pilot](../validation/dogfood-pilot.md) was revised to two individual YAML records without changing unit identities, source documents or catalog discovery values. That is historical evidence from the former shared-ID draft. Under D027 compare the explicit managed source identity against the OKF source identity. See [earlier manifest dogfooding](../validation/manifest-dogfood.md) for separate unit/source checks and duplicate detection in scoped fixtures. The [Markdown fixtures](../../examples/feasibility/README.md) exercise MVP-01 discovery, MVP-06 context and MVP-07 integrity boundaries. This direction does not claim an implemented Formula validator, performance advantage, finalized schema, or mandatory storage architecture for all future bases.

The [membership cases](../../examples/conformance/0.1.0-draft.1/README.md#membership-and-reverse-integrity-cases) give expected positive, negative and incomplete outcomes under the draft.
