#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'EOF'
Usage: ./scripts/install.sh <skill-name> --tool <tool> [--project <path>] [--force] [--dry-run]

Tools:
  codex | claude-code | opencode | gemini-cli | hermes | all

Examples:
  ./scripts/install.sh notion-diary-correction --tool codex
  ./scripts/install.sh notion-diary-correction --tool gemini-cli --project ~/work/my-project
EOF
}

if [[ "$#" -lt 3 ]]; then
  usage >&2
  exit 1
fi

skill_name="$1"
shift
tool=""
project_dir=""
force=false
dry_run=false

while [[ "$#" -gt 0 ]]; do
  case "$1" in
    --tool)
      tool="${2:-}"
      shift 2
      ;;
    --project)
      project_dir="${2:-}"
      shift 2
      ;;
    --force)
      force=true
      shift
      ;;
    --dry-run)
      dry_run=true
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Unknown option: $1" >&2
      usage >&2
      exit 1
      ;;
  esac
done

case "$tool" in
  codex|claude-code|opencode|gemini-cli|hermes|all) ;;
  *)
    echo "Choose a supported --tool value." >&2
    usage >&2
    exit 1
    ;;
esac

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
source_dir="$repo_root/skills/$skill_name"

if [[ ! -f "$source_dir/SKILL.md" ]]; then
  echo "Skill not found: $skill_name" >&2
  exit 1
fi

install_to() {
  local selected_tool="$1"
  local destination_root

  case "$selected_tool" in
    codex)
      destination_root="${project_dir:+$project_dir/}.agents/skills"
      [[ -n "$project_dir" ]] || destination_root="$HOME/.agents/skills"
      ;;
    claude-code)
      destination_root="${project_dir:+$project_dir/}.claude/skills"
      [[ -n "$project_dir" ]] || destination_root="$HOME/.claude/skills"
      ;;
    opencode)
      destination_root="${project_dir:+$project_dir/}.opencode/skills"
      [[ -n "$project_dir" ]] || destination_root="$HOME/.config/opencode/skills"
      ;;
    gemini-cli)
      destination_root="${project_dir:-$PWD}/.gemini/skills"
      ;;
    hermes)
      if [[ -n "$project_dir" ]]; then
        echo "Hermes only has a documented user-level install path; omit --project." >&2
        return 1
      fi
      destination_root="$HOME/.hermes/skills"
      ;;
  esac

  local destination="$destination_root/$skill_name"
  if [[ -e "$destination" && "$force" != true ]]; then
    echo "Already installed: $destination (use --force to replace it)" >&2
    return 1
  fi

  if [[ "$dry_run" == true ]]; then
    echo "Would install $skill_name for $selected_tool at $destination"
    return 0
  fi

  mkdir -p "$destination_root"
  if [[ -e "$destination" ]]; then
    rm -rf "$destination"
  fi
  cp -R "$source_dir" "$destination"
  echo "Installed $skill_name for $selected_tool at $destination"
}

if [[ "$tool" == all ]]; then
  if [[ -n "$project_dir" ]]; then
    echo "--tool all cannot be combined with --project because Hermes has no documented project path." >&2
    exit 1
  fi
  for selected_tool in codex claude-code opencode gemini-cli hermes; do
    install_to "$selected_tool"
  done
else
  install_to "$tool"
fi
