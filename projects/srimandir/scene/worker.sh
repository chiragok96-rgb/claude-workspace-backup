#!/usr/bin/env bash
# Distributed render worker.  usage: worker.sh <chunk> <f0> <f1>
# Output is v2_NN.mp4: the first pass burnt the old English subtitles, so those chunk_NN.mp4 are
# dead and the corrected pass must not collide with them.
# Builds the blend locally (so nothing binary has to travel), renders its frame range, burns the
# subtitles, encodes one near-lossless chunk and pushes it to stage.
set -u
CH=$1; F0=$2; F1=$3
NN=$(printf '%02d' "$CH")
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
N=$(ls /home/user/fin/f_*.jpg 2>/dev/null | wc -l)
WANT=$((F1 - F0 + 1))
[ "$N" -eq "$WANT" ] || { echo "have $N jpg, want $WANT"; exit 51; }
ffmpeg -y -loglevel error -framerate 24 -start_number "$F0" -i /home/user/fin/f_%05d.jpg \
  -frames:v "$WANT" -c:v libx264 -crf 10 -preset medium -pix_fmt yuv420p \
  "/home/user/v2_$NN.mp4" || exit 52
[ -s "/home/user/v2_$NN.mp4" ] || exit 53

step push
cd "$REPO" || exit 60
git config user.email "chiragok180@gmail.com"; git config user.name "Chirag"
mkdir -p render-chunks
cp "/home/user/v2_$NN.mp4" "render-chunks/v2_$NN.mp4" || exit 62
git add -f "render-chunks/v2_$NN.mp4" || exit 63
git diff --cached --quiet && { echo "nothing staged for v2_$NN"; exit 64; }
git commit -q -m "v2 chunk $NN (frames $F0-$F1)" || exit 65
for i in $(seq 1 15); do
  if git pull --rebase -q origin stage && git push -q origin HEAD:stage; then
    # only a file actually on the remote counts as pushed
    git fetch -q origin stage && git cat-file -e "FETCH_HEAD:render-chunks/v2_$NN.mp4" 2>/dev/null \
      && { echo "PUSHED v2_$NN"; exit 0; }
  fi
  git rebase --abort 2>/dev/null
  sleep $(( (RANDOM % 25) + 5 ))
done
exit 61
