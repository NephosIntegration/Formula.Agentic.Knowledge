# Tasks

## 1. Update the public entry point

- [x] 1.1 Rewrite the README introduction, role summaries and navigation. Compare the maturity and participation language with the release index, specification and roadmap.
- [x] 1.2 Draw the discovery route and link the project example, adopter kit and optional registry. Follow the example from the manifest to the PEP passage and verify its source identity and selection.
- [x] 1.3 Check the security notice against D026 and open the contribution, issues and license links. Record branding and repository discovery decisions for review.
- [x] 1.4 Extend the existing engineering README convention and check that its published anchor still resolves.

## 2. Verify the change

- [x] 2.1 Check new and changed links and anchors. Validate the Mermaid diagram and review desktop and mobile layouts in light and dark modes. Record the renderer and any limits.
- [x] 2.2 Run strict OpenSpec validation and the repository’s documented conformance, feasibility and scoped OKF checks. Record results and known limits for review.

## Verification evidence

- Followed the project manifest to the PEP passage, checked the managed-source identity and opened both registry locations. Rehearsed the adopter quickstart with disposable files, including a source identity mismatch and repair.
- Checked 110 local links and 27 heading anchors across 11 documents on the README and adoption routes. Rendered the diagram and reviewed 375 px and 1200 px layouts in Chromium with GitHub-style light and dark CSS. There was no horizontal overflow.
- Strict OpenSpec validation passed for the change and four maintained specs. The conformance script matched 29 schema expectations, 15 OKF projections and seven YAML probes. Both feasibility scripts passed. The OKF v0.3 validator reported zero errors across the six documented scopes and 22 warnings, including expected warnings for the isolated release index. Findings for the edited `docs/` bundle matched the base commit. `git diff --check` passed.

See [the draft’s verification report](../../../../specification/versions/0.1.0-draft.1/VERIFICATION.md) for check scopes and their limits.
