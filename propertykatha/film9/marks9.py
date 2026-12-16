"""placement_marks.csv - where every green-screen cutout goes, in the pixels of the delivered frame.
  python3 marks9.py <anchor-dir> <out.csv>"""
import os, sys, glob, json, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ov9 import FIGPLAN, HERO, W, H
if __name__ == "__main__":
    src, out = sys.argv[1], sys.argv[2]
    rows = []
    for p in sorted(glob.glob(os.path.join(src, "f_*.json"))):
        n = int(os.path.basename(p)[2:7]); t = n / 30.0
        pts = json.load(open(p))
        for k, (t0, t1, hpx) in sorted(FIGPLAN.items()):
            if not (t0 <= t <= t1): continue
            f = pts.get("f_" + k)
            if not f: continue
            fx, fy = round(f[0] * W), round(f[1] * H)
            wpx = round(hpx * 0.42)
            rows.append([n, "%.2f" % t, k, fx, fy, fx, fy - hpx, wpx, hpx,
                         fx - wpx // 2, fy - hpx, fx + wpx // 2, fy])
        if HERO[0] <= t <= HERO[1]:
            rows.append([n, "%.2f" % t, "C_HERO", (HERO[2] + HERO[4]) // 2, HERO[5],
                         (HERO[2] + HERO[4]) // 2, HERO[3], HERO[4] - HERO[2], HERO[5] - HERO[3],
                         HERO[2], HERO[3], HERO[4], HERO[5]])
    rows.sort(key=lambda r: (r[2], r[0]))
    with open(out, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["frame", "time_s", "who", "feet_x", "feet_y", "head_x", "head_y",
                    "width_px", "height_px", "box_x0", "box_y0", "box_x1", "box_y1"])
        w.writerows(rows)
    print("marks", out, len(rows))
