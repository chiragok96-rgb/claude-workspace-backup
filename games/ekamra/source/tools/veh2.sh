cd /tmp/ekamra; export PAGE=index.html; rm -f shots/v2*_*.png; T=${T:-1}
P='G.set.rain=0; document.querySelector("#ui").classList.add("off"); const W=G.W; W.setHour('${H:-9.5}'); warp(-45,1100); window.sc=async (t,ang,dist,h,fv)=>{ W.traffic.L.length=0; W.folk.L.length=0; const e=W.nav.near('${XZ:--45,1100}',90,e=>e.c<8&&e.w>4.5&&e.len>20); const q=W.nav.at(e.e,e.s,1,0,{}); const c=W.traffic.make(t,q.x,q.z,Math.atan2(q.dx,q.dz)); c.keep=1; W.hideHero=1; const a=c.h+ang, cx=c.x+Math.sin(a)*dist, cz=c.z+Math.cos(a)*dist, y=c.y+h; const m=W.cam; W.player.view=()=>{}; m.position.set(cx,y,cz); m.up.set(0,1,0); m.lookAt(c.x,c.y+c.ht*.42,c.z); m.fov=fv; m.updateProjectionMatrix(); m.updateMatrixWorld(); W.camF=new (Object.getPrototypeOf(m.position).constructor)(c.x,c.y,c.z); return [t,c.ht] };'
r(){ n=$1; shift; A=(); i=0; for v in "$@"; do D=$(case $v in bus|tata) echo 12;; mini|pickup|suv) echo 6.2;; sedan|hatch|swift|amby) echo 5.6;; auto|rick) echo 4;; *) echo 3;; esac); A+=("return await sc('$v',${A0:-1.15},$D,1.25,42)" "shot:$i"); i=$((i+1)); done; timeout 110 node play.mjs shots/v2$n "tier=$T&w=600&h=400&dpr=1&skip=1&touch=1" "$(cat bot.js)" "$P" "${A[@]}" > v2$n.log 2>&1; grep -h "ERR\|rror" v2$n.log | cut -c1-200; }
r a scooty pulsar bullet vespa cycle rick auto cart & r b hatch swift sedan suv amby pickup mini tata bus & wait
venv/bin/python - <<'E'
import cv2,numpy as np,glob
f=sorted(glob.glob('shots/v2[ab]_[0-9].png')); im=[cv2.imread(x) for x in f]; b=np.zeros_like(im[0]); 
while len(im)%4: im.append(b)
cv2.imwrite('shots/v2.jpg',np.vstack([np.hstack(im[i:i+4]) for i in range(0,len(im),4)]),[1,88])
E
