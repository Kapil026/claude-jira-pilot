#!/usr/bin/env bash
# PostToolUse hook: format and auto-fix lint on the Python file Claude just edited.
# Never blocks; verify.sh is the real gate.
set -uo pipefail

file="$(python3 -c 'import json,sys; d=json.load(sys.stdin); print(d.get("tool_input",{}).get("file_path",""))' 2>/dev/null)"

case "$file" in
  *.py)
    python3 -m ruff format --quiet "$file" 2>/dev/null || true
    python3 -m ruff check --fix --quiet "$file" 2>/dev/null || true
    ;;
esac
exit 0
