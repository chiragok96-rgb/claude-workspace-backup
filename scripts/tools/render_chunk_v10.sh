#!/bin/bash
# Helper-session renderer, v10. One contiguous block of frames -> visually lossless segments on
# the helper's OWN branch. Nothing is pushed to stage: the v9 fleet pushed every part to stage and
# spent its time fighting non-fast-forward rejections (see the v9 session summaries).
# usage: bash scripts/tools/render_chunk_v10.sh <film> <first> <last> <part>
# Needs render-jobs/<film>/{scene.blend,render.py}. Pushes render-out/<film>/part<N> to
# refs/heads/render/<film>-p<part>, a branch of its own that nothing else writes to.
set -euo pipefail
REPO=$(cd "$(dirname "$0")/../.." && pwd)
FILM=$1; F0=$2; F1=$3; PART=$4
BR="render/$FILM-p$PART"
# 2026-12-13 BUG FIX. The whole range worker fleet died on its SECOND chunk with
# "only 40 frames of 20": every chunk rendered into the one shared /home/user/render-<film>/frames
# and then counted EVERY png in it, so the count check passed once and failed for ever after.
# The idx.tar had the same fault - chunk 2 would have shipped chunk 1's object-index frames too.
# One directory per part fixes both and keeps render.py's resume-after-crash inside a chunk.
SRC=$REPO/render-jobs/$FILM; W=/home/user/render-$FILM/p$PART; PY=/home/user/bpyenv/bin/python
mkdir -p $W/frames
if [ ! -x $PY ]; then export PATH=/root/.local/bin:$PATH; uv venv -q --python 3.11 /home/user/bpyenv; uv pip install -q --python $PY bpy==5.0.1 numpy; fi
cd $SRC
echo "[$(date +%T)] frames $F0-$F1"
$PY render.py scene.blend $W/frames $F0 $F1 1 ${RPCT:-100} ${RSPP:-12} > $W/render.log 2>&1 || { tail -30 $W/render.log; exit 1; }
grep -q "ALL DONE" $W/render.log
# this dir holds THIS part only, so the count is the count of THIS part
N=$(ls $W/frames | grep -c '^f_.*\.png$'); [ "$N" -eq $((F1 - F0 + 1)) ] || { echo "only $N frames of $((F1 - F0 + 1))"; exit 1; }
echo "[$(date +%T)] packing $N frames"
OUT=$REPO/render-out/$FILM/part$PART; rm -rf $OUT; mkdir -p $OUT
# crf 8 in 4:4:4 rather than qp 0: visually indistinguishable at a quarter of the bytes, and the
# bytes are what the orchestrator has to fetch back for a hundred parts.
ffmpeg -loglevel error -y -start_number $F0 -i $W/frames/f_%05d.png -frames:v $N \
       -c:v libx264 -crf 8 -preset slow -pix_fmt yuv444p $OUT/seg_$(printf %05d $F0).mkv
[ -d $W/frames/idx ] && tar -cf $OUT/idx.tar -C $W/frames idx   # per-frame object-index masks
echo "$F0 $F1 $N" > $OUT/range.txt
cd $REPO
git fetch -q origin stage && git checkout -q -B $BR FETCH_HEAD
git add -f render-out/$FILM/part$PART
git -c user.name="render helper" -c user.email="render-helper@users.noreply.github.com" \
    commit -q -m "render $FILM part $PART: frames $F0-$F1 (temporary)"
for i in 1 2 3 4; do git push -q -f origin HEAD:refs/heads/$BR && break; sleep $((i * 5)); done
echo "[$(date +%T)] PUSHED part $PART ($N frames, $F0-$F1) to $BR"
