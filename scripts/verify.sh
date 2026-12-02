#!/usr/bin/env bash
# The single quality gate. A PR may only be opened when this exits 0.
# Runs: lint, format check, type check, tests with coverage.
set -uo pipefail
cd "$(dirname "$0")/.."

failed=0
summary=()

run() {
  local name="$1"; shift
  if "$@" >"/tmp/verify-$name.log" 2>&1; then
    summary+=("$name: pass")
  else
    summary+=("$name: FAIL (see below)")
    failed=1
    echo "----- $name output -----"
    tail -n 60 "/tmp/verify-$name.log"
  fi
}

run lint    python3 -m ruff check src tests
run format  python3 -m ruff format --check src tests
run types   python3 -m mypy
run tests   python3 -m pytest --cov=taskapi --cov-report=term-missing --cov-fail-under=80

echo
echo "===== verify summary ====="
printf '%s\n' "${summary[@]}"
grep -E "passed|failed" /tmp/verify-tests.log | tail -n 1 || true
grep -E "^TOTAL" /tmp/verify-tests.log || true

if [ "$failed" -ne 0 ]; then
  echo "verify: FAILED"
  exit 1
fi
echo "verify: OK"
