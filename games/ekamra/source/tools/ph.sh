cd /tmp/ekamra; export PAGE=index.html; rm -f shots/ph?_*.png
V='G.set.rain=0; window.at=async(x,z,h,yaw)=>{ G.W.setHour(h); const r=G.W.nav.near(x,z,90),q=G.W.nav.at(r.e,r.s,1,1.6,{}); warp(q.x,q.z); G.W.player.yaw=G.W.player.p.h=yaw??Math.atan2(q.dx,q.dz); G.W.player.cam.init=undefined; G.W.populate(); await go(2.2,()=>({my:1})); };'
r(){ n=$1; shift; A=(); i=0; for v in "$@"; do A+=("await at($v)" "shot:$i"); i=$((i+1)); done; timeout 100 node play.mjs shots/$n "tier=1&w=844&h=390&dpr=1.4&skip=1&touch=1" "$(cat bot.js)" "$V" "${A[@]}" > $n.log 2>&1; grep ERR $n.log; }
. ./ph_list.sh; wait
venv/bin/python - <<'E'
import cv2,numpy as np,glob
f=sorted(glob.glob('shots/ph[a-c]_[0-9].png')); im=[cv2.imread(x) for x in f]; im=[cv2.resize(i,(844,390),interpolation=cv2.INTER_AREA) if i.shape[1]!=844 else i for i in im]; im+=[im[0]*0]*(-len(im)%2); cv2.imwrite('shots/ph.png',np.vstack([np.hstack(im[i:i+2]) for i in range(0,len(im),2)]))
E
