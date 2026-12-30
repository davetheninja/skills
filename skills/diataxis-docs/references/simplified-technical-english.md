# Simplified Technical English

STE (ASD-STE100, https://www.asd-ste100.org/) is the controlled-English standard for technical documentation. It applies to every type and every page this skill writes or fixes, unless the repo has its own style guide.

## Rules

- **One idea per sentence.** About 20 words at most. Split anything longer.
- **Subject next to its verb.** Keep the doer and the doing together: "The scheduler runs the job at midnight", not "The job, because of the new configuration, is run at midnight by the scheduler".
- **Active voice.** Name the actor: "cron runs the job", not "the job is run". Use passive only when the actor is unknown or irrelevant.
- **Present tense.** No future or perfect tenses in prose: "The command prints the number", not "The command will have printed the number".
- **Imperative in steps.** "Open the file", not "You should open the file" or "The file is opened".
- **Must, should, may.** "Must" means a requirement. "Should" means a recommendation. "May" means a permission. "Can" states only an ability.
- **No contractions.** "does not", not "doesn't". "it is", not "it's".
- **One term, one meaning.** Pick a name for each concept and never vary it. Never use two words for one thing, and do not overload a normal word with a second meaning inside the docs.
- **Plain verbs.** Avoid verbs with many meanings: "draw", "make", "put", "run", "execute", "utilize". Prefer "create", "insert", "start", "use".
- **No idioms or figures of speech.** "fails silently" becomes "returns no error". No jokes, no rhetorical questions.
- **Acronyms spelled out at first use**, then used consistently: "Command Line Interface (CLI)", later "CLI".
- **The product's own names verbatim.** File names, options, labels and output exactly as the product shows them.
- **Articles always.** "a folder", "the crontab". Do not drop them to save space.
- **Short noun strings.** Three nouns at most. "the default snapshot save time", not "default snapshot save time setting value".
- **No possessives on things.** "the files in the folder", not "the folder's files". A person may keep one: "the reader's task".

## By type

- **Tutorial and how-to steps:** imperative, one action each. Expectations in present tense: "The output shows…".
- **Reference:** plain declarative statements, usually third-person fragments: "Saves a snapshot and prints its number."
- **Explanation:** present tense, active voice, reasons stated as facts the code confirms.

## Wording

Bad:

> You shouldn't be using `--keep` unless it's needed, since it will have deleted older snapshots which can't be recovered afterwards. The tool's automatic pruning behavior might also potentially cause unexpected data loss issues.

Good:

> `--keep` deletes old snapshots. Deleted snapshots cannot be recovered. `--keep` also removes snapshots the tool selects automatically, so the tool might delete a snapshot you wanted to keep.

The fix removed contractions, future tense and hedging ("potentially", "might also"), split one 45-word sentence into three, replaced the possessive "The tool's automatic pruning behavior" with a clause, and kept one term per concept ("deletes", "snapshots", "tool").
