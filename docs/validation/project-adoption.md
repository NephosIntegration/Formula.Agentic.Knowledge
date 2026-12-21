# Project documentation adoption — OKF dogfooding

> Historical evidence for the pre-D027 draft (shared unit/document identity and flat entry fields). For current contracts and reproducible results see [unit/source refactor](unit-source-refactor.md). The original results below are retained, not claims about the new draft.

**Status:** Observed feasibility evidence, not a release, formal schema conformance or implementation approval. Date: 2026-12-20.

## Inventory and scope

The [first pilot](dogfood-pilot.md) and [federation pilot](federation-pilot.md) preceded this incremental adoption under D012 and D025. Retain the root base UUID and the two original asset IDs. Adopt 19 more knowledge-bearing Markdown documents in place, one canonical record per document:

| Category | Documents | Treatment |
|---|---:|---|
| Foundations | 1 | Existing OKF concept and ID unchanged |
| Decision register, architecture, requirements, roadmap | 4 | Add OKF frontmatter and catalog records |
| Individual decisions D012–D025 | 14 | Add OKF frontmatter and catalog records; preserve decision IDs |
| Engineering conventions and ENG-DOC-01 | 2 | Adopt the substantive engineering handbook in place, retaining its README filename; existing standard and ID unchanged |
| Navigation indexes | 3 | OKF directory navigation, not knowledge assets or duplicate membership catalogs |
| Native repository files | 3 | Repository README, AGENTS and CONTRIBUTING stay native and outside the bundle |
| Engineering templates | 6 | Four Markdown templates and two DOT templates stay native |
| Validation reports | 3 | Point-in-time evidence linked from maintained knowledge; intentionally not independently adopted concepts in this increment |

All 19 added IDs use fresh immutable UUIDs and readable descriptors. Do not derive identity from filenames or renumber D001–D025 or MVP-01–MVP-08. All 21 concepts declare native `status: draft` during branch review, without inventing verification, generation or freshness evidence. Existing document body status and scope remain authoritative for the meaning of an approved decision or proposed specification. These deliberately conservative native lifecycle signals do not replace intentional catalog adoption.

The root docs index and two subdirectory indexes provide native OKF navigation independently of the collective Formula catalog. The root index advertises the bundle rather than becoming another asset. Root repository introduction and tooling instructions remain untouched. The adoption maintains document bodies verbatim except for a targeted roadmap link/status update; no existing Gherkin scenarios or architectural decisions are rewritten. Historical reports remain outside ordinary catalog discovery but accessible through links, preserving evidence without equating observed fixture behavior with normative requirements.

## Reproduce the checks

Use the pinned upstream scripts and instructions in [first pilot](dogfood-pilot.md), Python 3.12 and PyYAML. From the repository root:

```sh
python /path/to/pinned/validate.py docs --json --now 2026-12-20T00:00:00Z
python /path/to/pinned/scan.py docs --json --now 2026-12-20T00:00:00Z
python examples/feasibility/check-project-knowledge.py
python examples/feasibility/check-pilot.py
```

## Results

| Check | Observed outcome |
|---|---|
| Native OKF validator | Exit 0; 31 Markdown files checked; 0 errors; 7 W120 warnings (four Markdown templates and three validation reports). |
| Native OKF scanner | Exit 0; 21 concepts selected, 21 draft and unverified, 7 intentional non-concepts. |
| Project inventory checker | Exit 0; 21 embedded concepts, 21 distinct canonical UUIDs; exact identity/title/description agreement and native index entries. |
| Federation pilot | Exit 0; all 12 original scenarios passed with the expanded catalog. |
| Preservation | All 19 adopted bodies match their preceding source bodies except the explicitly linked roadmap update; the two previous concepts and their records remain unchanged. |

The inventory checker is a documented, read-only project-specific exercise, not the future Formula validator, strict duplicate-YAML-key parser, schema, or general Markdown parser. Native OKF's warnings for intentionally non-concept Markdown are expected; do not claim strict mode passes. The federation script now copies the complete project documentation and catalog into scratch so newly adopted source locators remain valid while exercising the selected shared document. No runtime dependency or upstream code is added to the repository.

Next: review remaining architectural contract questions and explicit implementation boundaries before OpenSpec planning. No automatic ingestion, governance, service, migration tooling or semantic indexing has been implemented.
