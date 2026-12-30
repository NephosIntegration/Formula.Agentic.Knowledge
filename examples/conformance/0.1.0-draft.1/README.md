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
## File-backed manifest and registry names

Use copies of the [fixture manifest](fixture/base/knowledge.md), [peer manifest](fixture/peer/knowledge.md) and [fixture registry](fixture/registry.md). Apply each variation independently. For rename cases, retain the file contents and inspect recorded directory entry names. On a case-insensitive filesystem, use an intermediate name for a case-only rename if needed and check which spelling is actually recorded. The expected outcomes follow [FAK §§3.3–3.4, 5.1–5.2, 5.5 and 6](../../../specification/versions/0.1.0-draft.1/SPEC.md#33-base-manifest). Run filename and boundary checks separately from schema projection.

| Case | Setup | Expected result |
|---|---|---|
| NAME-01 | Select `base/` with its exact `knowledge.md`. Assess it without selecting a registry. | The manifest filename check passes. No registry is required for this base, whether or not a registry happens to exist elsewhere. The selected manifest still has to satisfy its envelope and structural checks. |
| NAME-02 | Select the exact `registry.md` in the fixture root. Repeat with a registry co-located with `knowledge.md` and update descriptor locators to preserve their destinations. | The filename checks pass in both layouts. Relative registry descriptors use the registry directory as their anchor. The listing grants no retrieval permission. |
| NAME-03 | Select an inspectable base root with no manifest file. Repeat with a directory named `knowledge.md` in place of the file or with the file present only in a subdirectory. | The required manifest check fails at the selected root. |
| NAME-04 | At the selected root, rename `knowledge.md` to `Knowledge.md` and separately to `manifest.md`. Also try a case-variant local file locator to a correctly named manifest. | The substituted files or locator do not satisfy the contract, even if a native open succeeds or the contents can be projected into valid records. Apply the same rule to a permitted registry descriptor location or direct base hint. |
| NAME-05 | Supply `Registry.md` and separately `bases.md` as the selected registry. Also try a missing file at the declared registry location and a case-variant local locator to a correctly named registry. | The missing file, substituted files or locator do not satisfy the registry format. Standalone base conformance remains independent of the registry. The copies project to the same logical record as the exact-name file. |
| NAME-06 | Place the peer base below the selected base's catalog path, keeping the exact `knowledge.md`. Establish its distinct base identity and enough evidence of independent membership. | The parent does not claim child artifacts. The filename alone cannot establish that boundary. Recognition does not require registry lookup, network access or assessment of child conformance. |
| NAME-07 | An ordinary catalog subdirectory inspected for boundary evidence has no exact `knowledge.md`. | Reliable absence alone creates no missing-manifest finding and does not establish ownership. Ordinary authorized catalog discovery can continue when the other evidence permits it. |
| NAME-08 | At a relevant boundary, deny inspection, change the artifact during inspection, provide malformed content or supply conflicting identity or membership evidence. Also consider a host that cannot verify the recorded spelling. | Leave affected checks unverified wherever the remaining evidence is insufficient. Do not infer absence, parent ownership, child exclusion or orphan status from the inconclusive evidence. Independently established findings still stand. Denied destinations are not retrieved. |
| NAME-09 | Let the catalog overlap the manifest and a co-located, selected registry. Add a catalog marker to each for this exercise. Include otherwise eligible marked ordinary files named `knowledge.md` or `registry.md` at unrelated paths whose membership is independently established. | The manifest and selected registry are ineligible as catalog entries. The names alone do not exclude the unrelated ordinary records. Pinned OKF roles and exclusions still apply. |

## Membership and reverse integrity cases

These cases describe expected results under [§5.5](../../../specification/versions/0.1.0-draft.1/SPEC.md#55-base-membership-and-reverse-integrity) of the approved, unreleased draft. They use an illustrative file-backed layout with an authorized base at `a/knowledge.md` and a catalog at `.`. Existing structural tests do not execute membership or prove filesystem safety.

| Case | Arrangement | Expected evidence and result |
|---|---|---|
| MEM-01 | `a/docs/manual.md` has a managed marker. Two eligible canonical entries designate it with its source ID and distinct unit IDs. | Reverse requirement passes. Neither physical proximity nor identity alone is sufficient. |
| MEM-02 | Remove both designations and complete relevant discovery. Include an unrelated unmarked Markdown file. | The marked source is an orphan. The unmarked file has no reverse requirement. |
| MEM-03 | An unreadable eligible catalog candidate might designate the unmatched source. An independent duplicate unit identity is established elsewhere. | Orphan status is unverified. The duplicate remains a violation. |
| MEM-04 | Independent evidence establishes that `a/example/` belongs to a separate base. Its entries and sources sit below the selected catalog path. One of its entries is invalid. | Do not attribute its sources, entries or internal defects to the selected base. Independent membership does not require child conformance. |
| MEM-05 | Only the presence of `knowledge.md` or uncertain artifact evidence suggests another base. | Filename alone does not establish another base. Where the evidence leaves ownership uncertain, neither inclusion nor exclusion can be confirmed. |
| MEM-06 | An eligible entry of the selected base explicitly points to a source of the independent base. | Keep the forward relationship in its own scope, subject to authorization. It does not transfer ownership or expand collection discovery. |
| MEM-07 | An in-base link or junction leads to an excluded or unauthorized location. | The route does not enlist the destination. Indirection without safe support or proven scope leaves dependent work unverified. |
| MEM-08 | An entry uses the right source ID but its locator leads to another file. A child catalog also lists the otherwise unmatched parent source. | Neither relationship supplies the required parent designation. Establish an orphan only if remaining eligible evidence rules out a match. Report independent identity conflicts where established. |
