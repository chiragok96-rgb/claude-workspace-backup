# Scan every frame boundary for pops. A continuous one-shot camera should never jump:
# neighbouring frames differ by a small, smoothly-varying amount. A part seam that
# differs much more than its neighbours means two helpers disagreed about the scene.
import sys, os, numpy as np
from PIL import Image
CY = sys.argv[1] if len(sys.argv) > 1 else "cycles"
fs = sorted(int(f[2:7]) for f in os.listdir(CY) if f.startswith("f_") and f.endswith(".png"))
runs = []
for n in fs:
    if runs and n == runs[-1][-1] + 1: runs[-1].append(n)
    else: runs.append([n])
print("contiguous runs:", [(r[0], r[-1]) for r in runs])
prev = None; d = {}
for r in runs:
    for n in r:
        a = np.asarray(Image.open(os.path.join(CY, "f_%05d.png" % n)).convert("L"), np.float32)
        if prev is not None and prev[0] == n - 1:
            d[n] = float(np.abs(a - prev[1]).mean())
        prev = (n, a)
    prev = None
ks = sorted(d)
if not ks: sys.exit("no adjacent pairs")
v = np.array([d[k] for k in ks])
med = float(np.median(v)); mad = float(np.median(np.abs(v - med))) or 1e-6
# a pop is a frame-to-frame change far outside the local distribution
bad = [(k, d[k]) for k in ks if (d[k] - med) / (1.4826 * mad) > 8.0 and d[k] > med + 1.0]
print("pairs %d  median diff %.4f  max %.4f at frame %d" % (len(ks), med, v.max(), ks[int(v.argmax())]))
SEAMS = set(list(range(56, 1736, 56)) + [1736, 1807, 1876, 1932])
print("part seams present:", sorted(s for s in SEAMS if s in d))
for s in sorted(s for s in SEAMS if s in d):
    z = (d[s] - med) / (1.4826 * mad)
    print("  seam %5d  diff %.4f  z %+.1f%s" % (s, d[s], z, "   <-- POP" if z > 8.0 and d[s] > med + 1.0 else ""))
print("pops anywhere: %d" % len(bad))
for k, x in bad[:20]: print("   frame %5d  diff %.4f" % (k, x))
