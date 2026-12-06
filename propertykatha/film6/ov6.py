"""Video 5 overlays: the number cards and the patta, composited onto the Cycles frames and
anchored to the plot with the projected points Blender wrote beside each PNG. One element at a time."""
import os, sys, numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
def cl(x, a=0.0, b=1.0): return max(a, min(b, x))
def ss(a, b, t): x = cl((t - a) / (b - a)); return x * x * (3 - 2 * x)

_C = {}
def art(fn, w):
    k = (fn, w)
    if k in _C: return _C[k]
    im = Image.open(os.path.join(HERE, "tex", fn)).convert("RGBA")
    im = im.resize((w, max(1, round(im.height * w / im.width))), Image.LANCZOS)
    _C[k] = im; return im

def paste(fr, im, cx, cy, a=1.0):
    if a <= 0.004: return
    x0, y0 = int(cx - im.width / 2), int(cy - im.height / 2)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh.putalpha(im.split()[3].point(lambda v: int(v * .50)))
    for src, dx, dy in ((sh, 7, 11), (im, 0, 0)):
        x, y = x0 + dx, y0 + dy
        xa, ya = max(0, x), max(0, y); xb, yb = min(W, x + src.width), min(H, y + src.height)
        if xb <= xa or yb <= ya: continue
        crop = np.asarray(src.crop((xa - x, ya - y, xb - x, yb - y))).astype(np.float32)
        al = (crop[:, :, 3:4] / 255.0) * a
        reg = fr[ya:yb, xa:xb]
        reg[:] = reg * (1 - al) + crop[:, :, :3] * al

# (in, hold-out, art, width, centre y) - never two at once
CW, CYc = 820, 715                      # one size, one place: upper third, clear of the figures on the ground
CARDS = [(14.70, 18.30, "s435.png"), (18.62, 20.80, "sgun.png"), (21.10, 23.80, "smaa.png"),
         (24.30, 28.05, "s2g.png"), (28.35, 33.25, "s2178.png"), (40.35, 43.55, "s3366.png"),
         (44.05, 47.20, "s2299.png"), (47.42, 48.55, "sboth.png"), (64.50, 68.00, "sq.png")]
DOCS = [(55.15, 56.60, "patta.png", 400, 760)]
RISE = 22.0

def ov(fr, t, pts):
    for (t0, t1, fn) in CARDS:
        a = ss(t0, t0 + 0.40, t) * (1 - ss(t1 - 0.22, t1 + 0.16, t))
        if a <= 0.004: continue
        paste(fr, art(fn, CW), 540.0, CYc + RISE * (1.0 - ss(t0, t0 + 0.55, t)), a)
    for (t0, t1, fn, w, cy) in DOCS:
        a = ss(t0, t0 + 0.40, t) * (1 - ss(t1 - 0.22, t1 + 0.16, t))
        if a <= 0.004: continue
        paste(fr, art(fn, w), 540.0, cy + RISE * (1.0 - ss(t0, t0 + 0.55, t)), a)

if __name__ == "__main__":
    import glob, json
    src, dst = sys.argv[1], sys.argv[2]; os.makedirs(dst, exist_ok=True)
    for p in sorted(glob.glob(os.path.join(src, "f_*.png"))):
        n = int(os.path.basename(p)[2:7]); t = n / 30.0
        jp = p[:-4] + ".json"
        pts = json.load(open(jp)) if os.path.exists(jp) else {}
        im = Image.open(p).convert("RGB")
        if im.size != (W, H): im = im.resize((W, H), Image.LANCZOS)
        fr = np.asarray(im).astype(np.float32).copy()
        ov(fr, t, pts)
        Image.fromarray(np.clip(fr, 0, 255).astype(np.uint8)).save(os.path.join(dst, os.path.basename(p)))
    print("overlaid", dst)
