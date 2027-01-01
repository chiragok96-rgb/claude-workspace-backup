# fairs.sh TAG : Bindu Sagara at sunrise, noon, dusk and night (four at once), sheet shots/TAG_fair.jpg
cd /tmp/ekamra; export PAGE=index.html; N=$1
bash look.sh ${N}_m 1 6.9 0 -36 893 -8 850 1.7 99 & bash look.sh ${N}_e 2 17.0 0 -36 893 -8 850 1.7 99 & bash look.sh ${N}_n 1 19.3 0 -36 893 -8 850 1.7 99 & bash look.sh ${N}_g 2 18.6 0 -38 905 -46 888 1.7 99 & wait
venv/bin/python - $N <<'P'
import cv2,numpy as np,sys
n=sys.argv[1]; a=[cv2.imread(f'shots/{n}_{k}_0.png') for k in 'meng']; cv2.imwrite(f'shots/{n}_fair.jpg',np.vstack([np.hstack(a[:2]),np.hstack(a[2:])]),[1,90])
P
