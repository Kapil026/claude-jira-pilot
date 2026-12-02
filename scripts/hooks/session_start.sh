#!/usr/bin/env bash
# SessionStart hook: install dependencies in cloud sessions only.
# Skips the install when pyproject.toml has not changed since the last run.
set -uo pipefail

if [ "${CLAUDE_CODE_REMOTE:-}" != "true" ]; then
  exit 0
fi

cd "${CLAUDE_PROJECT_DIR:-.}" || exit 0
stamp=".claude/.setup-hash"
current="$(sha256sum pyproject.toml | cut -d' ' -f1)"

if [ -f "$stamp" ] && [ "$(cat "$stamp")" = "$current" ]; then
  exit 0
fi

if bash scripts/setup.sh; then
  echo "$current" > "$stamp"
fi
exit 0
