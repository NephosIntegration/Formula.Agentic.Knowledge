# Adopter catalog

Start at the [manifest](../knowledge.md) and use this index to browse the entries. The index is curated navigation. Tools discover eligible entry files in the directory declared by the manifest.

## What belongs in an entry

Choose a knowledge unit people might look for independently: a whole procedure, a relevant section of a policy, or a reference to a unit maintained by another base. Write a title a reader will recognize and a description that says what the unit helps answer. Put those discovery fields beside `type: Catalog Entry` in the outer frontmatter. Put the unit ID and role in `x-fak-catalog-entry`. The entry body can explain when to use the knowledge and give a reader a direct link. Keep the authoritative content at its source.

| Entry role | What to put in frontmatter |
| --- | --- |
| Canonical | The unit’s ID and its designated `source`. Use a managed source when it has a FAK source ID and an unmanaged source when it keeps its existing identity conventions. Give both a locator. Add a selection if the unit designates part of the source. |
| Reference | The existing unit’s ID and a qualified `target.address` preserving that identity. Supply an authorized base locator through your discovery setup, for example a direct location hint alongside the target address. |
| Redirect | The original unit’s ID and a target identifying its new route. Use it to preserve a former address after a move. Readers use redirects during resolution. |

## How to follow an entry

Use the entry’s role to follow its source or target. Preserve the unit ID when it moves or appears in another base. A managed source has a separate source ID. File-backed relative FAK locators are interpreted from the declaring manifest. Ordinary Markdown links are interpreted from the document that contains them.

The canonical entries below show fully qualified upstream locators and a local `included_source` hint for the shipped file. The specification entry shows a cross-base reference and a pinned `local_copy`. The project authoring entry shows an upstream reference with a fully qualified target locator. The feedback entry demonstrates how a manifest can advertise a local instruction unit. See the [adopter vocabulary](../vocabulary.md) for how to interpret those optional attributes. For your own catalog, use locators your intended readers can interpret and are permitted to open.

See the quickstart for a [managed Markdown source](../quickstart.md#build-the-first-route) and an [existing unmanaged source](../quickstart.md#add-the-other-sources). Compare those examples with the [specification reference](specification.md) in this catalog.

## Browse the entries

* [Start here](start-here.md) - Make a slice of existing organizational knowledge usable by people, agents, and tools.
* [Build your first FAK base](quickstart.md) - Organize related sources around a real question and test how people and agents use the base.
* [Adopt FAK with an assistant](with-an-assistant.md) - Hand the adopter guide to an agent and have it lead the interview, build the catalog, and check discovery.
* [Adopter base vocabulary](vocabulary.md) - Interpret local metadata used by this adopter example.
* [Adopting and composing FAK](adopting-and-composing-fak.md) - Practical adoption patterns for standalone bases, communities and federated knowledge.
* [FAK Specification](specification.md) - Find the current upstream specification or the revision bundled for the walkthrough.
* [Give feedback on the adopter base](feedback-guide.md) - Report a broken route, missing instruction, or confusing step to the people who maintain the adopter base.
* [Project knowledge organization and authoring](project-authoring.md) - See how the main FAK project organizes, describes, and maintains the knowledge it catalogs.
