#!/bin/sh
# sh finish.sh <framesdir> <song> <out.mp4> [song start seconds]   the song is only loudness-matched, never remixed
set -e; N=$(ls "$1"/f_*.jpg | wc -l); D=$(echo "scale=4;$N/30"|bc 2>/dev/null || python3 -c "print($N/30)")
ffmpeg -v error -y -framerate 30 -i "$1/f_%05d.jpg" -ss "${4:-0}" -i "$2" -t "$D" -af "loudnorm=I=-14:TP=-1.5:LRA=11,afade=t=out:st=$(python3 -c "print(max(0,$D-.6))"):d=0.6" -vf "scale=in_color_matrix=bt601:in_range=full:out_color_matrix=bt709:out_range=tv,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:v libx264 -preset medium -b:v 12M -maxrate 16M -bufsize 24M -pix_fmt yuv420p -c:a aac -b:a 256k -ar 48000 -movflags +faststart "$3"
ffprobe -v error -show_entries format=duration,size -of compact "$3"
