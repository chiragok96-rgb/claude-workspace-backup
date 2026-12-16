#!/usr/bin/env bash
# Orchestrator side, v11. Fetch EVERY render/<film>-pNNN branch the fleet has pushed so far and
# unpack it into one frame directory. Re-runnable: a part already unpacked is skipped, so this can
# be run every few minutes while the fleet is still working.
#   usage: bash scripts/tools/merge_all_v11.sh [film] [frames_dir]
set -uo pipefail
export PATH=/home/user/tools/ffmpeg/bin:$PATH
REPO=/home/user/claude-workspace-backup
FILM=${1:-srimandir}
FINAL=${2:-/home/user/sri_v11/frames}
STATE=$(dirname "$FINAL")/.merged
mkdir -p "$FINAL/idx" "$STATE"
cd "$REPO"
git fetch -q origin "+refs/heads/render/*:refs/remotes/origin/render/*" --prune || true
for br in $(git for-each-ref --format='%(refname:short)' refs/remotes/origin/render | grep -- "-p" || true); do
  case "$br" in *"/$FILM-p"*) ;; *) continue ;; esac
  part=${br##*-p}
  [ -f "$STATE/$part" ] && continue
  T=/home/user/render-in/$FILM/part$part; rm -rf "$T"; mkdir -p "$T"
  git archive "$br" "render-out/$FILM/part$part" 2>/dev/null | tar -x -C "$T" || { echo "no payload on $br"; rm -rf "$T"; continue; }
  D=$T/render-out/$FILM/part$part
  [ -d "$D" ] || { echo "no payload on $br"; rm -rf "$T"; continue; }
  if [ -f "$D/idx.tar" ]; then tar -xf "$D/idx.tar" -C "$T" && cp -n "$T"/idx/*.png "$FINAL/idx/" 2>/dev/null; fi
  for m in "$D"/seg_*.mkv; do
    [ -f "$m" ] || continue
    s=$(basename "$m" .mkv); s=$((10#${s#seg_}))
    ffmpeg -loglevel error -y -i "$m" -start_number "$s" -pix_fmt rgb24 "$FINAL/f_%05d.png"
  done
  echo "merged part $part  range $(cat "$D/range.txt" 2>/dev/null)"
  touch "$STATE/$part"; rm -rf "$T"
done
echo "frames now: $(ls "$FINAL" | grep -c '^f_[0-9]*\.png$')   idx: $(ls "$FINAL/idx" 2>/dev/null | grep -c '^f_[0-9]*\.png$')"
