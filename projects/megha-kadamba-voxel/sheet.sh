#!/bin/sh
# sh sheet.sh dir out.jpg cols [width]
cd "$1" && n=$(ls s_*.jpg|wc -l) && ffmpeg -v error -y -pattern_type glob -i 's_*.jpg' -vf "scale=${4:-430}:-2,tile=${3}x$(( (n+$3-1)/$3 ))" -frames:v 1 "$2"
