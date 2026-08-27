# Skills

Reusable Codex skills for focused workflows.

## Included Skills

| Skill | Description |
| --- | --- |
| [`notion-diary-correction`](skills/notion-diary-correction/SKILL.md) | Correct English diary entries in Notion, preserve the original, and add a polished American-English version with Chinese explanations. |

## Install

Clone this repository and copy a skill folder into your Codex skills directory:

```bash
git clone https://github.com/Talljack/skills.git
cp -R skills/skills/notion-diary-correction ~/.codex/skills/
```

Restart Codex or start a new task after installing. The skill can then be invoked as `$notion-diary-correction` or selected automatically for matching requests.

## Repository Layout

```text
skills/
├── skills/                       # Installable skills
│   └── notion-diary-correction/
│       ├── SKILL.md              # Skill instructions
│       └── agents/openai.yaml    # Optional Codex UI metadata
├── scripts/validate-skills.sh    # Lightweight repository validation
└── .github/workflows/validate.yml
```

## Contributing

Contributions are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md), keep each skill focused, and run the validation script before opening a pull request:

```bash
./scripts/validate-skills.sh
```

## Security

Never commit API tokens, browser cookies, saved authentication state, or personal diary content. See [SECURITY.md](SECURITY.md) for vulnerability reporting.

## License

This project is licensed under the [MIT License](LICENSE).
