# Proposal

## Why

A reader given a base root needs a deterministic manifest path while leaving ordinary catalog filenames flexible. [FAK Issue #20](https://github.com/NephosIntegration/Formula.Agentic.Knowledge/issues/20)

## What Changes

- Require exactly `knowledge.md` at a file-backed Markdown base root and exactly `registry.md` at the declared location of an adopted file-backed Markdown registry.
- Check directory-entry names separately from content and keep catalog membership independent of registry selection.
- Refine the unreleased draft in place. Align D021, OpenSpec, examples and adopter guidance.

## Capabilities

### Modified Capabilities

- `fak-artifact-contract` defines the exact artifact names, separate from envelope and projected record checks.
- `fak-scoped-discovery` applies the filename contract to local locators, catalog eligibility and optional boundary evidence.
- `fak-conformance-assessment` distinguishes established filename failures from unverified checks and logical schema results.

## Impact

Adopters using alternate names can rename the files or provide authorized links through the exact entries, then update affected locators. Logical identities and the existing schema shapes are preserved. Founder approval gates adoption. The separate fak-conform project owns its pin, implementation and evidence.
