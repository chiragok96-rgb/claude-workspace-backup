#!/usr/bin/env bash
# Render a handful of scattered frames with overlays burnt in, for a look-check before committing to
# a full distributed render.  usage: stills.sh <frame> [frame ...]
set -u
export PYTHONHASHSEED=0
export DEBIAN_FRONTEND=noninteractive
REPO=$(cd "$(dirname "$0")" && git rev-parse --show-toplevel)
PY=/home/user/bpyenv/bin/python
if [ ! -x "$PY" ]; then python3.11 -m venv /home/user/bpyenv || exit 11; fi
"$PY" -c 'import bpy' 2>/dev/null || /home/user/bpyenv/bin/pip install -q bpy==5.0.1 || exit 12
"$PY" -c 'import PIL, numpy' 2>/dev/null || /home/user/bpyenv/bin/pip install -q pillow numpy || exit 13
command -v ffmpeg >/dev/null || { apt-get update -qq && apt-get install -y -qq ffmpeg; }
rm -rf /home/user/srimandir; cp -r "$REPO/projects/srimandir/scene" /home/user/srimandir || exit 20
cd /home/user/srimandir || exit 21
echo "=== build ==="
"$PY" build.py >/tmp/build.log 2>&1 || { tail -25 /tmp/build.log; exit 30; }
grep -q 'built ' /tmp/build.log || { tail -25 /tmp/build.log; exit 31; }
mkdir -p "$REPO/stills"
for F in "$@"; do
  echo "=== frame $F ==="
  "$PY" render.py srimandir.blend /home/user/fr "$F" "$F" 1 100 10 >/tmp/r.log 2>&1 || { tail -15 /tmp/r.log; exit 40; }
  "$PY" finish.py /home/user/fr /home/user/fin "$F" "$F" >/tmp/f.log 2>&1 || { tail -15 /tmp/f.log; exit 50; }
  cp "/home/user/fin/f_$(printf '%05d' "$F").jpg" "$REPO/stills/chk_$(printf '%05d' "$F").jpg" 2>/dev/null \
    || cp /home/user/fin/f_*.jpg "$REPO/stills/chk_$(printf '%05d' "$F").jpg"
done
cd "$REPO"
git add stills/ && git -c user.email=noreply@anthropic.com -c user.name=claude commit -q -m "srimandir: look-check stills" || true
for i in $(seq 1 15); do git push -q origin HEAD:stage && { echo "PUSHED STILLS"; exit 0; }; git fetch -q origin stage && git merge --no-edit -q FETCH_HEAD; sleep 4; done
echo "push failed"; exit 60
