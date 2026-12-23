# Feasibility exercise — First project knowledge base

**Historical evidence:** this report retains the field names used during that exercise. D028 subsequently adopted `x-fak-source-id` in active drafts; see the current logical model and feasibility scripts, not the old manual identity procedure, for present checks.

> Historical evidence for the pre-D027 draft (shared unit/document identity and flat entry fields). For current contracts and reproducible results see [unit/source refactor](unit-source-refactor.md). The original results below are retained, not claims about the new draft.

**Status:** Observed pilot results; not a released schema, implemented Formula validator, or approval to adopt all project documents. Date: 2026-12-20.

## Objective and setup

Dogfood two existing repository documents without copying their bodies: [foundations](../foundations/01-foundations.md) and [ENG-DOC-01](../engineering/source-documentation.md). Their OKF frontmatter uses the agreed `x-formula-asset-id` extension, with matching UUIDs and discovery summaries in the [original single-file pilot catalog](https://github.com/NephosIntegration/Formula.Agentic.Knowledge/blob/b5fe920dd2cf3168ba309a2019460de0d0ca2227/catalog/assets.yml), now split into individual records in [catalog/](../../catalog/). The then-current root manifest (now represented by [knowledge.md](../../knowledge.md)) was illustrative. Its `contract_version: "0.1-draft"`, YAML field shapes, initial one-file catalog (superseded by the per-record layout below) and base-relative source paths are feasibility selections, not finalized serialization. The [docs index](../index.md) declares native OKF v0.3, independently of the candidate Formula contract. Other project documents and operational Markdown are not converted merely to satisfy this experiment.

Both embedded concepts use `status: draft` during this pilot review; no generation, verification or freshness claims are invented. The pre-existing body and decision statuses remain unchanged. Intentional adoption remains separate from native OKF lifecycle metadata.

The scratch snapshot was based on branch commit `61cbcdb5a148e72a81748635e40efa2cbdab8591` plus the pilot files. Inspected and ran upstream [validate.py](https://github.com/open-knowledge-format/open-knowledge-format/blob/dfef2d1572aba0f9a1b7d305f6cf02836b62cce1/skills/okf-generate/scripts/validate.py) and [scan.py](https://github.com/open-knowledge-format/open-knowledge-format/blob/dfef2d1572aba0f9a1b7d305f6cf02836b62cce1/skills/okf-consume/scripts/scan.py) at OKF repository revision `dfef2d1572aba0f9a1b7d305f6cf02836b62cce1`, with Python 3.12.16 and installed PyYAML 6.0.3. No upstream code or dependency was added to this repository. No network fetching or content execution occurred during the checks.

## Results

| Check | Observed outcome |
|---|---|
| Native OKF validation (non-strict) | Exit 0; 0 errors; 23 W120 warnings for non-concept Markdown in the final local pilot snapshot, including this report. |
| Native OKF scanning | 2 concepts (both draft and unverified); 23 non-concept Markdown files. |
| Formula pilot identity check | Both records have distinct canonical UUIDs and their embedded document UUID/title/description match catalog values. |
| Missing Formula ID negative control | In a temporary copy, removing the foundations concept's `x-formula-asset-id` still yielded native OKF exit 0 and 0 errors; one-off Formula identity assertion detected the missing field. The original files remained unchanged. |

The first scratch run (before adding this report) had 22 W120 findings; the additional non-concept report accounts for the final snapshot's 23. The scanner reports a `current` boolean of true for both draft documents, so the pilot does not equate that signal with reviewed, adopted or appropriate-for-use content. No strict-mode success is claimed: intentionally unconverted Markdown yields warnings. Native OKF pass is not complete Formula conformance, and the one-off check is not the planned reusable validator, duplicate-key parser, or formal schema validation.

To reproduce native checks after obtaining the pinned scripts in a separate scratch directory, install no project dependency unless needed and run from the candidate base root:

```shell
# Use a known as-of instant to make date-sensitive findings repeatable.
python /path/to/pinned/validate.py docs --json --now 2026-12-20T00:00:00Z
python /path/to/pinned/scan.py docs --json --now 2026-12-20T00:00:00Z
```

For the manual Formula-specific assertion, parse `knowledge.yml`, follow its `catalog` locator, enumerate the individual YAML record files in the pilot directory and compare each record's UUID (suffix after the final period) with the `x-formula-asset-id` in the source frontmatter. Compare title/description projections, ensure both canonical UUIDs are distinct and confirm the embedded paths remain inside the bundle. Repeat with the Formula asset ID removed **only in a scratch copy** to see the independent native/Formula boundary.

## What this proves and what is still open

The chosen incremental bundle layout allows selected actual project documents to be OKF concepts while other documentation stays in its native form. The upstream validator tolerates that mixed layout with explicit warnings; the native scanner exposes the selected subset and separates unconverted files. The Formula ID extension is accepted by native validation but not enforced, and the scanner's own path-based `id` is not the Formula UUID. Formula must separately validate its logical identities and projections.

This exercise does not establish finalized schema grammar, registry-assisted or registry-free federation, cross-base redirects, source-specific selectors, external verification, automatic synchronization, or production validator behavior. The subsequent [federation pilot](federation-pilot.md) covers initial catalog-only, registry/reference and relocation/failure exercises separately. Review of draft schema field choices remains necessary before OpenSpec. Preserve the two original document bodies; broader OKF conversion is a separate reviewed activity.

## Follow-up — Collective catalog layout

The maintainer preferred a directory of individual YAML records instead of a monolithic list, to improve independent maintenance and avoid one large asset file. See [D025](../decisions/d025-file-backed-collective-catalog.md). The same base and two asset UUIDs are preserved. The manifest now locates `catalog/`, containing foundations and human-first source documentation as separate YAML records. Their [current foundations entry](../../catalog/foundations/project-foundations.db5f8805-110c-48f1-868e-5a6135ccdb2a.md) and [current documentation entry](../../catalog/engineering/human-first-source-documentation.1b681676-f4aa-43e3-a38a-fa041bbc4fcb.md) use the later D025 Markdown representation. No aggregate index is maintained. The illustrative filenames use readable descriptor.UUID; the record's ID is authoritative.

Retested the revised snapshot: native OKF validator exit 0, zero errors, 24 W120 warnings (the added unconverted D025 explains the additional warning); scanner found the same two concepts and 24 non-concept Markdown files. One-off directory enumeration confirmed two distinct canonical UUIDs, matching source IDs, title and description projections, and exact equivalence of the old list's records to the new individual files. This is evidence for the layout adjustment, not an implemented general catalog reader or performance benchmark.
