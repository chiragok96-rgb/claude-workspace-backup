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
# Chunk table for the lime pass, as actually rendered. Two stretches needed splitting rather than
# resizing by guess: the Rosaghara steam close-up (volumetric plume at f/3.5, 6 frames a worker),
# and seven 100-102 frame chunks that ran past the 2 h wall while their same-sized siblings
# finished in under an hour - split four ways each. Verified gap-free: 57 chunks, 2026 frames.
cat > "$WORK/chunks_v6.txt" <<'EOT'
c00 0 101
c01 102 203
c02 204 305
f00 306 331
f01 332 357
f02 358 383
f03 384 407
c04 408 509
c05 510 611
c06 612 713
c07 714 815
c08 816 917
f04 918 943
f05 944 969
f06 970 995
f07 996 1019
f08 1020 1045
f09 1046 1071
f10 1072 1097
f11 1098 1121
e00 1122 1127
e01 1128 1133
e02 1134 1139
e03 1140 1145
e04 1146 1151
e05 1152 1157
e06 1158 1163
e07 1164 1169
e08 1170 1175
e09 1176 1181
e10 1182 1187
e11 1188 1193
e12 1194 1199
e13 1200 1205
e14 1206 1211
e15 1212 1217
e16 1218 1223
f12 1224 1248
f13 1249 1273
f14 1274 1298
f15 1299 1323
d01 1324 1423
d02 1424 1523
d03 1524 1623
f16 1624 1648
f17 1649 1673
f18 1674 1698
f19 1699 1723
f20 1724 1748
f21 1749 1773
f22 1774 1798
f23 1799 1823
d06 1824 1923
f24 1924 1949
f25 1950 1975
f26 1976 2001
f27 2002 2025
EOT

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
