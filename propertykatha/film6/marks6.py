"""Write placement_marks.csv: for every frame, where each character stands and how tall they are on
screen. Columns: frame, time, who, feet_x, feet_y, head_x, head_y, height_px  (pixels, 1080x1920).
Paste artwork with its base on (feet_x, feet_y) and scale it to height_px. Run after the frames exist."""
import os, sys, glob, json
HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1080, 1920, 30.0
TAG = {"grand": "GF", "father": "F", "broker": "B", "arch": "AR", "amin": "AM"}
src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "cycles")
out = os.path.join(HERE, "placement_marks.csv")
rows = ["frame,time,who,feet_x,feet_y,head_x,head_y,height_px"]
for p in sorted(glob.glob(os.path.join(src, "f_*.json"))):
    n = int(os.path.basename(p)[2:7]); d = json.load(open(p))
    for k, tag in TAG.items():
        f, h = d.get("f_" + k), d.get("h_" + k)
        if not f: continue
        fx, fy = f[0] * W, f[1] * H
        hx, hy = (h[0] * W, h[1] * H) if h else (fx, fy)
        rows.append("%d,%.3f,%s,%.1f,%.1f,%.1f,%.1f,%.1f" % (n, n / FPS, tag, fx, fy, hx, hy, abs(fy - hy)))
open(out, "w").write("\n".join(rows) + "\n")
print("%s  (%d placements over %d frames)" % (out, len(rows) - 1, len(glob.glob(os.path.join(src, "f_*.json")))))
