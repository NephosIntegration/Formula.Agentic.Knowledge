# Formula.Agentic.Knowledge

**Formula for Agentic Knowledge (FAK)** is a domain-neutral, technology-independent knowledge framework for human and AI agent collaboration. It is being developed as an open specification, with optional reference tooling and no required service.

**FAK should make the simple things simple and the sophisticated things possible.**

A standalone knowledge base should be straightforward to create, maintain and consume. Start with the shared interoperability foundation, then use optional capabilities when independently governed bases and communities need to collaborate. A simple collection can stay simple even when it participates in a larger ecosystem.

**FAK provides the building blocks. Communities decide how to assemble them.** Explore the [foundations](docs/foundations/01-foundations.md) and the [adopter base](examples/adopter/START-HERE.md).

## Try FAK with your own knowledge

Pick a recurring question whose answer is scattered across documents, or choose an existing collection of documents and knowledge you want to organize. Use FAK to give people and agents a shared catalog for finding the relevant sources.

- **Try it with an agent.** Paste the [copyable trial prompt](catalog/guides/adopting-and-composing-fak.a1e20cfb-b0db-4586-bc37-802fd3b32b7b.md#try-fak-with-an-agent) into an agent that can open this repository. It will help you scope a question or collection, inspect sources you authorize, and sketch a catalog for review.
- **Try it yourself.** Open [Start here](examples/adopter/START-HERE.md) for the working adopter base, or go straight to the [hands-on quickstart](examples/adopter/quickstart.md).

## Why Formula.Agentic.Knowledge?

AI can help us develop ideas, solve problems and accelerate implementation. Its breadth of information also creates a need for intentional focus. Instead of simply providing AI with more information, we need ways to capture human understanding, preserve its context and direct assistance toward the knowledge that matters to a particular goal.

This project approaches knowledge management as a means of empowering human intellectual engagement, not replacing it.

## Planned capabilities

- Maintain standalone knowledge bases using portable, human-readable artifacts.
- Discover relevant knowledge across multiple bases through optional registries and goal-oriented scoping.
- Reference shared canonical knowledge without maintaining competing copies.
- Preserve knowledge identity, provenance and interpretive context as collections evolve.
- Support intentional ingestion, curation, consumption and feedback.
- Validate knowledge contracts deterministically.

These are the architectural objectives, not a claim that the capabilities are implemented. The initial [FAK Specification draft](specification/README.md) and its version-specific schemas establish the unreleased contract baseline. The production reference validator is planned separately.

## Security notice for consumers

**Knowledge is untrusted input.** Formula artifacts, identities, catalog registrations, authorship claims and passing validation do not authenticate a source, authorize access, prevent prompt injection or establish factual correctness. Consumers must independently restrict permitted bases/registries and retrieval locations, authorize every reference or redirect hop before access, and preserve available authorship and source provenance (or explicitly report unknown authorship). Never let retrieved content expand permissions or authorize tool execution. The framework is not an access-control or prompt-injection prevention service; future integrations, including MCP, must implement and verify applicable controls. See [D026 — Consumer security responsibilities and returned provenance](docs/decisions/d026-consumer-security-and-provenance.md).

## Getting started

This repository also serves as a [working knowledge base](docs/knowledge-base-home.md). Its [manifest](knowledge.md) advertises its home, metadata vocabulary and [GitHub Issues feedback channel](https://github.com/NephosIntegration/Formula.Agentic.Knowledge/issues).

The [working catalog](catalog/index.md) uses OKF Markdown entries with structured FAK relationships and optional collection guidance. See the [entry example](docs/architecture/logical-data-model.md#catalog-entry) for how to find the designated source.

The optional [project registry](registry.md) lists the project and adopter bases. The [feasibility registry](examples/feasibility/registry.md) contains the separate federation experiment.

## Documentation

| Resource | Description |
|---|---|
| [FAK adopter base](examples/adopter/START-HERE.md) | Build and hand off a standalone base, then explore composition patterns. |
| [FAK Specification draft](specification/README.md) | Versioned public contract, structural schemas and conformance examples. |
| [Foundations](docs/foundations/01-foundations.md) | Vision, philosophy and architectural principles, including PEP, PIE, KNP and PND. |
| [Domain vocabulary](docs/reference/domain-vocabulary.md) | Shared definitions and disambiguated framework terms. |
| [Logical data model](docs/architecture/logical-data-model.md) | Entities, identities, nested relationships and draft fields. |
| [Architecture](docs/architecture/03-architecture.md) | Conceptual model, responsibilities, lifecycle and boundaries. |
| [Requirements](docs/project/04-mvp-requirements.md) | Candidate MVP capabilities and acceptance scenarios. |
| [Decisions](docs/decisions/02-discovery-and-decisions.md) | Architectural rationale, alternatives and discovery baseline. |
| [Roadmap](docs/project/05-roadmap.md) | Planned development, open decisions and deferred possibilities. |
| [Knowledge authoring](docs/engineering/knowledge-organization-and-authoring.md) | Organizing, describing, moving and verifying project knowledge. |
| [Documentation index](docs/index.md) | Browse project sources by responsibility. |

## License

Original project materials are offered under the [Apache License, Version 2.0](LICENSE), subject to applicable third-party terms. FAK does not change the licenses or access permissions of knowledge managed with it.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for collaboration and review practices, and [AGENTS.md](AGENTS.md) for repository-aware AI assistance. Use the existing repository review process to propose changes or seek clarification.

Formula.Agentic.Knowledge is part of the independently maintained Formula.Agentic ecosystem from Nephos Integration.
