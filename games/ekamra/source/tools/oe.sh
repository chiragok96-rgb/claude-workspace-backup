cd /tmp/ekamra; export PAGE=index.html
timeout 100 node play.mjs shots/oe "tier=2&w=844&h=390&dpr=1&skip=1" "$(cat bot.js)" 'G.ending(); await wait(1700); await go(3)' 'shot:a' 'await go(12)' 'shot:b' 'await go(8)' 'shot:c' > oe.log 2>&1 
venv/bin/python - <<'E'
import cv2,numpy as np
cv2.imwrite('shots/oe.png',np.vstack([cv2.imread(f'shots/oe_{k}.png') for k in 'abc']))
E
grep "ERR\|^shot" oe.log
