# Contributing

Thank you for improving this collection.

## Adding a Skill

1. Create `skills/<skill-name>/SKILL.md` with YAML frontmatter containing `name` and `description`.
2. Keep the description narrow enough that unrelated tasks do not trigger it.
3. Add only resources that the skill actually uses.
4. Document the new skill in the table in [README.md](README.md).
5. Run `./scripts/validate-skills.sh` before opening a pull request.

## Pull Requests

Keep each pull request focused. Do not include credentials, private documents, or generated authentication files. Explain the workflow the skill supports and how you verified it.
