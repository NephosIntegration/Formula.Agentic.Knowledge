# Architecture: [scope / system]

**Status:** Proposed | Accepted | Superseded  
**Audience:** [stakeholders]  
**Related:** [requirements, decisions, research, specifications]

Use the [knowledge authoring standard](../knowledge-organization-and-authoring.md) when adopting this document into the project catalog.

## Purpose and drivers

Problem, objectives, stakeholders, constraints, quality attributes and non-goals. Distinguish baseline, target and any transitional state where relevant.

## Context and boundaries

Name the system of interest; describe responsibilities, users, external dependencies and exclusions. Use [C4 context DOT](c4-context.dot) or the illustrative Mermaid flowchart:

```mermaid
flowchart LR
    P["Person: Maintainer"] -->|"Uses"| S["Software system: System of interest"]
    S -->|"Reads / writes via agreed interface"| E["External software system"]
```

## Logical design and views

Describe key concepts, responsibilities and relationships. Show the smallest useful set of views, with titles, scope, status and directional labels. Choose a [container DOT view](c4-container.dot) only when real runtime/data boundaries exist; add component, sequence or lifecycle diagrams when useful. Record data ownership, interfaces, failure behavior, trust boundaries and quality attributes as applicable. Avoid duplicating authoritative specifications.

## Alternatives and decisions

Link relevant ADRs, summarize trade-offs and record open assumptions. Identify deferred options under PEP.

## Requirements and validation

Link applicable requirement/spec IDs, describe how design satisfies them, and link evidence when available. Record gaps and risks; distinguish proposed and verified behavior.

## Implementation considerations

Outline incremental delivery, dependencies, migration or rollout if needed; link OpenSpec changes and roadmap rather than duplicating task lists. Address the human maintainability quality requirement in [ENG-DOC-01](../source-documentation.md): how source, scripts, interfaces, examples and non-obvious implementation choices will be documented for human learning and maintenance, including applicable review evidence.
