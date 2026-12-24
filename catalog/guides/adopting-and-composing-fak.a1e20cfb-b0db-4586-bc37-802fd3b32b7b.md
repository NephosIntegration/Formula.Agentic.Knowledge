---
type: Catalog Entry
title: Adopting and composing FAK
description: Organize existing knowledge so people, agents, and tools can find and use the right sources.
tags:
- engineering
- federation
- governance
x-fak-catalog-entry:
  id: adopting-and-composing-fak.a1e20cfb-b0db-4586-bc37-802fd3b32b7b
  type: reference
  target:
    address: base.fak-adopter.ed181f03-9184-4a22-badb-12cc264a46e3/unit.adopting-and-composing-fak.a1e20cfb-b0db-4586-bc37-802fd3b32b7b
    base:
      location: examples/adopter/knowledge.md
  attributes:
    classification: reference
    domain: formula-knowledge
---

# Adopt FAK with your own knowledge

The [FAK adopter base](../../examples/adopter/knowledge.md) walks you through a complete first use of FAK. Start with a recurring question and its sources, or choose an existing collection such as a project’s notes and documentation. You’ll give readers a shared starting point for finding the right material, then see how a colleague and an assistant use it to answer the question with evidence. The catalog is browsable by people and indexable by compatible agents and tools. Existing documents can stay where their owners maintain them.

## Try FAK with an agent

Paste this into an agent that can read the GitHub repository and the local files you choose to share. Start with a rough topic such as onboarding, or tell the agent which collection you already want to organize.

```text
Read the hosted FAK adopter guide at:
https://github.com/NephosIntegration/Formula.Agentic.Knowledge/blob/main/examples/adopter/START-HERE.md

Follow its links to the adopter manifest and agent workflow. Walk me through
a small trial with knowledge I already have. Ask me one question at a time.
If I give you a recurring question, help me find the sources that answer it.
If I give you a collection, inventory it and ask whether to catalog it in
place or make a self-contained copy. Inspect only the locations I authorize.

Show me the proposed catalog entries and a question we could use to check
discovery. Ask before writing a manifest or catalog or moving source files.

If we build the base, explain how to use it in its manifest and link to the
matching spec revision from:
https://github.com/NephosIntegration/Formula.Agentic.Knowledge
With my approval, add a pointer in the project’s agent instructions or README.
```

You can stop after reviewing the proposed entries, or authorize the agent to create the base and run the retrieval check. If the agent can’t open the hosted guide, give it the path to an authorized checkout or to `START-HERE.md` in an extracted adopter kit.

## Start with the walkthrough

1. Open [Start here](../../examples/adopter/START-HERE.md). Use the adopter base itself as the worked example by opening its manifest, finding the quickstart in the catalog, and following the entry to its source.
2. [Build your first base](../../examples/adopter/quickstart.md) with your own sources. The quickstart shows how the manifest, catalog entries, and sources fit together. You’ll check the routes and learn how to detect a source identity mismatch.
3. Give a colleague and an assistant the manifest and a representative question. Ask them to explain what they found and which sources support it. To have an agent lead the adoption, give it the [launch prompt](../../examples/adopter/START-HERE.md#hand-this-to-an-agent). It can interview you, inventory approved sources, and build and check the catalog once you authorize the work.

## Explore what comes next

Read [Adopting and composing FAK](../../examples/adopter/adopting-and-composing-fak.md) when you’re ready to add a local vocabulary, list bases in a registry, or share knowledge across independently maintained collections.

Browse the [whole adopter catalog](../../examples/adopter/catalog/index.md) for the walkthrough, guide, assistant prompt, vocabulary, and [specification entry](../../examples/adopter/catalog/specification.md). If you received a portable copy, start from its `START-HERE.md` and use the pinned specification when it is included.
