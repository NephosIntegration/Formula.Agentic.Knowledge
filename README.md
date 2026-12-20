# Formula.Agentic.Knowledge

A domain-neutral, service-optional framework for organizing, governing, discovering, managing and consuming knowledge in human and agentic environments.

**Status:** Foundational discovery and proposed architecture, draft 0.1 — December 20, 2026. No implementation or final interchange schema is included.

## Why this exists

AI can help people think, investigate and implement ideas at unprecedented speed. Its breadth also makes intentional focus important. Durable, curated knowledge gives humans and agents a shared context through which to pursue specific objectives, without outsourcing human judgment.

Formula.Agentic.Knowledge explores a simple, portable way to maintain independently managed knowledge bases, discover relevant assets, preserve their context and provenance, and improve them through intentional human-agent collaboration.

## Design direction

- Domain-neutral; human and agent consumption are both first-class.
- Individual-first, collaboration-ready.
- Independent knowledge bases; optional registries for goal-oriented federation.
- Stable logical identities distinct from physical storage and organizational boundaries.
- One canonical asset may be referenced by multiple bases.
- Declarative contracts, portable workflow guidance and deterministic validation.
- Service optional; no required database, API, daemon or centralized installation.

We follow the **Progressive Extensibility Principle (PEP)** and the **Principle of Intellectual Elevation (PIE)**.

## Documentation

Start with [foundations](docs/01-foundations.md), then review the [conceptual architecture](docs/03-architecture.md).

| Document | Purpose |
|---|---|
| [01 — Foundations](docs/01-foundations.md) | Vision, ecosystem, founder's reflections and principles |
| [02 — Discovery and decisions](docs/02-discovery-and-decisions.md) | Reviewed conversation, decision register, alternatives and rationale |
| [03 — Architecture](docs/03-architecture.md) | Proposed conceptual/logical model, responsibilities and boundaries |
| [04 — MVP requirements and scenarios](docs/04-mvp-requirements.md) | Candidate behavioral specifications and acceptance scenarios |
| [05 — Roadmap and open decisions](docs/05-roadmap.md) | Next steps, unresolved design issues, risks and deferred capabilities |

## Engineering and contribution conventions

This repository is the initial adopter of the proposed Formula.Agentic-wide [engineering conventions](docs/engineering/README.md). See [CONTRIBUTING.md](CONTRIBUTING.md) for maintenance and review practices and [AGENTS.md](AGENTS.md) for repository-aware agent guidance.

## Current phase

This is an architectural baseline for discussion, not a release or a claim of conformance. The next step is architecture review and a small set of contract feasibility exercises, followed by OpenSpec proposals and incremental implementation. Nothing here requires a particular agent host, programming language, storage vendor or distribution tool.

The intended project home is the independently maintained Nephos Integration repository named `Formula.Agentic.Knowledge`. This package contains no proprietary business or organization implementation or credentials; it is a synthesis of the independent Formula discovery discussion.
