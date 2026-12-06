#!/usr/bin/env bash
# Final assembly. The v2 chunks already carry the restyled Odia subtitles burnt in by finish.py,
# so all that is left is: concat -> uniform retime 84.4 -> 91.44 s -> mux the Odia VO -> encode.
set -euo pipefail
export PATH=/home/user/tools/ffmpeg/bin:$PATH
REPO=/home/user/claude-workspace-backup
CH=$REPO/render-chunks
WORK=/home/user/srimandir/assembly
VO=/home/user/srimandir/out/mix.wav          # voice + foley + bed, built by mix.py
OUT=$REPO/deliverables/Srimandir_Odia_v6.mp4
mkdir -p "$WORK"
# Chunk table for the lime pass. Frames 1122-1223 are the close-up on the steaming Rosaghara
# pots - a volumetric plume filling the frame at f/3.5 - where two 51-frame workers were killed at
# the 2 h wall while every other chunk finished in ~25 min. So that stretch goes 6 frames to a
# worker (e*) and the rest run 100-102 (c*, d*): 36 workers instead of 72, all well inside the wall.
: > "$WORK/chunks_v6.txt"
for i in $(seq 0 10); do printf 'c%02d %d %d\n' "$i" "$((102*i))" "$((102*i+101))" >> "$WORK/chunks_v6.txt"; done
for i in $(seq 0 16); do printf 'e%02d %d %d\n' "$i" "$((1122+6*i))" "$((1127+6*i))" >> "$WORK/chunks_v6.txt"; done
for i in $(seq 0 6);  do printf 'd%02d %d %d\n' "$i" "$((1224+100*i))" "$((1323+100*i))" >> "$WORK/chunks_v6.txt"; done
echo "d07 1924 2025" >> "$WORK/chunks_v6.txt"

echo "=== chunk inventory ==="
MISS=""
TOT=0
: > "$WORK/list.txt"
while read -r tag a b; do
  f="$CH/part_$tag.mp4"
  if [ ! -s "$f" ]; then MISS="$MISS $tag"; continue; fi
  n=$(ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 "$f")
  want=$((b - a + 1))
  if [ "$n" != "$want" ]; then echo "chunk $tag has $n frames, want $want"; MISS="$MISS $tag"; continue; fi
  TOT=$((TOT + n))
  echo "file '$f'" >> "$WORK/list.txt"
done < "$WORK/chunks_v6.txt"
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

echo "=== audio at -14 LUFS (two-pass, linear) ==="
# Pass 1 measures, pass 2 applies ONE constant gain (linear=true). Single-pass loudnorm is dynamic:
# it rides the level, lifting the quiet gaps between the Odia lines, which flattens the +4.2 dB
# breathe-up of the score that mix.py deliberately tunes and can pump on the long rests. Linear mode
# moves the whole file by a fixed amount, so the mix lands in the film exactly as it was built.
MEAS=$(ffmpeg -hide_banner -nostdin -i "$VO" -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 \
  | python3 -c 'import sys,json,re; t=sys.stdin.read(); m=re.search(r"\{[^{}]*\"input_i\".*?\}", t, re.S); d=json.loads(m.group(0)); print("measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s" % (d["input_i"], d["input_tp"], d["input_lra"], d["input_thresh"]))')
[ -n "$MEAS" ] || { echo "loudnorm pass 1 gave no measurement"; exit 72; }
echo "    $MEAS"
ffmpeg -y -loglevel error -i "$VO" -af "loudnorm=I=-14:TP=-1.5:LRA=11:${MEAS}:linear=true" -ar 48000 -ac 2 "$WORK/mix.wav"

echo "=== two-pass encode ==="
ffmpeg -y -loglevel error -i "$WORK/picture.mp4" -i "$WORK/mix.wav" \
  -c:v libx264 -b:v 9M -pass 1 -passlogfile /tmp/sri2pass -preset slow -pix_fmt yuv420p -an -f mp4 /dev/null
ffmpeg -y -loglevel error -i "$WORK/picture.mp4" -i "$WORK/mix.wav" \
  -map 0:v -map 1:a -c:v libx264 -b:v 9M -pass 2 -passlogfile /tmp/sri2pass -preset slow -pix_fmt yuv420p \
  -c:a aac -b:a 192k -movflags +faststart -shortest "$OUT"
ls -la "$OUT"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT"
