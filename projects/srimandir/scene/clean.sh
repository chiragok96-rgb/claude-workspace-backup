#!/usr/bin/env bash
# Second pass over frames a worker has already rendered: encode the TEXT-FREE frames.
# usage: clean.sh <chunk> <f0> <f1>
# worker.sh burnt English subtitles timed to the old 84.4 s English cut; the film's voice is the
# 91.44 s Odia recording, so the text has to be redone centrally. The raw frames are still in
# /home/user/fr, so this costs seconds and no Blender.
set -u
CH=$1; F0=$2; F1=$3
NN=$(printf '%02d' "$CH")
REPO=$(cd "$(dirname "$0")" && git rev-parse --show-toplevel)
WANT=$((F1 - F0 + 1))

N=$(ls /home/user/fr/f_*.png 2>/dev/null | wc -l)
[ "$N" -ge "$WANT" ] || { echo "only $N png in /home/user/fr, want $WANT"; exit 70; }

command -v ffmpeg >/dev/null || { apt-get update -qq && apt-get install -y -qq ffmpeg; }
ffmpeg -y -loglevel error -framerate 24 -start_number "$F0" -i /home/user/fr/f_%05d.png \
  -frames:v "$WANT" -c:v libx264 -crf 8 -preset medium -pix_fmt yuv420p \
  "/home/user/clean_$NN.mp4" || exit 71
[ -s "/home/user/clean_$NN.mp4" ] || exit 72

cd "$REPO" || exit 73
git config user.email "chiragok180@gmail.com"; git config user.name "Chirag"
mkdir -p render-chunks
cp "/home/user/clean_$NN.mp4" "render-chunks/clean_$NN.mp4"
for i in $(seq 1 20); do
  git add "render-chunks/clean_$NN.mp4"
  git diff --cached --quiet || git commit -q -m "clean chunk $NN (frames $F0-$F1)"
  if git pull --rebase -q origin stage && git push -q origin HEAD:stage; then
    echo "PUSHED clean_$NN"; exit 0
  fi
  git rebase --abort 2>/dev/null
  sleep $(( (RANDOM % 25) + 5 ))
done
exit 74
