# Proposal

## Why

FAK has an agreed architecture and working examples, but independent adopters need a versioned contract they can implement and assess consistently. The initial draft should make a standalone base simple to operate while preserving the building blocks for independently governed federation.

## What Changes

- Establish the public FAK Specification `0.1.0-draft.1` with normative prose, JSON Schema Draft 2020-12 companions and positive and negative examples with scoped expected outcomes.
- Specify the OKF Markdown artifacts, YAML-to-logical-data boundary, version inheritance, scheme-neutral identity, catalog entry roles, declared relationships and designated metadata extensions. Trace the contract to D014, D015, D020, D021, D023, D025, D027, D028 and D030 and the corresponding candidate MVP scenarios.
- Specify recursive catalog participation and authorized discovery and resolution, including optional registries, mixed supported versions, provenance and incomplete assessments. Use D016, D017, D019, D022, D023, D025 and D026 for the applicable boundaries.
- Review prose, schemas and examples together. Exercise their structural portions with existing schema tooling and document expected outcomes for checks outside JSON Schema. Use the five architectural scenario exercises to challenge unnecessary constraints and verify that optional behavior stays optional.
- Preserve the difference between catalog participation and current membership, discovery and targeted resolution, and authorization policy and registry admission. Make evidence claims testable without imposing a result serialization.
- Defer production validators, resolvers and remote provider adapters to separate work. Exclude services, capability negotiation, governance enforcement, mandatory registries or vocabularies, migration machinery and formal publication.

## Capabilities

### New Capabilities

- **`fak-artifact-contract`** covers the file-backed representations, logical data, versioning and core versus extension fields.
- **`fak-identity-and-relationships`** covers identity equality, qualified addresses, catalog roles, source identity and relationship integrity.
- **`fak-scoped-discovery`** covers catalog participation, authorized lookup, optional federation and attributed consumption.
- **`fak-conformance-assessment`** covers role-specific conformance claims, assessment outcomes and the evidence delivered with the contract.

### Modified Capabilities

None. The OpenSpec workspace has no maintained capabilities yet.

## Impact

The change delivers a version directory with bundled prose and schemas, its version-matched conformance examples, and a stable cataloged release index, with focused updates to documentation and traceability. D028 assigns normative authority to the public prose and structural schemas together. OpenSpec tracks development acceptance and future implementation behavior. The current PyYAML fixture checks and pinned OKF runs supply scoped feasibility evidence. There is no released compatibility commitment, production dependency or runtime change in this proposal. Rights and notices review and prose–schema reconciliation remain publication gates under D028 and D031.
