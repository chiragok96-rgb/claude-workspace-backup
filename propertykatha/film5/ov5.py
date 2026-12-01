"""Video 4 land overlays: the money figures, the second owner's stamp and the two offers.
Anchored to the 3D scene with the per-frame projected points Blender wrote next to each PNG, so nothing re-renders."""
import os, sys, math, numpy as np
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "film2"))
_a = sys.argv; sys.argv = ["compose", "/tmp/_unused", "0"]
import compose as C
sys.argv = _a
W, H = 1080, 1920
def cl(x, a=0.0, b=1.0): return max(a, min(b, x))
def ss(a, b, t): x = cl((t - a) / (b - a)); return x * x * (3 - 2 * x)

def _runs(s):
    out = []
    for ch in s:
        k = C.is_odia(ch)
        if out and out[-1][0] == k: out[-1][1] += ch
        else: out.append([k, ch])
    return out
def _text(d, s, cx, cy, size, fill, ls=0, latin=None):
    runs = _runs(s); fs = []
    for k, t in runs:
        f = C.font(C.OD7 if k else (latin or C.IT6), size if k else int(size * .92))
        fs.append((f, t, d.textlength(t, font=f) + ls * max(0, len(t) - 1)))
    x = cx - sum(w for _, _, w in fs) / 2
    for f, t, w in fs:
        if ls:
            for ch in t: d.text((x, cy), ch, font=f, fill=fill, anchor="lm"); x += d.textlength(ch, font=f) + ls
        else: d.text((x, cy), t, font=f, fill=fill, anchor="lm"); x += w

_CACHE = {}
def plate(fig, lab, hot=False, w=340, h=150):
    """a brass plate carrying a figure: the price, the advance, an offer"""
    k = (fig, lab, hot, w, h)
    if k in _CACHE: return _CACHE[k]
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    body = (244, 228, 192, 248) if hot else (226, 208, 172, 236)
    d.rounded_rectangle([3, 3, w - 4, h - 4], 10, fill=body, outline=(196, 146, 54, 255) if hot else (150, 112, 48, 235), width=6)
    d.rounded_rectangle([13, 13, w - 14, h - 14], 6, outline=(214, 176, 104, 150), width=2)
    _text(d, fig, w // 2, int(h * .42), 64 if len(fig) < 11 else 52, (52, 32, 14, 255), latin=C.CG6)
    _text(d, lab, w // 2, int(h * .76), 24, (134, 88, 22, 255), ls=5)
    _CACHE[k] = im; return im

def stamp(w=560, h=320):
    if "st" in _CACHE: return _CACHE["st"]
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    R = (208, 54, 38, 250)
    d.ellipse([46, 42, w - 47, h - 43], outline=R, width=15)
    d.ellipse([68, 64, w - 69, h - 65], outline=R, width=6)
    _text(d, "REGISTERED", w // 2, int(h * .42), 62, R, ls=9)
    _text(d, "TO SOMEONE ELSE", w // 2, int(h * .66), 30, R, ls=7)
    _CACHE["st"] = im; return im

def paste(fr, im, cx, cy, a=1.0, scale=1.0):
    if a <= 0.004: return
    if scale != 1.0:
        im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.LANCZOS)
    x0, y0 = int(cx - im.width / 2), int(cy - im.height / 2)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh.putalpha(im.split()[3].point(lambda v: int(v * .55)))
    for src, dx, dy in ((sh, 5, 7), (im, 0, 0)):
        x, y = x0 + dx, y0 + dy
        xa, ya = max(0, x), max(0, y); xb, yb = min(W, x + src.width), min(H, y + src.height)
        if xb <= xa or yb <= ya: continue
        crop = np.asarray(src.crop((xa - x, ya - y, xb - x, yb - y))).astype(np.float32)
        al = (crop[:, :, 3:4] / 255.0) * a
        reg = fr[ya:yb, xa:xb]
        reg[:] = reg * (1 - al) + crop[:, :, :3] * al

def ov(fr, t, pts):
    """pts: the projected scene points for this frame (x, y in 0..1, y already top-down)"""
    def P(k, dx=0, dy=0, ylim=1400, ylo=640, xlo=200):
        p = pts.get(k)
        if not p: return None
        return (cl(p[0] * W + dx, xlo, W - xlo), cl(p[1] * H + dy, ylo, ylim))
    # the opening is shot low and warm; lift the midtones so the plot and the brass read
    lf = ss(0.0, 0.3, t) * (1 - ss(8.9, 9.4, t))
    if lf > .01:
        np.power(fr / 255.0, 1.0 - 0.11 * lf, out=(b := np.empty_like(fr)))
        fr[:] = fr * (1 - lf) + b * 255.0 * lf
    # one figure at a time: the price, then the advance. Never both.
    a1 = ss(0.70, 1.25, t) * (1 - ss(1.95, 2.35, t))
    q = P("slab", 0, -205, 1340, 720)
    if q and a1 > .004: paste(fr, plate("₹25,00,000", "PLOT PRICE", False, 384, 164), q[0], q[1], a1, 1.0)
    a2 = ss(2.45, 2.95, t) * (1 - ss(3.45, 3.85, t))
    q = P("adv", 0, -160, 1340, 720)
    if q and a2 > .004: paste(fr, plate("₹5,00,000", "ADVANCE PAID", True, 384, 164), q[0], q[1], a2, 1.0)
    # registry day stays clean: nothing on screen but the land and the light
    # then the one thing that matters - the plot is already someone else's
    a3 = ss(6.20, 6.95, t) * (1 - ss(8.30, 8.85, t))
    q = P("g", -210, -660, 1000, 760, 400)
    if q and a3 > .004: paste(fr, stamp(), q[0], q[1], a3, 1.32)
    # the two offers: the seller takes the bigger one
    a4 = ss(9.30, 9.90, t) * (1 - ss(12.20, 12.80, t))
    if a4 > .004:
        q = P("c1", 0, -150, 1330, 700)
        if q: paste(fr, plate("₹25 ଲକ୍ଷ", "FIRST BUYER", False, 300, 136), q[0], q[1], a4 * .82, .92)
        q = P("c2", 0, -210, 1330, 700)
        if q: paste(fr, plate("₹30 ଲକ୍ଷ", "BIGGER OFFER", True, 300, 136), q[0], q[1], a4, 1.02)
