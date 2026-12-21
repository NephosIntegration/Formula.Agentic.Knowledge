---
type: Reference
title: Project knowledge metadata vocabulary
description: Optional project-specific descriptive metadata meanings and examples.
x-fak-source-id: metadata-vocabulary-source.a4dcb0cd-fb2b-4495-9cf7-0cb48b6ece7b
status: draft
---

# Project knowledge metadata vocabulary

This is the local metadata vocabulary advertised by the project base. It is distinct from the [framework domain vocabulary](domain-vocabulary.md), which defines the framework's entities and terms.

| Attribute | Meaning | Examples |
|---|---|---|
| `classification` | Collection-facing category of the knowledge unit. | `principle`, `reference`, `standard`, `decision` |
| `domain` | Broad topic relevant to scoped discovery. | `formula-knowledge`, `architecture`, `engineering` |
| `purpose` | Descriptive purpose of a base or registry entry. | `project-knowledge`, `feasibility` |

These examples are recommendations, not closed enumerations or required attributes. Only the applicable universal structural contract is deterministic. Unfamiliar domain keys within the designated `attributes` extension area are permitted (D030); do not assume their meaning or authority. A local classification does not authenticate knowledge, establish source authorship, expand access, or override source lifecycle and provenance.

For actual catalog examples see the PEP, KNP and PND entries and the knowledge-base home entry. Metadata is maintained for focused discovery rather than exhaustive classification.
