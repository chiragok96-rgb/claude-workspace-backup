#!/bin/bash
# join3.sh : v3 = new frames (F3) + kept keyframe groups of v2 copied bit for bit. Sound copied from the film. Never overwrites an older film.
set -e; S=${S:-/tmp/claude-0/s/192557512168/scratchpad/ag}; R=/home/user/claude-workspace-backup/deliverables; V=$R/titanic-saath_share_v2.mp4; O=$R/titanic-saath_share_v3.mp4; W=$S/sp3; mkdir -p $W; cd $W
X="keyint=60:min-keyint=6:ref=4"
enc(){ local C="-framerate 30 -start_number $3 -i $S/$2/f_%05d.jpg -frames:v $4 -vf scale=in_color_matrix=bt601:in_range=full:out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -preset slow -level 4.1 -b:v $5k -maxrate 14M -bufsize 18M -x264-params $X -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv"
 ffmpeg -v error -y $C -pass 1 -passlogfile $1 -an -f null /dev/null; ffmpeg -v error -y $C -pass 2 -passlogfile $1 -an $1.mp4; }
cut(){ ffmpeg -v error -y -ss $(python3 -c "print('%.6f'%($2/30))") -i $V -frames:v $3 -map 0:v -c copy -video_track_timescale 15360 $1.mp4; }
# frames 0-206 new, 207-710 kept, 711-1175 new, 1176-1211 kept (own rendered frames), 1212-1271 kept, 1272-1333 new
enc n1 F3 0 207 10500 & enc n2 F3 711 465 9500 & wait; enc n3 N 1176 36 9500 & enc n4 F3 1272 62 10500 & wait
cut o1 207 504; cut o2 1212 60; : > list.txt
for q in n1:207 o1:504 n2:465 n3:36 o2:60 n4:62; do f=${q%:*}; n=${q#*:}; c=$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 $f.mp4); [ "${c%,}" = "$n" ] || { echo "$f has $c frames, wanted $n"; exit 1; }; printf "file %s.mp4\nduration %s\n" $f $(python3 -c "print('%.6f'%($n/30))") >> list.txt; done
ffmpeg -v error -y -f concat -safe 0 -i list.txt -i $V -map 0:v -map 1:a -c copy -video_track_timescale 15360 -movflags +faststart $O
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration,bit_rate,start_time -of csv=p=0 $O
ffprobe -v error -select_streams v -show_entries packet=pts -of csv=p=0 $O | sort -n | python3 -c "
import sys;p=[int(x.strip(',\n')) for x in sys.stdin];print('frames',len(p),'first',p[0],'uneven',[(i,b-a) for i,(a,b) in enumerate(zip(p,p[1:])) if b-a!=512][:8])"
