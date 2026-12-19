"""Prove no overlay element ever touches a green-screen cutout, and that nothing leaves the safe box.
  python3 check9.py <anchor-dir>"""
import os, sys, glob, json
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ov9
ov9.NODIM = True
from ov9 import FIGPLAN, HERO, W, H
if __name__ == "__main__":
    src = sys.argv[1]
    bad = []
    off = []
    seen = 0
    for p in sorted(glob.glob(os.path.join(src, "f_*.json"))):
        n = int(os.path.basename(p)[2:7]); t = n / 30.0
        pts = json.load(open(p))
        boxes = []
        for k, (t0, t1, hpx) in FIGPLAN.items():
            if not (t0 <= t <= t1): continue
            f = pts.get("f_" + k)
            if not f: continue
            fx, fy = f[0] * W, f[1] * H
            wpx = hpx * 0.42
            boxes.append((k, int(fx - wpx / 2), int(fy - hpx), int(fx + wpx / 2), int(fy)))
        if HERO[0] <= t <= HERO[1]:
            boxes.append(("C_HERO", HERO[2], HERO[3], HERO[4], HERO[5]))
        seen += 1
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ov9.ov(im, t, pts)
        al = np.asarray(im.split()[3])
        # nothing of ours may run off the frame either: 40 px of margin left, right and bottom
        for nm, sl in (("left", al[:, :40]), ("right", al[:, W - 40:]), ("bottom", al[H - 60:, :])):
            if int((sl > 10).sum()) > 300: off.append((round(t, 2), nm, int((sl > 10).sum())))
        if not boxes: continue
        for k, x0, y0, x1, y1 in boxes:
            x0, y0 = max(0, x0), max(0, y0); x1, y1 = min(W, x1), min(H, y1)
            sub = al[y0:y1, x0:x1]
            hits = int((sub > 10).sum())
            if hits > 400:
                ys, xs = np.where(sub > 10)
                bad.append((round(t, 2), k, hits, x0 + int(xs.min()), x0 + int(xs.max()),
                            y0 + int(ys.min()), y0 + int(ys.max())))
    print("frames checked", seen, " collisions", len(bad), " off-frame", len(off))
    for b in bad[:30]: print("   t=%-6s %-7s %6d px  at x %d..%d  y %d..%d" % b)
    for o in off[:20]: print("   off  t=%-6s %-7s %6d px" % o)
