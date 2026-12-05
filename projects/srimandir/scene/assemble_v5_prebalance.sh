#!/usr/bin/env bash
# Final assembly. The v2 chunks already carry the restyled Odia subtitles burnt in by finish.py,
# so all that is left is: concat -> uniform retime 84.4 -> 91.44 s -> mux the Odia VO -> encode.
set -euo pipefail
export PATH=/home/user/tools/ffmpeg/bin:$PATH
REPO=/home/user/claude-workspace-backup
CH=$REPO/render-chunks
WORK=/home/user/srimandir/assembly
VO=/home/user/srimandir/out/mix.wav          # voice + foley + bed, built by mix.py
OUT=$REPO/deliverables/Srimandir_Odia_v5.mp4
mkdir -p "$WORK"

echo "=== chunk inventory ==="
MISS=""
TOT=0
: > "$WORK/list.txt"
while read -r i a b; do
  NN=$(printf '%02d' "$i")
  f="$CH/v5_$NN.mp4"
  if [ ! -s "$f" ]; then MISS="$MISS $NN"; continue; fi
  n=$(ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 "$f")
  want=$((b - a + 1))
  if [ "$n" != "$want" ]; then echo "chunk $NN has $n frames, want $want"; MISS="$MISS $NN"; continue; fi
  TOT=$((TOT + n))
  echo "file '$f'" >> "$WORK/list.txt"
done < /home/user/srimandir/chunks.txt
echo "frames: $TOT / 2026"
if [ -n "$MISS" ]; then echo "MISSING OR SHORT:$MISS"; exit 1; fi
[ "$TOT" -eq 2026 ] || { echo "frame total wrong"; exit 1; }

echo "=== concat ==="
ffmpeg -y -loglevel error -f concat -safe 0 -i "$WORK/list.txt" -c copy "$WORK/clean.mp4"

echo "=== retime ==="
# 84.4 s of picture over a 91.44 s recording. A piecewise warp anchored on the name beats was
# tried and rejected: it demanded a 2x speed-up through the Rekha Deula reveal. Uniform it is.
ffmpeg -y -loglevel error -i "$WORK/clean.mp4" \
  -vf 'setpts=1.083886*PTS,fps=24' \
  -an -c:v libx264 -crf 12 -preset medium -pix_fmt yuv420p "$WORK/picture.mp4"

echo "=== score ==="
[ -s "$VO" ] || /home/user/lemomo-ai/lemo-opuscar/.venv/bin/python /home/user/srimandir/mix.py || exit 70
[ -s "$VO" ] || { echo "mix.py produced no $VO"; exit 71; }

echo "=== audio at -14 LUFS ==="
ffmpeg -y -loglevel error -i "$VO" -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -ac 2 "$WORK/mix.wav"

echo "=== two-pass encode ==="
ffmpeg -y -loglevel error -i "$WORK/picture.mp4" -i "$WORK/mix.wav" \
  -c:v libx264 -b:v 9M -pass 1 -preset slow -pix_fmt yuv420p -an -f mp4 /dev/null
ffmpeg -y -loglevel error -i "$WORK/picture.mp4" -i "$WORK/mix.wav" \
  -map 0:v -map 1:a -c:v libx264 -b:v 9M -pass 2 -preset slow -pix_fmt yuv420p \
  -c:a aac -b:a 192k -movflags +faststart -shortest "$OUT"
ls -la "$OUT"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT"
