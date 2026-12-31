#!/bin/bash
# join.sh : old keyframe groups (copied) + new groups -> v2, sound copied from the film
set -e; S=/tmp/claude-0/s/192557512168/scratchpad/ag; R=/home/user/claude-workspace-backup/deliverables; V=$R/titanic-saath_share.mp4; O=$R/titanic-saath_share_v2.mp4; cd $S/sp
cut(){ ffmpeg -v error -y -ss $(python3 -c "print('%.6f'%($2/30))") -i $V -frames:v $3 -map 0:v -c copy -video_track_timescale 15360 $1.mp4; }
cut o1 0 60; cut o2 147 60; cut o3 429 483
for f in o1 n1 o2 n2 o3 n3; do ffmpeg -v error -y -i $f.mp4 -c copy -bsf:v h264_mp4toannexb -f mpegts $f.ts; echo $f $(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 $f.mp4); done
printf "file %s.mp4\nduration %s\n" o1 2 n1 2.9 o2 2 n2 7.4 o3 16.1 n3 14.066667 > list.txt
ffmpeg -v error -y -f concat -safe 0 -i list.txt -i $V -map 0:v -map 1:a -c copy -video_track_timescale 15360 -movflags +faststart $O
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration,bit_rate,start_time -of csv=p=0 $O
ffprobe -v error -select_streams v -show_entries packet=pts -of csv=p=0 $O | sort -n | python3 -c "
import sys;p=[int(x.strip(',\n')) for x in sys.stdin];print('frames',len(p),'first',p[0],'uneven',[(i,b-a) for i,(a,b) in enumerate(zip(p,p[1:])) if b-a!=512][:8])"
