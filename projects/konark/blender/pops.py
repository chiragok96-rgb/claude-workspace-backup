# pops.py <dir> <fps>: a pop is a change between two frames that neither neighbour pair shares
import sys, os, numpy as np; from PIL import Image
d, fps = sys.argv[1], float(sys.argv[2]); F = sorted(int(f[2:7]) for f in os.listdir(d) if f.startswith('f_') and f[-4:] in ('.png', '.jpg'))
def g(i):
    for e in ('png', 'jpg'):
        p = '%s/f_%05d.%s' % (d, i, e)
        if os.path.exists(p): return np.asarray(Image.open(p).convert('RGB').resize((72, 128), Image.BOX), float)
I = {i: g(i) for i in F}; pk = {}; S = set(F)
def blk(a, b): x = np.abs(a - b).mean(2).reshape(16, 8, 9, 8).mean((1, 3)); return x
D = {i: blk(I[i], I[i + 1]) for i in F if i + 1 in S}
R = []
for i in D:
    n = [D[j] for j in (i - 2, i - 1, i + 1, i + 2) if j in D]
    if len(n) < 2: continue
    e = D[i] - 1.6 * np.max(n, 0); R.append((float(np.sort(e.ravel())[-6:].mean()), i))
for s, i in sorted(R, reverse=True)[:int(sys.argv[3]) if len(sys.argv) > 3 else 22]: print('%6.1f  t=%.2f  frames %d>%d' % (s, (i + 1) / fps, i, i + 1))
