# sh finish.sh <frames dir> <3d|paper> <Name> : two-pass 9 Mbps H.264 + AAC 256k, faststart, 55.4 s
F=$1;P=out/pass_$2;V="-c:v libx264 -preset medium -b:v 9M -maxrate 13M -bufsize 18M -pix_fmt yuv420p -profile:v high -g 60 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p"
[ $(ls $F/f_*.jpg | wc -l) = 1662 ] || { echo "frames missing"; exit 1; }
ffmpeg -v error -y -framerate 30 -i $F/f_%05d.jpg $V -pass 1 -passlogfile $P -an -f null /dev/null && ffmpeg -v error -y -framerate 30 -i $F/f_%05d.jpg -i audio/$2_mix.wav $V -pass 2 -passlogfile $P -map 0:v -map 1:a -c:a aac -b:a 256k -ar 48000 -t 55.4 -movflags +faststart out/$3.mp4 && rm -f $P-*
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames,duration -of csv=p=0 out/$3.mp4
