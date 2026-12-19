#!/bin/bash
# Composite the 2D layer over the collected Cycles frames and encode the share master.
#   bash compose9.sh [cycles-dir] [out.mp4]
# Expects audio/mix_full.wav (python3 score9.py && python3 mix9.py) and a full set of f_NNNNN.png
# with their f_NNNNN.json beside them.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"; cd "$HERE"
CY="${1:-cycles}"; OUT="${2:-$HERE/../deliverables/propertykatha_mutation_patta.mp4}"
FR=$(ls "$CY"/f_*.png 2>/dev/null | wc -l)
echo "cycles frames: $FR"
if [ "$FR" -lt 1989 ]; then echo "ERROR: need 1989 frames (0..1988), have $FR"; exit 1; fi
python3 - "$CY" <<'EOF'
import sys, os
cy = sys.argv[1]
miss = [f for f in range(1989) if not os.path.exists(os.path.join(cy, "f_%05d.png" % f))]
if miss:
    print("ERROR: missing frames:", miss[:20], "..." if len(miss) > 20 else "")
    sys.exit(1)
nj = [f for f in range(1989) if not os.path.exists(os.path.join(cy, "f_%05d.json" % f))]
if nj:
    print("ERROR: missing anchors:", nj[:20]); sys.exit(1)
print("every frame and anchor present")
EOF
rm -rf final && python3 ov9.py "$CY" final
echo "composited $(ls final/*.png | wc -l) frames"
mkdir -p "$(dirname "$OUT")"
PASSLOG=/tmp/pk9_pass
ffmpeg -loglevel error -y -framerate 30 -i final/f_%05d.png \
  -c:v libx264 -preset slow -b:v 9M -pix_fmt yuv420p -profile:v high -level 4.1 \
  -x264-params "keyint=60:min-keyint=30:ref=4" -pass 1 -passlogfile "$PASSLOG" -an -f mp4 /dev/null
ffmpeg -loglevel error -y -framerate 30 -i final/f_%05d.png -i audio/mix_full.wav \
  -c:v libx264 -preset slow -b:v 9M -pix_fmt yuv420p -profile:v high -level 4.1 \
  -x264-params "keyint=60:min-keyint=30:ref=4" -pass 2 -passlogfile "$PASSLOG" \
  -c:a aac -b:a 256k -ar 48000 -ac 2 -shortest -movflags +faststart "$OUT"
rm -f "$PASSLOG"*
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames,bit_rate \
        -show_entries format=duration,size -of default=nw=1 "$OUT"
echo "wrote $OUT"
