#!/usr/bin/env bash
# Render every .puml in a folder to SVG and PNG with PlantUML's bundled C4 library.
# Usage: render.sh [folder]   (default: docs/architecture)
set -euo pipefail

dir="${1:-docs/architecture}"

if ! command -v plantuml >/dev/null 2>&1; then
  echo "PlantUML not found; installing from the OS package manager..."
  if command -v apt-get >/dev/null 2>&1; then
    SUDO=""; [ "$(id -u)" -ne 0 ] && SUDO="sudo"
    $SUDO apt-get install -y -qq plantuml >/dev/null 2>&1 \
      || { $SUDO apt-get update -qq >/dev/null 2>&1 && $SUDO apt-get install -y -qq plantuml >/dev/null 2>&1; }
  elif command -v brew >/dev/null 2>&1; then
    brew install plantuml >/dev/null
  else
    echo "Install PlantUML (needs Java and Graphviz) and re-run." >&2
    exit 1
  fi
fi

shopt -s nullglob
files=("$dir"/*.puml)
if [ ${#files[@]} -eq 0 ]; then
  echo "No .puml files in $dir" >&2
  exit 1
fi

status=0
for f in "${files[@]}"; do
  for fmt in svg png; do
    out="$(plantuml -t"$fmt" -failfast2 "$f" 2>&1 | grep -v -E '^Picked up' || true)"
    if [ -n "$out" ]; then
      echo "$f ($fmt): $out" >&2
      status=1
    fi
  done
  # PlantUML draws syntax errors into the image instead of failing; catch that too.
  if grep -q "Syntax Error" "${f%.puml}.svg" 2>/dev/null; then
    echo "$f: syntax error drawn in output" >&2
    status=1
  fi
done

[ "$status" -eq 0 ] && echo "rendered: ${files[*]}"
exit "$status"
