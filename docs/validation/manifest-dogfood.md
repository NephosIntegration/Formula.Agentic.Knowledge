# Full base manifest and representative contract dogfooding

**Status:** Local feasibility evidence for the unreleased 0.2-draft, not production conformance. The earlier [D027 report](unit-source-refactor.md) remains evidence of the prior inventory.

**Historical terminology and layout.** This report preserves the earlier YAML inventory. Its “native” source type is now `unmanaged` under [D027](../decisions/d027-unit-source-identity-and-vocabulary.md). Native OKF still refers to upstream conventions. The [current pilots](../../examples/feasibility/README.md) use [D025 Markdown entries](../decisions/d025-file-backed-collective-catalog.md), so rerunning them will produce different counts.

## Exercised artifacts

| Capability | Artifact / boundary |
|---|---|
| Standalone base and optional home | Root [current manifest](../../knowledge.md) points to the cataloged [home](../knowledge-base-home.md) by unit identity. |
| Metadata vocabulary | Local [vocabulary](../metadata-vocabulary.md) has its own catalog entry and documents optional project attributes. |
| Feedback | Manifest advertises GitHub Issues and human-readable submission guidance; the [synthetic report](../../examples/feasibility/feedback-example.md) is not cataloged or submitted. |
| Descriptive attribution and metadata | Base and registry examples use optional descriptive fields; these do not grant permissions or attest source authorship. |
| Managed, selected and native knowledge | Root catalog covers whole OKF documents, PEP/KNP selections and the pinned upstream OKF specification as a native locator. |
| Reference, redirect and optional registry | [Federation examples](../../examples/feasibility/README.md) include persistent membership and synthetic relocation records, plus runtime scratch relocation cases. |
| Minimal catalog-only base | Second base has no embedded content, home, vocabulary, feedback, attribution or attributes. |
| Unit identity | Every catalog entry type requires its own unit identity even for a native source. Missing IDs are exercised as failures. |

## Reproduce

Run both existing Python feasibility scripts with PyYAML, and reuse the upstream OKF scripts pinned in the [first pilot](dogfood-pilot.md):

```sh
python examples/feasibility/check-project-knowledge.py
python examples/feasibility/check-pilot.py
python /path/to/pinned/validate.py docs --json --now 2026-12-21T00:00:00Z
python /path/to/pinned/scan.py docs --json --now 2026-12-21T00:00:00Z
```

Run the federation script without Python optimization. It mutates temporary copies only. The project inventory check is read-only.

## Observations

- Root catalog: 30 distinct unit UUIDs, 27 managed OKF sources (29 managed unit entries), one native entry. Second catalog: three entries (canonical, reference, synthetic redirect). All 33 entries have IDs.
- Project inventory checks passed, including populated optional fields, matching source identities and native indexes, and no cataloging of the synthetic feedback report.
- Federation fixture: 26 checks passed. Nine added checks cover the persistent synthetic redirect, missing ID on each of the three entry types, minimal manifest omission, successful home and vocabulary resolution, and failure of each unresolved advertised ID.
- Native OKF validator: exit 0, 39 Markdown files, zero errors, nine intentional W120 warnings (four templates and five validation reports). Scanner: exit 0, 27 draft/unverified concepts and nine intentional non-concepts.

## Boundaries

The GitHub Issues location is advertised as requested; no issue is created and live submission or access permissions have not been tested. No remote native source is retrieved by the local checks. No production schema, semantic selector interpreter, governance, agent security enforcement, exhaustive conformance, automatic migration, or feedback service is claimed. Remaining Gherkin acceptance and human/agent behavior are not all executable yet. Deferred ideas remain deferred under PEP.
