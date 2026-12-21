# Federation and relocation feasibility fixtures

These are design experiments, not supported framework tooling or published schema examples. The repository's adopted OKF sources and selected units form the project base; this directory introduces a catalog-only base and an optional registry. No separate OKF bundle exists inside the catalog-only base.

- `registry.yml`: locates both bases.
- `catalog-only/knowledge.yml`: describes the second base, its catalog and purpose.
- `catalog-only/catalog/`: contains a shared reference to an existing project concept a canonical entry for the external W3C PROV Primer and an explicitly synthetic relocation redirect to PEP.
- [feedback-example.md](feedback-example.md): synthetic unreviewed report, not submitted or cataloged.
- `check-pilot.py`: exercises the local fixture contracts and temporary relocation cases.

## Reproduce

From the repository root, use Python 3.12 with PyYAML installed:

```sh
python examples/feasibility/check-project-knowledge.py
python examples/feasibility/check-pilot.py
```

The script copies its inputs to a temporary directory before changing anything, verifies the expected resolution and failure cases, and deletes the temporary copy on exit. It does not access the network. Python and PyYAML are experiment dependencies, not production technology commitments. Run without Python's optimization flag so that assertions remain active.

See the [federation pilot report](../../docs/validation/federation-pilot.md) for observed results, open questions and limitations. See the [first dogfood pilot](../../docs/validation/dogfood-pilot.md) for native OKF validation evidence.

The [D027 refactor report](../../docs/validation/unit-source-refactor.md) records the current nested format, independent source IDs, shared-source selection and relocation checks; the earlier reports are historical.

The [expanded manifest dogfood report](../../docs/validation/manifest-dogfood.md) records current inventory, feedback advertisement and persistent redirect evidence.
