cd /tmp/ekamra; export PAGE=index.html; rm -f shots/v1*_*.png
P='G.set.rain=0; document.querySelector("#ui").classList.add("off"); G.W.setHour(9.5); window.ve=async(t)=>{ const r=G.W.nav.near(85,-1300,60),q=G.W.nav.at(r.e,r.s,1,1.5,{}); if(G.W.player.car) G.W.player.leave(G.W); warp(q.x+1.4,q.z); G.W.focus.set(q.x,0,q.z); const c=G.story.car(t,q.x,q.z,Math.atan2(q.dx,q.dz)); await enter(c); G.W.player.cam.init=undefined; await go(2.2,()=>({gas:1})); G.W.player.yaw=c.h+.95; G.W.player.pit=.05; G.I.lastLook=performance.now(); for(let i=0;i<14;i++) one({gas:.3}); return [t,c.v,c.y,G.W.solid.ground(c.x,c.z,c.y+.5)] };'
r(){ n=$1; q=$2; shift; shift; A=(); i=0; for v in "$@"; do A+=("return await ve('$v')" "shot:$i"); i=$((i+1)); done; timeout 100 node play.mjs shots/$n "$q&w=844&h=475&dpr=1&skip=1&touch=1" "$(cat bot.js)" "$P" "${A[@]}" > $n.log 2>&1; grep -h "ERR\|^\[" $n.log | cut -c1-160; }
r v1a "tier=1" scooty pulsar bullet vespa & r v1b "tier=1" auto cycle hatch amby & wait
venv/bin/python - <<'E'
import cv2,numpy as np,glob
f=sorted(glob.glob('shots/v1[ab]_[0-9].png')); im=[cv2.imread(x) for x in f]; cv2.imwrite('shots/v1.jpg',np.vstack([np.hstack(im[i:i+2]) for i in range(0,len(im)-1,2)]),[1,88])
E
