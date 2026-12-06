#!/bin/bash
# Render tail parts in THIS container, straight into film6/cycles/ (no git round-trip).
# Takes the parts marked "local" in PARTS6.txt, newest-first, and renders each one.
set -uo pipefail
D="$(cd "$(dirname "$0")" && pwd)"; PY=/home/user/bpyenv/bin/python
for spec in "$@"; do
  echo "=== local part $spec $(date -u +%H:%M)"
  "$PY" "$D/anim6.py" "$D/cycles" "$spec" 0.62 12 >> /tmp/local6.log 2>&1 || echo "renderer exited non-zero for $spec"
  echo "=== done $spec $(date -u +%H:%M); cycles holds $(ls "$D/cycles" | grep -c '\.png$') png"
done
