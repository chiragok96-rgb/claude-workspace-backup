#!/bin/bash
# PropertyKatha "mutation / patta / bhulekh" - composite the 2D layer over the Cycles frames and encode.
# Segmented so it never needs disk for all 1989 finished frames at once:
#   for each 200-frame segment: ov9.py (CONSUME=1 frees each source PNG) -> visually-lossless CRF-12 mkv -> drop the PNGs
#   then concat the segments and two-pass 9 Mbps H.264 + AAC 256k, faststart.
#   bash compose9.sh
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"; cd "$HERE"
export PATH="$HOME/tools/ffmpeg/bin:$PATH"            # mux.sh / loudnorm need ffmpeg >= 7
CY=cycles; SEG=/tmp/pk9_seg; FIN=final
N0=0; N1=1988; STEP=200
# every frame and its anchors must be present before we start
python3 - "$CY" "$N0" "$N1" <<'EOF'
import os, sys
cy, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
miss = [f for f in range(a, b + 1)
        if not os.path.exists(os.path.join(cy, "f_%05d.png" % f))
        or not os.path.exists(os.path.join(cy, "f_%05d.json" % f))]
print("frames %d..%d  missing: %d" % (a, b, len(miss)))
if miss: print("first missing:", miss[:12]); sys.exit(1)
EOF
rm -rf "$SEG"; mkdir -p "$SEG" "$FIN"
: > "$SEG/list.txt"
for s in $(seq "$N0" "$STEP" "$N1"); do
  e=$((s + STEP - 1)); [ "$e" -gt "$N1" ] && e=$N1
  echo "== compositing $s..$e"
  FROM=$s TO=$e CONSUME=1 python3 ov9.py "$CY" "$FIN"
  ffmpeg -loglevel error -y -framerate 30 -pattern_type glob -i "$FIN/f_*.png" \
         -c:v libx264 -crf 12 -preset medium -pix_fmt yuv420p "$SEG/s_$(printf %05d "$s").mkv"
  rm -f "$FIN"/f_*.png
  echo "file '$SEG/s_$(printf %05d "$s").mkv'" >> "$SEG/list.txt"
done
echo "== concatenating segments"
ffmpeg -loglevel error -y -f concat -safe 0 -i "$SEG/list.txt" -c copy "$SEG/picture.mkv"
echo "== two-pass 9 Mbps"
OUT=../deliverables/propertykatha_mutation_patta.mp4; mkdir -p ../deliverables
ffmpeg -loglevel error -y -i "$SEG/picture.mkv" -c:v libx264 -b:v 9M -pass 1 -an \
       -preset slow -pix_fmt yuv420p -passlogfile /tmp/pk9_2p -f mp4 /dev/null
ffmpeg -loglevel error -y -i "$SEG/picture.mkv" -i audio/mix_full.wav \
       -c:v libx264 -b:v 9M -pass 2 -preset slow -pix_fmt yuv420p -passlogfile /tmp/pk9_2p \
       -c:a aac -b:a 256k -ac 2 -shortest -movflags +faststart "$OUT"
rm -rf "$SEG" /tmp/pk9_2p*
ls -lh "$OUT"; ffprobe -v error -show_entries format=duration,bit_rate -of default=nw=1 "$OUT"
echo "ALL DONE -> $OUT"
