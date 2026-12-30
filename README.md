# utvalda-skills

A curated selection of my agent skills, shared for anyone who finds them useful.

Each skill is a folder with a `SKILL.md` file in the [Agent Skills](https://agentskills.io) format. Claude Code, Codex, GitHub Copilot, Cursor and other agents that support this format can use them.

## Skills

| Skill | Description |
| --- | --- |
| [swedish-proofread-general](skills/swedish-proofread-general/SKILL.md) | Proofread Swedish text so it reads as written by a Swede, not translated from English. |
| [swedish-authoring](skills/swedish-authoring/SKILL.md) | Decide what goes into a Swedish document: facts and grounded recommendations only, no internal context or padding. Builds on swedish-proofread-general; install both. |
| [gen-z-translate](skills/gen-z-translate/SKILL.md) | Translate text into dense, natural-sounding gen-z English, with a dictionary organised by meaning. |

## Installation

Copy a skill folder into the skills directory of your agent. For example, for Claude Code:

```bash
git clone https://github.com/devmaximilian/utvalda-skills.git
cp -r utvalda-skills/skills/swedish-proofread-general ~/.claude/skills/
```

Other agents use their own skills directory. See the documentation of your agent.

You can also paste the content of a `SKILL.md` file into any chat assistant as instructions.

## License

[MIT](LICENSE)
