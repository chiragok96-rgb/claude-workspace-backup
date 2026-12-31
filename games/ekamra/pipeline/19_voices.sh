#!/bin/sh
# Trims, levels and compresses generated voice lines.  usage: sh 19_voices.sh <wav dir> <mp3 dir>
mkdir -p "$2"; for f in "$1"/*_a.wav; do k=$(basename "$f" _a.wav); g=$f; [ -f "$1/${k}_b.wav" ] && g="$1/${k}_b.wav"
[ "$2/$k.mp3" -nt "$g" ] || ffmpeg -v error -y -i "$g" -af "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.03,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.08,areverse,highpass=f=75,equalizer=f=3200:t=q:w=1:g=2,acompressor=threshold=-20dB:ratio=3:attack=4:release=120:makeup=2,loudnorm=I=-16:TP=-1.5:LRA=7" -ac 1 -ar 32000 -b:a 64k "$2/$k.mp3"; done; ls "$2" | wc -l
