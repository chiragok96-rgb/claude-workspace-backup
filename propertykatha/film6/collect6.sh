#!/bin/bash
# Fetch a finished helper part (branch render-m6-p<N>) and unpack it into film6/cycles/ (bit-exact PNGs + JSON).
#   bash collect6.sh <N>
set -euo pipefail
N="$1"; HERE="$(cd "$(dirname "$0")" && pwd)"; ROOT="$(git -C "$HERE" rev-parse --show-toplevel)"
CY="$HERE/cycles"; mkdir -p "$CY"; W=/tmp/pk6_collect_$N; rm -rf "${W:?}"; mkdir -p "$W"
git -C "$ROOT" fetch -q origin "render-m6-p$N"
git -C "$ROOT" archive FETCH_HEAD | tar -x -C "$W"
tar -xf "$W/json.tar" -C "$CY"
for mkv in "$W"/chunk_*.mkv; do
  lst="${mkv%.mkv}.txt"; T=$W/u; rm -rf "${T:?}"; mkdir -p "$T"
  ffmpeg -loglevel error -i "$mkv" -pix_fmt rgb24 "$T/u_%05d.png"
  i=1
  while read -r f; do mv "$T/$(printf u_%05d.png $i)" "$CY/$f"; i=$((i + 1)); done < "$lst"
done
echo "part $N unpacked; cycles now holds $(ls "$CY" | grep -c '\.png$' || true) frames"
