#!/usr/bin/env bash
# PostToolUse hook (Write|Edit): ruff-format the edited backend file, then run
# that module's tests (full backend suite for Python; `vitest related` for
# frontend). Non-zero exit (2) feeds the failure back to Claude.
set -uo pipefail

file="$(jq -r '.tool_input.file_path // .tool_response.filePath // empty')"
[ -z "$file" ] && exit 0

root="${CLAUDE_PROJECT_DIR:-$PWD}"

case "$file" in
  "$root"/backend/*.py)
    rel="${file#"$root"/backend/}"
    (cd "$root/backend" && uv run ruff format "$rel")

    output="$(cd "$root/backend" && uv run pytest -q 2>&1)"
    status=$?
    if [ "$status" -ne 0 ]; then
      echo "$output" >&2
      exit 2
    fi
    ;;
  "$root"/frontend/src/*.ts | "$root"/frontend/src/*.tsx)
    output="$(cd "$root/frontend" && pnpm exec vitest related "$file" --run 2>&1)"
    status=$?
    if [ "$status" -ne 0 ]; then
      echo "$output" >&2
      exit 2
    fi
    ;;
esac
exit 0
