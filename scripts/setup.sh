#!/usr/bin/env bash
# Install the project and dev tools. Safe to run repeatedly.
set -euo pipefail
cd "$(dirname "$0")/.."

PIP_FLAGS="--quiet"
# Cloud sessions and some containers use a system Python that needs this flag.
if python3 -m pip install --help 2>/dev/null | grep -q -- "--break-system-packages"; then
  if [ -z "${VIRTUAL_ENV:-}" ]; then
    PIP_FLAGS="$PIP_FLAGS --break-system-packages"
  fi
fi

python3 -m pip install $PIP_FLAGS -e ".[dev]"
echo "setup: ok"
