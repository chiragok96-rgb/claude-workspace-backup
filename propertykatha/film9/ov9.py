"""film9 2D layer: captions, the patta, Form 3, the case folder, the phone, the stamps and the end card,
composited over the Cycles frames and anchored with the projected points Blender wrote beside each PNG.
  python3 ov9.py <src-dir> <dst-dir>          MARK=1 also draws the green-screen placement marks.
Everything is drawn here, nothing is a pre-baked image, so a line can be re-cut without re-rendering."""
import os, sys, math, json, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
FD = os.path.join(HERE, "..", "film2", "fonts")
W, H = 1080, 1920
GOLD   = (236, 199, 122)
CREAM  = (243, 238, 226)
PAPER  = (240, 234, 219)
INK    = (38, 30, 22)
INK2   = (112, 96, 76)
RED    = (168, 44, 34)
GREEN  = (46, 110, 62)
AMBER  = (198, 142, 36)
WHITE  = (252, 250, 246)

# Odia must come from a face that carries every conjunct. The fontsource subset silently drops
# ଧ୍ୟ and ତ୍ତି - it renders ମଧ୍ୟ as ମଧ and ଆପତ୍ତି as ଆପତି - which is how a line ends up misspelt on
# screen without anything failing. NotoSansOriya carries them, and it is a sans, which is the face
# the published film actually used.
ORIYA_B = os.path.join(HERE, "fonts", "noto-sans-oriya-oriya-700-normal.ttf")
ORIYA_R = os.path.join(HERE, "fonts", "noto-sans-oriya-oriya-500-normal.ttf")

def fixy(s):
    """The script is typed with YYA (U+0B5F) after a virama - madhya, bhabishyata. No Odia face here
    forms a ya-phala from that sequence; every one of them silently drops it, so ମଧ୍ୟ comes out ମଧ.
    The ya-phala is YA (U+0B2F). Substituting it only where it follows a virama produces the right
    conjunct and leaves a standalone ୟ - dwitiya, trutiya - exactly as typed."""
    return s.replace("\u0B4D\u0B5F", "\u0B4D\u0B2F")
LAT_B   = os.path.join(FD, "inter-tight-latin-600-normal.ttf")
# Official paper is set in a Times-class serif, never in a UI sans. Liberation Serif is metric
# compatible with Times New Roman, which is what every Indian court and revenue form is typed in.
LIB     = "/usr/share/fonts/truetype/liberation/"
SER_R   = LIB + "LiberationSerif-Regular.ttf"
SER_B   = LIB + "LiberationSerif-Bold.ttf"
SER_I   = LIB + "LiberationSerif-Italic.ttf"
SER_BI  = LIB + "LiberationSerif-BoldItalic.ttf"
LOGO    = os.path.join(HERE, "..", "deliverables", "propertykatha_logo.png")
DOC     = (248, 243, 226)      # the cream of a real office sheet
DOCINK  = (26, 22, 18)
DOCSUB  = (96, 82, 62)
SEALRED = (186, 58, 42)
SEALGRN = (48, 106, 66)
LAT_R   = os.path.join(FD, "inter-tight-latin-500-normal.ttf")
SER_B   = os.path.join(FD, "cormorant-garamond-latin-600-normal.ttf")

_F = {}
def F(path, px):
    k = (path, px)
    if k not in _F: _F[k] = ImageFont.truetype(path, px)
    return _F[k]

def cl(x, a=0.0, b=1.0): return max(a, min(b, x))
def ss(a, b, t): x = cl((t - a) / (b - a)); return x * x * (3 - 2 * x)
def pulse(a, b, c, d, t): return ss(a, b, t) * (1 - ss(c, d, t))

# ------------------------------------------------------------------ mixed-script text
def _is_od(ch): return 0x0B00 <= ord(ch) <= 0x0B7F
def runs(s):
    """split a line into Odia and non-Odia runs, so each is drawn with a face that has the glyphs"""
    s = fixy(s)
    out = []
    for ch in s:
        k = "od" if _is_od(ch) else "la"
        if out and out[-1][0] == k: out[-1][1] += ch
        else: out.append([k, ch])
    return [(k, v) for k, v in out]

def measure(d, s, px, bold=True):
    w = 0
    for k, v in runs(s):
        f = F(ORIYA_B if bold else ORIYA_R, px) if k == "od" else F(LAT_B if bold else LAT_R, int(px * 0.92))
        w += d.textlength(v, font=f)
    return w

def draw_runs(d, x, y, s, px, fill, bold=True, accent=None, acol=GOLD):
    """y is the TOP of the Odia em box; Latin is nudged down so the two sit on one optical line"""
    for k, v in runs(s):
        f = F(ORIYA_B if bold else ORIYA_R, px) if k == "od" else F(LAT_B if bold else LAT_R, int(px * 0.92))
        dy = 0 if k == "od" else int(px * 0.10)
        col = acol if (accent is not None and accent) else fill
        d.text((x, y + dy), v, font=f, fill=col)
        x += d.textlength(v, font=f)
    return x

def layout(text, px, maxw, d):
    """split a caption on {gold} markers, then wrap on spaces so it never touches the frame edge"""
    parts, i, acc = [], 0, False
    buf = ""
    for ch in text:
        if ch == "{":
            if buf: parts.append((buf, acc)); buf = ""
            acc = True
        elif ch == "}":
            if buf: parts.append((buf, acc)); buf = ""
            acc = False
        else: buf += ch
    if buf: parts.append((buf, acc))
    words = []
    for seg, a in parts:
        for j, wd in enumerate(seg.split(" ")):
            if wd == "": continue
            words.append((wd, a))
    gap = px * 0.26
    def wd_(seq): return sum(measure(d, w_, px) for w_, _ in seq) + (len(seq) - 1) * gap
    if not words: return []
    if wd_(words) <= maxw: return [words]
    # two balanced lines: of every split that fits, take the one whose longer line is shortest.
    best = None
    for i in range(1, len(words)):
        a_, b_ = words[:i], words[i:]
        wa, wb = wd_(a_), wd_(b_)
        if wa > maxw or wb > maxw: continue
        sc = (max(wa, wb), abs(wa - wb))
        if best is None or sc < best[0]: best = (sc, [a_, b_])
    if best: return best[1]
    lines, cur = [], []
    for wd, a in words:
        trial = cur + [(wd, a)]
        if wd_(trial) > maxw and cur:
            lines.append(cur); cur = [(wd, a)]
        else: cur = trial
    if cur: lines.append(cur)
    return lines

def caption(im, d, t, odia, eng, t0, t1):
    """One Odia line (or two), one gold word, and a small English line under it. The reveal is a soft
    left-to-right wipe lasting 0.35 s and starting 0.25 s BEFORE the voice reaches the line, so the
    line is whole for every frame it is actually spoken over. The published film used the same wipe
    over more than a second, and four of twelve sampled moments caught a half-written word."""
    a = pulse(t0 - 0.25, t0 + 0.10, t1 - 0.10, t1 + 0.28, t)
    if a <= 0.01: return
    px = 56
    for _ in range(6):
        L = layout(odia, px, 940, d)
        if len(L) <= 2: break
        px -= 4
    L = layout(odia, px, 940, d)
    lay = Image.new("RGBA", (W, 300), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    y = 0
    gap = px * 0.26
    for ln in L:
        wtot = sum(measure(ld, w_, px) for w_, _ in ln) + (len(ln) - 1) * gap
        x = (W - wtot) / 2
        for wd, acc in ln:
            draw_runs(ld, x, y, wd, px, WHITE, True, acc)
            x += measure(ld, wd, px) + gap
        y += int(px * 1.30)
    if eng:
        fe = F(LAT_R, 23)
        sp = 4
        tw = sum(ld.textlength(c, font=fe) + sp for c in eng) - sp
        x = (W - tw) / 2
        for c in eng:
            ld.text((x, y + 16), c, font=fe, fill=(214, 202, 184, 255))
            x += ld.textlength(c, font=fe) + sp
    # wipe: a soft gradient edge sweeping across, not a hard cut
    k = ss(t0 - 0.25, t0 + 0.10, t)
    if k < 0.999:
        g = np.linspace(0, 1, W)[None, :]
        edge = k * 1.22 - 0.11
        m = np.clip((edge - g) / 0.11 + 1.0, 0, 1)
        al = np.asarray(lay.split()[3]).astype(np.float32) * m
        lay.putalpha(Image.fromarray(al.astype(np.uint8)))
    sh = lay.filter(ImageFilter.GaussianBlur(7))
    sh = Image.merge("RGBA", (Image.new("L", lay.size, 0),) * 3 + (sh.split()[3].point(lambda v: int(v * .55)),))
    im.alpha_composite(Image.merge("RGBA", sh.split()[:3] + (sh.split()[3].point(lambda v: int(v * a)),)), (0, 302))
    im.alpha_composite(Image.merge("RGBA", lay.split()[:3] + (lay.split()[3].point(lambda v: int(v * a)),)), (0, 300))

# ------------------------------------------------------------------ paper
def paper(w, h, radius=2):
    """a cut sheet of office paper: square corners, cream, and a thickness lip along the bottom
    and the right. Rounded corners are what made these read as app cards instead of paper."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w - 1, h - 1], fill=DOC + (255,))
    d.line([(1, h - 2), (w - 2, h - 2)], fill=(208, 197, 172, 255), width=3)
    d.line([(w - 2, 1), (w - 2, h - 2)], fill=(213, 202, 177, 255), width=3)
    d.rectangle([0, 0, w - 1, h - 1], outline=(201, 189, 164, 255), width=1)
    return im

def ctext(d, cx, y, txt, font, fill, track=0.0):
    """centred Latin, with optional letter tracking - caps headers always carry a little"""
    if track <= 0:
        w_ = d.textlength(txt, font=font); d.text((cx - w_ / 2, y), txt, font=font, fill=fill); return
    w_ = sum(d.textlength(c, font=font) + track for c in txt) - track
    x = cx - w_ / 2
    for c in txt: d.text((x, y), c, font=font, fill=fill); x += d.textlength(c, font=font) + track

def codia(d, cx, y, txt, px, fill):
    draw_runs(d, cx - measure(d, txt, px) / 2, y, txt, px, fill)

def arc_text(im, cx, cy, r, txt, font, fill, a0, a1):
    """Latin set around a circle, one glyph at a time - the ring of a rubber stamp"""
    n = max(1, len(txt) - 1)
    box = int(font.size * 2.6) | 1
    for i, ch in enumerate(txt):
        if ch == " ": continue
        ang = math.radians(a0 + (a1 - a0) * (i / n))
        t = Image.new("RGBA", (box, box), (0, 0, 0, 0)); td = ImageDraw.Draw(t)
        w_ = td.textlength(ch, font=font)
        td.text((box / 2 - w_ / 2, box / 2 - font.size * 0.70), ch, font=font, fill=fill)
        t = t.rotate(-(math.degrees(ang) + 90), Image.BICUBIC)
        im.alpha_composite(t, (int(cx + r * math.cos(ang) - box / 2),
                               int(cy + r * math.sin(ang) - box / 2)))

def red_seal(center, arc, r=92, col=SEALRED, rot=-9, seed=3):
    """a rubber stamp: two rings, a word across the middle, English arced along the bottom, pressed
    unevenly so the ink breaks up. The one thing that makes a prop sheet read as a real one."""
    sz = r * 2 + 40
    im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c = sz / 2.0
    d.ellipse([c - r, c - r, c + r, c + r], outline=col + (240,), width=max(4, int(r * 0.065)))
    d.ellipse([c - r + r * 0.13, c - r + r * 0.13, c + r - r * 0.13, c + r - r * 0.13],
              outline=col + (185,), width=max(2, int(r * 0.035)))
    px = int(r * 0.40)
    codia(d, c, c - px * 0.95, center, px, col)
    arc_text(im, c, c, r * 0.70, arc, F(SER_B, max(10, int(r * 0.20))), col + (225,), 152, 28)
    n = np.asarray(im).copy()
    sp = (np.random.default_rng(seed).random(n.shape[:2]) > 0.13).astype(np.uint8)
    n[:, :, 3] = n[:, :, 3] * sp
    return Image.fromarray(n).rotate(rot, Image.BICUBIC, expand=True)

# ---------------------------------------------------------------- paper that behaves like paper
PW_M, PD_M = 33 * 0.3048, 66 * 0.3048      # the plot, in metres - same numbers as anim9.py
GQ = None                                   # this frame's ground homography, set at the top of ov()

def _homog(src, dst):
    A, B = [], []
    for (x, y), (X, Y) in zip(src, dst):
        A.append([x, y, 1, 0, 0, 0, -X * x, -X * y]); B.append(X)
        A.append([0, 0, 0, x, y, 1, -Y * x, -Y * y]); B.append(Y)
    h = np.linalg.solve(np.asarray(A, float), np.asarray(B, float))
    return np.append(h, 1.0).reshape(3, 3)

def _ap(M, x, y):
    v = M @ np.array([x, y, 1.0])
    if abs(v[2]) < 1e-9: return None
    return v[0] / v[2], v[1] / v[2]

def perspec(pts):
    """the plot is a known rectangle on the ground and its four corners are projected every frame,
    so the whole ground plane is recoverable. Any sheet can then be laid on it in true perspective."""
    try:
        w = [(pts["w%d" % i][0] * W, pts["w%d" % i][1] * H) for i in range(4)]
    except (KeyError, TypeError, IndexError):
        return None
    hw, hd = PW_M / 2, PD_M / 2
    src = [(-hw, -hd), (hw, -hd), (hw, hd), (-hw, hd)]
    try:
        F = _homog(src, w); return F, np.linalg.inv(F)
    except np.linalg.LinAlgError:
        return None

def find_coeffs(dst, src):
    m = []
    for (xd, yd), (xs, ys) in zip(dst, src):
        m.append([xd, yd, 1, 0, 0, 0, -xs * xd, -xs * yd])
        m.append([0, 0, 0, xd, yd, 1, -ys * xd, -ys * yd])
    return np.linalg.solve(np.asarray(m, float), np.asarray(src, float).reshape(8))

def sheet_quad(cx, cy, wpx, aspect, yaw=0.0, face=0.66):
    """four screen corners for a sheet whose centre is (cx, cy) and whose width is about wpx,
    lying at the ground perspective of that spot and then tilted back toward camera by `face`
    (0 = flat on the soil, 1 = square to the lens). A little of the ground is what sells it."""
    if GQ is None: return None
    F, Fi = GQ
    wp = _ap(Fi, cx, cy)
    if wp is None or not (abs(wp[0]) < 500 and abs(wp[1]) < 500): return None
    wx, wy = wp
    c, s = math.cos(yaw), math.sin(yaw)
    def corners(wm):
        dm = wm * aspect; out = []
        for dx, dy in ((-wm / 2, dm / 2), (wm / 2, dm / 2), (wm / 2, -dm / 2), (-wm / 2, -dm / 2)):
            q = _ap(F, wx + dx * c - dy * s, wy + dx * s + dy * c)
            if q is None: return None
            out.append(q)
        return out
    q = corners(1.0)
    if q is None: return None
    wid = (math.hypot(q[1][0] - q[0][0], q[1][1] - q[0][1]) +
           math.hypot(q[2][0] - q[3][0], q[2][1] - q[3][1])) / 2
    if wid < 1e-3: return None
    q = corners(wpx / wid)
    if q is None: return None
    gx = sum(p[0] for p in q) / 4; gy = sum(p[1] for p in q) / 4
    fw, fh = wpx, wpx * aspect
    cs, sn = math.cos(yaw), math.sin(yaw)
    f = []
    for dx, dy in ((-fw / 2, -fh / 2), (fw / 2, -fh / 2), (fw / 2, fh / 2), (-fw / 2, fh / 2)):
        f.append((gx + dx * cs - dy * sn, gy + dx * sn + dy * cs))
    q = [(p[0] + (fp[0] - p[0]) * face, p[1] + (fp[1] - p[1]) * face) for p, fp in zip(q, f)]
    gx2 = sum(p[0] for p in q) / 4; gy2 = sum(p[1] for p in q) / 4
    return [(p[0] + cx - gx2, p[1] + cy - gy2) for p in q]

def sheet(art, bow=0.015, light=0.19, grain=0.040, seed=0):
    """a flat page becomes a real sheet: a gentle bow across its width, light falling across it,
    a vertical fall-off, and paper grain. Everything that makes a card stop reading as a sticker."""
    w, h = art.size
    pad = int(h * bow) + 8
    base = Image.new("RGBA", (w, h + 2 * pad), (0, 0, 0, 0))
    base.alpha_composite(art, (0, pad))
    W_, H_ = base.size
    amp = h * bow; K = 20; mesh = []
    for i in range(K):
        x0 = W_ * i / K; x1 = W_ * (i + 1) / K
        d0 = amp * math.sin(math.pi * (i / K)); d1 = amp * math.sin(math.pi * ((i + 1) / K))
        mesh.append(((int(round(x0)), 0, int(round(x1)), H_),
                     (x0, -d0, x0, H_ - d0, x1, H_ - d1, x1, -d1)))
    base = base.transform((W_, H_), Image.MESH, mesh, Image.BILINEAR)
    n = np.asarray(base).astype(np.float32)
    rng = np.random.default_rng(seed)
    gx = np.linspace(1.0 + light * 0.38, 1.0 - light * 0.50, W_, dtype=np.float32)[None, :, None]
    gy = np.linspace(1.0 - light * 0.19, 1.0 + light * 0.11, H_, dtype=np.float32)[:, None, None]
    gr = (1.0 + rng.normal(0.0, grain, (H_, W_, 1))).astype(np.float32)
    n[:, :, :3] = np.clip(n[:, :, :3] * gx * gy * gr, 0, 255)
    return Image.fromarray(n.astype(np.uint8))

def _place3d(im, art, cx, cy, a, yaw, face, lift, seed):
    art = sheet(art, seed=seed)
    q = sheet_quad(cx, cy, art.width, art.height / art.width, yaw, face)
    if q is None: return False
    if min(p[0] for p in q) < -900 or max(p[0] for p in q) > W + 900: return False
    try:
        co = find_coeffs(q, [(0, 0), (art.width, 0), (art.width, art.height), (0, art.height)])
    except np.linalg.LinAlgError:
        return False
    wp = art.transform((W, H), Image.PERSPECTIVE, co, Image.BICUBIC)
    al = wp.split()[3]
    off = (int(9 + 40 * lift), int(16 + 62 * lift))
    sh = al.filter(ImageFilter.GaussianBlur(6 + 22 * lift)).point(lambda v: int(v * 0.44 * a))
    lay = Image.new("L", (W, H), 0); lay.paste(sh, off)
    im.alpha_composite(Image.merge("RGBA", (Image.new("L", (W, H), 7),) * 3 + (lay,)))
    im.alpha_composite(Image.merge("RGBA", wp.split()[:3] + (al.point(lambda v: int(v * a)),)))
    return True

def place(im, art, cx, cy, a=1.0, rot=0.0, shadow=True, flat=False, face=None, lift=0.14, seed=0):
    if a <= 0.005: return
    if not flat and GQ is not None:
        if face is None: face = 0.93 if art.width >= 520 else 0.82
        if _place3d(im, art, cx, cy, a, -math.radians(rot), face, lift, seed): return
    if rot: art = art.rotate(rot, Image.BICUBIC, expand=True)
    if shadow:
        sh = Image.new("RGBA", art.size, (0, 0, 0, 0))
        sh.putalpha(art.split()[3].point(lambda v: int(v * 0.42)))
        sh = sh.filter(ImageFilter.GaussianBlur(11))
        im.alpha_composite(Image.merge("RGBA", (Image.new("L", sh.size, 6),) * 3 +
                           (sh.split()[3].point(lambda v: int(v * a)),)),
                           (int(cx - art.width / 2 + 6), int(cy - art.height / 2 + 14)))
    im.alpha_composite(Image.merge("RGBA", art.split()[:3] + (art.split()[3].point(lambda v: int(v * a)),)),
                       (int(cx - art.width / 2), int(cy - art.height / 2)))

def _veil(im):
    """a transparent layer the size of a sheet; composited back so the sheet stays opaque"""
    return Image.new("RGBA", im.size, (0, 0, 0, 0))

def fold(im, n=2):
    """two soft creases: a sheet that has been carried in a pocket, not printed a second ago"""
    w, h = im.size; v = _veil(im); d = ImageDraw.Draw(v)
    for i in range(1, n + 1):
        y = int(h * i / (n + 1))
        d.line([(0, y), (w, y)], fill=(126, 110, 86, 30))
        d.line([(0, y + 1), (w, y + 1)], fill=(255, 253, 246, 26))
    im.alpha_composite(v); return im

def aged(im, seed=0, specks=22):
    """a few age specks, the kind every office copy has"""
    w, h = im.size; rng = np.random.default_rng(seed); v = _veil(im); d = ImageDraw.Draw(v)
    for _ in range(specks):
        x = int(rng.integers(8, max(9, w - 8))); y = int(rng.integers(8, max(9, h - 8)))
        r = int(rng.integers(1, 3))
        d.ellipse([x - r, y - r, x + r, y + r], fill=(168, 146, 104, int(rng.integers(22, 58))))
    im.alpha_composite(v); return im

def sign_block(d, w, y, label, seed=0, px=16):
    """a ruled line, a scribble over it, and who signed - every official sheet has one"""
    x0, x1 = int(w * 0.52), w - 46
    pl = []
    for i in range(18):
        u = i / 17.0
        pl.append((x0 + 10 + (x1 - x0 - 20) * u,
                   y - 9 - 19 * math.sin(u * 7.3 + 0.7) * (0.30 + 0.70 * math.sin(math.pi * u))))
    d.line(pl, fill=(58, 70, 108), width=3, joint="curve")
    d.line([(x0, y + 7), (x1, y + 7)], fill=(190, 178, 156, 255), width=2)
    draw_runs(d, x0, y + 13, label, px, INK2)

def office_mark(im, x, y, r=44):
    """the faint round office impression every patta carries, deliberately unreadable"""
    v = _veil(im); d = ImageDraw.Draw(v)
    d.ellipse([x - r, y - r, x + r, y + r], outline=(130, 110, 76, 118), width=3)
    d.ellipse([x - r + 9, y - r + 9, x + r - 9, y + r - 9], outline=(130, 110, 76, 84), width=2)
    for i in range(3):
        d.line([(x - r + 16, y - 10 + i * 10), (x + r - 16, y - 10 + i * 10)],
               fill=(130, 110, 76, 74), width=3)
    im.alpha_composite(v)

def wipe(tile, k, soft=26):
    """reveal a tile left to right - a pen moving across the paper, not a cross-fade"""
    if k >= 0.999: return tile
    if k <= 0.001: return None
    w, h = tile.size
    g = Image.new("L", (w, h), 0); gd = ImageDraw.Draw(g)
    edge = int(w * k)
    gd.rectangle([0, 0, max(0, edge - soft), h], fill=255)
    for i in range(soft):
        x = edge - soft + i
        if 0 <= x < w: gd.line([(x, 0), (x, h)], fill=int(255 * (1 - i / soft)))
    out = tile.copy()
    out.putalpha(ImageChops.multiply(tile.split()[3], g))
    return out

def ink_line(d, x0, x1, y, k, col, w=4, wob=2.4):
    """a pen stroke across a word: drawn, slightly wobbly, never a clean rectangle"""
    if k <= 0.01: return
    n = 16; pl = []
    for i in range(n + 1):
        u = i / n
        if u > k: break
        pl.append((x0 + (x1 - x0) * u, y + wob * math.sin(u * 9.0 + 1.3)))
    if len(pl) > 1: d.line(pl, fill=col, width=w, joint="curve")

def ruled(d, x0, x1, y, n, step=34, col=(205, 193, 170)):
    for i in range(n): d.line([(x0, y + i * step), (x1, y + i * step)], fill=col, width=2)

def rows_doc(title, sub, rows, hi=None, hi_col=None, w=700, rowh=56, blur_val=False, seed=0,
             seal=None, mark=SEALRED):
    """The record of rights set the way an office actually types one: a tracked serif caps heading,
    a bracketed form line, a double rule, the Odia title, a numbered line with a blank, entries as
    'label : value' with a dotted leader, ruled blank lines below, a rubber stamp pressed across
    them and a 'By order' rule. Generic - no emblem, no department, no URL.
    The row that matters is not a coloured pill: it is underlined in red ink, the way a clerk marks
    the line he wants you to look at."""
    h = 950; m = 54
    im = paper(w, h); d = ImageDraw.Draw(im)
    ctext(d, w / 2, 52, sub, F(SER_B, 30), DOCINK, track=3.0)
    ctext(d, w / 2, 98, "( Form II  ·  Khatiyan )", F(SER_I, 19), DOCSUB)
    d.line([(m, 136), (w - m, 136)], fill=(60, 50, 38), width=3)
    d.line([(m, 143), (w - m, 143)], fill=(60, 50, 38), width=1)
    codia(d, w / 2, 160, title, 40, DOCINK)
    ctext(d, w / 2, 220, "Khatiyan  No. _____ / 2026", F(SER_R, 21), DOCINK)
    y = 272; lx, cx_ = 72, 310
    for i, (od, en, val) in enumerate(rows):
        draw_runs(d, lx, y, od, 26, DOCINK)
        d.text((cx_, y + 2), ":", font=F(SER_R, 24), fill=DOCINK)
        vx = cx_ + 28
        for dx in range(vx, w - m - 6, 9):
            d.line([(dx, y + 30), (dx + 3, y + 30)], fill=(196, 184, 160), width=1)
        if val and hi == i and blur_val:
            tile = Image.new("RGBA", (int(w * 0.40), rowh), (0, 0, 0, 0))
            td = ImageDraw.Draw(tile)
            for ox, oy in ((0, 0), (1, 1)): draw_runs(td, 2 + ox, 2 + oy, val, 26, (44, 36, 28))
            tile = tile.filter(ImageFilter.GaussianBlur(2.9))
            tile.putalpha(tile.split()[3].point(lambda v: min(255, int(v * 1.5))))
            im.alpha_composite(tile, (vx, int(y - 2)))
        elif val:
            draw_runs(d, vx, y, val, 26, DOCINK)
        else:
            d.text((vx, y + 4), "— — —", font=F(SER_R, 22), fill=(176, 164, 144))
        if hi == i:
            # a clerk's red pen: an underline under the entry and a bracket in the margin
            vw = max(140, measure(d, val, 26) if val else 140)
            d.line([(vx - 4, y + 38), (vx + vw + 16, y + 38)], fill=mark + (235,), width=3)
            d.line([(vx - 4, y + 42), (vx + vw + 10, y + 42)], fill=mark + (120,), width=2)
            d.line([(m - 16, y - 2), (m - 16, y + 44)], fill=mark + (210,), width=3)
            d.line([(m - 16, y - 2), (m - 6, y - 2)], fill=mark + (210,), width=3)
            d.line([(m - 16, y + 44), (m - 6, y + 44)], fill=mark + (210,), width=3)
        y += rowh
    ruled(d, 72, w - m, 706, 5)
    ctext(d, 0, 0, "", F(SER_R, 10), DOCINK)
    d.text((72, 858), "By order", font=F(SER_I, 22), fill=DOCINK)
    d.line([(72, 902), (300, 902)], fill=(176, 164, 144), width=2)
    if seal:
        sl = red_seal(seal[0], seal[1], 92, seal[2], rot=-11, seed=seed + 1)
        im.alpha_composite(sl, (int(w - m - sl.width + 18), int(760 - sl.height / 2)))
    return aged(fold(im), seed=seed, specks=18)

def chip(text, col=INK, bg=CREAM, px=26, pad=(26, 12)):
    tmp = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    tw = measure(tmp, text, px)
    w, h = int(tw + pad[0] * 2), int(px * 1.55 + pad[1] * 2)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], h // 2, fill=bg + (255,), outline=(188, 160, 104, 200), width=2)
    draw_runs(d, pad[0], pad[1], text, px, col)
    return im

def stamp(text, col=RED, px=44, w=440, h=120):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([3, 3, w - 4, h - 4], 10, outline=col + (235,), width=6)
    d.rounded_rectangle([14, 14, w - 15, h - 15], 6, outline=col + (120,), width=2)
    tw = measure(d, text, px)
    draw_runs(d, (w - tw) / 2, (h - px * 1.4) / 2, text, px, col)
    n = np.asarray(im).copy()
    sp = (np.random.default_rng(4).random(n.shape[:2]) > 0.13).astype(np.uint8)
    n[:, :, 3] = (n[:, :, 3] * sp)
    return Image.fromarray(n)

def seal_round(text, col=(124, 56, 38), r=70, px=21):
    """a round registry seal, pressed onto the deed. Generic wording, no emblem and no office name."""
    sz = r * 2 + 10
    im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c = sz / 2.0
    d.ellipse([c - r, c - r, c + r, c + r], outline=col + (255,), width=8)
    d.ellipse([c - r + 13, c - r + 13, c + r - 13, c + r - 13], outline=col + (205,), width=4)
    tw = measure(d, text, px)
    draw_runs(d, c - tw / 2, c - px * 0.92, text, px, col)
    d.line([(c - r + 24, c + px * 0.46), (c + r - 24, c + px * 0.46)], fill=col + (175,), width=2)
    d.text((c - 26, c + px * 0.62), "— — —", font=F(LAT_R, 15), fill=col + (150,))
    n = np.asarray(im).copy()
    sp = (np.random.default_rng(9).random(n.shape[:2]) > 0.11).astype(np.uint8)
    n[:, :, 3] = n[:, :, 3] * sp
    return Image.fromarray(n)

def phone(screen_rows, hi=None, chip_txt=None, chip_col=None, w=330):
    h = int(w * 2.03)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 30, fill=(26, 24, 23, 255), outline=(78, 70, 62, 255), width=3)
    d.rounded_rectangle([10, 14, w - 11, h - 15], 22, fill=(246, 243, 236, 255))
    d.rounded_rectangle([10, 14, w - 11, 74], 22, fill=(60, 52, 44, 255))
    d.rectangle([10, 56, w - 11, 74], fill=(60, 52, 44, 255))
    tw = measure(d, "ଭୂମି ତଥ୍ୟ", 22)
    draw_runs(d, (w - tw) / 2, 28, "ଭୂମି ତଥ୍ୟ", 22, CREAM)
    y = 96
    for i, r in enumerate(screen_rows):
        if hi == i:
            d.rounded_rectangle([22, y - 6, w - 23, y + 44], 7, fill=(250, 243, 214, 255),
                                outline=(188, 160, 104, 255), width=2)
        draw_runs(d, 36, y, r, 20, INK if hi != i else (104, 74, 20))
        y += 56
    if chip_txt:
        c = chip(chip_txt, col=(60, 48, 30), bg=chip_col or (250, 232, 184), px=18, pad=(16, 8))
        im.alpha_composite(c, (int((w - c.width) / 2), y + 6))
    return im

def folder(label, sub, w=420, h=300, seal=None):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 26, w - 1, h - 1], 10, fill=(206, 176, 126, 255), outline=(150, 120, 76, 255), width=2)
    d.rounded_rectangle([18, 0, 190, 54], 8, fill=(216, 188, 140, 255), outline=(150, 120, 76, 255), width=2)
    d.rounded_rectangle([26, 52, w - 27, h - 26], 6, fill=PAPER + (255,), outline=(198, 182, 156, 255), width=2)
    tw = measure(d, label, 30)
    draw_runs(d, (w - tw) / 2, 86, label, 30, INK)
    fe = F(LAT_R, 16); tw2 = d.textlength(sub, font=fe)
    d.text(((w - tw2) / 2, 134), sub, font=fe, fill=INK2)
    d.line([(70, 172), (w - 70, 172)], fill=(206, 192, 166), width=2)
    for i in range(3):
        d.line([(70, 196 + i * 22), (w - 70 - i * 46, 196 + i * 22)], fill=(214, 202, 180), width=4)
    if seal:
        d.ellipse([w - 128, h - 128, w - 42, h - 42], outline=seal + (230,), width=5)
        d.ellipse([w - 118, h - 118, w - 52, h - 52], outline=seal + (120,), width=2)
    return im

def endcard(a):
    im = Image.new("RGBA", (780, 560), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 779, 559], 26, fill=(246, 241, 229, 250), outline=(205, 193, 170, 255), width=2)
    d.ellipse([310, 54, 470, 214], outline=(186, 152, 86, 255), width=5)
    d.ellipse([322, 66, 458, 202], fill=(236, 226, 203, 255))
    # a stylised Odisha, not a traced map: a silhouette that reads at a glance and claims nothing
    sh = [(0.30, 0.06), (0.52, 0.02), (0.66, 0.12), (0.76, 0.10), (0.88, 0.24), (0.93, 0.42),
          (0.87, 0.58), (0.74, 0.74), (0.58, 0.88), (0.42, 0.95), (0.28, 0.87), (0.18, 0.70),
          (0.09, 0.54), (0.06, 0.34), (0.15, 0.17)]
    d.polygon([(322 + 136 * x, 66 + 136 * y) for x, y in sh], fill=(118, 86, 44, 255))
    f1 = F(SER_B, 72); tw = d.textlength("PropertyKatha", font=f1)
    d.text(((780 - tw) / 2, 248), "PropertyKatha", font=f1, fill=(52, 40, 28))
    fe = F(LAT_R, 20); sp = 5
    s = "ODISHA PROPERTY, EXPLAINED"
    tw2 = sum(d.textlength(c, font=fe) + sp for c in s) - sp
    x = (780 - tw2) / 2
    for c in s: d.text((x, 346), c, font=fe, fill=INK2); x += d.textlength(c, font=fe) + sp
    d.rounded_rectangle([282, 404, 498, 468], 32, fill=(74, 56, 36, 255))
    f2 = F(LAT_B, 26); tw3 = d.textlength("FOLLOW", font=f2)
    d.text(((780 - tw3) / 2, 424), "FOLLOW", font=f2, fill=CREAM)
    return im

# ------------------------------------------------------------------ the timeline
CAPS = [
 (0.11, 1.95, "ରାମ ବାବୁ {ଜମି କିଣିଲେ}", "RAM BABU BOUGHT LAND"),
 (2.03, 3.20, "{Registry} ବି କଲେ", "HE DID THE REGISTRY TOO"),
 (3.34, 6.15, "ହେଲେ {Bank} Loan ଦେବାକୁ ମନା କରିଦେଲା", "BUT THE BANK REFUSED THE LOAN"),
 (6.33, 9.40, "କାରଣ ପଟ୍ଟାରେ ଏବେ ବି {ପୁରୁଣା ମାଲିକଙ୍କ ନାଁ}", "THE PATTA STILL CARRIES THE OLD OWNER'S NAME"),
 (9.64, 14.35, "ରାମ ବାବୁ ଭାବୁଥିଲେ — {Registry} ସରିଲା ମାନେ ପଟ୍ଟାରେ ବି ନାଁ ବଦଳିଗଲା", "HE THOUGHT REGISTRY CHANGED THE PATTA TOO"),
 (14.53, 16.00, "{ହେଲେ ସେମିତି ହୁଏ ନାହିଁ}", "BUT IT DOES NOT WORK THAT WAY"),
 (16.14, 18.00, "{Registry} ତ କେବଳ ଆରମ୍ଭ", "REGISTRY IS ONLY THE BEGINNING"),
 (18.02, 22.25, "ତା ପରେ Sub-Registrar Office ତହସିଲକୁ {Form 3} ପଠାଏ", "THE SUB-REGISTRAR SENDS FORM 3 TO THE TAHASIL"),
 (22.37, 26.30, "ସେଠି {Mutation Case} ଖୋଲେ — ପଟ୍ଟାରେ ନାଁ ବଦଳିବାର Case", "A MUTATION CASE OPENS THERE"),
 (26.39, 29.30, "କିନ୍ତୁ Case ଖୋଲିବା ମାନେ {ନାଁ ବଦଳିଯିବା ନୁହେଁ}", "AN OPEN CASE IS NOT A CHANGED NAME"),
 (29.42, 32.05, "କାଗଜରେ ଭୁଲ୍ ବା କାହାର {ଆପତ୍ତି} ଥିଲେ", "IF A PAPER IS WRONG, OR SOMEONE OBJECTS"),
 (32.13, 35.20, "Case {ମାସ ମାସ ଅଟକିପାରେ} — ଖାରଜ ମଧ୍ୟ ହୋଇପାରେ", "IT CAN STALL FOR MONTHS, OR BE REJECTED"),
 (35.38, 38.90, "ଆଉ ପଟ୍ଟାରେ ନାଁ ନ ଥିଲେ {ଜମି ବିକିବା ବେଳେ ବି ଅସୁବିଧା}", "WITHOUT YOUR NAME, SELLING IS HARD TOO"),
 (39.02, 40.45, "ତେଣୁ {Registry ପରେ} —", "SO, AFTER THE REGISTRY"),
 (40.61, 45.45, "{ପ୍ରଥମ} — Bhulekh ରେ Mutation Case Status ଖୋଲି ନିଜ Case ଦେଖନ୍ତୁ", "FIRST — CHECK YOUR OWN CASE ON BHULEKH"),
 (45.63, 50.90, "{ଦ୍ୱିତୀୟ} — Case ଅଟକିଥିଲେ Deed ର କପି ନେଇ Tahasil ରେ କାରଣ ପଚାରନ୍ତୁ", "SECOND — TAKE THE DEED COPY AND ASK THE TAHASIL WHY"),
 (50.98, 55.20, "{ତୃତୀୟ} — Case ସରିଲେ ନୂଆ ପଟ୍ଟାରେ ନିଜ ନାଁ ନିଶ୍ଚିତ କରନ୍ତୁ", "THIRD — CONFIRM YOUR NAME ON THE NEW PATTA"),
 (55.34, 59.15, "{Loan ବେଳେ ନୁହେଁ} — Registry ପରେ ହିଁ ପଟ୍ଟା ଯାଞ୍ଚ କରନ୍ତୁ", "CHECK THE PATTA AFTER REGISTRY, NOT AT LOAN TIME"),
 (59.36, 62.20, "ଏହି Reel ଟି ଭବିଷ୍ୟତ ପାଇଁ {Save} କରି ରଖନ୍ତୁ", "SAVE THIS REEL FOR LATER"),
 (62.32, 65.96, "Property ର ଜରୁରୀ ତଥ୍ୟ ପାଇଁ {Follow} କରନ୍ତୁ", "FOLLOW FOR MORE ON ODISHA PROPERTY"),
]
PATTA_ROWS = [("ଜିଲ୍ଲା", "DISTRICT", ""), ("ତହସିଲ", "TAHASIL", ""), ("ମୌଜା", "MOUZA", ""),
              ("ଖାତିଆନ ନଂ", "KHATA NO", ""), ("ପ୍ଲଟ ନଂ", "PLOT NO", ""),
              ("ମାଲିକଙ୍କ ନାଁ", "NAME OF OWNER", "ପୁରୁଣା ମାଲିକ"), ("ରକବା", "AREA", "")]
NEW_ROWS   = [("ଜିଲ୍ଲା", "DISTRICT", ""), ("ତହସିଲ", "TAHASIL", ""), ("ମୌଜା", "MOUZA", ""),
              ("ଖାତିଆନ ନଂ", "KHATA NO", ""), ("ପ୍ଲଟ ନଂ", "PLOT NO", ""),
              ("ମାଲିକଙ୍କ ନାଁ", "NAME OF OWNER", "ରାମ ବାବୁ"), ("ରକବା", "AREA", "")]
MENU = ["ଖାତିଆନ ଖୋଜନ୍ତୁ", "ପ୍ଲଟ ବିବରଣୀ", "Mutation Case Status", "ନକ୍ସା ଦେଖନ୍ତୁ"]
STATUS = ["Case No.  MUT/—/—", "ଦାଖଲ ତାରିଖ", "ବର୍ତ୍ତମାନ ସ୍ଥିତି"]

def A(pts, k, dx=0, dy=0, fb=(0.5, 0.5)):
    p = pts.get(k, fb)
    return p[0] * W + dx, p[1] * H + dy

def ov(im, t, pts):
    global GQ
    GQ = perspec(pts)
    d = ImageDraw.Draw(im)
    # --- the sale deed, flat on the plot
    a = pulse(1.90, 2.16, 3.25, 3.58, t) + pulse(11.30, 11.62, 16.00, 16.40, t)
    if a > 0.01:
        dp = paper(520, 650); dd = ImageDraw.Draw(dp)
        ctext(dd, 260, 46, "SALE DEED", F(SER_B, 30), DOCINK, track=4.0)
        ctext(dd, 260, 92, "( Registered )", F(SER_I, 19), DOCSUB)
        dd.line([(44, 128), (476, 128)], fill=(60, 50, 38), width=3)
        dd.line([(44, 135), (476, 135)], fill=(60, 50, 38), width=1)
        codia(dd, 260, 152, "ବିକ୍ରୟ ଦଲିଲ", 38, DOCINK)
        ctext(dd, 260, 210, "Deed  No. _____ / 2026", F(SER_R, 20), DOCINK)
        dd.rectangle([46, 254, 134, 340], outline=(150, 120, 74), width=2)
        for i in range(5): dd.line([(56, 268 + i * 15), (124, 268 + i * 15)], fill=(203, 184, 150), width=3)
        ctext(dd, 90, 346, "STAMP", F(SER_R, 13), DOCSUB, track=1.5)
        for i, lb in enumerate(("ବିକ୍ରେତା", "କ୍ରେତା", "ମୌଜା", "ପ୍ଲଟ ନଂ")):
            yy = 256 + i * 46
            draw_runs(dd, 158, yy, lb, 23, DOCINK)
            dd.text((300, yy + 1), ":", font=F(SER_R, 21), fill=DOCINK)
            dd.text((324, yy + 4), "— — —", font=F(SER_R, 20), fill=(176, 164, 144))
        ruled(dd, 46, 476, 456, 4, 30)
        dd.text((46, 580), "ହସ୍ତାକ୍ଷର", font=F(SER_I, 19), fill=DOCINK) if False else \
            draw_runs(dd, 46, 576, "ବିକ୍ରେତାଙ୍କ ହସ୍ତାକ୍ଷର", 19, DOCSUB)
        dd.line([(46, 614), (250, 614)], fill=(176, 164, 144), width=2)
        # the seal is pressed, not faded up: it drops in oversize and settles onto the paper
        sk = ss(2.36, 2.72, t) if t < 10.0 else 1.0
        if sk > 0.02:
            sl = red_seal("ରେଜିଷ୍ଟ୍ରି", "SUB-REGISTRAR", 82, SEALRED, rot=-13, seed=11)
            sc = 1.0 + 0.55 * (1.0 - sk) ** 2
            sl = sl.resize((int(sl.width * sc), int(sl.height * sc)), Image.LANCZOS)
            al = sl.split()[3].point(lambda v: int(v * min(1.0, sk * 1.7)))
            dp.alpha_composite(Image.merge("RGBA", sl.split()[:3] + (al,)),
                               (int(368 - sl.width / 2), int(520 - sl.height / 2)))
        dp = aged(fold(dp), seed=11, specks=16)
        # the man stands left of centre in both windows this paper is up, so it keeps to the right
        cx, cy = A(pts, "plot", 218, 24)
        _dx = min(max(cx, 740), 772); _dy = min(max(cy, 1040), 1180)
        dim_behind(im, t, _dx, _dy, dp.width * 1.04, dp.height, min(1.0, a) * 0.34)
        place(im, dp, _dx, _dy, min(1.0, a), rot=-3, face=0.91,
              lift=0.07 + 0.45 * (1 - min(1.0, a * 1.15)), seed=1)
    # --- the loan slip, refused
    a = pulse(3.62, 3.90, 5.86, 6.22, t)
    if a > 0.01:
        sp_ = paper(500, 620); sd = ImageDraw.Draw(sp_)
        ctext(sd, 250, 44, "LOAN APPLICATION", F(SER_B, 27), DOCINK, track=3.0)
        ctext(sd, 250, 86, "( Housing Loan )", F(SER_I, 18), DOCSUB)
        sd.line([(42, 120), (458, 120)], fill=(60, 50, 38), width=3)
        sd.line([(42, 127), (458, 127)], fill=(60, 50, 38), width=1)
        codia(sd, 250, 144, "ଋଣ ଆବେଦନ", 36, DOCINK)
        ctext(sd, 250, 200, "Application  No. _____ / 2026", F(SER_R, 19), DOCINK)
        for i, lb in enumerate(("ଆବେଦନକାରୀ", "ଜମି", "ରାଶି")):
            yy = 248 + i * 48
            draw_runs(sd, 56, yy, lb, 23, DOCINK)
            sd.text((248, yy + 1), ":", font=F(SER_R, 21), fill=DOCINK)
            sd.text((272, yy + 4), "— — —", font=F(SER_R, 20), fill=(176, 164, 144))
        ruled(sd, 56, 444, 412, 4, 30)
        draw_runs(sd, 56, 548, "ଶାଖା ପରିଚାଳକ", 19, DOCSUB)
        sd.line([(56, 586), (250, 586)], fill=(176, 164, 144), width=2)
        st = ss(4.32, 4.76, t)
        if st > 0.02:
            s_ = red_seal("ମନା", "LOAN DECLINED", 86, SEALRED, rot=-14, seed=12)
            sc = 1.0 + 0.55 * (1.0 - st) ** 2
            s_ = s_.resize((int(s_.width * sc), int(s_.height * sc)), Image.LANCZOS)
            al = s_.split()[3].point(lambda v: int(v * min(1.0, st * 1.7)))
            sp_.alpha_composite(Image.merge("RGBA", s_.split()[:3] + (al,)),
                                (int(336 - s_.width / 2), int(474 - s_.height / 2)))
        sp_ = aged(fold(sp_), seed=12, specks=14)
        bx, by = A(pts, "bank", 0, -168)
        _sx = min(max(bx, 744), 776); _sy = min(max(by, 1080), 1210)
        dim_behind(im, t, _sx, _sy, sp_.width * 1.04, sp_.height, a * 0.32)
        place(im, sp_, _sx, _sy, a, rot=-3, face=0.91,
              lift=0.07 + 0.45 * (1 - min(1.0, a * 1.15)), seed=2)
    # --- the patta
    def patta_at(cx, cy, a, rows, hi, col, scale=1.0, gold_ring=False):
        if a <= 0.01: return
        isnew = rows is NEW_ROWS
        doc = rows_doc("ଅଧିକାର ଅଭିଲେଖ", "RECORD OF RIGHTS", rows, hi, col,
                       blur_val=not isnew, seed=int(cx) % 97,
                       seal=(("ନୂଆ ନାଁ", "NAME UPDATED", SEALGRN) if isnew
                             else ("ପୁରୁଣା ନାଁ", "NAME NOT UPDATED", SEALRED)),
                       mark=(SEALGRN if isnew else SEALRED))
        if scale != 1.0:
            doc = doc.resize((int(doc.width * scale), int(doc.height * scale)), Image.LANCZOS)
        dim_behind(im, t, cx, cy, doc.width * 1.04, doc.height * 1.00,
                   a * (0.42 if scale >= 0.95 else 0.24))
        place(im, doc, cx, cy, a, face=0.93, lift=0.10 + 0.45 * (1 - min(1.0, a * 1.15)),
              seed=int(cx) % 31)
    a = pulse(6.40, 6.68, 9.10, 9.60, t)
    patta_at(540, 1104, a, PATTA_ROWS, 5, (250, 230, 224), 1.08)
    a = pulse(12.60, 12.88, 16.00, 16.40, t)
    patta_at(740, 1036, a, PATTA_ROWS, 5, (250, 230, 224), 0.78)
    a = pulse(24.00, 24.32, 26.20, 26.70, t)
    patta_at(716, 1300, a, PATTA_ROWS, 5, (250, 243, 214), 0.84)
    # the hero window: the owner's 790 px cutout owns the lower-left, so the patta goes upper-right
    a = pulse(35.30, 35.62, 38.60, 39.00, t)
    patta_at(766, 880, a, PATTA_ROWS, 5, (250, 230, 224), 0.70)
    a = pulse(52.60, 52.92, 55.10, 55.60, t)
    patta_at(540, 1090, a, NEW_ROWS, 5, (226, 244, 228), 1.08)
    a = pulse(56.50, 56.82, 59.00, 59.50, t)
    patta_at(818, 1046, a, NEW_ROWS, 5, (226, 244, 228), 0.54)
    # --- the deed and the patta side by side at the payoff, with the bridge closing
    a = pulse(56.50, 56.82, 59.00, 59.50, t)
    if a > 0.01:
        dp = paper(230, 160, 8); dd = ImageDraw.Draw(dp)
        draw_runs(dd, 20, 18, "ଦଲିଲ", 26, INK)
        dd.text((20, 54), "DEED", font=F(LAT_R, 13), fill=INK2)
        dd.ellipse([150, 86, 212, 140], outline=(120, 58, 40, 220), width=4)
        place(im, dp, 520, 1058, a, rot=-5, face=0.79, lift=0.07, seed=9)
        k = ss(57.40, 58.40, t)
        if k > 0.02:
            d.line([(642, 1046), (642 + 86 * k, 1046)], fill=GOLD + (int(230 * a),), width=7)
    # --- Form 3 flying from the sub-registrar to the tahasil
    k = ss(19.70, 21.55, t)
    a = pulse(19.50, 19.92, 21.70, 22.20, t)
    if a > 0.01:
        rx, ry = A(pts, "regd", 0, 46); tx, ty = A(pts, "tahd", 0, 46)
        cx = rx + (tx - rx) * k; cy = max(ry + (ty - ry) * k - 112 * math.sin(math.pi * k), 646)
        fp = paper(250, 178, 7); fd = ImageDraw.Draw(fp)
        fd.text((22, 18), "FORM", font=F(LAT_B, 30), fill=INK)
        fd.text((118, 8), "3", font=F(LAT_B, 42), fill=(150, 112, 44))
        fd.line([(22, 66), (228, 66)], fill=(184, 156, 100), width=2)
        draw_runs(fd, 22, 74, "ସବ୍-ରେଜିଷ୍ଟ୍ରାର", 15, INK2)
        draw_runs(fd, 22, 96, "ତହସିଲଦାରଙ୍କୁ", 15, INK2)
        fd.rectangle([150, 74, 228, 120], outline=(206, 192, 166), width=2)
        fd.text((158, 92), "— —", font=F(LAT_R, 14), fill=(182, 170, 152))
        for i in range(2): fd.line([(22, 132 + i * 18), (196 - i * 38, 132 + i * 18)], fill=(216, 204, 182), width=4)
        fp = aged(fold(fp, 1), seed=4, specks=8)
        place(im, fp, cx, cy, a, rot=-18 + 36 * k, face=0.80, lift=0.85, seed=4)
    # --- the mutation case folder on the tahasil step
    a = pulse(22.30, 22.95, 35.10, 35.50, t)
    if a > 0.01:
        seal = GREEN if t > 51.6 else None
        fo = folder("ମ୍ୟୁଟେସନ Case", "CASE OPENED", seal=seal)
        fx = min(max(A(pts, "tah", -300, 230)[0], 250), 430)
        fy = min(max(A(pts, "tah", -300, 230)[1], 840), 1050)
        place(im, fo, fx, fy, a, rot=-3, face=0.86, lift=0.06, seed=3)
        # an error page and an objection slip drop onto it
        e = pulse(29.40, 30.10, 33.90, 34.30, t)
        if e > 0.01:
            ep = paper(190, 140, 6); ed = ImageDraw.Draw(ep)
            for i in range(4): ed.line([(18, 30 + i * 22), (160 - i * 20, 30 + i * 22)], fill=(214, 202, 180), width=4)
            ed.ellipse([96, 44, 168, 96], outline=RED + (235,), width=5)
            place(im, ep, fx - 30, fy + 185, e, rot=-14, face=0.81, lift=0.08, seed=8)
        o = pulse(30.40, 31.10, 33.90, 34.30, t)
        if o > 0.01:
            c = chip("ଆପତ୍ତି", (132, 40, 30), (250, 228, 222), 24)
            place(im, c, fx + 215, fy + 95, o, rot=8, flat=True)
        s = ss(34.05, 34.45, t) * (1 - ss(35.00, 35.40, t))
        if s > 0.01:
            st_ = stamp("ଖାରଜ", RED, 46, 330, 112)
            place(im, st_, fx + 20, fy + 10, s, rot=-9, shadow=False, flat=True)
    # --- the sale board's face, pushed back out of the soil
    a = pulse(37.00, 37.60, 38.45, 38.90, t)
    if a > 0.01:
        sg = paper(236, 150, 8); sd = ImageDraw.Draw(sg)
        tw = measure(sd, "ବିକ୍ରୟ ପାଇଁ", 28)
        draw_runs(sd, (236 - tw) / 2, 30, "ବିକ୍ରୟ ପାଇଁ", 28, INK)
        sd.text((74, 78), "FOR SALE", font=F(LAT_R, 15), fill=INK2)
        k = ss(37.55, 38.15, t)
        if k > 0.02:
            sd.line([(18, 128 - 0), (18 + 200 * k, 28)], fill=RED + (int(235 * k),), width=9)
        sx, sy = A(pts, "sale", 0, -46)
        place(im, sg, min(max(sx, 560), 940), min(max(sy, 1180), 1560), a, rot=-4, face=0.80, lift=0.05, seed=7)

    # --- the months running past while nothing moves
    a = pulse(32.10, 32.70, 33.80, 34.20, t)
    if a > 0.01:
        k = ss(32.10, 33.80, t)
        strip = Image.new("RGBA", (980, 92), (0, 0, 0, 0)); sd = ImageDraw.Draw(strip)
        names = ["ଜାନୁଆରୀ", "ଫେବୃଆରୀ", "ମାର୍ଚ୍ଚ", "ଅପ୍ରେଲ", "ମଇ", "ଜୁନ", "ଜୁଲାଇ", "ଅଗଷ୍ଟ"]
        off = int(k * 560)
        for i, nm in enumerate(names):
            x = 40 + i * 150 - off
            if -140 < x < 980:
                al = int(235 * (1 - abs(x + 60 - 490) / 560.0))
                if al > 6:
                    sd.rounded_rectangle([x, 20, x + 128, 76], 10, fill=(32, 24, 18, max(0, al - 90)),
                                         outline=GOLD + (al,), width=2)
                    tw = measure(sd, nm, 22)
                    draw_runs(sd, x + 64 - tw / 2, 32, nm, 22, GOLD)
        place(im, strip, 540, 700, a, shadow=False, flat=True)
    # --- the three gold numerals on the slabs
    for i, (ta, tb, num) in enumerate(((40.55, 45.50, "୧"), (45.58, 50.95, "୨"), (50.92, 52.60, "୩"))):
        a = pulse(ta, ta + 0.45, tb - 0.30, tb + 0.15, t)
        if a > 0.01:
            cx, cy = A(pts, "s%d" % (2 - i), 0, 0)
            c = chip(num, (84, 60, 20), (250, 243, 214), 58, (40, 16))
            place(im, c, cx, cy, a, flat=True)
    # --- the phone on the first slab
    a = pulse(41.25, 41.95, 45.40, 45.80, t) + pulse(46.55, 47.10, 47.90, 48.30, t)
    if a > 0.01:
        if t < 46.0:
            hi = 2 if t > 42.3 else None
            rows = MENU if t < 44.1 else STATUS
            ph = phone(rows, hi=(2 if rows is MENU and hi is not None else None),
                       chip_txt=("ଚାଲିଛି" if rows is STATUS else None),
                       chip_col=(250, 243, 214))
        else:
            ph = phone(STATUS, chip_txt="ଅଟକିଛି", chip_col=(250, 226, 178))
        cx, cy = A(pts, "s0", 150, -250)
        place(im, ph, min(max(cx, 380), 820), min(max(cy, 860), 1200), min(1.0, a), face=0.93, lift=0.5, seed=5)
    # --- the deed copy travelling to the tahasil counter
    a = pulse(47.90, 48.40, 50.70, 51.10, t)
    if a > 0.01:
        k = ss(48.30, 50.40, t)
        sx, sy = A(pts, "s1", -120, -60); tx, ty = A(pts, "tah", -195, 120)
        cx = sx + (tx - sx) * k; cy = sy + (ty - sy) * k - 120 * math.sin(math.pi * k)
        # it lands beside the clerk, never on him: his cut-out window starts at x 736
        cx = min(max(cx, 300), 536)
        dp = paper(244, 174, 6); dd = ImageDraw.Draw(dp)
        draw_runs(dd, 20, 16, "ଦଲିଲ କପି", 26, INK)
        dd.text((20, 54), "CERTIFIED COPY OF DEED", font=F(LAT_R, 12), fill=INK2)
        dd.line([(20, 76), (224, 76)], fill=(184, 156, 100), width=2)
        for i in range(3): dd.line([(20, 90 + i * 18), (176 - i * 36, 90 + i * 18)], fill=(216, 204, 182), width=4)
        dd.ellipse([164, 110, 226, 160], outline=(130, 110, 76), width=3)
        dp = aged(fold(dp, 1), seed=6, specks=8)
        place(im, dp, cx, cy, a, rot=-10 + 20 * k, face=0.80, lift=0.80, seed=6)
    # --- save mark pressed into the land
    a = pulse(59.30, 59.95, 62.00, 62.45, t)
    if a > 0.01:
        c = chip("Save", (84, 60, 20), (250, 243, 214), 48, (78, 22))
        _cd = ImageDraw.Draw(c); _by = c.height // 2 - 25
        _cd.polygon([(28, _by), (58, _by), (58, _by + 50), (43, _by + 35), (28, _by + 50)],
                    fill=(196, 150, 60, 255))
        cx, cy = A(pts, "plot", 0, 60)
        place(im, c, cx, min(cy, 1200), a, flat=True)
    # --- end card
    a = ss(62.30, 63.10, t)
    if a > 0.01:
        place(im, endcard(a), 540, 980, a, flat=True)
    # --- "the reason is-": the land dims for a breath and one shaft of light keeps the plot
    dk = pulse(6.02, 6.38, 6.68, 7.18, t)
    if dk > 0.01:
        cx, cy = A(pts, "plot", 0, 0)
        g = Image.new("L", (W, H), int(104 * dk)); gd = ImageDraw.Draw(g)
        for rr, vv in ((580, 92), (450, 58), (320, 26), (195, 0)):
            v = int(vv * dk)
            gd.ellipse([cx - rr * 1.12, cy - rr, cx + rr * 1.12, cy + rr], fill=v)
        g = g.filter(ImageFilter.GaussianBlur(110))
        im.alpha_composite(Image.merge("RGBA", (Image.new("L", (W, H), 9),) * 3 + (g,)))

    # --- captions last, so nothing is ever drawn over a line
    for (t0, t1, od, en) in CAPS:
        if t0 - 0.4 <= t <= t1 + 0.4: caption(im, d, t, od, en, t0, t1)

# Each window's planned cutout, in the pixels of the delivered 1080x1920 frame. The sizes come from
# the owner's own published cut (mid-ground 350-610 px, hero 790 px) - not from where a 1.7 m person
# would actually project, which is about 90 px from this camera.
FIGPLAN = {"A": (0.40, 5.95, 430), "B": (9.70, 15.80, 470), "D": (47.90, 51.00, 340), "E": (56.40, 59.20, 400)}
HERO = (35.00, 39.00, 16, 1118, 500, 1913)

FIGWIN = ((0.30, 6.10), (9.60, 15.95), (34.90, 39.10), (47.80, 51.15), (56.30, 59.35))
def fig_on(t):
    """true while the owner has a cut-out person on screen. Nothing of ours may darken the land
    then: his cutout would stay bright over a dimmed field and read as pasted on."""
    return any(a <= t <= b for a, b in FIGWIN)

def dim_behind(im, t, cx, cy, w_, h_, a):
    if fig_on(t): return
    """the land goes down a stop behind a full document, so the sheet reads as a lit object in the
    scene instead of a graphic pasted over it"""
    if a <= 0.01: return
    g = Image.new("L", (W, H), 0); gd = ImageDraw.Draw(g)
    for k, v in ((1.95, 0.20), (1.50, 0.46), (1.12, 0.86)):
        gd.ellipse([cx - w_ * k / 2, cy - h_ * k / 2, cx + w_ * k / 2, cy + h_ * k / 2],
                   fill=int(148 * v * a))
    im.alpha_composite(Image.merge("RGBA", (Image.new("L", (W, H), 11),) * 3 +
                                   (g.filter(ImageFilter.GaussianBlur(78)),)))

def pools(im, t, pts):
    """a soft contact pool under each pasted figure, sized to the cutout rather than to a 1.7 m man,
    so his people sit on the soil instead of hovering over it"""
    for k, (t0, t1, hpx) in FIGPLAN.items():
        a = pulse(t0, t0 + 0.55, t1 - 0.45, t1, t)
        f = pts.get("f_" + k)
        if a <= 0.01 or not f: continue
        fx, fy = f[0] * W, f[1] * H
        wpx = hpx * 0.42
        pw, ph = int(wpx * 1.30), int(wpx * 0.46)
        pad = int(wpx * 0.55)
        pool = Image.new("L", (pw + pad * 2, ph + pad * 2), 0)
        pd = ImageDraw.Draw(pool)
        pd.ellipse([pad, pad, pad + pw, pad + ph], fill=145)
        pool = pool.filter(ImageFilter.GaussianBlur(wpx * 0.26))
        lay = Image.merge("RGBA", (Image.new("L", pool.size, 16), Image.new("L", pool.size, 11),
                                   Image.new("L", pool.size, 8), pool.point(lambda v: int(v * a))))
        # the sun sits behind camera-left, so the pool sits a little to the lower right of the feet
        im.alpha_composite(lay, (int(fx - pool.width / 2 + wpx * 0.16), int(fy - pool.height / 2 + wpx * 0.10)))

TAG = {"A": "A", "B": "B", "D": "D", "E": "E"}
HEROW = (35.0, 39.0)
def box_for(k, pts):
    t0, t1, hpx = FIGPLAN[k]
    f = pts.get("f_" + k)
    if not f: return None
    fx, fy = f[0] * W, f[1] * H
    wpx = hpx * 0.42
    return (int(fx - wpx / 2), int(fy - hpx), int(fx + wpx / 2), int(fy), int(fx), int(fy), hpx)

NAMES = {"A": "PERSON 1  -  Ram Babu, looking at his land",
         "B": "PERSON 2  -  Ram Babu, holding the papers",
         "D": "PERSON 4  -  a clerk at the tahasil counter",
         "E": "PERSON 5  -  a surveyor, squatting on the plot"}

def marks(im, t, pts):
    """the paste guide: one gold box per person, a dot where the feet go, and the seconds to use.
    Plain words only - this sheet is read by a person, not by the code."""
    d = ImageDraw.Draw(im, "RGBA")
    G = (255, 206, 84, 255)
    for k in TAG:
        t0, t1, hpx = FIGPLAN[k]
        if not (t0 <= t <= t1): continue
        b_ = box_for(k, pts)
        if not b_: continue
        x0, y0, x1, y1, fx, fy, hp = b_
        d.rectangle([x0, y0, x1, y1], outline=G, width=3)
        d.ellipse([fx - 8, fy - 8, fx + 8, fy + 8], fill=G)
        d.text((max(8, x0), max(6, y0 - 60)), NAMES[k], font=F(LAT_B, 22), fill=G)
        d.text((max(8, x0), max(6, y0 - 60) + 28),
               "paste  %.1fs - %.1fs    size  %d x %d px    feet on the dot" % (t0, t1, x1 - x0, hp),
               font=F(LAT_R, 20), fill=G)
    if HERO[0] <= t <= HERO[1]:
        R = (255, 138, 104, 255)
        d.rectangle([HERO[2], HERO[3], HERO[4], HERO[5]], outline=R, width=4)
        d.text((HERO[2] + 10, HERO[3] - 62), "PERSON 3  -  Ram Babu, close to camera", font=F(LAT_B, 22), fill=R)
        d.text((HERO[2] + 10, HERO[3] - 34),
               "paste  35.0s - 39.0s    size  484 x 795 px    legs run off the bottom of the frame",
               font=F(LAT_R, 20), fill=R)

if __name__ == "__main__":
    src, dst = sys.argv[1], sys.argv[2]; os.makedirs(dst, exist_ok=True)
    MARK = os.environ.get("MARK", "0") == "1"
    for p in sorted(glob.glob(os.path.join(src, "f_*.png"))):
        n = int(os.path.basename(p)[2:7]); t = n / 30.0
        jp = p[:-4] + ".json"
        pts = json.load(open(jp)) if os.path.exists(jp) else {}
        im = Image.open(p).convert("RGB")
        if im.size != (W, H): im = im.resize((W, H), Image.LANCZOS)
        im = im.convert("RGBA")
        ov(im, t, pts)
        pools(im, t, pts)
        if MARK: marks(im, t, pts)
        im.convert("RGB").save(os.path.join(dst, os.path.basename(p)))
    print("overlaid", dst)
