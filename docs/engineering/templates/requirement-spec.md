# REQ-NNN — [Requirement title]

**Status:** Candidate | Accepted | Superseded  
**Source / rationale:** [objective, stakeholder, evidence]  
**Related:** [decision IDs, architecture, specifications; applicability and coverage]

Use the [knowledge authoring standard](../knowledge-organization-and-authoring.md) when adopting this document into the project catalog.

## Requirement

The system SHALL [observable outcome or measurable constraint]. Document scope, applicability and non-goals. Avoid implementation prescriptions unless they are a real constraint.

## Acceptance behavior

```gherkin
Scenario: SCN-NNN — [Successful behavior]
  Given [relevant initial state]
  When [one action or event occurs]
  Then [observable expected outcome]
  And [additional observable invariant]

Scenario: SCN-NNN — [Failure or boundary behavior]
  Given [relevant invalid, inaccessible or out-of-scope state]
  When [action is attempted]
  Then [observable handling or refusal]
```

Replace placeholder IDs with distinct stable values when adopting this template. Preserve existing stable scenario names/IDs. Include relevant success, failure and boundary cases; use separate scenarios or Scenario Outlines for alternatives. Avoid asserting unobservable model internals. Map behavioral ADRs to the canonical requirement and scenarios, update them with accepted changes, and identify intentional gaps and review triggers. Do not copy the same normative behavior into multiple documents.

## Validation / traceability

Link test cases, demonstration artifacts or evaluation evidence. State what has actually been verified and any limitations. An accepted requirement is not a verified implementation.

When OpenSpec is initialized, maintained behavioral requirements should live in its canonical capability specs. Adapt the above to the installed OpenSpec requirement/scenario syntax, rather than preserving a second normative copy.
