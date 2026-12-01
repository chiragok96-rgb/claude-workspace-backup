#!/bin/bash
# Final assembly for video 4 (the double sale): composite all frames, pop-scan, encode deliverables + cover.
set -euo pipefail
D="$(cd "$(dirname "$0")" && pwd)"; cd "$D"; OUT="$D/../deliverables"; mkdir -p final
miss=$(python3 -c "
import os
print(sum(not os.path.exists('cycles/f_%05d.png'%f) for f in range(0,706))+sum(not os.path.exists('frames/f_%05d.png'%f) for f in range(706,1836)))")
echo "missing frames: $miss"; [ "$miss" = "0" ] || exit 1
python3 cap5.py final 0-1835
python3 - <<'PY'
import numpy as np
from PIL import Image
d=[]; prev=None
for f in range(1836):
    a=np.asarray(Image.open('final/f_%05d.jpg'%f).resize((270,480))).astype(np.float32)
    if prev is not None: d.append(np.abs(a-prev).mean())
    prev=a
d=np.array(d); med=np.array([np.median(d[max(0,i-8):i+9]) for i in range(len(d))])
print('pop candidates (frame, diff, local median):',[(i+1,round(float(d[i]),1),round(float(med[i]),1)) for i in range(len(d)) if d[i]>max(6,3.2*med[i])])
PY
V=final_video_noaudio.mp4
ffmpeg -loglevel error -y -framerate 30 -i final/f_%05d.jpg -c:v libx264 -preset slow -b:v 9M -maxrate 12M -bufsize 18M -pix_fmt yuv420p -movflags +faststart -an "$V"
for k in full:PropertyKatha_DoubleSale nomusic:PropertyKatha_DoubleSale_NoMusic voice:PropertyKatha_DoubleSale_VoiceOnly; do
  a=${k%%:*}; n=${k##*:}
  ffmpeg -loglevel error -y -i "$V" -i "audio/mix_$a.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart "$OUT/$n.mp4"
done
cp final/f_00042.jpg "$OUT/PropertyKatha_DoubleSale_cover.jpg"
ls -la "$OUT"/*DoubleSale*
