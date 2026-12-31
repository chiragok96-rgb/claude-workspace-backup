cd /tmp/ekamra; B="$(cat bot.js)"; export PAGE=index.html; Q="tier=2&w=844&h=390&dpr=1&skip=1"
H='G.set.rain=0; document.querySelector("#ui").classList.add("off"); window.look=(x,z,tx,tz,h)=>{ warp(x,z); G.W.setHour(h); const p=G.W.player; p.yaw=Math.atan2(tx-x,tz-z); p.p.h=p.yaw; };'
r(){ n=$1; shift; timeout 100 node play.mjs shots/$n "$Q" "$B" "$H" "$@" > $n.log 2>&1; }
r la 'look(-60,905,-150,760,9); await go(1.2,()=>{G.W.player.yaw=Math.atan2(-90,-145); return {};}); ' 'shot:a' 'G.W.setHour(17.1); await go(.5)' 'shot:b' &
r lb 'look(-60,905,-150,760,21); await go(1.2,()=>{G.W.player.yaw=Math.atan2(-90,-145); return {};});' 'shot:a' 'look(60,700,-200,960,6.5); await go(1.2,()=>{G.W.player.yaw=Math.atan2(-260,300); return {};});' 'shot:b' & wait
venv/bin/python - <<'E'
import cv2,numpy as np
cv2.imwrite('shots/lake.png',np.vstack([np.hstack([cv2.imread(f'shots/{a}_{k}.png') for k in 'ab']) for a in('la','lb')]))
E
grep -h "ERR\|^shot\|CON" la.log lb.log | grep -v "404\|Uniforms\|computeB" | cut -c1-600
