#!/usr/bin/env bash
# Final assembly, v13. finish.py has already written 2026 finished JPEG frames (captions, Odia
# subtitles, name labels, the 214-foot rule, grade), so there are no per-part mp4 chunks to concat
# any more: the picture is encoded straight from the frame sequence. Everything else follows v8.
#   usage: bash assemble_v13.sh [FIN_DIR] [OUT_MP4] [EXPECT_FRAMES]
# 2026-12-16: the v11 copy of this script defaulted FIN to /home/user/sri_final/fin, which still
# held v11's finished jpgs.  Run unchanged it would have encoded v11 pictures under the v12 mix -
# the mirror of the bug that shipped v11 with v10's audio - and EXPECT=2026 would have passed.
# Every version since points at its OWN finished-frame directory and refuses one it cannot see.
# v13 reads /home/user/sri_v13/fin and nothing else, and its mix is mix_91s_v13.wav: a v13 picture
# under the v12 mix would lose the hall construction bed, which is half of what v13 is for.
set -euo pipefail
export PATH=/home/user/tools/ffmpeg/bin:$PATH
REPO=/home/user/claude-workspace-backup
FIN=${1:-/home/user/sri_v13/fin}
OUT=${2:-$REPO/deliverables/Srimandir_Odia_v13.mp4}
EXPECT=${3:-2026}
WORK=/home/user/sri_assembly_v13          # outside /home/user/srimandir, which workers rm -rf
VO=$REPO/projects/srimandir/mix_91s_v13.wav
mkdir -p "$WORK" "$(dirname "$OUT")"

[ -d "$FIN" ] || { echo "no finished-frame directory at $FIN - run finish.py first"; exit 70; }
echo "=== frame inventory ==="
N=$(ls "$FIN" | grep -c '^f_[0-9]*\.jpg$')
echo "frames: $N / $EXPECT"
[ "$N" -eq "$EXPECT" ] || { echo "FRAME COUNT WRONG - refusing to assemble"; exit 1; }
# a gap in the middle would silently shorten the film, so prove the numbering is contiguous
python3 - "$FIN" "$EXPECT" <<'PY'
import sys, os, re
d, n = sys.argv[1], int(sys.argv[2])
have = {int(m.group(1)) for f in os.listdir(d) if (m := re.fullmatch(r'f_(\d+)\.jpg', f))}
miss = [i for i in range(n) if i not in have]
print('missing frames:', miss[:20], '...' if len(miss) > 20 else '', len(miss))
sys.exit(1 if miss else 0)
PY

echo "=== picture: 24 fps, retimed 84.4 -> 91.44 s ==="
# Uniform warp. A piecewise warp anchored on the name beats was tried in v6 and rejected: it
# demanded a 2x speed-up through the Rekha Deula reveal.
ffmpeg -y -loglevel error -framerate 24 -i "$FIN/f_%05d.jpg" \
  -vf 'setpts=1.083886*PTS,fps=24' -an -c:v libx264 -crf 12 -preset medium -pix_fmt yuv420p "$WORK/picture.mp4"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$WORK/picture.mp4"

echo "=== audio at -14 LUFS (two-pass, linear) ==="
# linear=true applies ONE constant gain. Single-pass loudnorm rides the level and lifts the quiet
# gaps between the Odia lines, which flattens the breathe-up mix.py deliberately tunes.
[ -s "$VO" ] || { echo "no mix at $VO"; exit 71; }
MEAS=$(ffmpeg -hide_banner -nostdin -i "$VO" -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 \
  | python3 -c 'import sys,json,re; t=sys.stdin.read(); m=re.search(r"\{[^{}]*\"input_i\".*?\}", t, re.S); d=json.loads(m.group(0)); print("measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s" % (d["input_i"], d["input_tp"], d["input_lra"], d["input_thresh"]))')
[ -n "$MEAS" ] || { echo "loudnorm pass 1 gave no measurement"; exit 72; }
echo "    $MEAS"
ffmpeg -y -loglevel error -i "$VO" -af "loudnorm=I=-14:TP=-1.5:LRA=11:${MEAS}:linear=true" -ar 48000 -ac 2 "$WORK/mix.wav"

echo "=== two-pass encode ==="
ffmpeg -y -loglevel error -i "$WORK/picture.mp4" -i "$WORK/mix.wav" \
  -c:v libx264 -b:v 7.4M -pass 1 -passlogfile "$WORK/2pass" -preset slow -pix_fmt yuv420p -an -f mp4 /dev/null
ffmpeg -y -loglevel error -i "$WORK/picture.mp4" -i "$WORK/mix.wav" \
  -map 0:v -map 1:a -c:v libx264 -b:v 7.4M -pass 2 -passlogfile "$WORK/2pass" -preset slow -pix_fmt yuv420p \
  -c:a aac -b:a 192k -movflags +faststart -shortest "$OUT"
ls -la "$OUT"
ffprobe -v error -show_entries format=duration,size -of default=nw=1 "$OUT"
