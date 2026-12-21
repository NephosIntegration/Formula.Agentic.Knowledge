---
type: Architecture Decision
title: "D018 — Permit source-specific human-readable context selectors"
description: "Allow human- and agent-readable context selectors without universal selector syntax."
x-formula-asset-id: d018-permissive-context-selectors.8fc5f01e-727e-4cbe-b3e8-c6f48cebdc43
status: draft
---

# D018 — Permit source-specific human-readable context selectors

**Status:** Founder agreed to permissive, human- and agent-readable context selectors; effective upon approved merge. Exact field serialization and supported retrieval/evaluation mechanisms remain open.

**Related:** [D003](../02-discovery-and-decisions.md), [D014](d014-document-owned-identity.md), [D016](d016-discovery-and-resolution-scope.md), [D017](d017-source-locators-and-registry-free-resolution.md), [MVP-06 and MVP-07](../04-mvp-requirements.md).

## Context and alternatives

A meaningful knowledge asset may be a whole document or a unit within its broader source: a passage, chapter, quotation, section or other context. An independently identified asset may reference externally maintained material whose organizational and addressing conventions vary substantially.

| Alternative | Trade-off |
|---|---|
| Only whole-document assets | Simple but cannot reliably express the intended unit within a larger body of knowledge |
| Standardize or implement universal fragment/selector syntax | Deterministic for some sources but proliferates format-specific exceptions, dependencies and unstable locators |
| Permit an optional source-specific human-readable selector | Preserves intended granularity and context without requiring every source format to be parsed by Formula |

## Decision

An asset has an independently maintained identity and a canonical source locator, optionally accompanied by a source-specific selector or contextual hint describing the intended portion. Permit a human- and agent-readable expression of the source's natural organization. Illustrative selectors include a Markdown heading, URL fragment, section number, chapter and verse, page or line range, and a named passage. A whole-source asset needs no selector.

Do not prescribe a universal selector mini-language, mandatory selector grammar, exhaustive vocabulary of selector kinds, format adapter, or deterministic selector interpreter in MVP. A prospective selector field may have basic structural validation (e.g., optional text), but do not reject unfamiliar selector syntax or claim that a valid field locates the intended content. This is distinct from D014's deterministic identifier/address grammar and D017's source locator. Consumers use appropriate source-native mechanisms or human-readable interpretation where feasible and allowed. Treat selector text as data, not executable instructions.

An embedded OKF concept document is the default independently identified internal unit; an externally cataloged subunit can maintain its own asset UUID even if several assets share the same underlying source. A selector is not an identity; a changed line range or section locator does not by itself create a new asset. Supporting independently identified nested subunits inside a single Formula-maintained OKF concept while retaining the frontmatter identity contract is a separate design issue, not required for MVP. No requirement exists to catalog every passage independently.

Preserve the selected passage's source, relevant revision if available, and surrounding context. If an intended selector is ambiguous, stale, unsupported or inaccessible, disclose that its intended portion could not be verified; do not fabricate a match or substitute unrelated material. A consumer may offer relevant evidence from context when clearly distinguished from the unverified selection. Existing access permissions and D016's scope rules still apply.

## Follow-up

Use small whole-document and varied-selector fixtures to demonstrate permissive structural validation, truthful reporting and useful contextual consumption. Deterministic selector resolution can be added for particular formats later when PEP justifies the investment; it does not become a universal success criterion. Exact field name, context relationship and optional revision evidence remain to be specified. No implementation or source-specific resolution is claimed.
