#!/usr/bin/env bash
# Stop hook: if code changed in this session and verify.sh fails, tell Claude to keep working.
# Exit code 2 sends stderr back to Claude and prevents it from stopping.
set -uo pipefail

input="$(cat)"
active="$(printf '%s' "$input" | python3 -c 'import json,sys; print(json.load(sys.stdin).get("stop_hook_active", False))' 2>/dev/null)"

# Already continued once because of this hook: let it stop, to avoid an endless loop.
if [ "$active" = "True" ]; then
  exit 0
fi

cd "${CLAUDE_PROJECT_DIR:-.}" || exit 0

# Nothing changed under src/ or tests/: nothing to verify.
if git diff --quiet HEAD -- src tests 2>/dev/null && [ -z "$(git ls-files --others --exclude-standard src tests)" ]; then
  exit 0
fi

if ! output="$(bash scripts/verify.sh 2>&1)"; then
  {
    echo "scripts/verify.sh is failing. Fix the failures before finishing, or if you cannot,"
    echo "follow the stop rules in the implement-verify-report skill."
    echo "$output" | tail -n 40
  } >&2
  exit 2
fi
exit 0
