> Example page. `snapdir` is a made-up tool that saves copies of a folder.

# Command reference

The commands in `snapdir` 2.0. `<folder>` defaults to the current folder.

## `snapdir save [<folder>]`

Saves a snapshot of the folder and prints its number.

| Option | Type | Default | Description |
| --- | --- | --- | --- |
| `--keep <n>` | Integer, 1 or more | Keep all | Deletes all but the newest `n` snapshots after saving |
| `--quiet` | Flag | Off | Prints errors only |

**Exit codes:** `0` saved, `1` folder not found, `2` not enough disk space.

**Example:** `snapdir save ~/projects --keep 14`

## `snapdir restore <number> [<folder>]`

Replaces the files in the folder with those in the snapshot. The restore leaves files created after the snapshot in place.

| Option | Type | Default | Description |
| --- | --- | --- | --- |
| `--dry-run` | Flag | Off | Lists the files that would change, and changes nothing |

**Exit codes:** `0` restored, `1` folder not found, `3` no snapshot with that number.

**Example:** `snapdir restore 1 --dry-run`

## `snapdir list [<folder>]`

Lists the snapshots of the folder, newest first. It has no options.

**Exit codes:** `0` listed, `1` folder not found.

**Example:** `snapdir list ~/projects`
