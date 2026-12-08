#!/usr/bin/env bash
# Render HALF a chunk.  usage: worker_part.sh <tag> <f0> <f1>
# Same pipeline as worker.sh, but the frame range is arbitrary and the result is pushed as
# render-chunks/part_<tag>.mp4, to be concatenated into a chunk afterwards. Used when one chunk is
# so slow (volumetric steam) that it holds up the whole assembly: split it and render in parallel.
set -u
TAG=$1; F0=$2; F1=$3
export PYTHONHASHSEED=0          # the build must be identical in every worker
export DEBIAN_FRONTEND=noninteractive
REPO=$(cd "$(dirname "$0")" && git rev-parse --show-toplevel)
PY=/home/user/bpyenv/bin/python
step () { echo "=== $* ==="; }

step deps
if [ ! -x "$PY" ]; then python3.11 -m venv /home/user/bpyenv || exit 11; fi
"$PY" -c 'import bpy' 2>/dev/null || /home/user/bpyenv/bin/pip install -q bpy==5.0.1 || exit 12
"$PY" -c 'import PIL, numpy' 2>/dev/null || /home/user/bpyenv/bin/pip install -q pillow numpy || exit 13
command -v ffmpeg >/dev/null || { apt-get update -qq && apt-get install -y -qq ffmpeg; }
command -v ffmpeg >/dev/null || exit 14

step scene
rm -rf /home/user/srimandir
cp -r "$REPO/projects/srimandir/scene" /home/user/srimandir || exit 20
cd /home/user/srimandir || exit 21

step build
"$PY" build.py >/tmp/build.log 2>&1 || { tail -20 /tmp/build.log; exit 30; }
grep -q 'built ' /tmp/build.log || { tail -20 /tmp/build.log; exit 31; }

step "render $F0..$F1"
"$PY" render.py srimandir.blend /home/user/fr "$F0" "$F1" 1 100 12 >/tmp/render.log 2>&1 || { tail -20 /tmp/render.log; exit 40; }
grep -q 'ALL DONE' /tmp/render.log || { tail -20 /tmp/render.log; exit 41; }

step subtitles
"$PY" finish.py /home/user/fr /home/user/fin "$F0" "$F1" >/tmp/finish.log 2>&1 || { tail -20 /tmp/finish.log; exit 50; }

step encode
WANT=$((F1 - F0 + 1))
# 2026-12-08: this counted EVERY jpg in /home/user/fin, which accumulates across parts. So a worker
# running more than one part failed every part after the first with exit 51 - the frames were all
# rendered, the encode just refused. That is why each worker only ever produced a single part, in
# v7a, v7b and v8 alike. Count only the frames of THIS range.
N=0
for i in $(seq "$F0" "$F1"); do
  [ -f "$(printf '/home/user/fin/f_%05d.jpg' "$i")" ] && N=$((N + 1))
done
[ "$N" -eq "$WANT" ] || { echo "have $N of $WANT jpg in range $F0-$F1"; exit 51; }
ffmpeg -y -loglevel error -framerate 24 -start_number "$F0" -i /home/user/fin/f_%05d.jpg \
  -frames:v "$WANT" -c:v libx264 -crf 10 -preset medium -pix_fmt yuv420p \
  "/home/user/part_$TAG.mp4" || exit 52
[ -s "/home/user/part_$TAG.mp4" ] || exit 53

step push
cd "$REPO" || exit 60
git config user.email "chiragok180@gmail.com"; git config user.name "Chirag"
mkdir -p render-chunks
cp "/home/user/part_$TAG.mp4" "render-chunks/part_$TAG.mp4" || exit 62
git add -f "render-chunks/part_$TAG.mp4" || exit 63
if git diff --cached --quiet; then echo "PUSHED part_$TAG (identical, already present)"; exit 0; fi
git commit -q -m "srimandir part $TAG (frames $F0-$F1)" || exit 65
for i in $(seq 1 15); do
  if git pull --rebase -q origin stage && git push -q origin HEAD:stage; then
    git fetch -q origin stage && git cat-file -e "FETCH_HEAD:render-chunks/part_$TAG.mp4" 2>/dev/null \
      && { echo "PUSHED part_$TAG"; exit 0; }
  fi
  git rebase --abort 2>/dev/null
  sleep $(( (RANDOM % 25) + 5 ))
done
exit 61
