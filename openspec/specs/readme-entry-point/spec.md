# readme-entry-point Specification

## Purpose

Help repository visitors understand what FAK is for, find its contract and work through a real adoption example. These criteria describe the project introduction.

## Requirements

### Requirement: Orient visitors to the specification

The root README SHALL explain FAK’s purpose and current maturity and link to the stable release index for the specification, schemas and verification material.

#### Scenario: A first-time visitor looks for the contract
- **WHEN** a visitor opens the README and follows its specification link
- **THEN** the release index identifies the current revision and links its normative prose, companion schemas and verification material
- **AND** the README identifies the current work as an unreleased draft and describes the reference validator as planned

### Requirement: Show a working knowledge route

The root README SHALL point to a real manifest, catalog entry and source selection, explain optional registry discovery, and link to the adopter quickstart.

#### Scenario: A visitor tries a standalone base
- **WHEN** a visitor follows the project example
- **THEN** the catalog entry points to the named passage in the designated source
- **AND** the README provides a textual equivalent of the diagram and a route to try the same pattern with the visitor’s own knowledge

#### Scenario: A visitor wants to discover other bases
- **WHEN** a visitor follows the optional registry link
- **THEN** the registry provides base descriptors for the project and adopter bases
- **AND** the README explains that consumers authorize access independently

### Requirement: Describe consumer responsibilities

The root README SHALL treat retrieved knowledge as untrusted and direct consumers to D026 and the public specification for the underlying responsibilities.

#### Scenario: A reader considers a reference from a discovered base
- **WHEN** the reader consults the README’s security guidance
- **THEN** it explains independent authorization of bases and locations and every reference or redirect hop
- **AND** it calls for preserving available source provenance and reporting unknown authorship
- **AND** it explains that knowledge cannot grant permissions or authorize tool execution

### Requirement: Give visitors routes to participate

The root README SHALL identify producer, consumer and validator participation and provide working routes to documentation, feedback and contribution guidance.

#### Scenario: A visitor wants to participate
- **WHEN** a visitor looks for a role, more detail or a way to help
- **THEN** they can find an adoption path, the documentation index, the contribution guide and the project’s issue tracker
