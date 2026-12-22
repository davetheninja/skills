# Splitting a mixed page

An example of the reorganise steps in `SKILL.md`. `snapdir` is a made-up tool that saves copies of a folder.

## Before

One page, `docs/usage.md`, serving three needs:

```markdown
# Usage

Run `snapdir save` to save a folder. Snapshots are never edited, because you
need to trust them when something goes wrong.

Options: `--keep <n>` deletes all but the newest n. `--quiet` prints errors only.

To run it every night, add this to your crontab:

    0 2 * * * snapdir save ~/projects --quiet
```

## Label each part

| Part | Does or knows | Studying or working | Type |
| --- | --- | --- | --- |
| "Run `snapdir save`…" and the option list | Knows | Working | Reference |
| "Snapshots are never edited, because…" | Knows | Studying | Explanation |
| "To run it every night…" | Does | Working | How-to guide |

## After

| New page | What changed besides the move |
| --- | --- |
| `docs/reference/cli.md` | The option list became a table. Types, defaults and exit codes were added from the code. |
| `docs/how-to/snapshot-every-night.md` | The title names the goal. Prerequisites and a check that it ran were added. |
| `docs/explanation/snapshots.md` | The single sentence became a short discussion, with the cost and the rejected alternative supplied by the author. |

`docs/usage.md` is deleted, the README lists the new pages by type, and links to `usage.md` elsewhere in the repo are updated.

There is no tutorial, and no empty folder for one. One gets written when newcomers need it.

If nobody could supply more than that one sentence of explanation, it would stay as a single line in an existing explanation page, or beside the fact it explains. A page needs enough content to be worth opening.
