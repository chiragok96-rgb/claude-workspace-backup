export PAGE=index.html
rm -f shots/lat_*.png
V='G.set.rain=0; G.W.setHour(16.6); warp(-112,1006); G.W.populate(); const p=G.W.player; p.lathi=1; p.p.arm="lathi"; window.foe=async(h=60)=>{ const s=p.x+Math.sin(p.p.h)*1.35,t=p.z+Math.cos(p.p.h)*1.35; const e=G.story.goon?G.story.goon(s,t):null; return !!e; }; window.G2=Object.getOwnPropertyNames(Object.getPrototypeOf(G.story)).join(); await go(1.5); return G2'
timeout 100 node play.mjs shots/lat "tier=2&w=640&h=400&dpr=1&skip=1" "$(cat bot.js)" "$V" shot:0 'const p=G.W.player; p.cam.yaw=(p.cam.yaw||0); one({atk:1}); G.I.fire("atk"); await go(.42); return [p.p.act,p.p.clip]' shot:1 'const p=G.W.player; p.lathi=0; p.p.arm=null; G.W.nuts=5; G.I.fire("throw"); await go(.5); return [p.p.act,G.W.nuts]' shot:2 'await go(.35)' shot:3 > lat.log 2>&1; cut -c1-300 lat.log | tail -9
venv/bin/python -c "
import cv2,numpy as np
I=[cv2.imread(f'shots/lat_{i}.png') for i in range(4)]; cv2.imwrite('shots/z.png',np.vstack([np.hstack(I[:2]),np.hstack(I[2:])]))"
