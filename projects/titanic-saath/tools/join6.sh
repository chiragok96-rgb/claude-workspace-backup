#!/bin/bash
# join6.sh : v6 = new opening and lamps (F6, F7) + v5's middle and v3's ending copied bit for bit. Sound copied too. Never overwrites an older film.
set -e; S=${S:-/tmp/claude-0/s/192557512168/scratchpad/ag}; R=/home/user/claude-workspace-backup/deliverables; V=$R/titanic-saath_share_v5.mp4; O=$R/titanic-saath_share_v6.mp4; W=$S/sp6; mkdir -p $W/J; cd $W
X="keyint=60:min-keyint=6:ref=4"
# one folder of frames: new ones, and v2/v3's own rendered frames up to the next keyframe
ln_(){ for i in $(seq $2 $3); do f=$(printf "f_%05d.jpg" $i); [ -s $S/$1/$f ] || { echo "missing $1/$f"; exit 1; }; ln -sf $S/$1/$f J/$f; done; }
ln_ F3 0 44; ln_ F6 45 57; ln_ F7 58 163; ln_ F4 164 252; ln_ N 253 307; ln_ F3 902 949; ln_ F7 950 1145; ln_ F3 1146 1175
enc(){ local C="-framerate 30 -start_number $2 -i $W/J/f_%05d.jpg -frames:v $3 -vf scale=in_color_matrix=bt601:in_range=full:out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -preset slow -level 4.1 -b:v $4k -maxrate 14M -bufsize 18M -x264-params $X -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv"
 ffmpeg -v error -y $C -pass 1 -passlogfile $1 -an -f null /dev/null; ffmpeg -v error -y $C -pass 2 -passlogfile $1 -an $1.mp4; }
V3=$R/titanic-saath_share_v3.mp4
cut(){ ffmpeg -v error -y -ss $(python3 -c "print('%.6f'%($2/30))") -i ${4:-$V} -frames:v $3 -map 0:v -c copy -video_track_timescale 15360 $1.mp4; }
enc n1 0 308 10500
cut o1 308 594; enc n2 902 274 9000; cut o2 1176 158 $V3; : > list.txt
for q in n1:308 o1:594 n2:274 o2:158; do f=${q%:*}; n=${q#*:}; c=$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 $f.mp4); [ "${c%,}" = "$n" ] || { echo "$f has $c frames, wanted $n"; exit 1; }; printf "file %s.mp4\nduration %s\n" $f $(python3 -c "print('%.6f'%($n/30))") >> list.txt; done
ffmpeg -v error -y -f concat -safe 0 -i list.txt -i $V -map 0:v -map 1:a -c copy -video_track_timescale 15360 -movflags +faststart $O
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration,bit_rate,start_time -of csv=p=0 $O
ffprobe -v error -select_streams v -show_entries packet=pts -of csv=p=0 $O | sort -n | python3 -c "
import sys;p=[int(x.strip(',\n')) for x in sys.stdin];print('frames',len(p),'first',p[0],'uneven',[(i,b-a) for i,(a,b) in enumerate(zip(p,p[1:])) if b-a!=512][:8])"
