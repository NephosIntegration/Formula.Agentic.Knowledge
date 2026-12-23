---
type: Architecture Decision
title: "D030 — Conformance roles and necessary determinism"
description: "Distinguish producer, consumer and validator responsibilities; strictly validate shared structure while permitting flexible metadata."
x-fak-source-id: d030-conformance-roles-and-extension-boundaries-source.8e601f36-173f-40aa-8bc8-cc2c9d102da5
status: draft
tags:
  - validation
  - metadata
  - extensibility
---

# D030 — Conformance roles and necessary determinism

**Status:** Founder-agreed direction during specification preparation; effective upon maintainer-approved merge.

## Decision

FAK may be adopted by producers, consumers or validators independently, or by tools fulfilling multiple roles. Producers create and maintain conforming artifacts; consumers discover, resolve and interpret knowledge within permitted scope; validators evaluate applicable conformance constraints and report scope and limitations. No mandatory certification tiers, profiles, runtime or centralized service. A repository may contain FAK knowledge without running any tool; a validator need not judge knowledge meaning. Structural conformance is not trust, factual correctness, relevance, authorization or operational authority.

Apply the founder-endorsed [Principle of Necessary Determinism (PND)](../foundations/01-foundations.md#pnd--principle-of-necessary-determinism). Reject missing, malformed or unfamiliar fields in the defined core of a declared native FAK contract; permit arbitrary domain keys in designated extension areas such as `attributes` subject to their container/serialization contract. A vocabulary may explain them but is optional; an unknown term alone is not a failure. External representation fields remain governed by their native standard, not FAK's closed core. Extensions cannot redefine core semantics or grant access/authority; consumers may interpret understood meaning and disclose uncertainty. Tools rewriting artifacts preserve unfamiliar permitted metadata unless explicitly directed to remove it. Report unsupported contract versions rather than guessing.

Do not universally parse selector syntax, dictate domain classifications, enforce a global ontology or require policy engines. Deterministic checks establish interoperability and applicable integrity; human/agent interpretation handles contextual meaning. Security boundaries remain explicit and independent of claims (D026).

## Alternatives and trace

Strict universal metadata would create needless adoption barriers; allowing arbitrary keys at every structural level could hide typos and incompatible relationships. Selected boundary balances both. D018/D020/D023/D026 and MVP-01, MVP-06, MVP-07 cover existing boundaries. Additional candidate scenarios cover independent role adoption, unexpected core field rejection, and preserving unknown permitted metadata. Exact schema and validation behavior belong to first-change exploration. No implementation or security enforcement claim.
