# skills

Skills for coding agents. Each one is a folder in `skills/`, with a `SKILL.md` that tells the agent when and how to use it.

| Skill | Use it to |
| --- | --- |
| [diataxis-docs](skills/diataxis-docs/SKILL.md) | Write, review or reorganise a repo's documentation to the [Diátaxis](https://diataxis.fr/) standard |
| [repo-front-door](skills/repo-front-door/SKILL.md) | Set up a repo's contributing guide, agent rules, README and pull request template to one house standard |

## Install a skill

For Claude Code, copy the skill's folder into `~/.claude/skills/`:

```sh
git clone https://github.com/davetheninja/skills.git
mkdir -p ~/.claude/skills
cp -r skills/skills/diataxis-docs ~/.claude/skills/
```

To use it in one repo only, copy it into that repo's `.claude/skills/` instead.

## Licence

[Apache 2.0](LICENSE)
