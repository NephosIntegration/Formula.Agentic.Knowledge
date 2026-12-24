---
type: Knowledge Base Registry
title: Adopter example registry
description: Discover the local adopter base and the upstream Formula.Agentic.Knowledge base.
x-fak-registry:
  contract_version: 0.1.0-draft.1
  id: adopter-registry.91a1e28a-b750-4932-a7b9-c7388eb4eb5f
  bases:
  - id: fak-adopter.ed181f03-9184-4a22-badb-12cc264a46e3
    title: FAK adopter knowledge
    description: Build and test a small FAK base around a question your organization needs to answer.
    location: knowledge.md
  - id: formula-knowledge.19e9283e-88ab-4e26-9107-6ca55baec410
    title: Formula.Agentic.Knowledge project knowledge
    description: Selected project knowledge and engineering standards for the project's own dogfooding.
    location: https://raw.githubusercontent.com/NephosIntegration/Formula.Agentic.Knowledge/refs/heads/main/knowledge.md
---

# Adopter example registry

A registry is a list of bases a reader can discover. Start with the [adopter manifest](knowledge.md) to use the copy you have. The [Formula.Agentic.Knowledge manifest](https://github.com/NephosIntegration/Formula.Agentic.Knowledge/blob/main/knowledge.md) is the upstream base. It requires authorized online access.

## What to put in a registry

Use `type: Knowledge Base Registry` in the outer frontmatter. Give the registry a title, its own stable identity and a contract version. Put one descriptor per base under `x-fak-registry.bases`, with the base’s manifest ID, title, description, and locator. Use the base identity from its manifest. A relative base locator is resolved from the registry file. This registry demonstrates a local path that travels with the kit and a fully specified upstream URL.

## How to use it

Choose the base that fits your question, open its permitted manifest, and check that its ID matches the listing. Continue from that manifest to its catalog. For example, select the local adopter base to find the [quickstart entry](catalog/quickstart.md), or use the upstream descriptor to help locate the target base of the [authoring guidance reference](catalog/project-authoring.md).

You can use the adopter base directly from its manifest when offline. A registry listing provides a discovery route. Readers still need permission and a supported way to open each listed location. If the upstream base is unavailable, leave that route unverified and continue with the local workflows.
