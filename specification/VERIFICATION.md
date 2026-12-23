# Verification for FAK 0.1.0-draft.1

The [examples](../examples/conformance/README.md) distinguish expected outcomes from executable checks. The checks below can run from the repository root. Use local tools. Installing the verification tools may require registry access. The checks themselves use local files. No production validator, source retrieval, publishing step or repository dependency is required.

## Reproduce the checks

**Structural and parser examples.** Use Node.js and npm to install the tested AJV and YAML versions into an isolated temporary directory, then pass that directory to the check. If those exact packages are already available in a dedicated tool directory, use its absolute path and skip installation.

```powershell
$toolDir = Join-Path $env:TEMP ("fak-verify-" + [guid]::NewGuid())
npm.cmd install --prefix $toolDir --cache (Join-Path $toolDir 'cache') --no-audit --no-fund --ignore-scripts --fetch-retries=0 --save-exact ajv@8.18.0 yaml@2.8.3
if ($LASTEXITCODE -ne 0) { throw "Verification tool installation failed" }
node examples/conformance/check-examples.cjs $toolDir
if ($LASTEXITCODE -ne 0) { throw "Conformance example checks failed" }
```

The installation writes package files and cache only within the temporary tool directory. The verification script loads local schemas by their declared IDs, checks selected frontmatter projections and probes known YAML snippets. It does not perform recursive discovery, authorization or destination retrieval. Node.js is used for these checks. Implementations may use other Draft 2020-12 tooling.

**Repository and federation feasibility.** Use the established PyYAML environment.

```powershell
python -B examples/feasibility/check-project-knowledge.py
python -B examples/feasibility/check-pilot.py
openspec.cmd validate establish-fak-specification --strict --no-interactive --json
git diff --check
```

**Pinned OKF.** Use the validator already obtained from the [exact pinned revision](https://github.com/open-knowledge-format/open-knowledge-format/blob/dfef2d1572aba0f9a1b7d305f6cf02836b62cce1/skills/okf-generate/scripts/validate.py). Set `$okfValidator` to that local file. Scope each run deliberately.

```powershell
foreach ($scope in @('docs', 'catalog', 'examples/feasibility/catalog-only/catalog', 'examples/conformance/fixture', 'specification')) {
    python -B $okfValidator $scope --json --now 2026-12-22T00:00:00Z
    if ($LASTEXITCODE -ne 0) { throw "OKF check failed for $scope" }
}
```

## Observed results

| Check | Observed outcome | Limits |
|---|---|---|
| AJV 8.18.0, Draft 2020-12 | 29 projected cases matched their expectations and 14 selected OKF projections passed structure from an isolated install of the tested packages. All local schema references loaded. | Schema success checks shape and lexical form. It does not confirm authorization, external retrieval, UTF-8 decoding of an address, identity continuity or scoped uniqueness. |
| YAML 2.8.3 | Seven focused probes matched their expectations, including alias expansion, duplicate-key and tag diagnostics, and an intentionally exhausted alias setting. | These are parser observations on controlled examples. PyYAML fixture behavior and this set of probes do not establish full YAML 1.2 or FAK parser conformance. |
| Existing project checks | 41 distinct units, 34 managed source documents, one unmanaged source entry, and project registry and native indexes passed. The complete specification and three selected units share one source identity. | The project pilot exercises its flat catalog and UUID-shaped identifiers. |
| Existing federation checks | 27 cases passed. | These are local feasibility cases. They do not establish provider access or full consumer authorization enforcement. |
| Pinned OKF validator | Zero errors for `docs/` (48 files), `catalog/` (41), the feasibility catalog (3) the conformance fixture (11) and the separate specification bundle (6). Observed ten W120 findings in `docs/` and four in `specification/` for non-concept documents. The two catalogs and conformance fixture each had one W125 optional-index recommendation. | Each result is bounded to the checked scope. The [earlier E004 result](../examples/feasibility/README.md#okf-validation-scopes) from treating the entire repository as one bundle remains part of the record. |
| OpenSpec and documentation | Strict change validation passed. Reviewed traceability, local navigation, and prose–schema–example agreement. | The planning artifacts and example checks are not a production validator or general conformance suite. |

Filesystem cases involving actual indirection, multiple contract implementations, denied retrieval, layered provenance and semantic judgment are reviewed expected outcomes. They need execution or human evidence to claim runtime conformance. The [traceability map](TRACEABILITY.md) and [worked exercises](../docs/validation/architectural-scenario-exercises.md) identify that evidence without requiring a particular runtime or response format.

Publication still requires founder review, third-party rights and notices review, and resolution of any prose–schema discrepancy found during review. This verification does not publish the draft.
