"""Video 5 overlays: the number cards and the patta, composited onto the Cycles frames and
anchored to the plot with the projected points Blender wrote beside each PNG. One element at a time."""
import os, sys, numpy as np
from PIL import Image, ImageDraw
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

# ------------------------------------------------- number cards
# One size, one place, every time: a 560 px plate sitting in the clear band between the captions and
# the top edge of the land. The band was measured against the camera at every card's window, so a card
# never touches the plot, the fencing or a house. Each card also waits for the land to settle and, where
# a house grows in the same beat, it arrives only after the house is whole - never the two at once.
CW, CYc = 560, 575
# Each card waits for its own patch of land to finish rising (anim6: one 14.6-15.4, two 24.5-25.4,
# five 28.3-30.7) so the ground moves first and the number lands on top of it, never both at once.
CARDS = [(15.60, 18.30, "s435.png"), (18.62, 20.80, "sgun.png"), (21.10, 23.80, "smaa.png"),
         (25.60, 28.05, "s2g.png"), (30.90, 33.25, "s2178.png"), (66.00, 69.00, "sq.png")]
# the patta has to be read, so it holds for three and a half seconds at half the screen
DOCS = [(55.00, 58.00, "patta.png", 900, 1050)]
RISE = 22.0

# ------------------------------------------------- dimensions drawn on the land
# What used to be a nameplate at 40 s, 45 s and 47 s. The measurement belongs on the ground it measures,
# so each one is a line laid along the real edge of the plot, offset clear of it, with the figure on it.
GOLD = (236, 199, 122)
# likewise each pair of lines waits for its house to finish growing (hw whole at 41.6, hn at 45.5)
# A length runs outside the plot, along its real edge. A width is drawn straight across the middle of
# the house instead of along the near edge: the near edge of a 99 ft plot lands near y 1800, and no text
# of ours goes in the bottom 450 px. Across the middle it also reads the way the owner asked - the figure
# lying vividly on the house itself. (0,3)/(1,2) means "midpoint of those two corners".
# the last number is where the label sits along its own line: a width reads at the middle, a length
# high up its side, so the two labels never meet in the middle of the frame.
DIMS = [(41.70, 43.60, "w", (0, 3), (1, 2), "33 FT", False, 0.50),
        (41.70, 43.60, "w", 1, 2, "66 FT", False, 0.27),
        (45.70, 48.00, "n", (0, 3), (1, 2), "22 FT", False, 0.50),
        (45.70, 48.00, "n", 1, 2, "99 FT", False, 0.27),
        (58.10, 62.00, "w", (0, 3), (1, 2), "OSARA", True, 0.50),
        (58.10, 62.00, "w", 1, 2, "LAMBA", True, 0.27)]

def _label(im, d, cx, cy, text, font, a, ang=0.0):
    """A dimension figure. A length runs down the side of the plot, so its figure is turned to run with
    it, reading top to bottom, the way a draughtsman writes it; a width stays level."""
    tw = int(d.textlength(text, font=font)); th = font.size
    pw, ph = tw + 34, th + 20
    lab = Image.new("RGBA", (pw, ph), (0, 0, 0, 0)); ld = ImageDraw.Draw(lab)
    ld.rounded_rectangle([0, 0, pw - 1, ph - 1], radius=ph / 2,
                         fill=(18, 13, 8, int(195 * a)), outline=GOLD + (int(125 * a),), width=1)
    ld.text((pw / 2 - tw / 2, ph / 2 - th / 2 - 2), text, font=font, fill=GOLD + (int(252 * a),))
    if abs(ang) > 1.0: lab = lab.rotate(ang, expand=True, resample=Image.BICUBIC)
    w, h = lab.size
    x = min(max(cx, 60 + w / 2), 1020 - w / 2) - w / 2      # a figure never leaves the frame
    y = min(max(cy, 300 + h / 2), 1430 - h / 2) - h / 2     # nor drops into the bottom 450 px
    im.paste(lab, (int(x), int(y)), lab)

def _dim(im, d, a, b, cen, label, dotted, al, font, off, pos):
    import math as _m
    (ax, ay), (bx, by) = a, b
    dx, dy = bx - ax, by - ay; L = _m.hypot(dx, dy)
    if L < 8: return
    ux, uy = dx / L, dy / L; nx, ny = -uy, ux
    mx, my = (ax + bx) / 2, (ay + by) / 2
    if (mx + nx - cen[0]) ** 2 + (my + ny - cen[1]) ** 2 < (mx - nx - cen[0]) ** 2 + (my - ny - cen[1]) ** 2:
        nx, ny = -nx, -ny
    a2 = (ax + nx * off, ay + ny * off); b2 = (bx + nx * off, by + ny * off)
    th = lambda v: GOLD + (int(v * al),)
    if off:
        for p, q in ((a, a2), (b, b2)):                  # witness lines back to the corner
            d.line([p, q], fill=th(95), width=2)
    if dotted:
        n = max(2, int(L / 24))
        for i in range(n):
            u0, u1 = i / n, i / n + 0.62 / n
            d.line([(a2[0] + (b2[0] - a2[0]) * u0, a2[1] + (b2[1] - a2[1]) * u0),
                    (a2[0] + (b2[0] - a2[0]) * u1, a2[1] + (b2[1] - a2[1]) * u1)], fill=th(225), width=3)
    else:
        d.line([a2, b2], fill=th(235), width=3)
    for p in (a2, b2):                                   # end caps across the line
        d.line([(p[0] - nx * 9, p[1] - ny * 9), (p[0] + nx * 9, p[1] + ny * 9)], fill=th(235), width=3)
    k = 26 if off else 0
    lx, ly = a2[0] + (b2[0] - a2[0]) * pos, a2[1] + (b2[1] - a2[1]) * pos
    ang = 0.0
    if abs(uy) > abs(ux):                                # a line running down the frame: turn the figure
        vx, vy = (ux, uy) if uy > 0 else (-ux, -uy)
        ang = -_m.degrees(_m.atan2(vy, vx))
    _label(im, d, lx + nx * k, ly + ny * k, label, font, al, ang)

def ov(fr, t, pts):
    for (t0, t1, fn) in CARDS:
        a = ss(t0, t0 + 0.40, t) * (1 - ss(t1 - 0.22, t1 + 0.16, t))
        if a <= 0.004: continue
        paste(fr, art(fn, CW), 540.0, CYc + RISE * (1.0 - ss(t0, t0 + 0.55, t)), a)
    for (t0, t1, fn, w, cy) in DOCS:
        a = ss(t0, t0 + 0.40, t) * (1 - ss(t1 - 0.22, t1 + 0.16, t))
        if a <= 0.004: continue
        paste(fr, art(fn, w), 540.0, cy + RISE * (1.0 - ss(t0, t0 + 0.55, t)), a)
    live = [x for x in DIMS if ss(x[0], x[0] + 0.45, t) * (1 - ss(x[1] - 0.30, x[1] + 0.12, t)) > 0.004]
    if live and all(k in pts for k in ("w0", "n0")):
        im = Image.fromarray(np.clip(fr, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im, "RGBA")
        for (t0, t1, pre, i0, i1, label, dotted, pos) in live:
            al = ss(t0, t0 + 0.45, t) * (1 - ss(t1 - 0.30, t1 + 0.12, t))
            P = [pts.get("%s%d" % (pre, i)) for i in range(4)]
            if any(p is None for p in P): continue
            P = [(p[0] * W, p[1] * H) for p in P]
            cen = (sum(p[0] for p in P) / 4.0, sum(p[1] for p in P) / 4.0)
            mid = lambda i: P[i] if isinstance(i, int) else ((P[i[0]][0] + P[i[1]][0]) / 2,
                                                             (P[i[0]][1] + P[i[1]][1]) / 2)
            _dim(im, d, mid(i0), mid(i1), cen, label, dotted, al, _font(30),
                 40.0 if isinstance(i0, int) else 0.0, pos)
        fr[:] = np.asarray(im).astype(np.float32)
    if MARK: marks(fr, pts)

# ---- placement markers -------------------------------------------------------------------------
# MARK=1 draws a tiny tag at each character's standing point so artwork can be dropped in afterwards.
# Purely 2D, drawn here on the finished pixels - nothing is added to the 3D scene. The dot sits exactly
# on the feet; the faint tick above it is that person's height at this camera distance, so pasted art
# can be scaled to match. Off by default, so the delivered film carries no marks.
MARK = os.environ.get("MARK", "0") == "1"
TAG = {"grand": "GF", "father": "F", "broker": "B", "arch": "AR", "amin": "AM"}
_F = {}
def _font(px):
    if px in _F: return _F[px]
    from PIL import ImageFont
    for p in (os.path.join(HERE, "..", "film2", "fonts", "inter-tight-latin-600-normal.ttf"),
              "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
        try:
            _F[px] = ImageFont.truetype(p, px); return _F[px]
        except Exception: pass
    _F[px] = ImageFont.load_default(); return _F[px]

def marks(fr, pts):
    from PIL import ImageDraw
    im = Image.fromarray(np.clip(fr, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im, "RGBA")
    for k, tag in TAG.items():
        f, h = pts.get("f_" + k), pts.get("h_" + k)
        if not f: continue
        fx, fy = f[0] * W, f[1] * H
        d.ellipse([fx - 4, fy - 4, fx + 4, fy + 4], fill=(255, 214, 92, 235))
        if h:
            hx, hy = h[0] * W, h[1] * H
            d.line([(fx, fy), (hx, hy)], fill=(255, 214, 92, 90), width=1)
            d.line([(hx - 7, hy), (hx + 7, hy)], fill=(255, 214, 92, 140), width=1)
        d.text((fx + 9, fy - 7), tag, font=_font(17), fill=(255, 214, 92, 240))
    fr[:] = np.asarray(im).astype(np.float32)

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
