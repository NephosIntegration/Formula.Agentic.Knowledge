# Design

## Context

The project README links the initial draft and adopter guide. The draft release index owns the current version designation. Issue #5 led to a working adopter kit with a manual identity check and an agent handoff. Issue #6 remains open with candidate designs under review.

## Decisions

- **Start with purpose and clear routes.** Keep the project name as the page heading, lead with the recurring knowledge problem and the two project vision statements, and give visitors direct links to the specification, getting started, documentation and contributing. Use “unreleased draft” with the stable release index so the front page does not duplicate the current revision number.
- **Use existing evidence to show how FAK works.** Walk from the project manifest to the PEP catalog entry and the selected heading in the foundations. Draw the discovery route in a small vertical Mermaid chart. Use the walkthrough as its textual equivalent for narrow screens, assistive technology and readers whose renderer skips Mermaid. Link to the adopter kit for hands-on work and the root registry for optional discovery.
- **Use a text header and native links.** A small Shields.io row could convey draft status and licensing. Plain Markdown communicates both with authoritative links and avoids maintaining dynamic badge URLs or repeating contract and dependency versions. Add official artwork and revisit the tagline after issue #6 approves them.
- **Extend the existing README convention.** Add a short rule for specification-first repositories within the existing engineering section. Link to the current maturity, examples and contribution sources from the README.

## Review notes

GitHub reports a public repository, issues enabled and no published GitHub Releases. Its description and existing topics already cover knowledge management, interoperability, federation, open specifications, the ecosystem and human–AI collaboration. Retain the current 15 topics. For maintainer review, the description could become “Open specification for organizing, discovering and sharing focused knowledge across human and AI agent workflows.” Revisit a 1280 × 640 social preview when #6 supplies approved artwork. The current custom preview could not be confirmed from the repository API. Repository settings changes can be reviewed separately from this branch.
