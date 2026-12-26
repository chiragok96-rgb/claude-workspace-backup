#!/bin/bash
# Render a worker's whole range, 20 frames at a time, and stop before the harness's two-hour
# background limit so the worker can simply run the same command again. Progress lives in a file,
# so a re-run picks up at the next unfinished chunk instead of repeating work.
# usage: bash scripts/tools/render_range_v10.sh <film> <first> <last> <first_part>
# Prints RANGE_DONE when the whole range is pushed, RANGE_MORE when it stopped for time.
set -euo pipefail
REPO=$(cd "$(dirname "$0")/../.." && pwd)
FILM=$1; F0=$2; F1=$3; P0=$4
STEP=${RSTEP:-20}; BUDGET=${RBUDGET:-5400}          # 90 minutes, then hand back for a fresh call
STATE=/home/user/.render-range-$FILM-$F0-$F1
touch $STATE
T_START=$(date +%s)
p=$P0
for s in $(seq $F0 $STEP $F1); do
  e=$((s + STEP - 1)); [ $e -gt $F1 ] && e=$F1
  if grep -qx "$p" $STATE; then p=$((p + 1)); continue; fi
  if [ $(( $(date +%s) - T_START )) -ge $BUDGET ]; then echo "RANGE_MORE (next part $p, frames $s-$e)"; exit 0; fi
  bash "$REPO/scripts/tools/render_chunk_v10.sh" $FILM $s $e $(printf %03d $p)
  echo "$p" >> $STATE
  p=$((p + 1))
done
echo "RANGE_DONE $FILM $F0-$F1"
