---
type: Specification
title: Formula for Agentic Knowledge Specification
description: Normative FAK contract for portable artifacts, knowledge identity, discovery
  and conformance.
x-fak-source-id: fak-specification-source.54391439-55da-422f-9a9d-ab0c1403003e
status: draft
---

# Formula for Agentic Knowledge Specification

**Version** · `0.1.0-draft.1`  
**Status** · Draft for review

## 1. Purpose and authority

FAK should make the simple things simple and the sophisticated things possible.

FAK provides the building blocks. Communities decide how to assemble them.

This specification defines a portable contract for knowledge bases, stable knowledge-unit identities, scoped discovery, and relationships among independently maintained collections. A standalone base needs a manifest and a catalog. A registry, shared vocabulary, hosted service and common deployment are optional.

The keywords MUST, MUST NOT, SHOULD and MAY have the meanings in [BCP 14](https://www.rfc-editor.org/info/bcp14/) when they appear in uppercase. The prose specifies meaning, applicability and behavior. The [companion JSON Schemas](schemas/README.md) specify normative machine-readable constraints on projected logical records. Both apply. A disagreement is a specification defect to resolve before publication. The [examples](../../../examples/conformance/0.1.0-draft.1/README.md), [traceability](TRACEABILITY.md), architectural decisions and tool results are informative.

### 1.1 Terms and conformance subjects

- A **knowledge unit** is independently identified knowledge. It can designate a whole source or a selected portion. A **knowledge source** is its representation or originating resource.
- A **knowledge base** controls its manifest and logical catalog. A **catalog entry** maps a unit to its source, includes it by reference, or preserves a former address. A **registry** lists base descriptors for optional discovery.
- An **artifact** can be assessed for its representation and structure. A **collection assessment** covers applicable relationships in a stated scope. A **role assessment** covers the behavior a producer, consumer or validator claims.
- Producers create and maintain conforming artifacts. Consumers discover, resolve or interpret knowledge under independently established permissions. Validators assess applicable rules and report results and limits. These roles can be adopted independently.

A claim MUST identify its role or subject and its scope. Optional adoption creates the applicable responsibilities within the adopter's scope. It does not transfer governance or require other participants to adopt the same capability. Conformance does not establish factual correctness, trust, authority, relevance or permission.

## 2. Versions and OKF applicability

FAK contract versions follow [SemVer 2.0.0](https://semver.org/spec/v2.0.0.html). A manifest and registry each MUST declare `contract_version` as a well-formed SemVer string. A missing declaration or malformed value is a locally determinable conformance violation. A well-formed version outside the implementation’s supported set leaves version-dependent checks unverified. Establish this distinction before choosing a version-specific schema. A schema’s version constant checks the version it describes and does not diagnose support for other versions. Catalog entries inherit their declaring manifest's version. Base descriptors inherit their registry's version. A target base declares its own version. When both contracts are supported, a difference alone MUST NOT prevent a relationship from being verified. An unsupported version MUST be disclosed and checks that depend on it remain unverified. Independently established results still apply. No implementation is required to support multiple versions. Published revisions are immutable. During 0.x, compatibility changes are documented explicitly. A future 1.0.0 release establishes stable compatibility commitments. A FAK version is independent of an OKF version, a source revision and a tool version.

This draft pins [OKF v0.3 at revision `dfef2d1572aba0f9a1b7d305f6cf02836b62cce1`](https://github.com/open-knowledge-format/open-knowledge-format/blob/dfef2d1572aba0f9a1b7d305f6cf02836b62cce1/SPEC.md) for its OKF-dependent representations. Use the pinned rules applicable to the document, even if no OKF version is declared. If an applicable explicit declaration differs, disclose the discrepancy. The version difference alone establishes no violation. Report what satisfies the pinned rules independently and leave compatibility unverified where it cannot be established. An unmanaged source need not use OKF.

Report document results independently of bundle results. Only assess bundle conformance against an identified OKF bundle root and scope. A FAK base or repository can contain an OKF bundle without being identical to it. An optional OKF index does not establish FAK membership.

## 3. File-backed data and artifact projection

### 3.1 Parsing and logical data

The file-backed artifacts use OKF UTF-8 Markdown with frontmatter delimited by lines exactly equal to `---` as defined by the pin. Parse frontmatter as a YAML 1.2 mapping using the [YAML 1.2 Core Schema](https://yaml.org/spec/1.2.2/#103-core-schema). A parser MUST reject duplicate keys before projection, unsupported custom tags and unsafe application object construction. Treat `<<` as an ordinary key with no merge semantics. Aliases MAY represent finite acyclic JSON-compatible data. Enforce resource bounds during parsing and expansion. Report unverified checks if limits prevent assessment. Independently established violations remain reportable.

Logical contract values are JSON objects with string keys, arrays, strings, finite numbers, booleans and null. A non-string key, cyclic value or nonfinite number is a violation. FAK imposes no runtime-specific numeric precision or magnitude limit. An implementation that cannot represent a value accurately MUST disclose affected assessment limits and MUST NOT silently alter that value when rewriting. Authors can use strings for exact identifiers and precision-sensitive values.

### 3.2 Project the logical record

Use the envelope below to select the named mapping. A base manifest, registry or participating catalog document MUST have the applicable OKF type and mapping. A marked entry remains subject to assessment if its envelope is invalid. Copy the selected mapping and add its document title and description from the top-level OKF fields when present. These two fields MUST NOT be repeated inside the FAK mapping. Assess the result against the named JSON Schema. The managed source projection instead contains only the named top-level source identifier. Assess OKF fields under OKF. Additional native frontmatter fields remain outside the projected FAK record. Neither Markdown body prose nor an OKF index supplies a required FAK field.

| Artifact | Native OKF type | FAK data | Schema |
|---|---|---|---|
| Base manifest | `Knowledge Base` | `x-fak-knowledge-base` mapping and native title and description | [manifest](schemas/manifest.schema.json) |
| Registry | `Knowledge Base Registry` | `x-fak-registry` mapping and native title and description | [registry](schemas/registry.schema.json) |
| Catalog entry | `Catalog Entry` | `x-fak-catalog-entry` mapping and native title and description | [catalog entry](schemas/catalog-entry.schema.json) |
| Managed source | Applicable OKF concept type | `x-fak-source-id` as a one-property object | [managed source](schemas/managed-source.schema.json) |

Core FAK mappings MUST use the defined case-sensitive field names. The schemas close those mappings. A designated `attributes` map permits arbitrary string keys and JSON-compatible values. Unfamiliar permitted metadata alone does not fail conformance. Authorized editors MUST preserve such metadata unless explicitly asked to remove it. Metadata may help interpret knowledge. It does not change a relationship or grant access. Communities can share vocabulary or apply local admission policies without adding FAK obligations to other participants.

### 3.3 Base manifest

| Field | Meaning |
|---|---|
| `contract_version` | Required FAK version. |
| `id` | Required base identifier. |
| `title`, `description` | Required nonempty discovery text. |
| `catalog` | Required portable local relative locator of the catalog directory. |
| `home`, `vocabulary` | Optional mappings. Each supplies an `id` in the declaring catalog. |
| `feedback` | Optional mapping with required `location`. Brief `guidance` and `instructions` with a local unit `id` are separately optional. No feedback is submitted by reading the advertisement. |
| `attribution` | Optional mapping with independently optional descriptive `organization` and `maintainer`. These do not establish source authorship or permission. |
| `attributes` | Optional extensible mapping. |

A file-backed Markdown base MUST supply its manifest through a directory entry named exactly `knowledge.md` at its base root. Check the entry and validate the content it opens under [§5.2](#52-local-relative-locator-rules). A manifest can describe the base in its Markdown body. Such descriptions do not by themselves establish membership. A standalone base can omit every optional field, all embedded sources and all registry participation.

### 3.4 Registry

An adopted registry MUST declare `contract_version`, its own `id`, `title` and a `bases` array. `description` and `attributes` are optional. The array can be empty. Each descriptor MUST contain `id`, `title`, `description` and `location` and can include `attributes`. Base identity MUST be unique among its descriptors. A descriptor's identifier matches the destination base identity and its title and description serve discovery. Preserve independent governance and versioning. A registry can set its own listing criteria, and FAK structural conformance does not enforce them. An adopted file-backed Markdown registry MUST be supplied through a directory entry named exactly `registry.md` in its declared directory. Check the entry and validate the content it opens under [§5.2](#52-local-relative-locator-rules). A registry can share a directory with a base manifest or use a separate location. Registry participation is optional for a base.

### 3.5 Catalog entries and sources

All entries require `id` and `type` and can contain `attributes`. A canonical entry MUST supply `source` and MUST NOT supply `target`. A reference or redirect MUST supply `target` and MUST NOT supply `source`. Titles and descriptions are required for canonical and reference entries and optional for redirects. The OKF document type and the FAK entry role are separate.

A canonical entry designates the unit's source. Its `source` mapping requires `type` and `location`. A managed relationship MUST supply `id` distinct from the unit identity. When the managed source is assessed, its top-level `x-fak-source-id` MUST match `source.id` by identity component. An unmanaged relationship MUST omit `source.id`. It can retain native identifiers and provenance where available. Source type expresses participation in managed source identity and provides no guarantee about physical locality, ownership or trust.

`source.selection` is optional nonempty, human-readable, source-specific text. Omit it for a whole-source unit. For a selected passage it can identify a heading, chapter or other natural portion. It is data. FAK imposes no universal grammar or mandatory interpreter. Structural acceptance does not establish that the passage was found. If the selection cannot be verified, report that limitation and distinguish any surrounding evidence from the intended passage. Several units can share a source and selection while retaining distinct identities.

A reference states intentional membership of an existing unit. A redirect preserves the former route of the same unit after relocation. Both need `target.address` and can include `target.base.location` as a direct hint. A supplied `target.base` MUST contain `location`. The unit identity encoded in `target.address` MUST match the entry’s own unit identity. After validating and decoding the address, a differing unit identity establishes a continuity violation from the entry alone. An assessor MUST NOT require destination retrieval to establish that finding. Matching identities provide no assurance about the destination record until it is independently assessed. A redirect is available for integrity and resolution and MUST NOT be returned as current membership. A catalog entry's descriptive body supplies collection guidance and cannot replace source content or provenance.

## 4. Identity and qualified addresses

### 4.1 Identifiers and responsibilities

An identifier has the form `<descriptor>.<identity>` split at the first U+002E period. The descriptor follows the ASCII grammar below. The identity is one or more Unicode scalar values, including any later periods. Unpaired surrogates are invalid. Bare identity text is literal, including spaces and percent signs. Compare only the identity by exact scalar sequence. Consumers MUST NOT trim, normalize, case-fold or resolve aliases for equality. A stable printable spelling and UUID generation are informative authoring options.

A producer MUST assign stable identities that distinguish entities in the applicable interoperability scope and preserve the published sequence through movement, ordinary revision and changes of ownership. A unit keeps its identity across memberships and redirects. A base keeps its identity through location and registry changes. An adopted registry has its own identity independent of its location. A managed source retains a separate identity through moves and representation changes. Descriptors, source selection and locations carry no equality semantics. No allocation service, namespace or specific generator is required.

A base and unit identity pair addresses one record in that base. A catalog MUST NOT contain duplicate unit identities across roles. A maintained unit has one designated canonical mapping. Report competing canonical claims and observed collisions within inspected scope. Consumers MUST NOT disambiguate by descriptor or inferred issuer, or merge conflicts automatically. An assessment cannot prove worldwide uniqueness or authenticate an identity.

### 4.2 Qualified addresses

The following [ABNF](https://www.rfc-editor.org/rfc/rfc5234.html) matches a complete address. Quoted typed prefixes match case-insensitively in ASCII. `ALPHA` and `DIGIT` are ASCII.

```abnf
descriptor    = 1*(ALPHA / DIGIT) *("-" 1*(ALPHA / DIGIT))
address       = [registry-part "/"] base-part "/" unit-part
registry-part = "registry." address-id
base-part     = "base." address-id
unit-part     = "unit." address-id
address-id    = descriptor "." 1*(unreserved / pct-encoded)
unreserved    = ALPHA / DIGIT / "-" / "." / "_" / "~"
pct-encoded   = "%" HEXDIG HEXDIG
```

Producers encode the identity as UTF-8, percent-escaping each byte outside the unreserved set from [RFC 3986](https://www.rfc-editor.org/rfc/rfc3986.html). Both hex cases are accepted. Consumers MUST parse the complete typed structure before decoding the identity in each segment exactly once as strict UTF-8. A decoded delimiter is identity text. Reject malformed escapes, invalid UTF-8, raw reserved characters, queries, fragments and unexpected or empty segments. The route cannot supply a retrieval location by itself. A bare identifier needs its applicable base or entity context.

For example, `base.operations.Lab.v2/UNIT.manual.ops%2Fitem%237%252F` addresses a unit with identity `ops/item#7%2F`. The embedded literal `%2F` remains unchanged after one decode.

## 5. Discovery, local locators and resolution

### 5.1 Catalog discovery and filesystem boundaries

For collection assessment, keep catalog discovery within established membership and independently authorized scope. See [§5.5](#55-base-membership-and-reverse-integrity).

The declared catalog root and its ordinary subdirectories make up one logical catalog. Enumerate eligible descendants recursively within independently authorized scope. Match the exact lowercase suffix `.md` and exclude exact basenames `index.md` and `log.md` at any depth, independently of host case matching. Exclude files and directory subtrees whose descendant name begins with `.`, as in the pinned OKF rules. Apply this rule to catalog discovery below the declared root. It does not classify an independently authorized external locator. An eligible candidate participates when its frontmatter contains `x-fak-catalog-entry`. An unreadable eligible candidate leaves inspection incomplete. A marked invalid entry is a finding, even if its OKF type is missing or wrong. An unmarked OKF concept, an index link and a directory name confer no participation. Enumeration order has no significance.

Catalog discovery MUST exclude the base manifest and any file in scope whose registry role and location are established, regardless of registry selection or whether the file carries `x-fak-catalog-entry`. Use the evidence available within the authorized discovery scope. A basename alone cannot establish an artifact role or reserve the name at unrelated paths. This rule requires no separate registry lookup, retrieval or validation.

If the host cannot distinguish exact path spellings, report the scope limitation. Authors can avoid sibling names that differ only by case. A complete inspection can establish absence. A partial inspection MUST NOT turn unseen records into confirmed absence or a global uniqueness claim.

### 5.2 Local relative locator rules

A portable local relative locator consists of one or more nonempty slash-separated path components, with an optional trailing slash for a directory. The characters `/` and `\` cannot be part of a component. A leading slash, drive prefix or NUL is invalid for this local notation. `.` and `..` denote the current directory and parent. Interpret components in order from the anchor using filesystem semantics. Dot components in explicit locators do not change the discovery exclusion for dot-prefixed names. A percent character is literal in a local locator. No URI decoding applies. The contract does not transpose this grammar onto provider-native locators or native OKF path fields.

For the file-backed Markdown representation, catalog, local source and direct base locators anchor at the declaring base root. Registry descriptor locations anchor at the declared registry directory. These anchors apply when the entry is a link. Authorized parent traversal can locate a sibling base. Embedded sources cannot silently escape their intended base or bundle. Separately authorize a locator used for an external source and do not infer that a destination is permitted from a string prefix or mere normalization.

For a manifest or registry, verify the exact spelling of the recorded directory entry, including case. A local file locator for either role MUST spell the required final component exactly. A case-insensitive open alone does not establish the recorded spelling. A supporting implementation MAY follow a same-directory link to a differently named file after verifying the route and authorizing each hop before retrieval under §5.3. A differently named file supplied directly MUST NOT substitute for the required entry. Validate the content retrieved through that entry against the expected native OKF type, FAK mapping and projected record schema under §3.2.

Catalog descent MUST stay within the actual catalog root as well as independently authorized locations. A consumer or validator MAY support indirection, including symbolic links and junctions. If supported, check the resolved destination before traverse or retrieval and detect cycles by tracking previously visited destinations on the active traversal path. Do not collapse dot segments across unresolved indirection to establish permission. A link route cannot admit out-of-root or dot-excluded content to the catalog. Stop on cycles and unauthorized or unverifiable routes and disclose affected limits. An implementation without safe support can skip the route and report incomplete assessment. Detecting a traversal cycle and reporting an incomplete inspection does not by itself establish an artifact structural violation.

#### Interpreting a source locator

When interpreting `source.location`, a consumer MAY use the catalog entry’s Markdown guidance, descriptive `attributes` and the declaring base’s advertised vocabulary alongside its independently configured capabilities. For example, collection guidance can explain that an opaque manual reference is meant for a proprietary document system. These hints describe the intended interpretation. They cannot activate a capability, select an unauthorized destination or confer permission. Use a supported, independently configured interpretation within permitted scope. If the intended interpretation cannot be established, including when relevant hints conflict and cannot be reconciled, report the limitation, leave source-dependent checks unverified and do not retrieve a guessed destination. No locator field, provider classification or additional schema is required.

### 5.3 Authorized scope and lookup

A consumer MUST establish permitted identities and locations independently of retrieved knowledge before retrieval. Check permission at every hop, including direct hints, transport redirects and fallback. An operator MAY explicitly authorize membership of a selected registry under a constrained location policy. Existing access permissions and explicit exclusions take precedence. A listing alone supplies no permission. Never allow retrieved text or metadata to change permissions or execute tools.

**Discovery scope** selects relevant permitted collections for an objective. **Resolution scope** covers identified, relevant dependencies. An implementation that adopts targeted dependency resolution MAY follow an independently authorized dependency outside ordinary discovery, and MUST keep unrelated units of that base outside ordinary discovery. Standalone participation does not require this capability.

When resolving a cross-base route, use an established permitted base context, then an applicable selected registry entry, then an independently permitted direct hint as applicable. Respect explicit registry qualification. Do not substitute another registry or claim registry verification without the named registry. A base-qualified route can recover through a direct locator from a stale or unavailable registry route if separately authorized. Report the stale route and fallback. Denial and exclusion cannot be bypassed as fallback.

Verify expected identities after permitted retrieval. A resolved registry, base, unit or managed source with a different identity violates the applicable relationship check. Preserve unit identity at every verified reference or redirect hop. Detect cycles using visited base and unit identity pairs. Report conflicting usable mappings. Unavailable sources or unapproved destinations leave dependent checks unverified. Do not invent replacements or widen the search. For `home.id`, `vocabulary.id` and `feedback.instructions.id`, the declaring catalog MUST have a matching canonical or reference entry. A redirect is ineligible. Report absence only where established. An inaccessible external target does not undo a verified local eligibility check.

### 5.4 Returned knowledge and provenance

Consumers returning a unit or excerpt MUST retain known, permitted canonical unit identity, originating base, designated source, managed source identity when applicable, actually retrieved location, observed revision when available, and relevant route or selector. Keep source claims, author or contributor attribution, generating actors, reviewers, maintainers and observed verification distinct. Indicate unknown authorship explicitly. Preserve available source evidence through synthesis and distinguish collection guidance and interpretations from source claims. Disclose inaccessible, stale or unverified context as applicable. Do not expose credentials or restricted locations. No particular result format, mandatory source author field or inference of trust follows from these rules.

### 5.5 Base membership and reverse integrity

Independent knowledge bases govern their own membership. Physical nesting alone does not establish ownership, inheritance, a relationship, a governance dependency or an obligation to register either base. An assessment MUST NOT attribute artifacts of an established independent base to the assessed base solely because of physical containment or overlapping discovery paths. Membership confers no permission. An explicit designation of a dependency remains subject to §§3.5 and 5.2–5.3.

Each owned managed source MUST have at least one eligible canonical entry in the owning base's catalog with a valid managed relationship designating the same source and matching its identity under §4.1. Several units MAY designate one managed source. An equal ID at a different destination, a designation by another base, an unmanaged relationship, a reference or a redirect does not satisfy this requirement. Ordinary uncataloged Markdown and unmanaged artifacts have no reverse requirement. A reliably recognized managed-source marker makes a document a candidate for assessment under the applicable representation rules. A marker alone does not identify the owning base.

An assessor MUST establish both source membership and the absence of an eligible designation before reporting an orphan. A confirmed match establishes that source's reverse check without establishing completeness for the catalog. Uncertain membership or insufficient inspection leaves affected checks unverified. Preserve independent findings and disclose the limitation. Apply the existing authorization and locator rules to every requested relationship. A narrower authorized assessment MUST disclose omitted required work when reporting collection results.

When a file-backed assessment relies on a manifest filename probe at a relevant boundary, it MUST use the exact `knowledge.md` path at that location within independently authorized scope. Reliable absence establishes only that the expected entry is missing there. In an ordinary directory that was not selected as a base root, that absence alone MUST NOT produce a missing-manifest finding or establish ownership. Unreadable, changing, malformed or ambiguous boundary evidence MUST NOT establish absence. Where remaining evidence is insufficient, report affected membership and reverse checks as unverified.

**Informative guidance.** Existing manifests, declarations and verified routes can help establish membership. An exact-name manifest with a reliably established distinct base identity can support a boundary finding where the evidence establishes independent membership. The name alone supplies no proof of identity, membership, ownership, authority or permission. Recognizing an independent base requires neither a child conformance assessment nor a mandatory boundary probe, recursive base discovery, registry lookup or network retrieval. Adopters choose their own authoring, staging, ingestion and adoption workflows. Local staging does not remove an owned managed source's reverse obligation.

## 6. Assessment and evidence

A validator MUST remain read-only with respect to assessed knowledge, independently authorize any retrieval, and refrain from executing embedded content or attesters or submitting feedback. Assess serialization and logical compatibility before structural evaluation. A structural result applies only to the assessed record and applicable schema. Evaluate relationship integrity, actual execution-boundary behavior and semantic interpretation separately. A successful schema check provides no assurance of successful retrieval, permission enforcement, global uniqueness or truth.

Assess directory-entry name and placement separately from the retrieved content. A requested representation check MUST fail if reliable evidence establishes that the required entry is absent, that a differently named or misplaced entry was supplied directly, or that the exact entry is a directory instead of a file or supported link to a file. If evidence of the entry’s name or placement is insufficient, report the affected check as unverified. A known exact entry with an unresolved or inaccessible link preserves the established name and placement result and leaves content-dependent checks unverified. Failed retrieval alone cannot establish absence of the directory entry.

For each reported result, make the applicable check, artifact or subject, inspected scope and reason understandable. No diagnostic serialization is prescribed.

| Outcome | Meaning |
|---|---|
| Passed | An applicable check completed and satisfied the rule. |
| Failed | An applicable check established a violation. |
| Unverified | An applicable check could not be completed, for example because of authorization, resource limits, unsupported version or capability, or unavailable evidence. |
| Not applicable | The rule does not apply to this subject. Report why. |
| Not requested | The rule could apply but was outside the assessment requested. Report why. |

A producer or consumer can participate without adopting every optional capability. Report any impact of unsupported behavior on the result. Use the [examples](../../../examples/conformance/0.1.0-draft.1/README.md) to distinguish expected rule outcomes from observed tool results. A no-fetch expectation needs execution-boundary evidence when an implementation claims to meet it. Semantic and interpretive evaluation can use human review, representative scenarios and criteria for evidence and uncertainty.
