---
type: Architecture Decision
title: "D029 — Technology-independent contracts and reference tooling boundaries"
description: "Separate the standard from its optional tooling, with TypeScript as the initial reference implementation."
x-fak-source-id: d029-reference-tooling-and-repository-boundaries-source.bc4505c1-5d0f-4440-b419-086c81da5835
status: draft
tags:
  - engineering
  - extensibility
  - validation
---

# D029 — Technology-independent contracts and reference tooling boundaries

**Status:** Founder-agreed direction during specification preparation; effective upon maintainer-approved merge.

## Decision

Keep one repository initially, but distinct architectural and distribution boundaries. Each revision’s specification and companion schemas must be independently usable without Node.js. Place self-contained software projects in `tools/<tool>/`, with their own `src/`, tests, dependencies and documentation. `scripts/` is for repository maintenance where needed. Do not create empty future tool directories or monorepo management infrastructure. Initial tool: `tools/validator/`, TypeScript/Node.js, chosen for static typing, portability, developer ecosystem and ease of CLI adoption. Python and .NET remain valid independent implementations; neither is rejected as a technology. Existing Python fixtures are feasibility evidence, not production implementation or a second supported validator.

Plan separate OpenSpec changes: `establish-fak-specification` first (normative prose, schemas, conforming/nonconforming examples, traceable requirements); `implement-fak-validator` second (deterministic reference validation, tests and CI). Feasibility checks may inform the first without implementing the second. Later changes handle scoped federation resolution and lifecycle workflows. Keep candidate MVP requirements traceable even when deferred. No production dependencies, tools, OpenSpec scaffolding or publication added by this decision.

## Alternatives and reconsideration

Separate repos now would introduce unnecessary synchronization and cross-repository coordination. A root software-centric src tree would conflate the framework with its implementation. Reconsider independent repositories when real maintainer, release, technology, security or governance needs warrant it. Later MCP or publishing tools are possibilities, not commitments. Apply ENG-DOC-01 human-first documentation to scripts, code, tests and schemas.

D023 and MVP-07 establish deterministic behavior; this decision selects implementation and repository boundaries, not new behavioral requirements. PEP and Representation Independence apply.
