# mix.sh <vo> <fx dB> <music dB or off> <out.wav>   voice first; effects and piano duck gently under it
VO=$1;FX=$2;MU=$3;OUT=$4;set -e
if [ "$MU" = off ]; then MF="anullsrc=r=48000:cl=stereo,atrim=0:79.8[mu]"; else MF="[2:a]volume=${MU}dB[mu]"; fi
ffmpeg -v error -y -i "$VO" -i audio/fx.wav -i audio/mus.wav -filter_complex "[0:a]aresample=48000,pan=stereo|c0=c0|c1=c0,highpass=f=70,volume=3dB,apad,atrim=0:79.8,asplit=3[v][k1][k2];[1:a]volume=${FX}dB[fx];[fx][k1]sidechaincompress=threshold=0.05:ratio=2.2:attack=8:release=160[fd];${MF};[mu][k2]sidechaincompress=threshold=0.04:ratio=3.5:attack=25:release=420[md];[v][fd][md]amix=inputs=3:normalize=0,atrim=0:79.8[m]" -map "[m]" -c:a pcm_f32le audio/pre.wav
L(){ ffmpeg -hide_banner -i "$1" -af ebur128=peak=true -f null - 2>&1; };I=$(L audio/pre.wav | grep -E "^ +I:" | tail -1 | awk '{print $2}')
for k in 1 2; do G=$(python3 -c "print(-14.0-($I)+${ADJ:-0})");ffmpeg -v error -y -i audio/pre.wav -af "volume=${G}dB,aresample=192000,alimiter=limit=0.785:attack=4:release=70:level=disabled,aresample=48000" -c:a pcm_s16le "$OUT";J=$(L "$OUT" | grep -E "^ +I:" | tail -1 | awk '{print $2}');ADJ=$(python3 -c "print(${ADJ:-0}-14.0-($J))");done
echo "$OUT"; L "$OUT" | grep -E "^ +(I|LRA|Peak):" | tail -3
