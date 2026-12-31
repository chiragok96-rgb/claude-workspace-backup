cd /tmp/ekamra; export PAGE=index.html
P='G.set.rain=0; document.querySelector("#ui").classList.add("off"); const W=G.W; window.vw=async(h,x,y,z,yaw,pit,fov=58)=>{ W.focus.set(x,0,z); W.setHour(h); const p=W.player; if(!p.car) warp(x-Math.sin(yaw/57.3)*4,z-Math.cos(yaw/57.3)*4); W.populate(); await go(.4); W.player.view=()=>{}; W.hideHero=1; const T=(await import("./js/world.js")).THREE,c=W.cam,Y=W.city.H(x,z)+y,a=yaw/57.2958,b=pit/57.2958; c.position.set(x,Y,z); c.up.set(0,1,0); c.lookAt(x+Math.sin(a)*Math.cos(b),Y+Math.sin(b),z+Math.cos(a)*Math.cos(b)); c.fov=fov; c.updateProjectionMatrix(); c.updateMatrixWorld(); W.camF=new T.Vector3(x,Y,z); W.still=1; };'
r(){ n=$1; shift; A=(); i=0; for v in "$@"; do A+=("await vw($v)" "shot:$i"); i=$((i+1)); done; timeout 100 node play.mjs shots/$n "tier=2&w=640&h=400&dpr=1&skip=1" "$(cat bot.js)" "$P" "${A[@]}" > $n.log 2>&1; grep ERR $n.log; }
. ./tm_list.sh; wait
venv/bin/python - <<'E'
import cv2,numpy as np,glob
f=sorted(glob.glob('shots/tm[a-c]_[0-9].png')); im=[cv2.imread(x) for x in f]; im+=[im[0]*0]*(-len(im)%3); cv2.imwrite('shots/tm.png',np.vstack([np.hstack(im[i:i+3]) for i in range(0,len(im),3)]))
E
