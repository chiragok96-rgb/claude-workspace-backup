#!/bin/bash
# PropertyKatha "mutation / patta" - render one contiguous chunk of the film9 Cycles frames on a helper session.
#   bash propertykatha/film9/helper9.sh <part> <frame-spec> [scale]  e.g.  bash ... 3 160-239 0.72
# Resumable: run it again after a timeout and it continues where it stopped.
# Output: branch render-m9-p<part> holding lossless chunks (libx264rgb -qp 0, bit-exact vs PNG) + per-frame JSON.
set -euo pipefail
PART="$1"; SPEC="$2"; SCALE="${3:-0.72}"; CHECK=1085
ROOT="$(git rev-parse --show-toplevel)"; cd "$ROOT"
git fetch -q origin propertykatha-backup
REV=$(git rev-parse FETCH_HEAD); git worktree remove --force /tmp/pk_src9 2>/dev/null || true; git worktree prune
git worktree add -q --detach /tmp/pk_src9 "$REV"
SRC=/tmp/pk_src9/propertykatha/film9
PY=/home/user/bpyenv/bin/python
if [ ! -x "$PY" ]; then
  export PATH=/root/.local/bin:$PATH
  uv venv -q --python 3.11 /home/user/bpyenv && uv pip install -q --python "$PY" bpy==5.0.1 numpy
fi
# Blender's GPU module needs libEGL even for CPU-only Cycles; some containers ship without it
python3 -c "import ctypes; ctypes.CDLL('libEGL.so.1')" 2>/dev/null || {
  echo "installing libEGL"; apt-get update -qq >/dev/null 2>&1 || true
  apt-get install -y -qq libegl1 libgles2 libgl1 >/dev/null 2>&1 || true
  python3 -c "import ctypes; ctypes.CDLL('libEGL.so.1')" 2>/dev/null && echo "libEGL ok" || echo "libEGL still missing"; }
OUT=/tmp/pk9_frames_p$PART; mkdir -p "$OUT"
echo "rendering part $PART: $SPEC (+ check frame $CHECK)"
LOG=/tmp/render_p$PART.log
"$PY" "$SRC/anim9.py" "$OUT" "$SPEC,$CHECK" "$SCALE" 12 > "$LOG" 2>&1 || echo "renderer exited non-zero"
grep -E "FRAME|Error|Traceback" "$LOG" | tail -5 || true
# verify every frame exists
LOG="$LOG" python3 - "$OUT" "$SPEC" <<'EOF'
import os, sys
out, spec = sys.argv[1], sys.argv[2]; need = []
for p in spec.split(","):
    a, b = (p.split("-") + [p])[:2]; need += range(int(a), int(b) + 1)
miss = [f for f in need if not os.path.exists(os.path.join(out, "f_%05d.png" % f))]
print("missing:", len(miss))
if miss:
    print("---- last 40 lines of the renderer log ----")
    print(open(os.environ["LOG"]).read()[-4000:])
sys.exit(1 if miss else 0)
EOF
# pack: lossless chunks of 30 frames (stays under GitHub's 100 MB file limit)
PK=/tmp/pk9_pack_p$PART; rm -rf "$PK"; mkdir -p "$PK"
cd "$OUT"; ls f_*.png | sort > /tmp/pk9_list_$PART
split -l 30 -d -a 3 /tmp/pk9_list_$PART /tmp/pk9_grp_${PART}_
for g in /tmp/pk9_grp_${PART}_???; do
  first=$(head -1 "$g" | sed 's/^f_0*\([0-9][0-9]*\)\.png$/\1/')
  SQ=/tmp/pk9_seq_$PART; rm -rf "$SQ"; mkdir -p "$SQ"; i=0
  while read -r f; do ln -s "$OUT/$f" "$SQ/s_$(printf %05d $i).png"; i=$((i + 1)); done < "$g"
  ffmpeg -loglevel error -y -framerate 30 -i "$SQ/s_%05d.png" -frames:v "$i" -c:v libx264rgb -qp 0 -preset veryfast "$PK/chunk_$(printf %05d "$first").mkv"
  cp "$g" "$PK/chunk_$(printf %05d "$first").txt"
done
tar -cf "$PK/json.tar" -C "$OUT" $(cd "$OUT" && ls f_*.json)
cd "$PK"; git init -q; git checkout -q -b "render-m9-p$PART"
git add . && git -c user.name="render-helper" -c user.email="render-helper@users.noreply.github.com" commit -q -m "Mutation-patta render part $PART ($SPEC)"
git remote add origin "$(cd "$ROOT" && git remote get-url origin)"
for i in 1 2 3 4; do git push -q -f origin "render-m9-p$PART" && break || sleep $((i * 5)); done
echo "ALL DONE part $PART -> branch render-m9-p$PART"
