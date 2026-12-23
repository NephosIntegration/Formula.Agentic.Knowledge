---
type: Knowledge Base Registry
title: Formula.Agentic.Knowledge feasibility registry
description: Local discovery example connecting the project and catalog-only reference library.
x-fak-registry:
  contract_version: 0.1.0-draft.1
  id: feasibility-registry.9f235283-4861-4c72-952d-0b13735d1016
  bases:
  - id: formula-knowledge.19e9283e-88ab-4e26-9107-6ca55baec410
    title: Formula.Agentic.Knowledge project knowledge
    description: Selected project knowledge and engineering standards for the project's own dogfooding.
    location: ../../knowledge.md
    attributes:
      purpose: project-knowledge
  - id: reference-library.c8e1ad1b-d5da-4aad-be48-e55a4c3aae2f
    title: Reference Library
    description: Selected engineering and provenance references for the federation feasibility exercise.
    location: catalog-only/knowledge.md
    attributes:
      purpose: feasibility
  attributes:
    purpose: feasibility
---

# Feasibility bases

This registry connects the [project knowledge base](../../knowledge.md) and the [Reference Library](catalog-only/knowledge.md) for the local federation exercise.
