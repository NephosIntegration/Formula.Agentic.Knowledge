---
type: Engineering Standard
title: Human-first source documentation standard (ENG-DOC-01)
description: "Required teaching-oriented source documentation and human maintainability review."
x-fak-source-id: human-first-source-documentation-source.26482730-8433-41b2-853f-366984aa26ec
status: draft
tags:
  - engineering
  - agentic-engineering
  - validation
---

# Human-first source documentation standard (ENG-DOC-01)

**Status:** Founder-required engineering standard; effective upon approved merge. Applies to all maintained Formula.Agentic engineering source and scripts in this repository, and is intended as reusable guidance for the wider ecosystem.

**Principles:** [PIE — Principle of Intellectual Elevation](../foundations/01-foundations.md), [PEP — Progressive Extensibility Principle](../foundations/01-foundations.md). See [engineering conventions](README.md).

## Purpose

AI-assisted development must leave humans able to understand, review, operate, debug, modify and maintain what is produced without depending on the agent that wrote it. A skilled software developer may still be unfamiliar with a particular language, runtime, library, idiom or implementation. Treat the source itself as a teaching and maintenance artifact, not merely instructions for a machine. Favor clear, substantial human-facing documentation even where a model can infer intent directly from code.

This is a required engineering quality standard, not an optional commenting preference. PEP limits speculative implementation; it does not justify omitting the explanation needed to maintain the implementation we actually create.

## Required documentation in maintained source

Use the documentation syntax and conventions appropriate to the language (docstrings, XML documentation comments, JSDoc/TSDoc, block or line comments, shell comments, or the equivalent). Give human readers sufficient context to learn the implementation without reverse-engineering it:

- **File/module/script documentation:** explain purpose, role in the system, intended use, important dependencies and assumptions, and how it relates to neighboring artifacts or requirements. For a runnable script, document invocation, prerequisites, inputs/configuration, outputs, exit behavior, filesystem/network side effects, examples, and safe failure/recovery concerns as applicable.
- **Public interfaces, functions and significant internal routines:** use documentation blocks that explain responsibility, parameters and their meaning, return values, expected errors, preconditions, invariants and side effects where relevant. Describe the reasoning and contract, not just the signature. For nontrivial internals, include enough documentation to allow a human maintainer to modify the routine safely.
- **Inline teaching comments:** explain the intent of meaningful steps, important algorithms, control flow, unfamiliar language/runtime idioms, non-obvious syntax, external library behavior, assumptions, trade-offs and why a design or safeguard exists. Prefer readable, annotated code over clever compact code. Explain failure branches, identity/scope checks, data transformations and boundaries. Use clear language for a developer who may be new to this technology. Do not assume a readable function name or type signature is sufficient documentation.
- **Tests and fixtures:** describe the scenario, why it matters, expected behavior or invariant, and how inputs demonstrate it, including meaningful failure/boundary cases. Link requirement/scenario IDs when helpful for traceability.
- **Schemas, configuration and other source artifacts:** use descriptions, comments and examples in the supported format. If a format prohibits comments, use its native documentation/description fields or a colocated human-readable explanation rather than make the artifact invalid. Document generated artifact source and regeneration steps; do not hand-edit generated output or third-party code merely to add comments.
- **Usage and maintenance guidance:** supplement the inline documentation with concise project-local tutorials, operational steps or troubleshooting guides when a component cannot be adequately explained in code. Include practical examples and verification commands; link authoritative specs rather than repeating normative contracts.

Heavy documentation means meaningful explanatory coverage, not an arbitrary comment-to-code ratio. Simple code needs enough explanation for its purpose and context; complex or unfamiliar code merits more teaching detail. Avoid stale comments, unrelated essays, misleading assurances or repetitive paraphrases of obvious operations. Do not expose credentials or private source information in documentation. Update comments, doc blocks and guides in the same change as the behavior they describe.

## Human review and acceptance

A source contribution is not review-ready solely because it builds or its tests pass. The maintainer should be able to:

- Understand the problem and architecture, identify where to make a change, and explain the non-obvious implementation steps.
- Run the component or script using documented instructions, predict meaningful outputs and side effects, and understand failures and how to investigate them.
- Identify its dependencies, constraints, relevant contracts and validation evidence.
- Modify the maintained source with reasonable confidence without requiring the AI to interpret its own previous work.

Review source documentation as part of every source/script change, alongside the applicable requirement/specification and evidence. Automated documentation checks may assist where appropriate, but comment count or generated API documentation alone cannot demonstrate human understanding. Record material documentation gaps and address them before considering the contribution ready for human review.

No requirement is introduced to reproduce proprietary documentation, use a particular language, adopt a documentation generator, or implement a service. This standard applies to small feasibility scripts and tests as well as production code.
