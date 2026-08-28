#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
temp_dir="$(mktemp -d)"
trap 'rm -rf "$temp_dir"' EXIT

test_install() {
  local tool="$1"
  local expected_path="$2"

  if [[ "$tool" == gemini-cli ]]; then
    HOME="$temp_dir/home" "$repo_root/scripts/install.sh" notion-diary-correction --tool "$tool" --project "$temp_dir/project"
  else
    HOME="$temp_dir/home" "$repo_root/scripts/install.sh" notion-diary-correction --tool "$tool"
  fi

  test -f "$expected_path/SKILL.md"
}

test_install codex "$temp_dir/home/.agents/skills/notion-diary-correction"
test_install claude-code "$temp_dir/home/.claude/skills/notion-diary-correction"
test_install opencode "$temp_dir/home/.config/opencode/skills/notion-diary-correction"
test_install gemini-cli "$temp_dir/project/.gemini/skills/notion-diary-correction"
test_install hermes "$temp_dir/home/.hermes/skills/notion-diary-correction"

echo "Installer smoke tests passed."
