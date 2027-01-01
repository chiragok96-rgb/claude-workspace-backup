#!/bin/sh
# sh finish-b.sh <framesdir> <out.mp4>   builds the effects, mixes them under the untouched song, encodes
set -e; T=$(mktemp -d); python3 tools/sfx.py $T/sfx.wav; python3 tools/mix.py audio/song.mp3 $T/sfx.wav $T/mix.wav
ffmpeg -v error -y -framerate 30 -i "$1/f_%05d.jpg" -i $T/mix.wav -t 40.1667 -af "afade=t=out:st=39.97:d=0.19" -vf "scale=in_color_matrix=bt601:in_range=full:out_color_matrix=bt709:out_range=tv,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:v libx264 -preset medium -b:v 13M -maxrate 18M -bufsize 26M -c:a aac -b:a 256k -ar 48000 -movflags +faststart "$2"
ffprobe -v error -show_entries format=duration,size:stream=width,height,nb_frames -of compact "$2"
