# four street pictures, two at a time, into shots/l4.jpg
cd /tmp/ekamra; H=${H:-10.5}; W=${W:-.6}
bash look.sh a1 ${T:-2} $H $W -300 1008 -200 1060 & bash look.sh a2 ${T:-2} $H $W -30 1180 -60 1240 & wait; bash look.sh a3 ${T:-2} $H $W 85 1090 20 1105 & bash look.sh a4 ${T:-2} $H $W ${P4:--175 1275 -230 1258} & wait
venv/bin/python -c "
import cv2,numpy as np
f=lambda i:cv2.imread(f'shots/a{i}_0.png'); cv2.imwrite('shots/l4.jpg',np.vstack([np.hstack([f(1),f(2)]),np.hstack([f(3),f(4)])]))"
