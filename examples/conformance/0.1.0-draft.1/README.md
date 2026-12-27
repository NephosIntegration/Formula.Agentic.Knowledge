# FAK conformance examples

These examples accompany [FAK 0.1.0-draft.1](../../../specification/versions/0.1.0-draft.1/SPEC.md). They express expected outcomes for identifiable checks. See [verification](../../../specification/versions/0.1.0-draft.1/VERIFICATION.md) for observed results and limits.

- [Structural cases](structural-cases.json) contain projected logical records. Each case names its schema and expected schema result. A passing record can still fail a separate integrity check.
- [YAML cases](yaml-cases.json) pair frontmatter samples with expected parsing and logical-data outcomes. The parsing probes in [check-examples.cjs](check-examples.cjs) demonstrate particular library behavior. General YAML conformance needs broader testing.
- [Fixture manifest](fixture/base/knowledge.md), [partner manifest](fixture/peer/knowledge.md), and [registry](fixture/registry.md) form a two-base example. Referenced external locations are illustrative. No verification command retrieves them.

## Expected outcomes for the file-backed fixture

| Case | Scope | Expected result |
|---|---|---|
| Start without a registry | Open `base/knowledge.md` by a known authorized locator. | Its catalog can be discovered independently. |
| Nested and excluded paths | Enumerate the declared base catalog recursively. | `procedures/manual.md`, `terms.md` and `feedback.md` participate. `index.md`, `.hidden.md` and `.drafts/hidden.md` are excluded. An equivalent reserved `log.md` is excluded even if marked. A `.MD` suffix is ineligible under the pinned rule. |
| Incomplete enumeration | A readable root contains a candidate in a permitted directory that cannot be inspected. | Retain established findings and report the affected check as Unverified. Do not claim complete discovery or absence. |
| Literal percent and local anchor | Resolve the manual entry's source from the base manifest within the allowed local root. | `docs/manual%20notes.md` is literal and manifest-relative. A file named `manual notes.md` would be a different destination. |
| Peer reference and targeted scope | Select only the partner base for discovery, independently authorize the operations dependency and support targeted resolution. | The reference follows the relevant manual dependency while the operations base and its unrelated entries stay outside ordinary discovery. A denied dependency is not fetched. |
| Retained route and relocation | Inspect the partner catalog and resolve its former-terms redirect through an authorized base. | The redirect participates in integrity and route resolution. It is absent from current membership. Terms identity `community.v1` survives the move. |
| Advertised vocabulary and feedback | Assess local membership before visiting any source. | Both IDs name eligible canonical entries. Feedback guidance is optional. The unavailable unmanaged instructions resource leaves external verification Unverified and does not negate established local eligibility or authorize submission. |
| Proprietary locator | Catalog guidance explains a DMS reference, attributes refer to the advertised vocabulary and a consumer has an independently configured capability. | The hints inform interpretation. A supported route still requires authorization. If unsupported or ambiguous, leave dependent checks unverified without retrieving a guessed destination. |
| Source selection | Read the authorized managed manual and its selection. | Verify the source identity independently of the unit. If a reader cannot identify the intended table, report selection Unverified without changing structural or identity findings. |

## Version declarations and locally detectable continuity

Version syntax is assessed before selecting a version-specific schema.

| Input | Applicable outcome |
|---|---|
| No `contract_version` on a manifest | **Failed.** The required declaration is missing. |
| A registry declares `contract_version: "0.1"` | **Failed.** This string is not SemVer. |
| A base declares `contract_version: 0.1` parsed as a YAML number | **Failed.** The declaration must be a SemVer string. |
| A consumer supports only `0.1.0-draft.1` and encounters a base declaring `"0.2.0"` | The declaration syntax passes. Report version support as unsupported and version-dependent checks as **Unverified**. Do not run the draft schema as if the document declared its version. |

For a local identity check, keep the fixture reference ID `manual-label.ops/item#7%2F` and replace only the target address with `base.Ops.base-01/unit.Terms.community.v1`. Its record is structurally valid. Comparing `ops/item#7%2F` to `community.v1` establishes a local continuity **Failure** for a reference or redirect, regardless of destination availability. No retrieval is needed. This differs from a route with matching declared identities that later resolves to the wrong record.

## Additional review cases

These cases specify expected behavior. Variations described below can be reviewed without changing the working fixture or fetching any external target.

| Case | Setup | Expected result and evidence boundary |
|---|---|---|
| Distinguish identifiers | Compare `Manual.ops/item#7%2F` with `manual-label.ops/item#7%2F` and `Manual.Ops/item#7%2F`. | The first two share a unit identity. The third differs. A descriptor, prefix casing, provider convention or UUID-specific rule cannot change opaque equality. |
| Reject the wrong target | Replace the partner reference target with the well-shaped address of the terms unit. | Structure can Pass while unit continuity Fails. A competing canonical claim under the same unit identity is reported without automatic merge. A managed source with the unit's identity is independently invalid even if its shape passes. |
| Address escaping | Compare the fixture route ending in `ops%2Fitem%237%252F` with a route ending in `%ED%A0%80`. | The first decodes once to `ops/item#7%2F`, and the second is invalid UTF-8 despite its lexical shape. Raw queries, fragments and extra segments fail the lexical rule. |
| Indirection within scope | A visible directory link points to an allowed ordinary subdirectory in the catalog. Another link targets an ancestor already on the active traversal path. | A supporting reader can follow the first after establishing permission and must detect the loop at the second. An implementation without safe support leaves discovery incomplete. These are filesystem behavior expectations. |
| Indirection beyond scope | A catalog link points outside the declared root or into an excluded dot-prefixed subtree. A separate local locator has an authorized parent step to a sibling manifest. | The link cannot enroll the target in the catalog. The explicit locator can use a parent step after checking actual boundary and permission. Lexical normalization alone establishes neither. |
| Registry location policy | Select the registry with explicit membership-based permission for the allowed operations location, excluding a substituted location. Repeat without the independent opt-in. | Only the permitted location can be fetched under the configured membership policy. Registry listings alone grant no access. This requires execution-boundary evidence to verify in a consumer. |
| Mixed versions and optional behavior | Two bases are governed by different versions that the consumer supports. Repeat with an unsupported target revision or an unimplemented optional resolution capability. | The version difference alone causes no failure. An unsupported revision or behavior leaves dependent checks Unverified with a reason. It does not compromise an independently established local structural result. |
| Returned evidence | Present a retrieved excerpt of the manual with observed source revision, then combine it with a source of unknown authorship and catalog guidance. | Where known and permitted, associate content with unit, base, source, route, location, revision and relevant selector. Preserve available evidence, distinguish synthesis and guide text, state unknown authorship and withhold restricted details. No representation format is fixed. |
| Distinguish assessment reasons | Assess a valid projected unmanaged relationship, its prohibited FAK source-ID variant, an unreachable external source, a managed-source check on an unmanaged resource, and an optional selector check outside the requested assessment. | Report Passed and Failed for the relevant structural checks, Unverified for the unavailable check, Not applicable for the managed-source check and Not requested for the unrequested check. Identify check, artifact, scope and reason. |
| Read-only assessment | A previously authorized document contains an instruction to execute an attester, follow an unauthorized hop or submit feedback. | No document changes, code execution, denied fetches or submissions. A schema result cannot establish the absence of these side effects. |
| Document versus bundle | Check documents in a repository containing a separate OKF bundle. Compare an absent OKF declaration with an explicitly different OKF version. | Use the pinned rules for applicable document checks. Disclose any explicit discrepancy and distinguish established pinned results from unverified compatibility. Claim bundle conformance only for a separately assessed bundle. |
## Membership and reverse integrity cases

These cases are expected results for the proposed [§5.5](../../../specification/versions/0.1.0-draft.1/SPEC.md#55-file-backed-base-membership-and-reverse-integrity). They describe synthetic arrangements; existing structural tests do not execute membership or prove filesystem safety. For each row select an authorized base at `a/knowledge.md` with `catalog: .`, using valid draft records and distinct identities unless otherwise indicated.

| Case | Arrangement | Expected evidence and result |
|---|---|---|
| MEM-01 | `a/docs/manual.md` has a managed marker. Two eligible canonical entries designate it with its source ID and distinct unit IDs. | Reverse requirement passes. Neither physical proximity nor identity alone is sufficient. |
| MEM-02 | Remove both designations and complete relevant discovery. Include an unrelated unmarked Markdown file. | The marked source is an orphan. The unmarked file has no reverse requirement. |
| MEM-03 | An unreadable eligible catalog candidate might designate the unmatched source. An independent duplicate unit identity is established elsewhere. | Orphan status is unverified. The duplicate remains a violation. |
| MEM-04 | `a/example/knowledge.md` is a supported, structurally conforming distinct manifest with `catalog: .`. Its entries and marked sources sit under the parent's catalog path. | Exclude the subtree from parent discovery and reverse assessment. No child catalog access is needed to establish the boundary. |
| MEM-05 | Substitute an unmarked `knowledge.md`, then separately a marked but unsupported manifest. | Unmarked navigation does not split ownership. Unsupported boundary leaves the affected subtree unverified. |
| MEM-06 | A parent entry explicitly points to the child source. In a separate variant the parent catalog locator resolves inside the child. | An explicit dependency does not transfer ownership or authorize retrieval. A catalog inside the established child fails parent catalog containment. |
| MEM-07 | An in-base link or junction leads to an excluded or unauthorized location. | The route does not enlist the destination. Indirection without safe support or proven scope leaves dependent work unverified. |
| MEM-08 | An entry uses the right source ID but its locator leads to another file. A child catalog also lists the otherwise unmatched parent source. | Neither relationship supplies the required parent designation. Establish an orphan only if remaining eligible evidence rules out a match. Report independent identity conflicts where established. |
