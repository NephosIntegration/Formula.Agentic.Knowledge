---
type: Reference
title: Adopter base vocabulary
description: Interpret local metadata used by this adopter example.
x-fak-source-id: adopter-vocabulary-source.bd6899b6-ab46-4045-a592-e7c4a73495a0
---

# Adopter base vocabulary

A vocabulary explains what a base means by its local metadata. A reader or agent should be able to tell where a field appears, what values it accepts, how to interpret those values, and what to do when the field or the thing it names is unavailable.

## What to put in your own vocabulary

Document the terms you actually use. For each term, give its exact spelling and placement, expected value or shape, path anchor if applicable, and an example. Explain which choices the field supports and what consumers can conclude from it. Add a catalog entry for the vocabulary and advertise that entry’s unit ID in the manifest’s `vocabulary.id`. This base’s [vocabulary entry](catalog/vocabulary.md) and [manifest](knowledge.md) show both relationships.

Both conventions below live in `x-fak-catalog-entry.attributes`. They describe the files in this adopter base. A FAK consumer can use the ordinary catalog relationships without implementing either convention.

## included_source

A string holding the manifest-relative path to the managed source already included in this adopter folder. For example, the [quickstart entry](catalog/quickstart.md) declares `included_source: quickstart.md`. Its fully qualified `source.location` identifies the upstream document. Its included file is the source shipped with the walkthrough.

For this kit, stay inside the authorized extracted folder, open the included file, and compare its `x-fak-source-id` with the entry’s `source.id` by identity component. Report the included path actually used. If the path is unavailable or unauthorized, leave the dependent check unverified. If the identities differ, report the mismatch. The catalog’s ordinary Markdown link is a way for a person to reach the same file.

## local_copy

An optional entry attribute for a pinned copy intended to travel with this adopter base for offline use. It records where to place or find the copy and which upstream revision it represents. The declaration can be present before assembly. Check that the file exists before using it. The catalog reference still identifies the upstream unit. For a worked declaration, see the [specification entry](catalog/specification.md).

| Field | Meaning |
| --- | --- |
| `location` | Path to the bundled file, relative to this adopter base’s manifest. Keep the file inside the distributed folder. |
| `upstream_revision` | Exact upstream Git commit to use when copying or verifying the file. |
| `unit_id` | Specific upstream unit represented by the copy. For a reference to the specification release index, identify the complete revision that was selected when the copy was assembled. |

For the walkthrough, use the pinned copy and its companion schemas together. Report the source revision when citing the bundled material. Checking whether the upstream designation has advanced is a separate, authorized lookup. If the copy is missing or outside permitted scope, leave dependent checks unverified.

These conventions are local to the adopter base. An implementation must explicitly support their interpretation before it can act on either attribute. The attributes supply descriptive information and cannot grant access or invoke any action.
