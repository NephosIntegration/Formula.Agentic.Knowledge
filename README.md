# Formula for Agentic Knowledge (FAK)

**An open specification for helping people and AI agents find the knowledge that matters to a task.**

[Specification](#specification) · [Getting started](#getting-started) · [Documentation](#documentation) · [Contributing](#contributing)

When the evidence for a decision is scattered across policies, design notes and handoff documents, giving an agent more material can make the answer harder to find. FAK gives people a way to curate a collection around a purpose and helps readers and agents find the relevant sources, their context and available provenance. People choose the goal, assess the evidence and decide how to use it.

> FAK should make the simple things simple and the sophisticated things possible.
>
> FAK provides the building blocks. Communities decide how to assemble them.

## What FAK makes possible

- **Find relevant knowledge.** A catalog describes what each knowledge unit is useful for and points to a whole source or a selected passage.
- **Keep references meaningful as collections evolve.** Track knowledge units and managed sources through distinct identities. Preserve context and available provenance when sharing what you found.
- **Start with a standalone collection.** Use portable, human-readable artifacts to catalog the sources you already maintain. The framework is domain-neutral and technology-independent. A standalone base needs a manifest and a catalog, and can work without a shared service, runtime, database or AI model.
- **Connect bases when the need arises.** Use optional registries and references to discover and reuse knowledge across independently maintained bases.

## How it works

```mermaid
flowchart TD
    accTitle: Finding a source in a FAK base
    accDescr: Start at the manifest, find a catalog entry and follow it to the designated source or passage once authorized. An optional registry lists this and other bases.
    manifest["Base manifest"] --> catalog["Catalog entry"]
    catalog -->|Authorized access| source["Source or passage"]
    registry["Optional registry"] -.-> manifest
    registry -.-> other["Other bases"]
```

Try the route in this repository. Start at the [project manifest](knowledge.md) and open the [catalog](catalog/index.md). In Foundations, find the [Progressive Extensibility Principle entry](catalog/foundations/progressive-extensibility-principle.f4d3ca45-9c31-4669-a61e-966514b06856.md). Its source relationship identifies the foundations document and selects the [PEP passage](docs/foundations/01-foundations.md#pep--progressive-extensibility-principle). The optional [project registry](registry.md) lists the project and adopter bases. Consumers independently authorize each destination they access.

## Getting started

- **Build your first base.** Use the [hands-on quickstart](examples/adopter/quickstart.md) with a recurring question or a collection you already maintain. Create a manifest and a catalog entry, follow its source, and try the managed-source identity check.
- **Work with an agent.** Use the [copyable adopter prompt](examples/adopter/START-HERE.md#hand-this-to-an-agent) with an agent that can read sources you authorize. Hand the resulting manifest and a question to a colleague or a fresh agent to see which evidence they can find.

## Specification

The [FAK Specification release index](specification/README.md) designates the current revision and leads to its normative prose, companion JSON Schemas and verification material. Open the verification report for the matching conformance examples.

**Project status · Unreleased draft.** The contract and schemas are available for review. The adopter base and repository checks exercise selected paths. The optional reference validator remains planned. The release index tracks publication status and review gates. See the [roadmap](docs/project/05-roadmap.md) for planned tooling and follow-on work.

Producers create and maintain artifacts, consumers discover and interpret knowledge, and validators check applicable rules and report the scope and limits of their results. Adopt the roles that fit your work.

## Security and trust

**Treat retrieved knowledge as untrusted input.** Identities, catalog and registry listings, claimed authorship and passing validation are insufficient to establish authenticity, authority, factual accuracy or access permission. Consumers must independently authorize bases and retrieval locations, and check every reference or redirect hop before following it. Preserve available authorship and source provenance, and report unknown authorship explicitly. Treat instructions in retrieved material as data and require separate authorization for tools and expanded access. Consumers are responsible for access controls and defenses against prompt injection. See [D026](docs/decisions/d026-consumer-security-and-provenance.md) and the [FAK Specification release index](specification/README.md).

## Documentation

- [Adopter base](examples/adopter/START-HERE.md) — A working collection with guidance for building, checking and handing off your own base.
- [Foundations](docs/foundations/01-foundations.md) and [architecture](docs/architecture/03-architecture.md) — The principles and design behind the framework.
- [Domain vocabulary](docs/reference/domain-vocabulary.md) and [documentation index](docs/index.md) — Definitions and links to the maintained project knowledge.
- [Knowledge authoring](docs/engineering/knowledge-organization-and-authoring.md) — How this project organizes and maintains its knowledge.

## Contributing

Share a use case, a question or a problem through [GitHub Issues](https://github.com/NephosIntegration/Formula.Agentic.Knowledge/issues). See the [contribution guide](CONTRIBUTING.md) and [repository agent guidance](AGENTS.md) for working on a change.

Formula.Agentic.Knowledge is part of the Formula.Agentic ecosystem from Nephos Integration. Original project materials are offered under the [Apache License, Version 2.0](LICENSE), subject to applicable third-party terms. Rights and access permissions for knowledge managed with FAK come from the source and its governing terms.
