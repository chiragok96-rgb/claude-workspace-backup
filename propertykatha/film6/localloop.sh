#!/bin/bash
# Render an assigned span of frames into cycles/, a chunk at a time, skipping anything already there.
# Safe to re-run after a container restart or a killed task: it simply picks up the missing frames.
#   bash localloop.sh <first> <last> [chunk]
set -uo pipefail
D="$(cd "$(dirname "$0")" && pwd)"; cd "$D"; PY=/home/user/bpyenv/bin/python
A="$1"; B="$2"; CH="${3:-24}"
while :; do
  SPEC=$($PY - "$A" "$B" "$CH" <<'PYEOF'
import os, sys
a, b, ch = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
have = {int(f[2:7]) for f in os.listdir("cycles") if f.endswith(".png")}
miss = [f for f in range(a, b + 1) if f not in have][:ch]
if not miss: print(""); raise SystemExit
out, s, p = [], miss[0], miss[0]
for f in miss[1:] + [None]:
    if f == p + 1: p = f; continue
    out.append("%d-%d" % (s, p) if s != p else str(s)); s = p = f
print(",".join(out))
PYEOF
)
  [ -z "$SPEC" ] && { echo "LOCAL SPAN $A-$B COMPLETE"; break; }
  echo "=== local $SPEC $(date -u +%H:%M)"
  "$PY" anim6.py cycles "$SPEC" 0.62 12 >> /tmp/local6.log 2>&1 || echo "renderer exited non-zero for $SPEC"
done
