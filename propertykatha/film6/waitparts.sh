#!/bin/bash
# Wait until every named render branch exists on the remote. One notification, no polling cost.
cd "$(git rev-parse --show-toplevel)"
left="$*"
while [ -n "$left" ]; do
  nxt=""
  for p in $left; do
    git ls-remote --heads origin "render-m6-p$p" 2>/dev/null | grep -q . || nxt="$nxt $p"
  done
  left="$(echo $nxt)"
  [ -z "$left" ] && break
  sleep 120
done
echo "ALL PARTS READY: $*"
