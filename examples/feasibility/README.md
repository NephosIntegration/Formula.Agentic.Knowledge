# Federation and relocation feasibility fixtures

These are design experiments, not supported framework tooling or published schema examples. The repository's adopted OKF sources and selected units form the project base; this directory introduces a catalog-only base and an optional registry. Its OKF Markdown entries describe knowledge without embedding the designated sources.

- `registry.md`: locates both bases for the experiment. The [root registry](../../registry.md) advertises only the actual project base.
- `catalog-only/knowledge.md`: describes the second base, its catalog and purpose.
- `catalog-only/catalog/`: contains a shared reference to an existing project concept, a canonical entry for the external W3C PROV Primer and an explicitly synthetic relocation redirect to PEP.
- [feedback-example.md](feedback-example.md): synthetic unreviewed report, not submitted or cataloged.
- `check-pilot.py`: exercises the local fixture contracts and temporary relocation cases.

## Reading the examples

Start at the manifest’s `catalog` location. The [project PEP entry](../../catalog/progressive-extensibility-principle.f4d3ca45-9c31-4669-a61e-966514b06856.md) adds collection guidance after the frontmatter. Compare its unit UUID with the [synthetic redirect](catalog-only/catalog/progressive-extensibility-principle.f4d3ca45-9c31-4669-a61e-966514b06856.md) and its managed source ID with the [foundations document](../../docs/01-foundations.md). The [unmanaged example](catalog-only/catalog/prov-derivation-and-revision.933ec864-4ff0-41b2-90c1-cad0b2141b68.md) needs only a locator and its optional selection in addition to the source type.

Both scripts use [catalog_fixture.py](catalog_fixture.py) to combine native OKF discovery labels with nested FAK fields for manifests, registries and entries. The project check reads the known flat catalog and reconciles sources and navigation. The federation check rewrites disposable copies only. Keep the scratch writer aligned with the [logical mapping](../../docs/logical-data-model.md#catalog-entry) when fixture fields change. The pilots assume these exact Markdown files and ordinary PyYAML inputs. They establish no general file discovery policy or full YAML 1.2 conformance.

## Reproduce

From the repository root, use Python 3.12 with PyYAML installed:

```sh
python -B examples/feasibility/check-project-knowledge.py
python -B examples/feasibility/check-pilot.py
```

The federation script copies its inputs to a temporary directory before changing anything, verifies the expected resolution and failure cases, and deletes the temporary copy on exit. It does not access the network. Python and PyYAML are experiment dependencies, not production technology commitments. Run without Python's optimization flag so that assertions remain active.

## Markdown manifest and registry check

The working examples now use OKF Markdown for both manifests and both registries. The project check resolves the one entry in the root registry to the actual project manifest. The federation exercise uses its own two-base registry and still covers both direct and registry-assisted resolution. All 27 federation checks passed.

The pinned OKF validator accepted all four administrative documents with zero errors in an isolated check. The scanner recognized two knowledge base documents and two registry documents. The isolated check warned about a missing bundle-root index and two links whose targets are present in the repository. Checking the whole repository as one OKF bundle triggers E004 on the existing version-only docs/index.md when the validator treats it as a non-root index. Checking docs/ as its own bundle passed. The catalogs also passed in separate checks. FAK discovery uses its explicit locators across those boundaries.

## Markdown catalog pilot results

The project and federation checks passed on 2026-12-22 using the existing manifests. The project check found 35 entries and 31 managed source documents. The federation script passed 27 checks, including rejection of `source.id` on an unmanaged relationship.

A field-by-field comparison against the previous YAML inventory found 38 entries across both catalogs. The 36 distinct unit UUIDs and all managed-source UUIDs were preserved, along with roles, targets, locators and selections. The two cross-base entries intentionally reuse their target units' UUIDs.

The OKF v0.3 validator and scanner pinned in the [first dogfood pilot](../../docs/validation/dogfood-pilot.md#results) accepted and discovered all 38 catalog documents with zero errors. Each catalog directory produced a W125 recommendation for a bundle-root index. The source documentation check also passed with zero errors and ten W120 warnings for Markdown outside the OKF concept set. Neither check exercised remote retrieval or general catalog enumeration.

See the [federation pilot report](../../docs/validation/federation-pilot.md) for observed results, open questions and limitations. See the [first dogfood pilot](../../docs/validation/dogfood-pilot.md) for native OKF validation evidence.

The [D027 refactor report](../../docs/validation/unit-source-refactor.md) records the earlier standalone YAML format, independent source IDs, shared-source selection and relocation checks; the earlier reports are historical.

The [expanded manifest dogfood report](../../docs/validation/manifest-dogfood.md) records historical inventory, feedback advertisement and persistent redirect evidence.
