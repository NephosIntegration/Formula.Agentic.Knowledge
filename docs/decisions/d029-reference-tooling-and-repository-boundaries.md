---
type: Architecture Decision
title: "D029 — Technology-independent contracts and reference tooling boundaries"
description: "Separate the specification from optional tooling and record the governance of independent implementations."
x-fak-source-id: d029-reference-tooling-and-repository-boundaries-source.bc4505c1-5d0f-4440-b419-086c81da5835
status: draft
tags:
  - engineering
  - extensibility
  - validation
---

# D029 — Technology-independent contracts and reference tooling boundaries

**Status.** Founder-approved direction for incubation in [FAK PR #18](https://github.com/NephosIntegration/Formula.Agentic.Knowledge/pull/18).

## Context

Adopters need to use the versioned FAK specification and companion schemas without installing a particular runtime. Tool maintainers need to choose implementation technology, evaluate behavior and publish artifacts on their own development cycle.

## Decision

Maintain tooling in independent repositories. The FAK repository owns the public specification, companion schemas, normative conformance requirements, specification governance and release designation. Each tooling repository owns its implementation, architecture, diagnostics, implementation requirements, research and distribution. Each selects its supported immutable FAK snapshots in reviewed changes and states its assessment scope.

[fak-conform](../tooling/fak-conform.md) is the first independent tooling project. The [project registry](../../registry.md) advertises its knowledge base for discovery. Its technology choices are local to that tool. Any implementation can exercise the contract using a suitable runtime.

## Alternatives and rationale

A single repository with separated specification and tool boundaries would simplify coordinated edits and make it easier to review one checkout. It would tie the tool's release and dependency decisions to a common repository and increase the chance that adopters treat that implementation as part of the contract. Independent repositories better support separate maintenance, distribution and adoption. The cost is explicit coordination across repository changes and release designations.

## Consequences and traceability

Review the compatibility pair before release. Coordinate the first formal fak-conform release with the upstream specification designation and record the applicable revision in the release records. Repository scripts and Python fixtures support feasibility and verification. Tool implementations and their dependencies are optional for FAK adoption. Add further tools only when demonstrated needs warrant them under PEP. Apply Representation Independence and [ENG-DOC-01](../engineering/source-documentation.md).

[D028](d028-fak-specification-and-versioning.md) establishes normative authority and versioning. [D023](d023-layered-validation-and-versioned-contracts.md) and [MVP-07](../project/04-mvp-requirements.md#mvp-07--deterministic-conformance-d008-d009-d014-d015-d017-d018-d019-d020-d021-d022-d023-d025-d026-d027-d028-d030) trace deterministic assessment. This governance decision requires no behavioral scenario.
