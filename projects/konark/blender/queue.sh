#!/bin/bash
# renders lines "first last outdir" from queue.txt one after another; add lines any time
cd /home/user/konark
while pgrep -f "render.py x /home/user/konark/local" >/dev/null || [ -s queue.txt ]; do
  if pgrep -f "render.py x /home/user/konark/local" >/dev/null; then sleep 5; pgrep -f "render.py x /home/user/konark/local" >/dev/null || sleep 5; continue; fi
  L=$(head -1 queue.txt); sed -i 1d queue.txt; set -- $L; echo "$(date +%T) $L"
  (cd job2 && /home/user/bpyenv/bin/python render.py x /home/user/konark/$3 $1 $2 1 100 10 > /home/user/konark/q.log 2>&1) || tail -3 q.log
done
