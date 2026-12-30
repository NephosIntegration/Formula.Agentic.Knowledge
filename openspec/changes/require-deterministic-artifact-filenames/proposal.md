# Proposal

## Why

[FAK Issue #20](https://github.com/NephosIntegration/Formula.Agentic.Knowledge/issues/20) identifies a mismatch found during fak-conform Increment 02A review. The approved draft treats manifest and registry names as conventions. A reader given a base root needs a deterministic manifest path without scanning unrelated documents for matching frontmatter.

## What Changes

- Require exactly `knowledge.md` at a file-backed Markdown base root and exactly `registry.md` at the declared location of an adopted file-backed Markdown registry.
- Define what exact filename evidence establishes at a selected root and at relevant nested boundaries. Keep authorization, independent membership and reverse reconciliation under their existing rules.
- Refine the unreleased draft in place. Align the architecture, D021, acceptance scenarios, examples and traceability.

## Capabilities

### Modified Capabilities

- `fak-artifact-contract` defines the exact artifact names, separate from envelope and projected record checks.
- `fak-scoped-discovery` applies the filename contract to local locators, catalog eligibility and optional boundary evidence.
- `fak-conformance-assessment` distinguishes established filename failures from unverified checks and logical schema results.

## Impact

Any adopter with an alternate manifest or registry spelling must rename the file and repair affected locators and links. Logical identities and the existing schema shapes are preserved. Founder approval gates adoption. The separate fak-conform project owns its pin, implementation and evidence.
