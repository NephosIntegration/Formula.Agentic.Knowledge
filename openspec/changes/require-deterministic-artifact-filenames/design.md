# Design

## Artifact placement and lookup

FAK assigns the existing exact basenames to two file-backed Markdown roles. A selected base root fixes the manifest path. Registry selection supplies the registry location independently. A registry can share a directory with a manifest or live elsewhere. Each declared registry directory holds one registry artifact at that basename. Separate registries can use separate declared directories without imposing a hierarchy or central service.

Local file locators for these roles must spell the required final component exactly and reach the expected file-backed artifact. A case-insensitive open can succeed with a misspelled path or a misnamed file, so assess the recorded filename when reliably observable. If exact spelling or the destination cannot be established, leave dependent checks unverified. The existing local anchors and per-hop authorization rules apply. Provider-native locator syntax and logical identity are independent of the artifact basename.

Keep OKF's pinned catalog rules and add a role-based exclusion for the base manifest and any selected registry in catalog scope. The two basenames have no global reservation for ordinary Markdown at unrelated locations. Ordinary sources and eligible catalog entries keep their naming flexibility.

## Boundary evidence

Use the exact manifest path when an assessment relies on a filename probe at a relevant, authorized boundary. This constrains the evidence a probe can provide without requiring a particular traversal algorithm. An expected file with a reliably established distinct base identity can support independent membership together with the available boundary evidence. Its presence alone establishes neither ownership nor permission. Recognizing the boundary need not entail validating the child catalog or other child relationships.

Distinguish a reliably absent file at a selected base root from a reliably absent file at a directory inspected only for boundary evidence. The selected root fails the manifest requirement. An ordinary directory incurs no missing-manifest finding. Inaccessible, changing, malformed or ambiguous evidence leaves affected ownership and reverse checks unverified wherever the remaining evidence is insufficient. Retain independent findings and keep retrieval within authorized scope.

## Alternatives and compatibility

Content-based discovery would require scanning unrelated files and resolving competing candidates. Explicit file locators alone leave root selection ambiguous and can behave differently on case-insensitive hosts. A universal scan or additional ownership marker adds work and still leaves authorization and conflicting evidence unresolved.

The rule applies to the defined file-backed Markdown representation. A future alternate representation would need its own selection and validation contract under PEP. Co-located manifests and registries already exist in the project and adopter base. Case-only renames may need a temporary intermediate name so Git and a case-insensitive filesystem both record the intended change. Update incoming manifest and registry locators and links while preserving IDs. Apply the refinement in place in the unreleased draft.

Founder review precedes adoption. A subsequent CLI change must reconcile the approved immutable pin, CLI-D005/D007/D036, requirements, tests and OpenSpec. Increment 02A's implementation convention and explicit baseline limitation can proceed independently. Slice B remains separately gated.
