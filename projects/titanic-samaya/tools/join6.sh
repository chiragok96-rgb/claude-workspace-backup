#!/bin/bash
# join6.sh : v6 = new frames 0-194 and 1176-1204 (O6; 1122-1175 from O4) + v3's middle copied bit for bit. Sound copied too.
set -e; S=${S:-/tmp/claude-0/s/192557512168/scratchpad/ag}; R=/home/user/claude-workspace-backup/deliverables; V=$R/titanic-samaya_share_v3.mp4; O=$R/titanic-samaya_share_v6.mp4; W=$S/spo6; for i in $(seq 1122 1175); do ln -sf $S/O4/f_0$i.jpg $S/O6/f_0$i.jpg; done; mkdir -p $W; cd $W
TS=$(ffprobe -v error -select_streams v -show_entries stream=time_base -of csv=p=0 $V | cut -d/ -f2 | tr -d ,)
enc(){ local C="-framerate 30 -start_number $2 -i $S/O6/f_%05d.jpg -frames:v $3 -vf scale=in_color_matrix=bt601:in_range=full:out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -preset slow -level 4.1 -b:v $4k -maxrate 14M -bufsize 18M -x264-params keyint=60:min-keyint=6:ref=4 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -video_track_timescale $TS"
 ffmpeg -v error -y $C -pass 1 -passlogfile $1 -an -f null /dev/null; ffmpeg -v error -y $C -pass 2 -passlogfile $1 -an $1.mp4; }
enc n1 0 195 11000 & enc n2 1122 83 12000 & wait
ffmpeg -v error -y -ss $(python3 -c "print('%.6f'%(195/30))") -i $V -frames:v 927 -map 0:v -c copy -video_track_timescale $TS o1.mp4
: > list.txt
for q in n1:195 o1:927 n2:83; do f=${q%:*}; n=${q#*:}; c=$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 $f.mp4); [ "${c%,}" = "$n" ] || { echo "$f has $c frames, wanted $n"; exit 1; }; printf "file %s.mp4\nduration %s\n" $f $(python3 -c "print('%.6f'%($n/30))") >> list.txt; done
ffmpeg -v error -y -f concat -safe 0 -i list.txt -i $V -map 0:v -map 1:a -c copy -video_track_timescale $TS -movflags +faststart $O
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration,bit_rate,start_time -of csv=p=0 $O
ffprobe -v error -select_streams v -show_entries packet=pts_time -of csv=p=0 $O | tr -d , | sort -n | python3 -c "
import sys;p=[float(x) for x in sys.stdin];print('frames',len(p),'uneven',[(i,round(b-a,4)) for i,(a,b) in enumerate(zip(p,p[1:])) if abs(b-a-1/30)>.001][:8])"
