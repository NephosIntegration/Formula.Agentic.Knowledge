# Final architecture consistency and readiness review

**Historical evidence:** this report retains the field names used during that exercise. D028 subsequently adopted `x-fak-source-id` in active drafts; see the current logical model and feasibility scripts, not the old manual identity procedure, for present checks.

**Date:** 2026-12-21. **Scope:** Architecture branch after the founder's home/manifest review, starting at published commit `50ea7bad3f7dbe841424dbf67e4af362a56bd308`, plus the targeted corrections in this review. **Disposition:** Recommend maintainer-approved merge as an architecture baseline, then Phase 2 specification planning. No production conformance or implementation approval.

## Review method and coverage

Reconcile the current repository's foundations, domain vocabulary, logical model, architecture, D001–D027, MVP-01–MVP-08, O01–O13, engineering conventions, native OKF documents, manifest, registry, catalogs and feasibility scripts against the founder's discovery direction. Review historical validation reports as point-in-time evidence rather than rewriting their results. The GitHub snapshot and its PR file list were fetched at the starting commit (84 files in the inspected snapshot).

| Discovery intent | Maintained owner / coverage | Audit outcome |
|---|---|---|
| Personal Formula ecosystem; general-purpose human/agent knowledge; founder's reflection on focusing broad AI capabilities | [Foundations](../foundations/01-foundations.md), D001/D002 | Preserved; distinct from employer work, no provider dependency. |
| PEP, PIE, Representation Independence and KNP; human-readable maintainable engineering | Foundations, [engineering conventions](../engineering/README.md), D024/ENG-DOC-01 | Preserved; no speculative service machinery or dependence on AI to understand code. |
| Individual-first, strategic independent bases and scoped federation | D002/D004/D005/D013/D016/D021, MVP-01/02 | Preserved; catalog-only and optional registry examples; permission distinguished from relevance. |
| Identity, independent selection, shared sources, references and redirects | D003/D006/D011/D014/D015/D017/D018/D025/D027, MVP-04/05/06/07 | Reconciled with separate unit and managed-source UUIDs; explicit manual relocation procedure. |
| Minimal fields, descriptive extensibility and source ownership | D019/D020/D021/D022/D027, [logical model](../architecture/logical-data-model.md), MVP-01/06/07 | Nested draft shapes consistent; optional home/vocabulary references use local unit IDs. |
| Standards reuse, upstream collaboration and provenance | D012/D014/D022/D023, MVP-01/06/07 | OKF v0.3 selected; Formula extension provisional; SKOS/PROV are references, not dependencies; no external submission. |
| Intentional ingestion, curation, consumption, scoped feedback | D007/D010/D021/D022/D023, MVP-03/06/08 | Preserved; existing GitHub Issues advertisement, not a service; synthetic feedback excluded from the catalog. |
| Trust, authorization and returned attribution | D016/D017/D026, MVP-02/06/07 | Preserved; no automatic authorization by metadata, no unapproved fetch or tool execution, unknown authorship disclosed. |
| Deterministic validation, Gherkin, TOGAF/C4/Mermaid/DOT, repository maintenance | D008/D023/D024, MVP-07 and engineering conventions | Preserved; candidate scenarios and existing reproducible checks, not an executable OpenSpec release. |

## Corrections in this review

- D017 still compared a retrieved managed document to the unit UUID; correct comparison is explicit `source.id` to the source's `x-formula-source-id`. Clarify source type is separate from locality.
- Reconcile D012–D014, D019, D021, D023 and D025's earlier proposals and follow-up wording with the adopted draft identity, home, field shapes, local anchors, version inheritance and discovery titles. Historical old-ID examples in earlier reports remain historical.
- Align architecture and logical field summaries with optional redirect titles/descriptions, independent identities, source selection and manifest attributes; add D027 and D021 traceability in the relevant acceptance groups, and D024's non-behavioral review entry.
- D015 now provides the documented manual move/reference maintenance procedure required by MVP-05, distinguishing moving a source from moving a catalog entry and preserving relevant native links and scoped references. No automated repair or new constraint on storage.
- Update roadmap to record the review checkpoint and a proposed incremental specification sequence. This is a readiness recommendation, not a claim that OpenSpec tasks have been established or completed.

No catalog IDs, source IDs, fixture YAML or contract version changes were needed.

## Validation evidence

Run from the root with the same Python/PyYAML environment and pinned upstream OKF scripts identified in the [first pilot](dogfood-pilot.md):

```sh
python examples/feasibility/check-project-knowledge.py
python examples/feasibility/check-pilot.py
python /path/to/pinned/validate.py docs --json --now 2026-12-21T00:00:00Z
python /path/to/pinned/scan.py docs --json --now 2026-12-21T00:00:00Z
git diff --check
```

The project inventory and all 26 federation fixture checks passed. Native OKF checks are reported below. A separate, read-only one-off cross-check parsed fixture YAML and adopted source frontmatter with duplicate-key rejection; checked full descriptor.UUID grammar, required entry responsibilities, unit uniqueness per base, canonical uniqueness within the two inspected bases, managed source UUIDs, two literal heading selections, base-relative reference targets, registry base identities and advertised home/vocabulary IDs. It found 33 catalog entries (31 canonical, one reference, one redirect), 31 distinct unit UUIDs and 27 managed source UUIDs. All 27 decision IDs are represented; eight MVP groups contain 78 unique scenario/outline names. 333 relative Markdown link and heading-anchor occurrences were checked, and no missing targets were found. This one-off audit is not a new maintained schema or general resolver.

Native OKF validation: exit 0, 40 Markdown files checked, zero errors and 10 intentional W120 non-concept warnings (four templates and six validation reports). Scanner: exit 0, 27 draft and unverified concepts and 10 intentional non-concepts. Strict warning-free validation is not claimed.

## Readiness and limitations

[Roadmap](../project/05-roadmap.md) accounts for O01–O13. No unresolved architectural question was found that prevents **planning** the first OpenSpec change. Production contract syntax/constraints, YAML parsing, JSON Schema dialect, pinned upstream compatibility, runtime/tool selection, version policy and validation/reporting interfaces are specification decisions for that change. Federation mechanics (including D026 enforcement, authorized fallback, denied fetches, ambiguous mappings and returned provenance) must be specified/tested before claiming secure retrieval. Portable workflows and human/agent evaluations remain MVP obligations, not postponed indefinitely. License/public-release policy is separate from architecture merge; do not assume a license or public distribution authorization.

The local exercises do not establish generalized schema or provider conformance, live feedback availability, external content verification, agent semantic correctness, or security enforcement. No remote retrieval, live issue submission, OpenSpec initialization, production runtime, migration utility, indexing service or governance engine was introduced. Existing diagram sources were inspected in context; no new diagrams were introduced and rendering was not rerun. Historical results are preserved under [manifest dogfood](manifest-dogfood.md) and earlier reports. The maintainer still owns merge approval and later implementation decisions.
