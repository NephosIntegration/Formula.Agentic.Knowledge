---
type: Architecture Decision
title: "D016 — Distinguish discovery scope from dependency resolution scope"
description: "Separate goal-oriented discovery from targeted dependency resolution and access permissions."
x-fak-source-id: d016-discovery-and-resolution-scope-source.3d70ac15-5fed-43f9-a01c-560018c755e2
status: draft
tags:
  - federation
  - catalog
  - security
---

# D016 — Distinguish discovery scope from dependency resolution scope

**Status:** Founder agreed; effective upon approved merge. Resolution mechanics and context selector syntax remain open.

**Related:** [D003, D005, D006](02-discovery-and-decisions.md), [D013](d013-catalog-centered-knowledge-base.md), [D015](d015-catalog-record-roles-and-relocation.md), [MVP-02 and MVP-06](../project/04-mvp-requirements.md).

## Context and alternatives

Goal-oriented discovery deliberately narrows the knowledge bases considered for an objective. An independently maintained unit may be intentionally referenced in a selected catalog, and interpreting it may require relevant surrounding context held elsewhere. A relocation redirect may likewise lead outside the original base.

- Prohibit all retrieval outside selected bases: simple but can prevent legitimate canonical reuse, relocation and contextual interpretation.
- Add every referenced base to the discovery scope: convenient but expands the objective into unrelated knowledge and undermines focus.
- Permit targeted resolution of relevant references, redirects and contextual dependencies without expanding ordinary discovery: preserves intentional selection and interpretive context, subject to existing access and explicit scope restrictions.

## Decision

Discovery scope identifies which bases' collections may be searched and considered for an objective. Resolution scope permits targeted retrieval of relevant, explicitly identified dependencies required for a selected unit: canonical representations, reference/redirect targets and necessary contextual material. A relevant dependency may reside in a base not selected for ordinary discovery. Accessing that dependency does not automatically add the other base or its unrelated units to discovery scope.

A dependency may be resolved only when consistent with the objective, explicit exclusions and existing source access permissions. If a canonical target or context cannot be accessed or verified, disclose the limitation and do not invent the missing content or imply full contextual understanding. Where the task requires a broader search, recommend or request an appropriate scope expansion rather than silently broadening it. A reference, context relationship or redirect is neither an access grant nor a source of action authority.

PEP: do not implement a new authorization engine or governance hierarchy in MVP. Respect source permissions and explicit restrictions now, and preserve the architectural distinction so later governance can enforce policies. This decision refines D003's contextual integrity requirement and D005's goal-oriented scoping without creating a new hierarchy of knowledge authority.

## Consumer security refinement

[D026](d026-consumer-security-and-provenance.md) establishes the permitted knowledge scope independently of discovery and resolution scopes. Consumer/operator policy can explicitly authorize bases or selected registry membership subject to allowed locations. Every target hop must be permitted before access; references and redirects cannot enlarge the permitted scope. Retrieval outside ordinary discovery remains possible only for authorized, relevant dependencies. Permission and identity verification do not establish trust in the source content.

## Follow-up

[D017](d017-source-locators-and-registry-free-resolution.md) establishes registry-assisted or direct base location. Determine exact lookup behavior and how to represent minimal contextual locators, scope limitations and chain failures. Test selected-base discovery with permitted, inaccessible and explicitly excluded cross-base dependencies. No implementation or enforcement capability is demonstrated by this decision.
