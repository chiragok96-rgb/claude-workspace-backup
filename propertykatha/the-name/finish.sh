# finish.sh <frames dir> : encodes both masters (two-pass 9 Mbps H.264, AAC 256k, faststart)
F=$1;V="-c:v libx264 -preset medium -b:v 9M -maxrate 13M -bufsize 18M -pix_fmt yuv420p -profile:v high -g 60 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p"
ffmpeg -v error -y -framerate 30 -i $F/f_%05d.jpg $V -pass 1 -passlogfile out/p -an -f null /dev/null && ffmpeg -v error -y -framerate 30 -i $F/f_%05d.jpg $V -pass 2 -passlogfile out/p -an out/silent.mp4 || exit 1
for k in piano nomusic; do ffmpeg -v error -y -i out/silent.mp4 -i audio/mix_$k.wav -c:v copy -c:a aac -b:a 256k -ar 48000 -t 66.3 -movflags +faststart out/PropertyKatha_Registry_vs_Patta_$k.mp4;done; rm -f out/p-* out/silent.mp4
