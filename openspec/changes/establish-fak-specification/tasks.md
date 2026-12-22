# Tasks

## 1. Public prose and traceability

- [ ] 1.1 Draft `specification/SPEC.md`, the directory introduction and draft revision notes for `0.1.0-draft.1`. Verify the separate roles of public prose, schemas, OpenSpec, examples and reference tooling against D028 and D029.
- [ ] 1.2 Write the artifact, YAML and versioning sections from the logical model. Check field ownership for the three OKF envelopes, managed source extension, independent version inheritance and pinned OKF applicability. Review the minimal standalone and independent registry cases alongside the text.
- [ ] 1.3 Write identity, relationship, discovery and authorization sections. Verify the full address grammar against D014 examples, add escape and decoding boundary cases, and review local anchors, recursive discovery, stale fallback and no-fetch expectations against D017, D025 and D026.
- [ ] 1.4 Define role-specific obligations and scoped outcome distinctions. Review significant mandatory constraints against decisions and candidate requirements. Use the five worked exercises to verify that composition, varied identity mechanisms and local governance retain the agreed invariants.

## 2. Companion schemas and structural examples

- [ ] 2.1 Add documented Draft 2020-12 schemas for the extracted logical manifest, registry, role-specific catalog entries and managed source identity. Reuse common definitions where useful. Verify schema validity and local references with existing Draft 2020-12 tooling.
- [ ] 2.2 Assess conforming and nonconforming extracted data examples for role fields, exact field names, extensible attributes, managed and unmanaged identity, non-UUID and mixed-case values, and qualified address lexical boundaries. Record the command, expected outcomes and observed results. Keep parsing and scoped integrity expectations outside schema claims.

## 3. Cross-layer examples and review

- [ ] 3.1 Add paired YAML and logical-data examples for Core Schema scalar handling, finite aliases, invalid tags, duplicate keys, cycles, and incomplete parsing. Record expected outcomes and any results from available tools without claiming the PyYAML pilot verifies YAML 1.2.
- [ ] 3.2 Add compact linked examples for recursive discovery, reserved names, managed and unmanaged sources, references and relocation, vocabulary eligibility, independent registry policies, mixed versions, and unsupported optional behavior. Include expected local, external, denied and unverified outcomes. Review them against the four capability deltas without executing unauthorized retrieval.
- [ ] 3.3 Review prose, schema constraints and example outcomes together. Record coverage and intentional limits against the candidate MVP scenarios and retain the existing scoped OKF evidence, including the whole-repository E004 finding. Reconcile contradictory wording and update navigation and affected status text without overwriting historical pilot observations.
- [ ] 3.4 Run strict OpenSpec validation, schema/example checks, local link checks and the existing project and federation feasibility checks. Record commands and actual results. Identify rights and notices review and unresolved prose–schema disagreement as publication gates.
