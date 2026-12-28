---
type: Knowledge Base Registry
title: Formula.Agentic.Knowledge project registry
description: Discover the FAK project, adopter and independent conformance tooling knowledge bases.
x-fak-registry:
  contract_version: 0.1.0-draft.1
  id: project-registry.dca2992c-4815-4471-b4be-1c9cc7ed1da1
  bases:
  - id: formula-knowledge.19e9283e-88ab-4e26-9107-6ca55baec410
    title: Formula.Agentic.Knowledge project knowledge
    description: Selected project knowledge and engineering standards for the project's own dogfooding.
    location: knowledge.md
  - id: fak-adopter.ed181f03-9184-4a22-badb-12cc264a46e3
    title: FAK adopter knowledge
    description: Build and test a small FAK base around a question your organization needs to answer.
    location: examples/adopter/knowledge.md
  - id: fak-conform.e68de143-10b7-4853-93dc-9a1d87f08baa
    title: FAK Conformance CLI project knowledge
    description: Discover the independent fak-conform project's requirements, architecture, research and release planning.
    location: https://raw.githubusercontent.com/NephosIntegration/Formula.Agentic.Knowledge.CLI.Conformance/refs/heads/main/knowledge.md
---

# Project knowledge registry

This optional registry lists the [Formula.Agentic.Knowledge base](knowledge.md), the [adopter base](examples/adopter/knowledge.md) and the independent [fak-conform project base](https://github.com/NephosIntegration/Formula.Agentic.Knowledge.CLI.Conformance/blob/main/knowledge.md). The [tooling note](docs/tooling/fak-conform.md) explains fak-conform's status and relationship to the specification.

The project maintains this registry as an example of registry adoption. Listing a base helps a reader find it. The listing does not transfer governance, verify every catalog relationship, or grant permission to retrieve the base's sources. Consumers establish their own permitted scope and access policy before following a listed location. A base can still participate in FAK without appearing in this registry.

The [feasibility registry](examples/feasibility/registry.md) is a separate example with synthetic federation fixtures.
