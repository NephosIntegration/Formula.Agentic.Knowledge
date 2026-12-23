---
type: Architecture Decision
title: "D024 — Human-first source documentation and maintainability"
description: "Require human-first code, script and schema documentation and maintainability review."
x-fak-source-id: d024-human-first-source-documentation-source.e2657f42-31a7-432c-b0d9-244da24c086d
status: draft
tags:
  - engineering
  - agentic-engineering
  - validation
---

# D024 — Human-first source documentation and maintainability

**Status:** Explicit founder requirement; effective upon approved merge as engineering standard ENG-DOC-01.

**Related:** [PIE and PEP](../foundations/01-foundations.md), [engineering conventions](../engineering/README.md), [ENG-DOC-01](../engineering/source-documentation.md).

The founder emphasized that AI-assisted implementation must not leave human maintainers dependent on their AI partner to understand what was built. Even experienced developers may not know a generated language, library or technique. Detailed inline explanation, documentation blocks, practical instruction and teaching-oriented comments are central to the way Formula.Agentic projects are developed, not optional niceties.

Adopt [ENG-DOC-01 — Human-first source documentation standard](../engineering/source-documentation.md) for maintained source, scripts, tests, schemas and supporting documentation. Prefer comprehensive human comprehension to a minimalist commenting philosophy, while keeping comments accurate and purposeful. Require source documentation and human maintenance review in the same change as implementation. This operationalizes PIE without adding speculative software or imposing a specific runtime under PEP.

This is a cross-cutting engineering and human maintainability requirement, not application runtime behavior. The canonical standard and contribution review checklist own its acceptance criteria; an artificial Gherkin scenario is not applicable. Implementation-related scenarios still follow the separate behavioral specification rules. No source code or script has been created by this decision.
