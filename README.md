# Skills

Reusable Agent Skills for focused workflows. Skills in this repository follow the open `SKILL.md` format and work with Codex, Claude Code, OpenCode, Gemini CLI, and Hermes Agent.

## Included Skills

| Skill | Description |
| --- | --- |
| [`notion-diary-correction`](skills/notion-diary-correction/README.md) | Correct English diary entries in Notion, preserve the original, and add a polished American-English version with Chinese explanations. |

## Install

Clone this repository, then use the installer to copy a skill to your chosen agent's native skill directory:

```bash
git clone https://github.com/Talljack/skills.git
cd skills
./scripts/install.sh notion-diary-correction --tool codex
```

The installer never overwrites an existing skill unless you pass `--force`.

### Supported Agents

| Agent | Default install location | Install command |
| --- | --- | --- |
| Codex | `~/.agents/skills` | `./scripts/install.sh notion-diary-correction --tool codex` |
| Claude Code | `~/.claude/skills` | `./scripts/install.sh notion-diary-correction --tool claude-code` |
| OpenCode | `~/.config/opencode/skills` | `./scripts/install.sh notion-diary-correction --tool opencode` |
| Gemini CLI | `./.gemini/skills` in the current project | `./scripts/install.sh notion-diary-correction --tool gemini-cli` |
| Hermes Agent | `~/.hermes/skills` | `./scripts/install.sh notion-diary-correction --tool hermes` |

To install into a specific project, use `--project` with Codex, Claude Code, OpenCode, or Gemini CLI:

```bash
./scripts/install.sh notion-diary-correction --tool claude-code --project /path/to/project
```

Use `--tool all` to install to every supported agent's default location. Gemini CLI is installed in the current directory's `.gemini/skills` folder in this mode.

See [Compatibility](docs/COMPATIBILITY.md) for discovery paths, behavior, and official documentation links.

## Repository Layout

```text
skills/
├── skills/                       # Installable skills
│   └── notion-diary-correction/
│       ├── SKILL.md              # Skill instructions
│       └── agents/openai.yaml    # Optional Codex UI metadata
├── scripts/                      # Install and validation utilities
├── docs/COMPATIBILITY.md         # Agent-specific installation details
└── .github/workflows/validate.yml
```

## Contributing

Contributions are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md), keep each skill focused, and run the validation script before opening a pull request:

```bash
./scripts/validate-skills.sh
./scripts/smoke-test-installer.sh
```

## Security

Never commit API tokens, browser cookies, saved authentication state, or personal diary content. See [SECURITY.md](SECURITY.md) for vulnerability reporting.

## License

This project is licensed under the [MIT License](LICENSE).
