#!/bin/bash
# Fetch a finished helper part (branch render-heir-p<N>) and unpack it into film4/cycles/ (bit-exact PNGs + JSON).
#   bash collect4.sh <N>     -> prints frame count; keeps each part's copy of check frame 600 as cycles_check/p<N>.png
set -euo pipefail
N="$1"; HERE="$(cd "$(dirname "$0")" && pwd)"; ROOT="$(git -C "$HERE" rev-parse --show-toplevel)"
CY="$HERE/cycles"; CK="$HERE/cycles_check"; mkdir -p "$CY" "$CK"; W=/tmp/pk4_collect_$N; rm -rf "${W:?}"; mkdir -p "$W"
git -C "$ROOT" fetch -q origin "render-heir-p$N"
git -C "$ROOT" archive FETCH_HEAD | tar -x -C "$W"
tar -xf "$W/json.tar" -C "$CY"
for mkv in "$W"/chunk_*.mkv; do
  lst="${mkv%.mkv}.txt"; T=$W/u; rm -rf "${T:?}"; mkdir -p "$T"
  ffmpeg -loglevel error -i "$mkv" -pix_fmt rgb24 "$T/u_%05d.png"
  i=1
  while read -r f; do
    if [ "$f" = "f_00600.png" ] && [ "$N" != "25" ]; then mv "$T/$(printf u_%05d.png $i)" "$CK/p$N.png"
    else mv "$T/$(printf u_%05d.png $i)" "$CY/$f"; fi
    i=$((i + 1))
  done < "$lst"
done
echo "part $N unpacked; cycles now holds $(ls "$CY" | grep -c png) frames"
