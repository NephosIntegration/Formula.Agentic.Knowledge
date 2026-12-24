# Federation and relocation feasibility fixtures

These are design experiments, not supported framework tooling or published schema examples. The repository's adopted OKF sources and selected units form the project base; this directory introduces a catalog-only base and an optional registry. Its OKF Markdown entries describe knowledge without embedding the designated sources.

- `registry.md`: locates both bases for the experiment. The [root registry](../../registry.md) advertises the project and adopter bases.
- `catalog-only/knowledge.md`: describes the second base, its catalog and purpose.
- `catalog-only/catalog/`: contains a shared reference to an existing project concept, a canonical entry for the external W3C PROV Primer and an explicitly synthetic relocation redirect to PEP.
- [feedback-example.md](feedback-example.md): synthetic unreviewed report, not submitted or cataloged.
- `check-pilot.py`: exercises the local fixture contracts and temporary relocation cases.

The [FAK conformance examples](../conformance/0.1.0-draft.1/README.md) are maintained separately. The feasibility scripts here demonstrate historical and working local cases, including recursive enumeration of our local catalog and UUID-shaped test values. They do not exercise all allowed identifiers or filesystem shapes in the draft specification.

The project inventory checks the source documentation, catalog navigation and each specification version within their independent OKF bundles. It checks the release index as a standalone managed document. The catalog exercise verifies release designation, version-series relationships and distinct whole and selected units that share the managed-source identity on `specification/versions/0.1.0-draft.1/SPEC.md`. The heading checks are local fixture assertions. They do not impose a FAK selector grammar.

For a walkthrough of assembling and checking the adopter kit, see [Rehearse the adopter base offline](../adopter-packaging.md).

## Reading the examples

Start at the manifest’s `catalog` location. The [project PEP entry](../../catalog/foundations/progressive-extensibility-principle.f4d3ca45-9c31-4669-a61e-966514b06856.md) adds collection guidance after the frontmatter. Compare its unit UUID with the [synthetic redirect](catalog-only/catalog/progressive-extensibility-principle.f4d3ca45-9c31-4669-a61e-966514b06856.md) and its managed source ID with the [foundations document](../../docs/foundations/01-foundations.md). The [unmanaged example](catalog-only/catalog/prov-derivation-and-revision.933ec864-4ff0-41b2-90c1-cad0b2141b68.md) needs only a locator and its optional selection in addition to the source type.

Both scripts use [catalog_fixture.py](catalog_fixture.py) to combine native OKF discovery labels with nested FAK fields for manifests, registries and entries. The project check starts at the manifest and reconciles marked entries, sources and navigation under the known recursive catalog. The federation check rewrites disposable copies only. Keep the scratch writer aligned with the [logical mapping](../../docs/architecture/logical-data-model.md#catalog-entry) when fixture fields change. The pilots assume these exact Markdown files and ordinary PyYAML inputs. They establish no general file discovery policy or full YAML 1.2 conformance. Their UUID-only checks exercise the current fixtures. The [draft conformance examples](../conformance/0.1.0-draft.1/README.md) cover additional scheme-neutral identity and escaping cases. The fixture scripts do not implement or execute those behaviors.

## Reproduce

From the repository root, use Python 3.12 with PyYAML installed:

```sh
python -B examples/feasibility/check-project-knowledge.py
python -B examples/feasibility/check-pilot.py
```

The federation script copies its inputs to a temporary directory before changing anything, verifies the expected resolution and failure cases, and deletes the temporary copy on exit. It does not access the network. Python and PyYAML are experiment dependencies, not production technology commitments. Run without Python's optimization flag so that assertions remain active. On Windows, if the sandbox's temporary directory makes the fixture copy exceed the usable path length, point the check's TEMP and TMP environment variables at a shorter writable directory for that run.

## Markdown manifest and registry check

These results record the earlier Markdown conversion and its assessment scopes.

The working examples now use OKF Markdown for both manifests and both registries. At the time, the project check resolved the root registry’s single entry to the project manifest. The registry now also lists the adopter base. The federation exercise uses its own two-base registry and still covers both direct and registry-assisted resolution. All 27 federation checks passed.

### OKF validation scopes

A Git repository defines a physical checkout. A FAK knowledge base is identified by its manifest and catalog and can refer to sources beyond the checkout. An OKF bundle defines a scope for OKF navigation, path interpretation and validation. These boundaries can coincide or differ.

| Assessment | Scope and observed result |
|---|---|
| OKF source bundle | `docs/`, with `docs/index.md` as its bundle-root index. The pinned validator passed with zero errors and ten W120 findings for Markdown outside the concept set. |
| OKF catalog documents | The project and feasibility catalog directories checked separately. Both passed with zero errors and one W125 index recommendation each. |
| OKF manifest and registry documents | A temporary copy of the four administrative documents. The validator reported zero errors, a W125 index recommendation and two link warnings for targets absent from the isolated copy. The scanner recognized two base manifests and two registries. The separate local-link check found both targets in the checkout. |
| FAK fixture relationships | The project and federation scripts start from their explicit manifests and registry locators. They check the known local data, including relationships crossing the OKF assessment scopes. |

A separate run that placed the whole checkout under one OKF validation root returned exit 1 with **E004** on `docs/index.md`. Under that scope the validator treated the existing source bundle’s version-only root index as a nested index and reported that it had no frontmatter. `docs/index.md` passed under its intended scope, when `docs/` was the root. The whole-repository run records what occurs when separate roles and scopes are assessed as a single bundle. This finding does not warrant an additional index, mandatory bundle layout or repository restructure.

## Markdown catalog pilot results

The project and federation checks passed on 2026-12-22 using the existing manifests. The project check found 35 entries and 31 managed source documents. The federation script passed 27 checks, including rejection of `source.id` on an unmanaged relationship.

A field-by-field comparison against the previous YAML inventory found 38 entries across both catalogs. The 36 distinct unit UUIDs and all managed-source UUIDs were preserved, along with roles, targets, locators and selections. The two cross-base entries intentionally reuse their target units' UUIDs.

The OKF v0.3 validator and scanner pinned in the [first dogfood pilot](../../docs/validation/dogfood-pilot.md#results) accepted and discovered all 38 catalog documents with zero errors. Each catalog directory produced a W125 recommendation for a bundle-root index. The source documentation check also passed with zero errors and ten W120 warnings for Markdown outside the OKF concept set. Neither check exercised remote retrieval or general catalog enumeration.

See the [federation pilot report](../../docs/validation/federation-pilot.md) for observed results, open questions and limitations. See the [first dogfood pilot](../../docs/validation/dogfood-pilot.md) for native OKF validation evidence.

The [D027 refactor report](../../docs/validation/unit-source-refactor.md) records the earlier standalone YAML format, independent source IDs, shared-source selection and relocation checks; the earlier reports are historical.

The [expanded manifest dogfood report](../../docs/validation/manifest-dogfood.md) records historical inventory, feedback advertisement and persistent redirect evidence.
