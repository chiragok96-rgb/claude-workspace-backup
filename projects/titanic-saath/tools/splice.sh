#!/bin/bash
# splice.sh : new frames for whole keyframe groups, untouched groups are copied bit for bit
set -e; S=/tmp/claude-0/s/192557512168/scratchpad/ag; V=/home/user/claude-workspace-backup/deliverables/titanic-saath_share.mp4; W=$S/sp; mkdir -p $W; cd $W
X="keyint=60:min-keyint=6:ref=4"
enc(){ # name first count kbit
 local C="-framerate 30 -start_number $2 -i $S/N/f_%05d.jpg -frames:v $3 -vf scale=in_color_matrix=bt601:in_range=full:out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -preset slow -level 4.1 -b:v $4k -maxrate 14M -bufsize 18M -x264-params $X -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv"
 ffmpeg -v error -y $C -pass 1 -passlogfile $1 -an -f null /dev/null; ffmpeg -v error -y $C -pass 2 -passlogfile $1 -an $1.mp4; }
enc n1 60 87 9500 & enc n2 207 222 9500 & enc n3 912 422 9500 & wait
ls -la n?.mp4
