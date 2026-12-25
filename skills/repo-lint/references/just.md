# The task runner

Every repo has a `justfile` at its root, and [just](https://just.systems/man/en/) is the only task runner. People, agents, git hooks and CI all call the same recipes.

- Pin just the way the repo pins its other tools.
- Describe a recipe with `[doc('…')]`, not a comment, so that `just --list` shows it.
- A package manager's own scripts, such as those in `package.json`, may stay when a tool needs them. Call them from a recipe, and document only the recipe.
- `scripts/check.py` reports a missing `justfile`, and any Taskfile or Makefile outside vendored code.

## Move a repo from Taskfile

1. List every task with `task --list-all`, and every place that calls one: docs, scripts, CI, git hooks, agent instructions and messages printed by the tasks themselves.
2. Write a recipe for each task, using the table below.
3. Compare the two before you delete anything. For each task, `task --dry <name>` and `just --dry-run <name>` must show the same commands. Run only recipes that change nothing outside the repo. Ask before you run one that deploys, deletes or touches a live system.
4. Update every caller from step 1, then delete the Taskfile and its pinned version in the same PR.
5. List the renamed commands under **Breaking changes**, and the recipes you didn't run under **How to test**.

| Taskfile | justfile |
| --- | --- |
| `vault:init` | `vault-init`. Recipe names cannot hold a colon |
| `desc` | `[doc('…')]` |
| `internal: true` | `[private]`, or a name that starts with `_` |
| `vars` for the whole file | `name := 'value'` |
| `requires`, as in `task init ENV=dev` | A parameter with no default: `init env:`, called with `just init dev` |
| `{{.REF \| default "latest"}}` | A parameter with a default: `deploy ref='latest':` |
| `{{.CLI_ARGS}}` | `*args` |
| `deps` | `build: generate`. These run in order. Add `[parallel]` for Taskfile's behaviour |
| `task: other` first or last in `cmds` | `build: first && last` |
| `cmds` with a <code>- \|</code> block | A recipe that starts with `#!/usr/bin/env bash` and `set -euo pipefail`. Otherwise each line runs in its own shell |
| `dir` | `[working-directory: 'folder']` |
| `dotenv` | `set dotenv-load` |
| `platforms` | `[linux]`, `[macos]` or `[windows]` |
| `prompt` | `[confirm('…')]` |
| `preconditions` | A test at the start of the recipe that prints the message and exits with 1 |
| `status` | A test at the start of the recipe that exits with 0 when there is nothing to do |
| `sources`, `generates` | Nothing. Let the tool's own cache decide, or always run it |

Two traps:

- just also uses `{{ }}`. Write `{{{{` for a literal `{{`, such as in a Go or Helm template.
- just pastes a parameter into the script as text. Use `{{quote(name)}}` for any value that may hold spaces or shell characters.
