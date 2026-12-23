---
type: Reference
title: Start here
description: Make a slice of existing organizational knowledge usable by people, agents, and tools.
x-fak-source-id: adopter-home-source.2851a8a1-09db-43a4-8db5-8f415073f537
---

# Start here

Pick a small area of organizational knowledge people already use, such as support escalation or onboarding. Bring a recurring question and the related sources a person or assistant would need to answer it. Build a catalog that people can browse and agents and tools can index. Keep authoritative documents where their owners already maintain them and point catalog entries at those sources.

## Hand this to an agent

Open an agent that can read files and write to a workspace you approve. Give it this folder or its repository location and paste the prompt below with the path or URL to this page. A rough topic is enough to start. The agent will ask what you need to find and where it can look.

> Use the FAK adopter guide at `<path-or-URL-to-adopter/START-HERE.md>` to help me build a FAK base for knowledge my organization already maintains. Read the adopter manifest and the agent workflow linked from the guide, then start the interview. Ask me one question at a time and inspect the sources I authorize. Lead the work through proposing, creating, and checking a catalog that points to those sources where they already live.

Expect a new manifest and catalog you can hand to someone else, plus an answer to your first question with links to the evidence. The [agent workflow](with-an-assistant.md) describes the steps. For a hands-on walkthrough, go straight to the [quickstart](quickstart.md).

## What is in this base

- [Manifest](knowledge.md) explains what the base identifies and how to discover its catalog, home, and vocabulary. Give the manifest to a reader or tool that already knows what question it wants to answer.
- [Catalog](catalog/index.md) explains what belongs in an entry and how to reach the authoritative source. The entries in this kit are worked examples.
- [Quickstart](quickstart.md) and [agent workflow](with-an-assistant.md) help you build and test a base for your own knowledge.
- [Vocabulary](vocabulary.md) explains the local metadata that lets this kit travel as a folder, including how to use its pinned copy of the spec when present.
- [Composition guide](adopting-and-composing-fak.md) helps you grow beyond one base. Try the [example registry](registry.md) and [upstream authoring reference](catalog/project-authoring.md) to see how portable discovery works with an optional online source.
- [Feedback guide](feedback-guide.md) shows how to report a problem and how to offer a similar route in your own base.

## Walk through it yourself

Open the [base manifest](knowledge.md), browse its [catalog](catalog/index.md), and follow the [quickstart entry](catalog/quickstart.md) to its source. Use the [quickstart](quickstart.md) to build your own base. Give a colleague and an agent the same manifest and question, then compare the sources they find, what they can answer, and what remains uncertain.

For reference, see the [specification entry](catalog/specification.md). In a portable copy, use the pinned spec indicated by that entry. Once the base helps answer the question, use [Adopting and composing FAK](adopting-and-composing-fak.md) to decide what to add next.

## Write a home for your own base

Tell readers what questions the base helps answer, whose knowledge it covers, and what step to take first. Give them a direct route to the catalog and to any local vocabulary they need. An agent should be able to tell which sources to consider from the scope you describe and the entries it reads.

Use this page as an example of a home document. Give your home a catalog entry and place that entry’s unit ID in `home.id` on your manifest if you want to advertise it. Keep the orientation here and the topic descriptions in their catalog entries. Keep the home, manifest and catalog links together when distributing the base.
