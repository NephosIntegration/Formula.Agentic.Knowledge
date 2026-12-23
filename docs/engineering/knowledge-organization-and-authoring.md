---
type: Engineering Standard
title: Knowledge organization and authoring
description: Project conventions for organizing, describing, relocating and verifying maintained knowledge.
x-fak-source-id: knowledge-organization-and-authoring-source.f533dcf1-db95-4e2c-bd48-66b3a581be00
status: draft
tags:
  - engineering
  - catalog
  - okf
---

# Knowledge organization and authoring

Use this standard when adding, reviewing or moving knowledge in Formula.Agentic.Knowledge. The [FAK specification](../../specification/README.md) and the [pinned OKF specification](https://github.com/open-knowledge-format/open-knowledge-format/blob/dfef2d1572aba0f9a1b7d305f6cf02836b62cce1/SPEC.md) govern interchange. This page describes how this project organizes and curates its knowledge. The pinned [authoring](https://github.com/open-knowledge-format/open-knowledge-format/blob/dfef2d1572aba0f9a1b7d305f6cf02836b62cce1/skills/okf-generate/SKILL.md) and [consumption](https://github.com/open-knowledge-format/open-knowledge-format/blob/dfef2d1572aba0f9a1b7d305f6cf02836b62cce1/skills/okf-consume/SKILL.md) guidance offers practices for working with OKF.

## Give each document a clear responsibility

Place maintained sources by their primary responsibility. Foundations explain why, architecture explains the design, decisions preserve its rationale, project documents track requirements and plans, and references define terminology and local conventions. Use guides for tasks and decisions readers face. Use validation documents for exercises, observed evidence and limitations. Follow the [engineering conventions](README.md) for document ownership and C4 views, and keep diagrams in maintainable Mermaid or DOT source.

Start with a short statement of purpose. Give readers a path from orientation to evidence or detail. Keep an authoritative document together while its sections share the same ownership and maintenance cycle. A selected catalog unit can guide readers to a useful passage without splitting or copying the document.

## Author for discovery and retrieval

A catalog entry answers what knowledge is available and when to consult it. Use a title and short discovery description in native OKF frontmatter. Add a concise body explaining a realistic reason to retrieve the source, its scope, related knowledge or a limitation the reader should know. Link to related catalog entries where the connection helps the reader choose. Keep facts and normative rules with their authoritative owner. For selected units, summarize the chosen passage and preserve its selection cue.

Give readers a descriptive Markdown link to the designated source in the entry body when it has a usable destination. Link to a stable heading for a selected passage. In a manifest or registry, link to advertised resources or bases when that helps readers navigate. Reuse a useful link already in the prose. A provider-native locator may have no usable Markdown destination.

The frontmatter remains the authoritative FAK relationship. A body link is a navigation aid. Write relative Markdown links from the containing document, using the manifest as the anchor for a relative FAK source locator. Maintain both when a source moves. A link that crosses the OKF bundle boundary can work in the repository even when the bundle-scoped OKF tool reports it outside the bundle. Check these links from the checkout.

Read the source before drafting a summary. Distinguish accepted decisions, illustrative examples and observed results. For unmanaged sources, use the existing locator and preserve available attribution. If the source is outside the permitted scope or could not be inspected, make that limitation visible. Discovery guidance and local attributes cannot authorize retrieval. See [D019](../decisions/d019-catalog-discovery-and-provenance-ownership.md) and [D026](../decisions/d026-consumer-security-and-provenance.md).

When adopting a managed document, allocate an independent source identity and one identity per independently maintained knowledge unit. A source may serve multiple units. The working catalog is recursive beneath the manifest-declared root, with an explicit participation marker on each entry. Category directories and navigation indexes help readers find entries. FAK participation, role and identity are established by the records themselves.

## Make navigation and metadata work together

Use directory placement for primary organization, native OKF **tags** for cross-cutting topics and native **type** for the document's kind. The FAK catalog role is the canonical, reference or redirect relationship. Use local FAK **attributes** where a reader needs a classification, domain, context or relationship explained by the [advertised vocabulary](../reference/metadata-vocabulary.md). Add a few specific tags as a native YAML sequence. Include only topics a reader would reasonably search for to find that document. Selected units may use different tags from their shared source.

Use the bundle-root index to orient readers and child indexes to expose useful concepts in the next level. Link directly to each child’s index.md so readers open the curated overview when browsing on GitHub. Use a short description for each link, drawing on the linked concept’s discovery wording where applicable. Keep OKF version and other bundle metadata in the root index. Keep child indexes plain Markdown. Keep the documentation, catalog and each specification revision separately navigable. Add an optional OKF log only when knowledge maintenance history adds context readers cannot already find in the changelog, Git or OpenSpec.

## Record evidence and maturity accurately

Use native OKF metadata when there is evidence and a reader benefits. Use named sources and claim citations to trace actual derivations. Use generated metadata for known generation details and verified metadata for actual verification. Record freshness expectations only when the content has a real review horizon. Use resource for its native linking purpose where appropriate, without copying FAK source relationships. Record known lifecycle status and use superseded_by only to indicate actual supersession with the appropriate target. Follow the pinned OKF field shapes and [D022](../decisions/d022-reuse-okf-provenance-and-lifecycle.md).

An accepted architecture decision, the maturity of a maintained source, the lifecycle of a catalog entry and the publication status of the FAK contract are distinct. Keep review or provenance claims within the substance and scope actually reviewed. A link repair, tag change, move or merge provides no evidence that the content was verified. A successor revision does not by itself deprecate an earlier revision. Metadata describes claims and lifecycle; consumer authorization is determined independently.

## Relocate without breaking discovery

1. Record the source and unit identities, roles, locators, selections, navigation links and advertised relationships that touch the document. Decide destinations before editing. For widespread moves, a temporary relocation map helps compare the inventories.
2. Preserve the source identity and each unit's logical identity. Keep meaningful heading anchors where possible. Update the physical locator and any selector whose intended heading changes. Carry relevant metadata and evidence forward.
3. Rebase each link from the location governing it. Markdown relative links, including images and reference definitions, resolve from the document and use URL encoding. OKF bundle-relative paths, including a leading slash where the pinned syntax permits it, use the intended bundle root. File-backed FAK source locators resolve from the declaring base manifest. Registry-published relative base locators resolve from the registry document. Literal percent characters in file-backed FAK locators stay literal. Logical identifiers and qualified addresses use the FAK identity and address contract.
4. Repair both incoming links and outgoing relative links inside moved files. Check directory indexes, fragments, case, diagram assets, archived relative links and script assumptions. Keep intentionally invalid fixtures as they were. Consider a compatibility stub only for a demonstrated inbound need and keep any stub outside FAK catalog participation.
5. Compare inventories, inspect meaningful selections at the source and run the [local feasibility checks](../../examples/feasibility/README.md). Validate the affected OKF roots separately. Follow the [revision verification instructions](../../specification/versions/0.1.0-draft.1/VERIFICATION.md) for the contract artifacts. Record what ran and where evidence is incomplete.

Walk through at least one real discovery objective after a substantial reorganization. Start at the manifest, home or index, select a catalog entry, then inspect its authoritative source. The [architectural scenario exercises](../validation/architectural-scenario-exercises.md) distinguish evidence about a particular scenario from claims about all consumers.
