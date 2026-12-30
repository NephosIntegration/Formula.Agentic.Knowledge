---
type: Reference
title: Build your first FAK base
description: Organize related sources around a real question and test how people and agents use the base.
x-fak-source-id: adopter-quickstart-source.f3dc4e02-3b43-48f1-a934-1fac3836f891
---

# Build your first FAK base

Choose the path that matches what you already know.

- [Start with a question](#choose-a-question-and-scope-the-knowledge) if you want to make the evidence for a recurring task easier to find.
- [Adopt an existing collection](#adopt-an-existing-collection) if you already know which project notes, documentation, or other material you want to organize.

Both paths use the same manifest and catalog. Use the [launch prompt](START-HERE.md#hand-this-to-an-agent) if you want an agent to lead the work.

## Choose a question and scope the knowledge

Pick a recurring question that takes some digging. For example, “When should support escalate a report of intermittent data loss, and what should the handoff contain?” A team might already have most of the answer across three places.

| Existing source | What it contributes |
| --- | --- |
| Incident severity policy | The thresholds for deciding whether to escalate. |
| Support handoff procedure | The context and evidence the next team needs. |
| On-call guide | The team or route to contact, and where to check current coverage. |

Keep the catalog separate from the storage of the source documents. A catalog entry gives people and agents a title, a description, and a route to the source. The source can stay in its existing repository, shared drive, or document system. Readers and tools still need permission and a supported way to open it.

List the sources a knowledgeable colleague would use, who maintains them, and which versions apply. Include a known gap if there is one. Start from existing material you’re allowed to use, including sources in their current formats. Ask an assistant to help inventory and describe the sources if useful. Have a maintainer confirm which ones should answer the question and flag any conflicts or stale guidance.

## Adopt an existing collection

Start here if you want to make a whole body of knowledge discoverable. For example, a project repository may already hold research notes, architecture diagrams, proposed designs, and a decision register. Choose the collection now and pick questions to test it after the inventory.

1. **Inventory and agree on scope.** Record the documents, dependencies, and external references in scope. Note which material is maintained guidance, draft work, historical evidence, or an unresolved claim. Flag exclusions and inaccessible sources.
2. **Choose what happens to the sources.** To keep the current layout, point the catalog to the existing authoritative locations. To retire an old layout, make a self-contained copy under a location you choose, such as `FAK/`. Keep the originals for comparison. Carry forward original locations and known revisions as provenance. Preserve external locators and get permission before retrieving or copying external material.
3. **Build a faithful first pass.** Create a manifest, catalog, and home. Account for the material in the inventory and keep evidence, interpretations, and decisions distinguishable. Use the [worked example](#follow-the-worked-example) to create the first catalog route.
4. **Curate for day-to-day use.** Group material around how people find and maintain it. A file can support one or several useful units. Choose which units deserve independent discovery. Preserve assigned identities and provenance when reorganizing, then check links and locators again. For a migration, declare the new edit location after you’ve reviewed the base.
5. **Test discovery from the manifest.** Pick representative questions, such as “What evidence supports this finding?” and “Has the proposed direction been approved?” Give a fresh reader only the manifest, a question, and permitted scope. If you intend to retire the old layout, check that the migrated content and links work without relying on the old tree. See the [agent handoff example](with-an-assistant.md#help-a-new-agent-find-the-base).

## Follow the worked example

Open this adopter base’s [manifest](knowledge.md). Its `catalog` field points to a directory of entries. Open the [entry for this quickstart](catalog/quickstart.md). Its `source.location` names the upstream file using a full URL. The entry’s Markdown link opens the file in your folder. Agents can also use the manifest-relative `included_source` attribute described in the [adopter vocabulary](vocabulary.md). In the practice base below, the source locator uses a relative path, which FAK resolves from the declaring manifest.

## Build the first route

Use the handoff procedure to learn the file relationships, then add the other sources in your scope. For this practice route, a local Markdown copy lets you try the source-ID exercise without editing the original. When cataloging your real sources, use their existing locations wherever practical. Create this layout in a new folder. Place the manifest at the root and name it exactly `knowledge.md`, including case.

```text
knowledge.md
catalog/
  handoff.md
sources/
  handoff.md
```

Replace the example titles and descriptions below with your own. Generate three distinct UUIDs, one each for the base, the unit and the managed source. Substitute the same source ID in both places it appears. PowerShell’s `New-Guid` or a local UUID generator will work. UUIDs are a convenient convention. See the [specification entry](catalog/specification.md) for the contract this walkthrough uses.

**`knowledge.md`**

```markdown
---
type: Knowledge Base
title: Team handoff knowledge
description: How the team hands off open work.
x-fak-knowledge-base:
  contract_version: 0.1.0-draft.1
  id: team-handoff.<base-uuid>
  catalog: catalog/
---

# Team handoff knowledge

Find the [support handoff entry](catalog/handoff.md).
```

**`catalog/handoff.md`**

```markdown
---
type: Catalog Entry
title: Support handoff
description: What to include when handing off an open support request.
x-fak-catalog-entry:
  id: support-handoff.<unit-uuid>
  type: canonical
  source:
    type: managed
    id: support-handoff-source.<source-uuid>
    location: sources/handoff.md
---

Read the [support handoff procedure](../sources/handoff.md).
```

**`sources/handoff.md`**

```markdown
---
type: Reference
title: Support handoff
description: What to include when handing off an open support request.
x-fak-source-id: support-handoff-source.<source-uuid>
---

# Support handoff

Put your existing Markdown here.
```

The [manifest field guide](knowledge.md#what-belongs-in-a-manifest) and [catalog entry guide](catalog/index.md#what-belongs-in-an-entry) explain what each file is responsible for. To add an introductory page or a vocabulary when you need one, follow the examples in [Start here](START-HERE.md#write-a-home-for-your-own-base) and the [vocabulary](vocabulary.md#what-to-put-in-your-own-vocabulary).

If the document already has frontmatter, merge the applicable fields into that header. Keep the source title and description meaningful for the document. If you change any filenames or paths, update the locators and human-facing links together.

## Check and repair the route

- Start at `knowledge.md` and find the declared catalog and entry.
- Open the file named by `source.location` from the manifest directory. Compare the entry’s `source.id` with the document’s `x-fak-source-id`. The identity component after the first period must match. The unit, source, and base have distinct identities.
- Change the source-ID UUID **in the entry only** to a different UUID. Walk the route again. The file still opens, but the two source identities disagree. Restore the original identity and repeat the check.
- Open the ordinary Markdown links and any locally required assets from the copy you plan to hand off.

These checks establish the discovery path, the file location, and the source identity match for this example. Full FAK and pinned OKF conformance, the accuracy of the content, and external retrieval remain unverified.

## Add the other sources

Add catalog entries for the remaining knowledge in scope. Write each title and description so a reader can tell when to use it. Choose a managed source relationship when the source participates in FAK source identity. To catalog an existing source in place without adding a FAK source ID, create an unmanaged source relationship. Give it the existing locator and omit `source.id`. Both types can point to a source maintained outside your catalog.

For example, if the severity policy is a PDF in your document system, add an entry like this under `catalog/`. Replace the sample URL and unit ID with your own. Keep the PDF where its owner maintains it.

```yaml
---
type: Catalog Entry
title: Incident severity policy
description: Thresholds for deciding when a support incident must be escalated.
x-fak-catalog-entry:
  id: incident-severity.<unit-uuid>
  type: canonical
  source:
    type: unmanaged
    location: https://docs.example.org/support/incident-severity.pdf
---

Use this policy to determine whether the incident meets the escalation threshold.
```

Ask yourself whether the on-call guide deserves its own entry. If it answers a distinct question and has a usable locator, add it the same way. For existing knowledge already cataloged by another FAK base, see the [composition guide](adopting-and-composing-fak.md#5-share-knowledge-across-independent-bases) for when to use a reference.

Check that each entry leads to its intended source and identify who will update the entry when the source moves or is superseded. Keep access limits visible to the people reviewing the base.

## Leave instructions for the next reader

In your manifest’s Markdown body, explain what the base covers, how to use the catalog to reach and cite sources, and which specification revision the base follows. Follow the [adopter manifest’s example](knowledge.md#how-to-follow-the-manifest). Add a pointer to the manifest in the project’s existing agent instructions or README if you maintain that file. The [agent handoff guide](with-an-assistant.md#help-a-new-agent-find-the-base) shows what that pointer can say.

## Try the same question with a colleague and an assistant

Give both readers the manifest and the same question. Ask them to use the catalog to find relevant sources, answer what they can with links or citations, and say what is missing or conflicts. If you have another tool that understands the artifacts, check whether it can enumerate the entries and open the permitted sources from the same manifest.

The escalation example succeeds when the readers can find the applicable severity rule and handoff procedure, identify the contact guidance, and say which facts still need confirmation. A maintainer should review the answers against the actual sources. Compare the experience with the way the team answers the question today. If sources are missed or hard to distinguish, revise the catalog and try again.

When another independently maintained base is worth discovering, [explore the registry pattern](adopting-and-composing-fak.md#4-use-a-registry-with-local-admission-criteria).
