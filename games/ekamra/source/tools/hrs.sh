r(){ n=$1; shift; timeout 100 node play.mjs shots/$n "$Q" "$B" "$@" > $n.log 2>&1; }
H='G.set.rain=0; document.querySelector("#ui").classList.add("off");'
r ha "$H warp(-120,1015); G.W.setHour(6.6); await go(2,walk(-100,1008,0))" 'shot:a' 'G.W.setHour(7.6); await go(1.0,walk(-100,1008,0))' 'shot:b' 'G.W.setHour(9); await go(.6,walk(-100,1008,0))' 'shot:c' &
r hb "$H warp(-85,1190); G.W.setHour(16.2); await go(2,walk(-150,1190,0))" 'shot:a' 'G.W.setHour(17.0); await go(1,walk(-150,1190,0))' 'shot:b' 'G.W.setHour(17.6); warp(80,-1405); await go(2,walk(70,-1440,0))' 'shot:c' &
r hc "$H warp(-60,1060); G.W.setHour(17.3); await go(2,walk(-61,946,0))" 'shot:a' 'G.W.setHour(18.1); warp(-150,1085); await go(2,walk(-110,1000,0))' 'shot:b' 'G.W.setHour(21); warp(-58,935); await go(2,walk(-80,820,0))' 'shot:c' & wait
venv/bin/python - <<'E'
import cv2,numpy as np
r=[np.hstack([cv2.imread(f'shots/{a}_{k}.png') for k in 'abc']) for a in('ha','hb','hc')]; cv2.imwrite('shots/hours.png',np.vstack(r))
E
grep -h "ERR" ha.log hb.log hc.log
