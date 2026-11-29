# Caption-band check: on caption-free renders, the band where captions sit (x 120–960, y 1360–1485) must be dark and calm
# enough for cream Cormorant text. Fails a frame if it is too bright or too busy (edge density).  usage: capcheck.py <dir> [prefix]
import sys, glob, os
import numpy as np
from PIL import Image
D = sys.argv[1]; pre = sys.argv[2] if len(sys.argv) > 2 else 'nc_'
bad = 0
for f in sorted(glob.glob(os.path.join(D, pre + '*.jpg')), key=lambda p: float(os.path.basename(p)[len(pre):-4])):
    a = np.asarray(Image.open(f).convert('L'), dtype=np.float32)[1360:1485, 120:960]
    lum = a.mean(); p95 = np.percentile(a, 95)
    gx = np.abs(np.diff(a, axis=1)).mean(); gy = np.abs(np.diff(a, axis=0)).mean(); edge = gx + gy
    ok = lum < 105 and p95 < 175 and edge < 9
    bad += not ok
    print(f'{"ok  " if ok else "FAIL"} {os.path.basename(f):14s} mean {lum:5.1f}  p95 {p95:5.1f}  edges {edge:4.1f}')
print('ALL CLEAR' if not bad else f'{bad} frame(s) fail')
