# Verification for FAK 0.1.0-draft.1

The [examples](../examples/conformance/README.md) distinguish expected outcomes from executable checks. The checks below can run from the repository root. Use local tools. No production validator, remote retrieval, publishing step or repository dependency is required.

## Reproduce the checks

**Structural and parser examples.** Use Node.js with an existing directory containing `node_modules/ajv` supporting Draft 2020-12 and `node_modules/yaml` with YAML 1.2 Core Schema support. Pass that absolute directory as the argument. The verification script loads local schemas by their declared IDs, compiles them, exercises positive and negative projected data, and probes specific behaviors on controlled YAML snippets.

```powershell
node examples/conformance/check-examples.cjs 'C:/nvm4w/nodejs/node_modules/appium'
```

The path is the tool location used in review. Replace it if your local installation differs. Node.js is convenient for this check. Implementations may choose other Draft 2020-12 tooling. The script reads explicit fixtures and neither discovers catalogs nor performs authorized retrieval. A YAML library warning, cyclic object or numeric value is probed as specific evidence. The script does not turn probes into a general parser conformance claim.

**Repository and federation feasibility.** Use the established PyYAML environment.

```powershell
python -B examples/feasibility/check-project-knowledge.py
python -B examples/feasibility/check-pilot.py
openspec.cmd validate establish-fak-specification --strict --no-interactive --json
git diff --check
```

**Pinned OKF.** Use the validator already obtained from the [exact pinned revision](https://github.com/open-knowledge-format/open-knowledge-format/blob/dfef2d1572aba0f9a1b7d305f6cf02836b62cce1/skills/okf-generate/scripts/validate.py). Set `$okfValidator` to that local file. Scope each run deliberately.

```powershell
foreach ($scope in @('docs', 'catalog', 'examples/feasibility/catalog-only/catalog', 'examples/conformance/fixture')) {
    python -B $okfValidator $scope --json --now 2026-12-22T00:00:00Z
    if ($LASTEXITCODE -ne 0) { throw "OKF check failed for $scope" }
}
```

## Observed results

| Check | Observed outcome | Limits |
|---|---|---|
| AJV 8.18.0, Draft 2020-12 | 25 projected cases matched their expectations and 13 selected OKF projections passed structure. All local schema references loaded. | Schema success checks shape and lexical form. It does not confirm authorization, external retrieval, UTF-8 decoding of an address, identity continuity or scoped uniqueness. |
| YAML 2.8.3 | Seven focused probes matched their expectations, including alias expansion, duplicate-key and tag diagnostics, and an intentionally exhausted alias setting. | These are parser observations on controlled examples. PyYAML fixture behavior and this set of probes do not establish full YAML 1.2 or FAK parser conformance. |
| Existing project checks | 37 distinct units, 33 managed source documents, one unmanaged source entry, and project registry and native indexes passed. | The project pilot exercises its flat catalog and UUID-shaped identifiers. |
| Existing federation checks | 27 cases passed. | These are local feasibility cases. They do not establish provider access or full consumer authorization enforcement. |
| Pinned OKF validator | Zero errors for `docs/` (48 files), `catalog/` (37), the feasibility catalog (3) and the conformance fixture (11). Observed ten W120 non-concept warnings in `docs/` and one W125 optional-index recommendation per other scope. | Each result is bounded to the checked scope. The [earlier E004 result](../examples/feasibility/README.md#okf-validation-scopes) from treating the entire repository as one bundle remains part of the record. |
| OpenSpec and documentation | Strict change validation passed. Reviewed traceability, local navigation, and prose–schema–example agreement. | The planning artifacts and example checks are not a production validator or general conformance suite. |

Filesystem cases involving actual indirection, multiple contract implementations, denied retrieval, layered provenance and semantic judgment are reviewed expected outcomes. They need execution or human evidence to claim runtime conformance. The [traceability map](TRACEABILITY.md) and [worked exercises](../docs/validation/architectural-scenario-exercises.md) identify that evidence without requiring a particular runtime or response format.

Publication still requires founder review, third-party rights and notices review, and resolution of any prose–schema discrepancy found during review. This verification does not publish the draft.
