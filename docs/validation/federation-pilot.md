# Federation and relocation feasibility pilot

> Historical evidence for the pre-D027 draft (shared unit/document identity and flat entry fields). For current contracts and reproducible results see [unit/source refactor](unit-source-refactor.md). The original results below are retained, not claims about the new draft.

**Date:** 2026-12-20  
**Status:** Observed local fixture evidence; not an implementation or conformance claim.

## Objective

Extend the [first dogfood pilot](dogfood-pilot.md) using the project's actual embedded knowledge documents, without converting additional documents or introducing a service. Exercise D013–D019, D021, D023 and D025 with a small catalog-only base, direct references, an optional registry, external source metadata and a temporary manual move.

## Layout and execution

The [fixtures](../../examples/feasibility/README.md) use the existing root knowledge base and a second base that contains only its manifest and catalog. They demonstrate that catalog membership does not imply physical document ownership. The second base references the root human-first documentation asset without copying its content, and identifies a native external source, the [W3C PROV Primer, section 2.6](https://www.w3.org/TR/prov-primer/). The section was independently inspected during the exercise; runtime network retrieval was not tested.

The optional registry advertises the two manifests. Direct base locations are relative to the referencing manifest, registry locations relative to the registry. The test removes the direct hint to exercise registry resolution independently. Only the referenced local document is opened during each successful resolution; other catalog records may be inspected without reading their knowledge content. No policy or access authorization is provided by the fixture.

Run from the repository root using Python 3.12 and PyYAML:

```sh
python examples/feasibility/check-pilot.py
```

## Observations

Twelve checks passed in the local exercise (exit code 0):

```text
PASS registry-free reference: only selected project document opened
PASS registry-assisted reference without direct hint
PASS native external record and selector preserved (external content unverified by script)
PASS excluded dependency: target base excluded
PASS wrong base locator: base UUID mismatch
PASS unavailable base: unavailable file: knowledge.yml
PASS relocated canonical record and document: old reference resolves, UUID and bytes preserved
PASS retained membership preserves same source address
PASS wrong asset target: target asset UUID mismatch
PASS redirect cycle: cycle in qualified addresses
PASS duplicate record UUID: ambiguous duplicate record UUID
PASS redirect plus membership: ambiguous duplicate record UUID
Completed fixture exercise; temporary mutations removed.
```

The original document and its canonical record are moved into a third, scratch-only base; the old canonical record is replaced with a redirect. The chain preserves the asset UUID and the actual document bytes. The test independently checks the alternative of retaining a membership reference in the old base. Wrong identity, unreachable locations, an explicitly excluded dependency, cycles, and duplicate record identities are reported rather than resolved by guessing. All mutations are confined to the temporary copy. A second run compared SHA-256 checksums of the original local fixture inputs before and after execution; no changes were detected.

## Design finding accepted by the founder (O02)

A base-qualified address identifies the combination of a base UUID and an asset UUID. Allowing a redirect and a membership reference for the same asset UUID within a single base would make that address ambiguous, even though both roles may eventually lead to the same canonical record.

**Accepted clarification (see [D015](../decisions/d015-catalog-record-roles-and-relocation.md)):** allow at most one catalog record per asset UUID within a given base. When a canonical asset moves, replace its former entry with a redirect if the base no longer includes it, or a membership reference if the former base intentionally retains it. Both preserve the old qualified address. D015 and the candidate MVP requirements now reflect this decision. This does not prevent the same asset from being referenced in multiple distinct bases. An alternative would introduce separate record identities or a role-qualified address; neither is needed for the observed use case.

The pilot detects duplicates as ambiguous rather than choosing a winner. It also demonstrates healthy cross-base relocation without conflating an unchanged asset UUID with a reference cycle (cycles are detected by base UUID plus asset UUID).

## Limitations and next steps

- The script is a fixture-specific experiment, not a complete parser, validation tool or production language selection. It does not validate the whole contract, strict grammar, duplicate YAML keys, general locator types, URI resolution, remote access or all registry behaviors.
- Registry-first lookup with an explicitly supplied registry is an experimental implementation choice; conflicting locator precedence and chain handling remain to be specified under O02.
- Excluded dependency behavior is simulated; no authorization, governance engine or semantic retrieval is implemented.
- A source selector is preserved as readable metadata; its existence at the external source is not checked by the script. No external material is treated as authoritative merely because it is cataloged.
- The relocated document was byte-preserved, but native relative link repair and post-move OKF bundle validation were not exercised. The earlier OKF pilot report describes its own separate snapshot.
- The observed checks inform candidate behavioral specifications, but do not prove all Gherkin scenarios or normative schema conformance.

The O02 uniqueness clarification is accepted and recorded in D015 and the Gherkin requirements. Subsequent architecture review established resolution and consumer security boundaries in D017 and D026; this earlier fixture does not demonstrate enforcement. The subsequent project documentation adoption is recorded separately. Do not convert native tool files or fixtures indiscriminately, and do not use this experiment as a production validator.
