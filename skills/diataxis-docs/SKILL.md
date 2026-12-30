---
name: diataxis-docs
description: Write, review or reorganise a repo's documentation to the Diátaxis standard, written in Simplified Technical English. Use for any work on a README, docs folder, tutorial, how-to guide, reference or explanation, even if Diátaxis isn't named.
---

# Diátaxis documentation

Every documentation page serves one reader need. Diátaxis (https://diataxis.fr/) names four, and most documentation problems come from mixing them. Use this skill to write new pages, check existing ones and sort out mixed ones. Diátaxis fixes the structure. The prose follows Simplified Technical English (ASD-STE100, https://www.asd-ste100.org/), for every type.

## Pick the type

Ask two questions about the content, whether it is a page, a section or a single sentence:

1. Does it guide what the reader **does**, or tell them what they need to **know**?
2. Is the reader **studying** (gaining skill) or **working** (using skill they have)?

| Content | Reader is | Type | Answers | Rules and template | Example |
| --- | --- | --- | --- | --- | --- |
| Guides action | Studying | **Tutorial** | "Can you teach me to…?" | [tutorial](references/tutorial.md) | [example](examples/tutorial.md) |
| Guides action | Working | **How-to guide** | "How do I…?" | [how-to guide](references/how-to-guide.md) | [example](examples/how-to-guide.md) |
| Gives knowledge | Working | **Reference** | "What is…?" | [reference](references/reference.md) | [example](examples/reference.md) |
| Gives knowledge | Studying | **Explanation** | "Why…?" | [explanation](references/explanation.md) | [example](examples/explanation.md) |

Read the rules for a type before you write or review a page of that type. Open its example when you need to see the finished shape.

Judge by the reader's need, not by the title or the difficulty. The types that get confused most:

- **Tutorial or how-to guide?** Basic versus advanced is the wrong test. A tutorial is a lesson on a safe, managed path, where the author is responsible for the reader's success. A how-to guide helps someone who is already competent do a real task, where conditions vary and the reader is responsible. A page that only installs and configures the product is normally a how-to guide.
- **Reference or explanation?** Would someone open it in the middle of a task, or read it after stepping away to think? Tables and lists of options are reference. Reasons, history and trade-offs are explanation.

## Write in Simplified Technical English

Every page this skill writes or fixes uses Simplified Technical English (STE), the controlled-English standard for technical documentation. It applies to all four types. Full rules: [simplified technical english](references/simplified-technical-english.md).

The rules that catch most existing prose:

- One idea per sentence, about 20 words at most.
- Active voice. Name the actor: "cron runs the job", not "the job is run".
- Present tense. Steps use the imperative: "Open the file", not "You should open the file".
- No contractions: "does not", not "doesn't".
- One term per concept, forever. Pick "folder" and never switch to "directory".
- Plain verbs with one meaning. Avoid "draw", "put", "execute", "utilize".
- No idioms, jokes or rhetorical questions.
- Keep articles ("a", "the"). Avoid noun strings longer than three nouns.

## Layout for a repo

Diátaxis sets no folder names. These are our conventions, so that every repo looks familiar:

```text
README.md            landing page
docs/tutorials/      lessons
docs/how-to/         named by goal: deploy-the-collector.md
docs/reference/      named by the thing described: cli.md, configuration.md
docs/explanation/    named by topic: masking.md
```

- **Create a folder only when it has a real page.** Never add empty sections or placeholder pages. A small repo may have one folder, or only a README.
- **Put new pages in these folders, even if older pages sit loose in `docs/`.** Move an older page only when it is part of the job. The exception is a repo with a docs site, or folders that already sort pages by another scheme: keep that layout and apply the types within it.
- **The README is a landing page, not a fifth type.** It says what the project is and who it is for, offers one quick way to try it, and introduces the docs, saying what each link is for. Short mixed content is fine there. Move a section to `docs/` once it grows past what a newcomer needs.
- **Group doc links by type** in the README, or in `docs/README.md` when there are more than about seven. When you add a page, you may regroup the existing links. Leave the rest of the README alone.
- **Leave conventional files where tools expect them**: `ARCHITECTURE.md`, `CONTRIBUTING.md`, `AGENTS.md`, `CHANGELOG.md`, `SECURITY.md`, `LICENSE`. Keep their usual form, and apply the types to long sections inside them.
- **For very different audiences**, such as users and contributors, split by audience where it helps the reader, and keep the types distinct inside each.

These are layout conventions, so a repo's own instructions win over them. STE is different: it is the default for every repo. Only a repo's explicit style guide replaces it.

## How to work

Do what was asked. A request for a review gets a report, not edits. A request to fix one page covers that page, the pages its content moves to, and the links between them. It doesn't cover other pages' problems: mention those in your reply.

### Write a page

1. Name the reader, their need and the type. If the need spans two types, plan two linked pages.
2. Read the code or run the product to get the facts. Don't add a claim you haven't confirmed.
3. Write to the rules for that type.
4. Move anything that belongs to another type to its own page, and link the two. If that page is out of scope, mention the gap in your reply.
5. Add the page to the README or docs index, then run the checks below.

### Review documentation

Read every page in scope and compare its claims with the code: commands, options, defaults, versions and paths. A page can be the right type and still be wrong, and wrong facts hurt readers more than mixed types. Report in this form, most harmful problem first, with one row per problem:

```markdown
| Page | Type now → should be | Problem | Smallest useful fix |
| --- | --- | --- | --- |

**No problems found:** pages read that need nothing.
**Missing:** reader needs that no page serves, and how you know readers have them.
**Do first:** the one change that helps readers most.
**Checked:** what you ran or compared with the code, and what you couldn't.
```

Quote the sentence or name the section at fault. A stray clause that helps the reader isn't worth reporting. Not every project needs all four types, so an absent type is a gap only when a real need goes unmet. STE faults are reportable too: quote the sentence and give the shortest compliant rewrite.

### Reorganise existing documentation

Work in small steps that each leave the docs better and complete. Don't plan a grand structure first; let it form as content moves. See [splitting a mixed page](examples/splitting-a-mixed-page.md) for one worked through.

1. Start with the page you were asked about, or else the one that mixes types most.
2. Label each section with its type, and move the ones that don't belong. If the destination already has a fact, merge the two rather than repeat it.
3. Rewrite the moved text for its new type. Pasting it under a new heading isn't enough.
4. Keep every fact that is still true. Correct those the code contradicts, and add missing ones the reader needs. Keep a claim you can't check, and list it in your reply.
5. Search the whole repo for links to moved pages and headings, including code, tests, CI and agent instructions, and update them.
6. If you were asked to do more than one page, repeat. Commit each step separately if you are committing.

## Check before you finish

- [ ] Each page serves one type, and the title shows which need it meets.
- [ ] Steps contain no digressions, and reference contains no advice or argument.
- [ ] You ran the commands and checked the facts against the code. Your reply lists what you couldn't check.
- [ ] Every link and heading anchor works, and every page can be reached from the README.
- [ ] There are no empty sections or placeholders.
- [ ] The prose follows Simplified Technical English: short active sentences, no contractions, one term per concept.

Diátaxis keeps types apart, but it can't make content accurate, complete or consistent. Those still need checking. If a rule makes a page worse for its reader, favour the reader and say why.
