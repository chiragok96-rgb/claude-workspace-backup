cd /tmp/ekamra; export WW=800 HH=450; T=${T:-2}
bash look.sh b1 $T 10 .3 -140 1215 -258 1161 12 99 & bash look.sh b2 $T 9 .5 -72 930 -28 922 1.8 99 & bash look.sh b3 $T 18.6 .9 150 -1440 60 -1440 1.8 99 & wait
bash look.sh b4 $T 10 .2 440 703 468 701 1.8 99 & bash look.sh b5 $T 21 .9 -60 1062 -140 1048 & bash look.sh b6 $T 7 .7 -145 1130 -146 1200 1.8 99 & wait
venv/bin/python -c "
import cv2,numpy as np
f=lambda i:cv2.imread(f'shots/b{i}_0.png'); cv2.imwrite('shots/l6.jpg',np.vstack([np.hstack([f(1),f(2)]),np.hstack([f(3),f(4)]),np.hstack([f(5),f(6)])]))"
