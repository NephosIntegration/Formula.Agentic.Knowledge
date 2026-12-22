# Contributing

Formula.Agentic.Knowledge is currently an architecture-first project. Contributions may be documentation, research, feasibility exercises, specifications, tests or implementation, according to the project's current phase.

Read the [engineering conventions](docs/engineering/README.md) and [current roadmap](docs/05-roadmap.md) before proposing changes. The existing [discovery decisions](docs/02-discovery-and-decisions.md) are the baseline; don't reopen them without a concrete reason.

## Licensing and participation

The founder has selected [Apache License, Version 2.0](LICENSE) for original project materials, including the specification, schemas, code, examples and documentation. Contributions intentionally submitted for incorporation are subject to the applicable license terms; submit only material you have the right to contribute. Identify third-party material, its license and required attribution or notices. Do not submit employer-owned or confidential material without authorization. The maintainers review changes through GitHub pull requests and welcome feedback through GitHub Issues. No separate contributor agreement or governance board is required at this stage; revisit if justified.

FAK does not change rights or restrictions on knowledge managed by adopters. See [D031](docs/decisions/d031-licensing-and-contributions.md).

## Change workflow

1. Establish the objective and inspect relevant current artifacts. Identify affected requirement, decision and specification IDs; do not treat research as an approved design.
2. Determine the smallest useful change under PEP. Document options and trade-offs for consequential decisions; routine editorial changes do not require an ADR.
3. Create a focused branch from the intended base (normally `main`), for example `docs/engineering-conventions` or `feat/knowledge-validation`. Keep unrelated changes separate and preserve existing contributor work.
4. For behavioral changes, update the canonical requirements and Gherkin acceptance scenarios (including applicable failure/boundary behavior) alongside the decision, or explicitly link existing coverage. Use OpenSpec for development changes and maintained implementation behavior. Keep specification-preparation scenarios in the MVP requirements until the relevant behavior is captured in OpenSpec. The public specification and schemas own the normative framework contract under [D028](docs/decisions/d028-fak-specification-and-versioning.md). If intentionally deferred, record the gap and its review trigger. Do not manufacture implementation or initialize tooling as a side effect of a documentation-only task.
5. Update affected authoritative artifacts and links together; include source diagrams when diagrams change. For any source or script changes, fulfill [ENG-DOC-01](docs/engineering/source-documentation.md) in the same contribution, including doc blocks, teaching-oriented inline comments and applicable run/maintenance instructions. Record actual validation performed and any limitations.
6. Commit with a concise, descriptive message and open a pull request for review. Prefer small coherent commits. Describe purpose, scope, decisions, validation and unresolved risks. Do not merge without maintainer approval.

## Documentation review checklist

- [ ] Terms and nested relationship field names follow the [domain vocabulary](docs/domain-vocabulary.md) and [logical data model](docs/logical-data-model.md); change them deliberately alongside affected contracts.

- [ ] Objective, scope and non-goals are clear; changes honor PEP and PIE.
- [ ] Current architecture, decisions and proposed/maintained specifications agree or explicitly identify differences. Reconcile normative prose and schema conflicts before any contract publication.
- [ ] Contributions have appropriate rights and third-party attribution/notice obligations; no unapproved redistribution.
- [ ] New durable requirements and significant decisions have stable references.
- [ ] Each accepted behavioral decision links to current requirements and Gherkin scenarios covering observable success and relevant failure/boundary behavior, or explicitly documents existing coverage or a deferred gap. Non-behavioral decisions need no artificial scenarios.
- [ ] Research claims link to their sources; uncertainty and evidence limitations are visible.
- [ ] Diagram sources, captions, links and paths are consistent; inspect rendered diagrams where possible.
- [ ] README changes introduce or orient readers; development progress remains in the roadmap, issue tracking or Git history.
- [ ] No redundant canonical descriptions, secrets, proprietary third-party material, or unrelated edits.
- [ ] Validation results are reported accurately, including anything not exercised.
- [ ] Source, scripts, tests and schemas satisfy [ENG-DOC-01](docs/engineering/source-documentation.md): meaningful human-facing documentation, explanatory inline comments and doc blocks, applicable examples and operational/maintenance instructions, kept consistent with behavior. A passing test alone is not acceptance of human maintainability.

Approval of a proposed document is not proof of implementation. Report structural checks, behavioral evaluations and human review separately. Existing repository and host permissions apply; guidance does not grant additional permissions.

## Organization and naming

Use descriptive lowercase kebab-case file names for new prose documents; preserve established filenames and stable IDs for existing artifacts. Place new artifacts according to the [documentation ownership rules](docs/engineering/README.md#documentation-ownership-and-organization). Create directories only when useful. Reorganizing existing documents is a separate justified change, not a requirement of this initial convention.

## Templates

- [Project README](docs/engineering/templates/readme.md)
- [Architecture document](docs/engineering/templates/architecture.md)
- [Architectural decision](docs/engineering/templates/adr.md)
- [Requirement and behavioral specification](docs/engineering/templates/requirement-spec.md)
- [C4 context diagram source](docs/engineering/templates/c4-context.dot)
- [C4 container diagram source](docs/engineering/templates/c4-container.dot)
