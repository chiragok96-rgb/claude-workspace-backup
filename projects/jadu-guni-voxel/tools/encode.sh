#!/bin/sh
# sh tools/encode.sh FRAMES_DIR song.mp3 out.mp4   -> graded, two-pass 9 Mbps, -14 LUFS, faststart
set -e; F=$1; S=$2; O=$3; D=$(cd "$(dirname "$0")" && pwd); T=$(mktemp -d); python3 -I "$D/grade.py" "$T/g.cube"
N=$(ls "$F"/f_*.jpg | wc -l); L=$(python3 -c "print($N/30)"); FO=$(python3 -c "print($N/30-.6)")
V="format=gbrp,lut3d=$T/g.cube:interp=tetrahedral,format=yuv420p,noise=c0s=2:c0f=t"
ffmpeg -v error -y -framerate 30 -i "$F/f_%05d.jpg" -vf "$V" -c:v libx264 -preset medium -b:v 9M -pass 1 -passlogfile "$T/p" -an -f null -
ffmpeg -v error -y -framerate 30 -i "$F/f_%05d.jpg" -i "$S" -t "$L" -vf "$V" -af "loudnorm=I=-14:TP=-1.5:LRA=11,volume=-1.1dB,afade=t=out:st=$FO:d=0.55" -c:v libx264 -preset medium -b:v 9M -maxrate 14M -bufsize 20M -pass 2 -passlogfile "$T/p" -pix_fmt yuv420p -c:a aac -b:a 256k -ar 48000 -movflags +faststart "$O"
rm -r "$T"
