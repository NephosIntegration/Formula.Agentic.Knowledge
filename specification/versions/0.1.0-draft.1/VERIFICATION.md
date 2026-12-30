# Verification for FAK 0.1.0-draft.1

This report corresponds to the schema and prose in this version directory and the version-matched corpus at `examples/conformance/0.1.0-draft.1/`. The same repository snapshot supplies all three. Publication preserves that snapshot under its Git tag. The [examples](../../../examples/conformance/0.1.0-draft.1/README.md) distinguish expected outcomes from executable checks. The checks below can run from the repository root. Use local tools. Installing the verification tools may require registry access. The checks themselves use local files. No production validator, source retrieval, publishing step or repository dependency is required.

## Reproduce the checks

**Structural and parser examples.** Use Node.js and npm to install the tested AJV and YAML versions into an isolated temporary directory, then pass that directory to the check. If those exact packages are already available in a dedicated tool directory, use its absolute path and skip installation.

```powershell
$toolDir = Join-Path $env:TEMP ("fak-verify-" + [guid]::NewGuid())
npm.cmd install --prefix $toolDir --cache (Join-Path $toolDir 'cache') --no-audit --no-fund --ignore-scripts --fetch-retries=0 --save-exact ajv@8.18.0 yaml@2.8.3
if ($LASTEXITCODE -ne 0) { throw "Verification tool installation failed" }
node examples/conformance/0.1.0-draft.1/check-examples.cjs $toolDir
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
foreach ($scope in @('docs', 'catalog', 'examples/feasibility/catalog-only/catalog', 'examples/conformance/0.1.0-draft.1/fixture', 'specification/versions/0.1.0-draft.1')) {
    python -B $okfValidator $scope --json --now 2026-12-22T00:00:00Z
    if ($LASTEXITCODE -ne 0) { throw "OKF check failed for $scope" }
}
```

For the release index as a standalone OKF document, copy only `specification/README.md` into a fresh temporary directory. The OKF verifier takes a directory, so this isolate checks the document without treating the live publication directory as an enclosing bundle. Its link targets stay in the repository and are checked there separately.

```powershell
$releaseCheckDir = Join-Path $env:TEMP ("fak-release-index-" + [guid]::NewGuid())
New-Item -ItemType Directory -Path $releaseCheckDir | Out-Null
Copy-Item -LiteralPath 'specification/README.md' -Destination $releaseCheckDir
python -B $okfValidator $releaseCheckDir --json --now 2026-12-22T00:00:00Z
if ($LASTEXITCODE -ne 0) { throw "Release-index document check failed" }
```

## Observed results

The table records the verification run for this specification baseline. The repository layout and working catalog have since evolved. See the [knowledge organization discovery exercises](../../../docs/validation/knowledge-organization-review.md) for the reorganized checkout. The original observations are preserved below.

| Check | Observed outcome | Limits |
|---|---|---|
| AJV 8.18.0, Draft 2020-12 | 29 projected cases matched their expectations and 15 selected OKF projections passed structure from an isolated install of the tested packages. All local schema references loaded. | Schema success checks shape and lexical form. It does not confirm authorization, external retrieval, UTF-8 decoding of an address, identity continuity or scoped uniqueness. |
| YAML 2.8.3 | Seven focused probes matched their expectations, including alias expansion, duplicate-key and tag diagnostics, and an intentionally exhausted alias setting. | These are parser observations on controlled examples. PyYAML fixture behavior and this set of probes do not establish full YAML 1.2 or FAK parser conformance. |
| Existing project checks | 42 distinct units, 35 managed source documents, one unmanaged source entry, and project registry and native indexes passed. The release index points to the complete draft. Its whole and three selected units share one source identity and point back to the series. | The project pilot exercises its flat catalog and UUID-shaped identifiers. |
| Existing federation checks | 27 cases passed. | These are local feasibility cases. They do not establish provider access or full consumer authorization enforcement. |
| Pinned OKF validator | Zero errors for `docs/` (48 files), `catalog/` (42), the feasibility catalog (3), conformance fixture (11), revision bundle (5) and isolated release index (1). W120 non-concept findings were ten in `docs/` and three in the revision bundle. The catalogs, fixture and isolated release index each had one W125 optional-index recommendation. The isolated index had five W115 findings for links whose targets were outside that isolated copy. | Each result is bounded to the checked scope. The [earlier E004 result](../../../examples/feasibility/README.md#okf-validation-scopes) from treating the entire repository as one bundle remains part of the record. |
| OpenSpec and documentation | Strict change validation passed. Checked 557 local links with 54 anchors and verified OpenSpec traceability. The five schema files and synthetic fixture data were preserved through relocation, as were the four revision unit identities, shared source identity and selectors. | The planning artifacts and example checks are not a production validator or general conformance suite. |

Filesystem cases involving actual indirection, multiple contract implementations, denied retrieval, layered provenance and semantic judgment are reviewed expected outcomes. They need execution or human evidence to claim runtime conformance. The [traceability map](TRACEABILITY.md) and [worked exercises](../../../docs/validation/architectural-scenario-exercises.md) identify that evidence without requiring a particular runtime or response format.

Publication still requires founder review, third-party rights and notices review, and resolution of any prose–schema discrepancy found during review. This verification does not publish the draft.

## Proposed membership refinement verification

On Windows x64 with Node 24.15.0, Ajv 8.18.0 and YAML 2.8.3, the existing checker passed 29 projected structural cases, 15 frontmatter projections and seven YAML probes. The Python 3.12.10/PyYAML 6.0.3 project check passed with 44 catalog units, 36 managed sources and the new registry descriptor checked offline. The federation pilot passed its 27 existing cases using a short temporary path. Strict OpenSpec validation passed for the five maintained specifications and membership change. The [membership cases](../../../examples/conformance/0.1.0-draft.1/README.md#membership-and-reverse-integrity-cases) are review expectations. No production membership traversal, orphan detection, denied read or reparse handling was executed.

### Bounded adoption inventory

This read-only inventory examined tracked Markdown at the initial FAK PR #18 and CLI PR #4 heads (`6e3335a` and `096e2d9`). It compared marked managed sources to declarations in the observed catalogs by path and identity and reviewed examples, fixtures, archives and unmanaged material. It did not exercise authorization, classify every membership, resolve remote routes or run a production conformance assessment.

| Area | Observation and adoption implication |
|---|---|
| FAK project and fixtures | 180 tracked Markdown files, 44 managed-source markers and five observed manifest locations. The project catalog designated 36 project sources by local path. Two managed documents in the synthetic conformance base had local designations. Examples and fixture bases have independent scope. Archived OpenSpec material and unmarked Markdown supplied no additional managed markers. |
| FAK adopter | Six marked sources have matching declarations using remote raw URLs that name their same-repository paths. No URL was fetched. A local-only run without independently verified same-destination evidence has an unresolved relationship, not an established orphan. |
| CLI project | 102 tracked Markdown files and 20 managed-source markers. All 20 had matching local designations. Experimental sources, captures and other unmarked content did not establish additional ownership. |

Neither inventory found a tracked `_staging` path component. No observed conflict warrants extra exclusion configuration or ownership metadata. These counts describe the inspected snapshots and are not conformance results.

### Post-merge adoption checklist

1. **Approved baseline recorded.** [FAK PR #18](https://github.com/NephosIntegration/Formula.Agentic.Knowledge/pull/18) was approved and merged at [`0962e6bb4262ec9ab33f74cfdd971e1fc821ec92`](https://github.com/NephosIntegration/Formula.Agentic.Knowledge/tree/0962e6bb4262ec9ab33f74cfdd971e1fc821ec92/specification/versions/0.1.0-draft.1). This immutable snapshot is the candidate CLI pin for the approved, unreleased draft.
2. **OpenSpec synchronized and archived.** The approved deltas are in [scoped discovery](../../../openspec/specs/fak-scoped-discovery/spec.md) and [conformance assessment](../../../openspec/specs/fak-conformance-assessment/spec.md). One requirement changed, two were added and 14 unaffected requirements were preserved. Strict validation passed before archiving. All six tasks were complete when [`mature-base-membership`](../../../openspec/changes/archive/2026-12-27-mature-base-membership/proposal.md) was archived with spec updates skipped because synchronization had already been verified.
3. **Issue disposition pending review and merge of the archival follow-up.** Leave issue #13 open until then. In the maintainer workflow, link the [approved §5.5 prose](https://github.com/NephosIntegration/Formula.Agentic.Knowledge/blob/0962e6bb4262ec9ab33f74cfdd971e1fc821ec92/specification/versions/0.1.0-draft.1/SPEC.md#55-base-membership-and-reverse-integrity), expected cases and archive. Record production membership and filesystem verification as outstanding.
4. **CLI repin pending.** Compare [fak-conform PR #4](https://github.com/NephosIntegration/Formula.Agentic.Knowledge.CLI.Conformance/pull/4)'s provisional snapshot with the approved commit in step 1. Update its baseline, CLI-D007, requirements, matrix, report examples and supporting references as needed. Review the prose, schemas, pinned OKF and example corpus together. Preserve earlier captures and coordinate any formal CLI release with the upstream specification designation.

## Issue #20 filename refinement

The [OpenSpec change](../../../openspec/changes/require-deterministic-artifact-filenames/proposal.md) and [file-backed cases NAME-01–09](../../../examples/conformance/0.1.0-draft.1/README.md#file-backed-manifest-and-registry-names) describe the refinement for founder review. The following checks ran on Linux x86-64.

| Check | Observed result | Scope |
|---|---|---|
| Strict OpenSpec 2.5.0 validation | `openspec validate --all --strict --no-interactive` passed for the change and all five maintained specifications. OpenSpec reported all four change artifacts complete. | The active deltas are pending approval and synchronization. |
| Schema and parser examples | Node 24.22.3 with AJV 8.18.0 and YAML 2.8.3 passed 29 structural cases, 15 selected projections and seven YAML probes. All five schema JSON files are unchanged. | The checker loads explicitly named fixtures and evaluates projected records offline. |
| Local filename evidence | In fresh temporary directories, enumerated entries from copies of the manifest and registry fixtures. For each artifact, only the exact-case file satisfied the expected-name check. Absence, a directory with the expected name, a case variant and an arbitrary rename did not satisfy it. Each of the three filename variants projected to the same valid logical record. Verified a base without a registry, then added a co-located registry. Observed the exact manifest with a distinct declared base identity in a nested directory and no manifest in an ordinary directory. | This checks recorded Linux filenames, fixture layout and schema independence. It does not assess registry route resolution or ownership. |
| Inconclusive boundary inputs | A temporary directory with traversal and read permissions removed raised `PermissionError` when enumerated. A separate present manifest with malformed YAML raised a parser error. | These observations illustrate the distinction between absence and insufficient or invalid evidence. They do not measure how a consumer classifies a boundary or prevents a denied fetch. |
| Repository feasibility and links | Python 3.12.14 with PyYAML 6.0.3 passed the project checks for 44 distinct catalog units and 36 embedded sources and passed all 27 federation cases. Checked new or changed local links, including section anchors, and ran `git diff --check`. | Existing feasibility scripts exercise their local fixtures and report their own scope limits. |

Case-insensitive host behavior, changing or conflicting boundaries, authorization enforcement, and end-to-end membership and orphan assessment remain expected outcomes for implementation verification. The Issue #20 review gates CLI pinning and downstream work.
