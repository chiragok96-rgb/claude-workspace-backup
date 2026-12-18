#!/usr/bin/env bash
# Orchestrator side, v13. Fetch every render/<film>-pNNNN branch the v13 fleet has pushed and
# unpack it into the v13 frame directory. Re-runnable: a part already unpacked is skipped, so this
# can be run every few minutes while the fleet is still working.
#   usage: bash scripts/tools/merge_all_v13.sh [film] [frames_dir] [min_part]
#
# Two things differ from merge_all_v12.sh and both matter.
#
# 1. The v13 frame directory is built as HARDLINKS of the v12 one, because only about a fifth of
#    the film changed and a full copy is 4 GB on a disk with 7 GB free. A hardlink shares its
#    inode, so writing to the v13 path through an open-and-truncate - which is exactly what ffmpeg
#    and a plain cp both do - would write into v12's frame as well and quietly corrupt the
#    delivered version's source. Every destination is therefore unlinked first. rm of a hardlink
#    only drops that name; v12 keeps its own.
#
# 2. Parts are filtered by NUMBER, not by commit date. The v10, v11 and v12 fleets left dozens of
#    render/srimandir-pNNN(N) branches behind holding frames from an older blend, and a date cutoff
#    has to be re-derived and re-argued every version. The v13 fleet was given part numbers from
#    2401 up and nothing before it ever used four digits that high, so ">= 2401" is exact.
set -uo pipefail
export PATH=/home/user/tools/ffmpeg/bin:$PATH
REPO=/home/user/claude-workspace-backup
FILM=${1:-srimandir}
FINAL=${2:-/home/user/sri_v14/frames}
MINPART=${3:-2601}
STATE=$(dirname "$FINAL")/.merged
mkdir -p "$FINAL/idx" "$STATE"
cd "$REPO"
git fetch -q origin "+refs/heads/render/*:refs/remotes/origin/render/*" --prune || true
for br in $(git for-each-ref --format='%(refname:short)' refs/remotes/origin/render | grep -- "-p" || true); do
  case "$br" in *"/$FILM-p"*) ;; *) continue ;; esac
  part=${br##*-p}
  case "$part" in ''|*[!0-9]*) continue ;; esac
  [ "$((10#$part))" -ge "$MINPART" ] || continue
  [ -f "$STATE/$part" ] && continue
  T=/home/user/render-in/$FILM/part$part; rm -rf "$T"; mkdir -p "$T"
  git archive "$br" "render-out/$FILM/part$part" 2>/dev/null | tar -x -C "$T" || { echo "no payload on $br"; rm -rf "$T"; continue; }
  D=$T/render-out/$FILM/part$part
  [ -d "$D" ] || { echo "no payload on $br"; rm -rf "$T"; continue; }
  if [ -f "$D/idx.tar" ]; then
    tar -xf "$D/idx.tar" -C "$T" && for p in "$T"/idx/*.png; do
      [ -f "$p" ] && cp --remove-destination "$p" "$FINAL/idx/"
    done
  fi
  for m in "$D"/seg_*.mkv; do
    [ -f "$m" ] || continue
    s=$(basename "$m" .mkv); s=$((10#${s#seg_}))
    n=$(ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 "$m")
    for i in $(seq "$s" $((s + n - 1))); do rm -f "$(printf "$FINAL/f_%05d.png" "$i")"; done
    ffmpeg -loglevel error -y -i "$m" -start_number "$s" -pix_fmt rgb24 "$FINAL/f_%05d.png"
  done
  echo "merged part $part  range $(cat "$D/range.txt" 2>/dev/null)"
  touch "$STATE/$part"; rm -rf "$T"
done
echo "frames now: $(ls "$FINAL" | grep -c '^f_[0-9]*\.png$')   idx: $(ls "$FINAL/idx" 2>/dev/null | grep -c '^f_[0-9]*\.png$')"
