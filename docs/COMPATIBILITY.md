# Compatibility

This repository uses directory-based Agent Skills: each skill is a directory containing a `SKILL.md` file with `name` and `description` frontmatter. The workflow itself is portable; only discovery locations differ by agent.

| Agent | User-level location | Project-level location | Notes |
| --- | --- | --- | --- |
| Codex | `~/.agents/skills` | `.agents/skills` | Codex scans repository skill folders from the working directory to the repository root. |
| Claude Code | `~/.claude/skills` | `.claude/skills` | The skill directory name becomes the slash-command name. |
| OpenCode | `~/.config/opencode/skills` | `.opencode/skills` | Also discovers compatible `.claude/skills` and `.agents/skills` folders. |
| Gemini CLI | Not documented for user-level skills | `.gemini/skills` | Skills are project-scoped and activated by the agent when relevant. |
| Hermes Agent | `~/.hermes/skills` | Use an external skill directory if needed | Hermes uses this as its source-of-truth directory. |

## Official References

- [OpenAI Codex: Build skills](https://developers.openai.com/codex/skills)
- [Anthropic Claude Code: Extend Claude with skills](https://code.claude.com/docs/en/skills)
- [OpenCode: Skills](https://opencode.ai/v2/docs/skills/)
- [Gemini CLI: Activate skill tool](https://geminicli.com/docs/tools/activate-skill/)
- [Hermes Agent: Skills system](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills/)

## Design Constraints

- Use a lowercase kebab-case directory name and a `SKILL.md` file.
- Keep the common `name` and `description` frontmatter fields so agents can discover the skill.
- Avoid agent-specific extensions unless the skill needs an agent-only capability; portable instructions should remain in the body of `SKILL.md`.
- Treat a skill as executable guidance: review it before installation and never publish credentials, authentication state, or private documents.
