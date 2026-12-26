#!/bin/bash
# Bring back rendered parts of a film and unpack them to numbered frames. Only parts not fetched yet are touched.
# usage: fetch_parts_konark.sh <film> <frames_dir> <first_part> <last_part> [png|jpg]
set -uo pipefail
OUT=$(realpath -m "$2"); cd "$(dirname "$0")/../.."; FILM=$1; A=$3; B=$4; X=${5:-png}; FF=/home/user/tools/ffmpeg/bin/ffmpeg; mkdir -p $OUT/.done
for p in $(git ls-remote origin "refs/heads/render/$FILM-p*" | sed 's/.*-p//' | sort -n); do
  n=$((10#$p)); [ $n -lt $A ] && continue; [ $n -gt $B ] && continue; [ -e $OUT/.done/$p ] && continue
  git fetch -q --depth 1 origin "+refs/heads/render/$FILM-p$p:refs/remotes/origin/render/$FILM-p$p" || { echo "fetch $p failed"; continue; }
  D=render-out/$FILM/part$p; S=$(git ls-tree --name-only refs/remotes/origin/render/$FILM-p$p $D/ | grep '\.mkv$'); read F0 F1 N < <(git show refs/remotes/origin/render/$FILM-p$p:$D/range.txt)
  T=$(mktemp -d); git show refs/remotes/origin/render/$FILM-p$p:$S > $T/s.mkv; $FF -v error -y -i $T/s.mkv -start_number $F0 -q:v 2 $OUT/f_%05d.$X && touch $OUT/.done/$p && echo "part $p frames $F0-$F1"; rm $T/s.mkv; rmdir $T
done
echo "frames here: $(ls $OUT | grep -c '^f_')"
