# Reference

Reference describes the product so that a reader at work can look up a fact and trust it. Source: https://diataxis.fr/reference/

## Rules

- **Describe, and only describe.** Give facts, options, defaults, limits, errors and warnings, in neutral words.
- **Follow the structure of the product**: one section per command, module, endpoint or group of settings.
- **Use the same format for every similar item**, in an order readers can predict.
- **Be complete within the scope you state.** If something is left out, say so.
- **Check every fact against the code.** Generate reference from the code where you can. It doesn't replace the other types.
- **Add short examples** that show usage, without turning them into instructions.
- **State obligations plainly**: "You must…", "Never…".

## Wording

- "Returns the matching snapshots, newest first."
- "Default: `30`."
- "You must set x before y."

## Template

```markdown
# <The thing described>

<One sentence: what it is and what this page covers.>

## `<command, endpoint or setting group>`

<What it does, in one sentence.>

| Option | Type | Default | Description |
| --- | --- | --- | --- |

**Errors:** <what it returns, and when>

**Example:** <one short usage>
```

## Common mistakes

- It says why a default was chosen. Move that to explanation.
- It recommends a setting for a situation. Move that to a how-to guide.
- Similar items are described in different formats.
