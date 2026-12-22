# How-to guides

A how-to guide takes a competent reader to a goal they already have. Source: https://diataxis.fr/how-to-guides/

## Rules

- **Name the goal in the title.** "How to deploy the collector" is good. "Deploying the collector" could be about whether to. "Collector" could be anything. Links to the guide may drop "How to".
- **Choose goals people have**, not operations the tool offers. "Press Deploy to deploy" helps nobody.
- **Say what is needed first**: versions, access and anything already set up.
- **Order steps to avoid backtracking.** Keep the reader in one tool or file for as long as you can.
- **Allow for real conditions.** Branch where the real world does: "If you want x, do y."
- **Leave out teaching, background and full option lists.** Link to them. A short table of only the values this task needs can stay.
- **Start and stop at sensible points.** The guide needn't be complete from end to end.
- **Finish with a way to check it worked**, when that isn't obvious.

## Wording

- "This guide shows you how to…"
- "If you want x, do y. To achieve w, do z."
- "For every option, see <reference page>."

## Template

```markdown
# How to <reach the goal>

This guide shows you how to <goal>. You need <prerequisites>.

1. <Action, with its command.>
2. <Action.> If <condition>, <different action>.
3. Check that it worked: <command and what it should show>.

## Related

- <Reference page>: every option
- <Explanation page>: why it works this way
```

Use headings instead of a numbered list when steps are long.

## Common mistakes

- It explains how the system works between two steps.
- It documents every flag instead of the ones this goal needs.
- It covers several goals. Split it, one guide for each.
