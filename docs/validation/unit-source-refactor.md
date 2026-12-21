# Unit/source identity and nested relationship feasibility

**Status:** Observed local feasibility for the D027 branch draft, not production conformance or a release. The previous validation reports retain their historical results for 0.1-draft.

## What changed

The 22 previously cataloged units retain their UUIDs. Each adopted source now owns a separate, freshly generated source UUID in OKF frontmatter. Three new documents (domain vocabulary, logical data model and D027) are cataloged. PEP and KNP each have a new independent catalog entry selecting their section within the existing foundations source, alongside the whole-source entry. No knowledge content was copied to create those two selections. The project now contains 25 managed sources and 27 canonical unit entries. The catalog-only base continues to carry one membership reference and one native external entry.

The unreleased manifest and registry contract version is 0.2-draft. The address segment is unit rather than asset. The existing old draft is not a supported compatibility format; Git retains the earlier state. The examples continue to use per-entry YAML without a second source directory.

## Reproduce

From the repository root with Python and PyYAML already available:

```sh
python examples/feasibility/check-project-knowledge.py
python examples/feasibility/check-pilot.py
python /path/to/pinned/validate.py docs --json --now 2026-12-20T00:00:00Z
python /path/to/pinned/scan.py docs --json --now 2026-12-20T00:00:00Z
```

Reuse the exact upstream OKF tools identified in the [first pilot](dogfood-pilot.md); no new runtime dependency is introduced. The two project scripts operate only on local fixtures (temporary copies for mutations). Run the federation script without Python optimization so its assertions remain active.

## Observations

- Project inventory: 25 managed OKF sources and 27 distinct canonical unit UUIDs; 25 independent source UUIDs; all source-ID relationships and native index entries agree. Whole-source entries use the project-local literal projection convention; selected entries need not mirror source summaries.
- Federation: 17 checks passed, including the 12 original checks translated to the nested shape and five added checks: distinct selected units sharing a source, wrong explicit source UUID, missing explicit source ID, stale shared locator, and relocation with all affected identities preserved. No external source retrieval.
- Native OKF validator: exit 0, 36 Markdown files checked, zero errors and eight W120 warnings (four intentional non-concept templates and four validation reports). Scanner: exit 0, 25 draft and unverified concepts, eight intentional non-concepts. Strict warning-free conformance is not claimed.

## Limitations

The inventory script is project-specific, not a generic validator; the federation exercise does not implement strict YAML parsing, all nested field constraints, global ambiguity detection, full address syntax, provider support, general fallback policy, access-control enforcement, or provenance/semantic verification. Source selections remain descriptive; the fixture confirms their independent identity and preservation, not arbitrary selection interpretation. The local boundary and excluded-base tests do not establish authorization security. No migration service, separate source catalog, inline source, OpenSpec installation or production implementation is introduced.
