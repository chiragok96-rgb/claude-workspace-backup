cd /tmp/ekamra; B="$(cat bot0.js)"; export PAGE=index.html
timeout 100 node play.mjs shots/op "tier=1&w=640&h=360&dpr=1&new=1" 'await new Promise(r=>setTimeout(r,300)); return [!!document.querySelector("#go"),G.started]' 'shot:t' "$B" 'await go(2.5)' 'shot:a' 'await go(4.5)' 'shot:b' 'await go(5)' 'shot:c' 'await go(6)' 'shot:d' 'await go(7)' 'shot:e' 'await go(7)' 'shot:f' 'await go(8)' 'shot:g' 'await go(8); return st()' 'shot:h' > op.log 2>&1 &
timeout 100 node play.mjs shots/oe "tier=1&w=640&h=360&dpr=1&skip=1" "$(cat bot.js)" 'G.ending(); await wait(1700); await go(3)' 'shot:a' 'await go(12)' 'shot:b' 'await go(8)' 'shot:c' 'G.menu("pause"); await wait(300)' 'shot:d' 'G.menu("settings"); await wait(300); return document.querySelector("#menu").innerText.slice(0,600)' 'shot:e' > oe.log 2>&1 & wait
venv/bin/python - <<'E'
import cv2,numpy as np
im=[cv2.imread(f'shots/op_{k}.png') for k in 'tabcdefgh']+[cv2.imread(f'shots/oe_{k}.png') for k in 'abcde']; im+= [im[0]*0]*(-len(im)%3); cv2.imwrite('shots/op.png',np.vstack([np.hstack(im[i:i+3]) for i in range(0,len(im),3)]))
E
grep -h "ERR\|^\[" op.log oe.log | cut -c1-500
