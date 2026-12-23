---
type: Architecture Decision
title: "D031 — Permissive licensing and community contributions"
description: "Select Apache 2.0 for original FAK materials while preserving independent knowledge licensing."
x-fak-source-id: d031-licensing-and-contributions-source.e75755e0-ad6c-46d3-b7ea-a22e48a2c030
status: draft
tags:
  - governance
  - engineering
  - provenance
---

# D031 — Permissive licensing and community contributions

**Status:** Founder-approved license selection; branch review pending. Publication requires confirmation of rights and applicable notices; this is not a public specification release.

## Context and decision

Adopt [Apache License, Version 2.0](https://www.apache.org/licenses/LICENSE-2.0) (SPDX: Apache-2.0) for original Formula.Agentic.Knowledge materials, including normative specification, schemas, reference tooling, examples and project documentation. Commercial and proprietary adoption is intended. The root LICENSE contains the standard license text, not a custom license. Third-party material retains its applicable terms; identify and preserve required notices.

The alternatives considered were MIT (simpler, permissive, without an express patent grant) and separate Creative Commons documentation licensing (additional license boundaries). Apache 2.0 was selected because its explicit, limited contributor patent grant and patent-litigation termination provision provide clearer terms for commercial collaboration. Section 3 only covers qualifying claims licensable by contributors; it is not blanket freedom from patent infringement or a comprehensive patent policy for independent implementations. No patent filing or transfer of ownership is implied. The project is not affiliated with the Apache Software Foundation.

FAK's license does not license or grant access to knowledge managed or linked by FAK. Adopters may maintain proprietary or confidential collections; rights and permissions remain independent of structural conformance. Reflect this distinction in the specification's informative licensing/security guidance, without introducing a mandatory license metadata field or policy engine.

## Contributions and review

Nephos Integration maintains the project; GitHub Issues and pull requests provide feedback and contribution channels. Require appropriate contribution rights and identify third-party licenses/notices. Apply normal maintainer review and versioned release procedure (D028). No separate CLA, foundation, standards committee or certification program is introduced. Before public release, confirm the copyright holder(s), contribution rights, and required notices; do not assume authority over unrelated or employer materials. Revisit patent or contribution governance only when actual adoption warrants it.

This is a repository governance and publication decision, not a new executable conformance requirement. No new Gherkin scenario is needed; existing D026 and MVP security boundaries remain unchanged.
