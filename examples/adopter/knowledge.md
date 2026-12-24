---
type: Knowledge Base
title: FAK adopter knowledge
description: Build and test a small FAK base around a question your organization needs to answer.
x-fak-knowledge-base:
  contract_version: 0.1.0-draft.1
  id: fak-adopter.ed181f03-9184-4a22-badb-12cc264a46e3
  catalog: catalog/
  home:
    id: adopter-home.e710e96a-8114-4122-a863-00bce3cee71c
  vocabulary:
    id: adopter-vocabulary.724ad329-c265-43c0-8b25-5551c729fb19
  feedback:
    location: https://github.com/NephosIntegration/Formula.Agentic.Knowledge/issues
    guidance: Describe your goal, the path you tried, and what happened. Share only material approved for the issue audience.
    instructions:
      id: adopter-feedback.59429d1a-87ea-4211-a70c-98889a8c81dd
---

# FAK adopter knowledge

This manifest is the stable starting point for the adopter base. It identifies the collection, declares the FAK contract it uses, and tells readers and tools how to discover its knowledge. The **home** introduces the collection and the **catalog** describes individual units and where to find them.

To use this base, open [Start here](START-HERE.md) or browse the [adopter catalog](catalog/index.md). To create your own, start with the [quickstart](quickstart.md).

## What belongs in a manifest

Start the file with YAML frontmatter between lines containing only `---`. Set the outer `type` to `Knowledge Base` and put the base title and description alongside it. Choose a title people recognize and a description that tells them what questions the base helps answer. Put the machine-readable relationships in `x-fak-knowledge-base`. The draft requires the title, description, contract version, base identity, and catalog location. The home, vocabulary, and feedback advertisements are optional. Use the Markdown body after the header to introduce the base and link to the routes people use.

| Field | How to fill it in |
| --- | --- |
| `contract_version` | Declare the FAK contract the base actually follows. This example follows `0.1.0-draft.1`. See the [specification entry](catalog/specification.md) for the upstream index and pinned offline revision. |
| `id` | Assign a distinct, stable base identity. A readable descriptor followed by a UUID is the convention used here. Preserve the identity when the same base moves. Assign a new one when creating an independently maintained base. |
| `catalog` | Locate the directory that holds the entries. This base uses `catalog/` relative to this manifest. Keep the catalog reachable when you copy the folder. |
| `home.id` | Optionally advertise a unit that introduces the base. Use the unit ID from an eligible canonical or reference entry in this catalog. This example uses the [Start here entry](catalog/start-here.md). |
| `vocabulary.id` | Optionally advertise the unit that explains your local metadata. Use the unit ID from an eligible canonical or reference entry in this catalog. This example uses the [vocabulary entry](catalog/vocabulary.md). |
| `feedback` | Optionally tell readers where to report gaps or corrections. Set `location` to a channel the maintainers use. Add brief `guidance` and, if useful, point `instructions.id` to a unit in the catalog. This base advertises the [feedback instructions](catalog/feedback-guide.md). |

## How to follow the manifest

Formula for Agentic Knowledge (FAK) gives people and agents a shared path from a question to the documents that provide evidence. Recognize this as a FAK manifest by its outer `type: Knowledge Base` and `x-fak-knowledge-base` frontmatter. Read the entries under the declared catalog directory. Select entries by their titles, descriptions, and relevance to the question. Follow a canonical entry to its source or a reference entry to its target unit, checking permissions at each hop. Resolve file-backed relative source locations from the directory containing this manifest. Cite the sources you use and say when evidence is missing or conflicting. The [catalog introduction](catalog/index.md) explains those roles and shows how to author an entry.

For this kit, the [local vocabulary](vocabulary.md) explains how to find the included files in an offline copy. Human readers can follow the local Markdown links. An agent can use the same links or interpret the documented local metadata within the folder it was given. The optional [registry](registry.md) demonstrates how to discover this manifest alongside the upstream project base. The manifest also works as a direct starting point. To tell a new agent where a project keeps its base, use the [workspace instruction example](with-an-assistant.md#help-a-new-agent-find-the-base).

This base follows the [pinned FAK 0.1.0-draft.1 specification](https://github.com/NephosIntegration/Formula.Agentic.Knowledge/blob/4330b7da594957eaec5650a37a9a783cbbdafebd/specification/versions/0.1.0-draft.1/SPEC.md) from [Formula.Agentic.Knowledge](https://github.com/NephosIntegration/Formula.Agentic.Knowledge). For an offline package, see the [specification entry](catalog/specification.md) for the bundled copy.

When you maintain a base, check that its advertised home, vocabulary, and feedback instruction IDs still select the intended entries. Use the manifest to orient readers, the home to guide them, and the catalog to describe the actual knowledge.

## How feedback works

Use the [feedback instructions](feedback-guide.md) to prepare a report. The frontmatter tells you which channel the maintainers monitor and how to find their reporting instructions through the catalog. A person or agent can draft a report offline. Posting it is a separate action that requires authorization and access to the advertised channel.

When you create your own base, choose a channel and an owner who reviews incoming reports. Keep reports separate from maintained knowledge until someone has reviewed the evidence and decided what to adopt.
