cd /tmp/ekamra; export PAGE=index.html
for v in "844 390 l" "390 844 p"; do set -- $v; timeout 60 node play.mjs shots/ti_$3 "tier=0&w=$1&h=$2&dpr=1&new=1&touch=1" 'await new Promise(r=>setTimeout(r,700))' 'shot:t' > ti_$3.log 2>&1 & done; wait
venv/bin/python -c "
import cv2,numpy as np
a=cv2.imread('shots/ti_l_t.png');b=cv2.imread('shots/ti_p_t.png');a=cv2.copyMakeBorder(a,0,844-390,0,0,0);cv2.imwrite('shots/ti.png',np.hstack([a,b]))"
