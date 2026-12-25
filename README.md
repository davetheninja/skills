# skills

Skills for coding agents. Each one is a folder in `skills/`, with a `SKILL.md` that tells the agent when and how to use it.

| Skill | Use it to |
| --- | --- |
| [diataxis-docs](skills/diataxis-docs/SKILL.md) | Write, review or reorganise a repo's documentation to the [Diátaxis](https://diataxis.fr/) standard |
| [repo-lint](skills/repo-lint/SKILL.md) | Bring a repo's `AGENTS.md`, `ARCHITECTURE.md`, `README.md` and `CONTRIBUTING.md` to one house standard, and sync them when it changes |

## Install a skill

For Claude Code, copy the skill's folder into `~/.claude/skills/`. `repo-lint` uses `diataxis-docs`, so install both:

```sh
git clone https://github.com/davetheninja/skills.git
mkdir -p ~/.claude/skills
cp -r skills/skills/diataxis-docs skills/skills/repo-lint ~/.claude/skills/
```

To use it in one repo only, copy them into that repo's `.claude/skills/` instead.

To update, run `git pull` in your clone and copy the folders again.

## Licence

[Apache 2.0](LICENSE)
