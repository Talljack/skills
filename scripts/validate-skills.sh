#!/usr/bin/env bash
set -euo pipefail

status=0

while IFS= read -r skill_file; do
  if ! head -n 1 "$skill_file" | grep -qx -- '---'; then
    echo "Missing YAML frontmatter: $skill_file" >&2
    status=1
    continue
  fi

  if ! sed -n '2,/^---$/p' "$skill_file" | grep -qE '^name: [a-z0-9-]+$'; then
    echo "Missing or invalid name in: $skill_file" >&2
    status=1
  fi

  if ! sed -n '2,/^---$/p' "$skill_file" | grep -qE '^description: .+'; then
    echo "Missing description in: $skill_file" >&2
    status=1
  fi

  if grep -q '\[TODO:' "$skill_file"; then
    echo "Unfinished TODO in: $skill_file" >&2
    status=1
  fi
done < <(find skills -type f -name SKILL.md | sort)

# Guard against personal device IDs, local paths, and private infrastructure leaks
privacy_pattern='([0-9A-Fa-f]{8}-[0-9A-Fa-f]{16}|/Users/yugangcao|talljack\.me|com\.talljack|youxuplan\.top|Talljack/ios-indie-starter|verify_yg_device)'
while IFS= read -r content_file; do
  if grep -En "$privacy_pattern" "$content_file" >&2; then
    echo "Private/personal identifier leak detected in: $content_file" >&2
    status=1
  fi
done < <(find skills -type f ! -path '*/evals/fixtures/*' | sort)

if [[ "$status" -eq 0 ]]; then
  echo "All skills passed validation."
fi

exit "$status"
