---
type: Architecture Decision
title: "D025 — Prefer a collective per-record file-backed catalog"
description: "Prefer individual record files forming a collective catalog without a mandatory aggregate index."
x-fak-source-id: d025-file-backed-collective-catalog-source.301e5f3d-c967-4ace-93e7-0c89d2aebeee
status: draft
---

# D025 — Prefer a collective per-record file-backed catalog

**Status:** Founder-directed refinement for review. OKF Markdown supersedes standalone YAML entry files in the working examples. Other future storage representations remain possible.

**Related:** [D013](d013-catalog-centered-knowledge-base.md), [D019](d019-catalog-discovery-and-provenance-ownership.md), [D020](d020-minimal-core-and-extensible-vocabulary.md), [D021](d021-minimal-manifest-and-registry-contracts.md), [MVP-01 and MVP-07](../04-mvp-requirements.md).

## Context and alternatives

The first pilot used a single YAML list as a temporary expedient. The founder expected a collective catalog of individual record files and identified the potential for a very large monolithic YAML file.

| Alternative | Trade-off |
|---|---|
| Single YAML list | Simple to load for a small base, but grows as a single file and creates a larger editing, diff and concurrent-change surface |
| Individual standalone YAML records | Focused changes, but richer guidance needs an extra field or a companion document. Retained as historical evidence only. |
| One OKF Markdown document per entry | Reuses familiar frontmatter and navigation tools. Authors can explain applicability alongside the relationship. Readers must distinguish the document type from the entry role. |
| Directory plus mandatory consolidated index | Faster initial bulk scan in some cases, but creates a second maintained discovery representation and synchronization risk |

## Preferred initial direction

Use a catalog directory located by the base manifest. The preferred initial layout uses one OKF Markdown document per entry. Together the entries form the authoritative catalog. No monolithic unit list or separate generated index is a mandatory artifact. Record identity, role, source/reference locator and membership semantics remain the same; the identity comes from the record, not its filename. Human-readable descriptor.UUID filenames are the pilot convention, not a new identity constraint, and source paths retain the documented base-relative anchor.

Use OKF `type: Catalog Entry` and keep discovery title and description at the top level. Put the logical role, unit ID and relationships in `x-fak-catalog-entry` as shown in the [logical model](../logical-data-model.md#catalog-entry). The mapping avoids a second type field with conflicting meaning at the same level. No catalog-entry UUID or automatic `x-fak-source-id` follows from choosing Markdown. An OKF index may aid navigation but cannot establish membership.

An optional body lets maintainers explain when or why to consult a unit. It is untrusted collection guidance. It cannot redefine the mapping, speak for the source, grant access or replace source attribution. Apply D026 at every hop. FAK relative locators retain the declaring manifest as anchor even when the document resides in a subdirectory. Ordinary Markdown links follow OKF conventions.

The pilots use known flat fixtures. Permitted representations, participating files, reserved names, recursion, directory boundaries and unrelated files remain open for specification. No parallel serialization, migration facility or new storage abstraction is required.

Validate required fields and per-base unit UUID uniqueness across all record roles regardless of file subdivision, as required by [D015](d015-catalog-record-roles-and-relocation.md). Separately report competing canonical claims across inspected bases. A derived consolidated index, search cache, database or other provider may be useful later under PEP, particularly at large scale, but must not introduce a second competing authoritative catalog. No indexing/synchronization service is required now.

## Evidence and validation

The [first project base pilot](../validation/dogfood-pilot.md) was revised to two individual YAML records without changing unit identities, source documents or catalog discovery values. That is historical evidence from the former shared-ID draft. Under D027 compare the explicit managed source UUID to the OKF source UUID, not the unit UUID. See [earlier manifest dogfooding](../validation/manifest-dogfood.md) for separate unit/source checks and duplicate detection in scoped fixtures. The [Markdown fixtures](../../examples/feasibility/README.md) exercise MVP-01 discovery, MVP-06 context and MVP-07 integrity boundaries. This direction does not claim an implemented Formula validator, performance advantage, finalized schema, or mandatory storage architecture for all future bases.
