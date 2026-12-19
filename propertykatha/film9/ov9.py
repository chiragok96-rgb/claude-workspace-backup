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
        sc = (max(wa, wb) + (92 if len(b_[0][0]) <= 2 else 0), abs(wa - wb))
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
        t = t.rotate(90 - math.degrees(ang), Image.BICUBIC)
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
NODIM = False                               # check9 sets this: skip the full-frame darkening passes
BASE = None                                 # the land as it was before this frame's overlay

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

def sheet(art, bow=0.015, light=0.19, grain=0.040, seed=0, bounce=0.55):
    """a flat page becomes a real sheet: a gentle bow across its width, light falling across it,
    a vertical fall-off, paper grain, and - the piece that was missing - warm light bouncing up off
    the red laterite the sheet is lying on. A sheet with no bounce from the ground under it always
    reads as pasted on, however good its shadow is."""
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
    if bounce > 0.001:
        # the soil throws warm light back up into the lower part of the sheet
        u = (np.linspace(0.0, 1.0, H_, dtype=np.float32) ** 2.2)[:, None, None] * bounce
        warm = np.array([1.075, 0.972, 0.892], np.float32)[None, None, :]
        n[:, :, :3] = np.clip(n[:, :, :3] * ((1.0 - u) + warm * u), 0, 255)
    return Image.fromarray(n.astype(np.uint8))

def _scene_light(im, q):
    """Sample the land the sheet is about to cover, and return how its brightness varies about its
    own mean. The sheet is then multiplied by that, so the same sun, the same palm shadow and the
    same exposure fall across the paper as across everything else in the shot. A sheet that keeps
    its own even studio light never belongs to the frame, however good its cast shadow is - this is
    the single thing that was still making these read as pasted on."""
    x0 = int(max(0, min(p[0] for p in q))); x1 = int(min(W, max(p[0] for p in q)))
    y0 = int(max(0, min(p[1] for p in q))); y1 = int(min(H, max(p[1] for p in q)))
    if x1 - x0 < 24 or y1 - y0 < 24: return None
    src = BASE if BASE is not None else im
    a_ = np.asarray(src.crop((x0, y0, x1, y1)).convert("L").resize((22, 22), Image.BOX)
                    .filter(ImageFilter.GaussianBlur(0.9))).astype(np.float32)
    m = float(a_.mean())
    if m < 4.0: return None
    return a_ / m, (x0, y0, x1 - x0, y1 - y0)

def _place3d(im, art, cx, cy, a, yaw, face, lift, seed, bow=0.015, grain=0.040, bounce=0.55):
    art = sheet(art, bow=bow, grain=grain, seed=seed, bounce=bounce)
    q = sheet_quad(cx, cy, art.width, art.height / art.width, yaw, face)
    if q is None: return False
    if min(p[0] for p in q) < -900 or max(p[0] for p in q) > W + 900: return False
    try:
        co = find_coeffs(q, [(0, 0), (art.width, 0), (art.width, art.height), (0, art.height)])
    except np.linalg.LinAlgError:
        return False
    wp = art.transform((W, H), Image.PERSPECTIVE, co, Image.BICUBIC)
    lf = _scene_light(im, q)
    if lf is not None:
        rel, (bx, by, bw, bh) = lf
        fa = np.asarray(Image.fromarray(np.clip(rel * 96.0, 0, 255).astype(np.uint8))
                        .resize((bw, bh), Image.BICUBIC)).astype(np.float32) / 96.0
        fa = np.clip(fa * 0.66 + 0.34, 0.85, 1.13)[:, :, None]
        rg = np.asarray(wp.crop((bx, by, bx + bw, by + bh))).astype(np.float32)
        rg[:, :, :3] = np.clip(rg[:, :, :3] * fa, 0, 255)
        wp.paste(Image.fromarray(rg.astype(np.uint8)), (bx, by))
    al = wp.split()[3]
    off = (int(9 + 40 * lift), int(16 + 62 * lift))
    sh = al.filter(ImageFilter.GaussianBlur(6 + 22 * lift)).point(lambda v: int(v * 0.44 * a))
    lay = Image.new("L", (W, H), 0); lay.paste(sh, off)
    im.alpha_composite(Image.merge("RGBA", (Image.new("L", (W, H), 7),) * 3 + (lay,)))
    # contact shadow: tight, dark, barely offset, and only while the sheet is near the ground
    con = max(0.0, 1.0 - lift * 1.6)
    if con > 0.02:
        cs = al.filter(ImageFilter.GaussianBlur(3.4)).point(lambda v: int(v * 0.62 * a * con))
        cl_ = Image.new("L", (W, H), 0); cl_.paste(cs, (3, 6))
        im.alpha_composite(Image.merge("RGBA", (Image.new("L", (W, H), 4),) * 3 + (cl_,)))
    im.alpha_composite(Image.merge("RGBA", wp.split()[:3] + (al.point(lambda v: int(v * a)),)))
    return True

def place(im, art, cx, cy, a=1.0, rot=0.0, shadow=True, flat=False, face=None, lift=0.14, seed=0,
          bow=0.015, grain=0.040, bounce=0.55):
    if a <= 0.005: return
    if not flat and GQ is not None:
        if face is None: face = 0.93 if art.width >= 520 else 0.82
        if _place3d(im, art, cx, cy, a, -math.radians(rot), face, lift, seed, bow, grain, bounce):
            return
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

PENBLUE = (32, 50, 116)

def mix(c1, c2, k):
    """blend two opaque colours. Faint marks on a sheet are made by blending toward the paper,
    never by lowering alpha: PIL writes alpha straight onto an opaque image and punches a hole."""
    return tuple(int(c1[i] + (c2[i] - c1[i]) * k) for i in range(3))

def rows_doc(title, sub, rows, hi=None, w=700, rowh=56, seed=0, seal=None, mark=SEALRED,
             strike=0.0, newname=None, newk=0.0, newstrike=0.0):
    """The record of rights set the way an office actually types one: a tracked serif caps heading,
    a bracketed form line, a double rule, the Odia title, a numbered line with a blank, entries as
    'label : value' with a dotted leader, ruled blank lines below, the faint round office impression,
    a rubber stamp and a 'By order' rule. Generic - no emblem, no department, no URL.
    The owner's name is never blurred. It is typed in clean ink and the row is marked the way a
    clerk marks a line: a red underline and a bracket in the margin.
    strike / newname / newk / newstrike act out a correction on that row - the old name struck
    through, the new one written in above it in blue, and that correction struck out in turn."""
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
        if val:
            draw_runs(d, vx, y, val, 26, DOCINK)
        else:
            d.text((vx, y + 4), "— — —", font=F(SER_R, 22), fill=(176, 164, 144))
        if hi == i:
            vw = max(140, measure(d, val, 26) if val else 140)
            d.line([(vx - 4, y + 38), (vx + vw + 16, y + 38)], fill=mark, width=3)
            d.line([(vx - 4, y + 43), (vx + vw + 8, y + 43)], fill=mix(mark, DOC, 0.45), width=2)
            d.line([(m - 16, y - 2), (m - 16, y + 44)], fill=mix(mark, DOC, 0.12), width=3)
            d.line([(m - 16, y - 2), (m - 4, y - 2)], fill=mix(mark, DOC, 0.12), width=3)
            d.line([(m - 16, y + 44), (m - 4, y + 44)], fill=mix(mark, DOC, 0.12), width=3)
            if newname and newk > 0.01:
                nw = measure(d, newname, 29)
                nt = Image.new("RGBA", (int(nw) + 28, 54), (0, 0, 0, 0))
                draw_runs(ImageDraw.Draw(nt), 12, 6, newname, 29, PENBLUE)
                nt = wipe(nt, newk)
                if nt is not None:
                    nt = nt.rotate(2.6, Image.BICUBIC, expand=True)
                    im.alpha_composite(nt, (int(vx + 26), int(y - 50)))
                if newstrike > 0.01:
                    ink_line(d, vx + 30, vx + nw + 42, y - 26, newstrike, mark, 4)
            if strike > 0.01:
                ink_line(d, vx - 8, vx + vw + 16, y + 14, strike, mark, 5)
        y += rowh
    ruled(d, 72, w - m, 706, 5)
    office_mark(im, 214, 816, 48)
    d.text((72, 858), "By order", font=F(SER_I, 22), fill=DOCINK)
    d.line([(72, 902), (300, 902)], fill=(176, 164, 144), width=2)
    if seal:
        sl = red_seal(seal[0], seal[1], 92, seal[2], rot=-11, seed=seed + 1)
        im.alpha_composite(sl, (int(w - m - sl.width + 18), int(760 - sl.height / 2)))
    return aged(fold(im), seed=seed, specks=18)

def head_block(d, w, m, cap, brac, title, titlecol, caseline, capx=25, titlepx=46):
    """every official sheet in this film opens the same way, because every real one does:
    a tracked caps heading, a bracketed sub-line, a thick-then-thin double rule, the Odia title
    and a numbered case line with a blank."""
    ctext(d, w / 2, 46, cap, F(SER_B, capx), DOCINK, track=2.6)
    ctext(d, w / 2, 46 + capx + 15, brac, F(SER_I, 18), DOCSUB)
    yr = 46 + capx + 54
    d.line([(m, yr), (w - m, yr)], fill=(60, 50, 38), width=3)
    d.line([(m, yr + 7), (w - m, yr + 7)], fill=(60, 50, 38), width=1)
    codia(d, w / 2, yr + 20, title, titlepx, titlecol)
    ctext(d, w / 2, yr + 24 + int(titlepx * 1.32), caseline, F(SER_R, 20), DOCINK)
    return yr + 70 + int(titlepx * 1.32)

def _plain_rows(d, x, y, rows, labw=210, px=24, step=46):
    for od, val in rows:
        draw_runs(d, x, y, od, px, DOCINK)
        d.text((x + labw, y + 2), ":", font=F(SER_R, px - 2), fill=DOCINK)
        if val:
            draw_runs(d, x + labw + 24, y, val, px, DOCINK)
        else:
            d.text((x + labw + 24, y + 4), "— — —", font=F(SER_R, px - 4),
                   fill=(176, 164, 144))
        y += step
    return y

def docket_doc(w=620, seed=0, status="ଚାଲିଛି"):
    """The register entry the tahasil writes when a mutation case is opened. This is a different
    sheet from the patta on purpose: the beat 'a case opens to change the name' was being told with
    the patta a third time, and one prop repeated is what makes a viewer scroll."""
    h = 780; m = 48
    im = paper(w, h); d = ImageDraw.Draw(im)
    y = head_block(d, w, m, "MUTATION CASE REGISTER", "( Entry )",
                   "ମ୍ୟୁଟେସନ ମାମଲା",
                   DOCINK, "Case  No.  MUT / _____ / 2026", 24, 42)
    y = _plain_rows(d, m + 18, y + 6, (
        ("ଆବେଦନକାରୀ", "ରାମ ବାବୁ"),
        ("ପୁରୁଣା ନାଁ", "ପୁରୁଣା ମାଲିକ"),
        ("ନୂଆ ନାଁ", "ରାମ ବାବୁ"),
        ("ଦାଖଲ ତାରିଖ", None)), 250)
    # the status line is the one a clerk fills by hand, so it is written, not typed
    draw_runs(d, m + 18, y, "ସ୍ଥିତି", 24, DOCINK)
    d.text((m + 228, y + 2), ":", font=F(SER_R, 22), fill=DOCINK)
    draw_runs(d, m + 252, y - 2, status, 26, PENBLUE)
    ruled(d, m + 18, w - m, y + 76, 4, 32)
    office_mark(im, w - 148, h - 196, 46)
    d.text((m + 18, h - 150), "By order", font=F(SER_I, 21), fill=DOCINK)
    d.line([(m + 18, h - 108), (m + 232, h - 108)], fill=(176, 164, 144), width=2)
    return aged(fold(im), seed=seed, specks=14)

def notice_doc(w=640, seed=0, kharij=0.0):
    """The objection a neighbour files, and the order that kills the case. The beat used to be an
    unreadable blank slip with a red circle on it and a rounded chip reading 'objection' - neither
    said anything. This sheet says what it is."""
    h = 820; m = 48
    im = paper(w, h); d = ImageDraw.Draw(im)
    y = head_block(d, w, m, "BEFORE THE TAHASILDAR", "( Mutation Proceeding )",
                   "ଆପତ୍ତି", (150, 40, 30),
                   "Mutation  Case No. _____ / 2026", 25, 52)
    y = _plain_rows(d, m + 18, y + 4, (
        ("ଆପତ୍ତିକାରୀ", None),
        ("କାଗଜରେ ଭୁଲ୍", None),
        ("ତାରିଖ", None)), 250)
    for ln in ("ଉକ୍ତ ମାମଲାରେ ଆପତ୍ତି ଦାଖଲ ହୋଇଛି",
               "ଶୁଣାଣି ନ ହେବା ଯାଏ ମାମଲା ଅଟକି ରହିବ"):
        draw_runs(d, m + 18, y + 16, ln, 23, DOCINK, bold=False)
        y += 40
    ruled(d, m + 18, w - m, y + 30, 3, 34)
    d.text((m + 18, h - 152), "By order", font=F(SER_I, 21), fill=DOCINK)
    d.line([(m + 18, h - 110), (m + 232, h - 110)], fill=(176, 164, 144), width=2)
    im = aged(fold(im), seed=seed, specks=14)
    if kharij > 0.02:
        # the order is pressed, not faded up: it lands oversize and settles onto the paper
        sl = red_seal("ଖାରଜ", "CASE REJECTED", 100, SEALRED, rot=-14, seed=seed + 5)
        sc = 1.0 + 0.60 * (1.0 - kharij) ** 2
        sl = sl.resize((int(sl.width * sc), int(sl.height * sc)), Image.LANCZOS)
        al = sl.split()[3].point(lambda v: int(v * min(1.0, kharij * 1.7)))
        im.alpha_composite(Image.merge("RGBA", sl.split()[:3] + (al,)),
                           (int(w * 0.70 - sl.width / 2), int(h * 0.805 - sl.height / 2)))
    return im

def chit(num, w=170, seed=0):
    """a numbered paper slip pinned into the soil. The three steps used to be rounded pills, which
    is the sticker look the owner threw out twice; this is the same paper language as everything
    else on screen."""
    h = int(w * 0.70)
    im = paper(w, h); d = ImageDraw.Draw(im)
    d.line([(int(w * 0.12), int(h * 0.76)), (int(w * 0.88), int(h * 0.76))],
           fill=(188, 158, 100), width=2)
    f = F(SER_B, int(w * 0.40))
    tw = measure(d, num, int(w * 0.40))
    draw_runs(d, (w - tw) / 2, int(h * 0.10), num, int(w * 0.40), (92, 64, 24))
    d.ellipse([int(w * 0.46), 7, int(w * 0.54), 17], fill=(52, 44, 34, 255))
    return aged(im, seed=seed, specks=6)

def calsheet(name, w=280):
    """one leaf of a wall calendar"""
    h = int(w * 1.16)
    im = paper(w, h); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w - 1, int(h * 0.29)], fill=(146, 40, 32, 255))
    codia(d, w / 2, int(h * 0.055), name, int(w * 0.112), (250, 244, 232))
    f = F(SER_R, int(w * 0.062)); n = 1
    for r in range(5):
        for c in range(7):
            if n > 31: break
            x = int(w * 0.125 + c * w * 0.125); y = int(h * 0.37 + r * h * 0.118)
            tw = d.textlength(str(n), font=f)
            d.text((x - tw / 2, y), str(n), font=f, fill=(150, 44, 36) if c == 6 else DOCINK)
            n += 1
    for hx in (int(w * 0.26), int(w * 0.74)):
        d.ellipse([hx - 7, 7, hx + 7, 21], fill=(44, 36, 28, 255))
    return im

def tied_bundle(w=400, seed=0):
    """An office file tied shut with tape - what a person actually does with a paper they mean to
    keep. The papers have to read as papers first: five sheets fanned, then the cover, then the
    tape, with a knot and two tails. A clean band crossing a flat slab reads as a parcel."""
    h = int(w * 0.76)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    rng = np.random.default_rng(seed)
    for i in range(5):
        sh_ = paper(w - 86, h - 82)
        sh_ = sh_.rotate(float(rng.uniform(-3.6, 3.6)), Image.BICUBIC, expand=True)
        im.alpha_composite(sh_, (int(38 + rng.uniform(-9, 9)), int(32 + rng.uniform(-7, 7) - i * 2)))
    cw, ch = w - 96, h - 92
    cv = Image.new("RGBA", (cw, ch), (0, 0, 0, 0)); cd = ImageDraw.Draw(cv)
    cd.rectangle([0, 0, cw - 1, ch - 1], fill=(186, 156, 106, 255), outline=(136, 106, 64, 255), width=2)
    cd.line([(1, 2), (cw - 2, 2)], fill=(210, 182, 132, 255), width=2)
    cd.line([(1, ch - 3), (cw - 2, ch - 3)], fill=(152, 122, 78, 255), width=3)
    draw_runs(cd, 28, 22, "\u0b1c\u0b2e\u0b3f \u0b2b\u0b3e\u0b07\u0b32", 25, (58, 40, 20))
    cd.line([(28, 60), (150, 60)], fill=(142, 112, 70, 255), width=2)
    for i in range(3):
        cd.line([(28, 80 + i * 19), (cw - 48 - i * 30, 80 + i * 19)], fill=(160, 130, 88, 255), width=3)
    im.alpha_composite(cv, (44, 36))
    d = ImageDraw.Draw(im)
    tp, tp2 = (152, 38, 32, 255), (112, 24, 20, 255)
    # office tape is tied off-centre, towards the opening edge - never a ribbon across the middle
    bx = 44 + int(cw * 0.79); by = 36 + int(ch * 0.71)
    d.rectangle([bx, 26, bx + 13, 36 + ch + 6], fill=tp)
    d.rectangle([bx, 26, bx + 3, 36 + ch + 6], fill=tp2)
    d.rectangle([34, by, 44 + cw + 8, by + 13], fill=tp)
    d.rectangle([34, by, 44 + cw + 8, by + 3], fill=tp2)
    # a flat knot: the tape simply folded over itself where it crosses, no rosette, no wax
    d.polygon([(bx - 7, by - 4), (bx + 21, by - 1), (bx + 19, by + 17), (bx - 5, by + 15)], fill=tp)
    d.polygon([(bx - 7, by - 4), (bx + 21, by - 1), (bx + 20, by + 3), (bx - 6, by + 1)], fill=tp2)
    d.line([(bx - 5, by + 7), (bx + 20, by + 9)], fill=tp2, width=2)
    # two tails hanging limp off the knot, unequal, both falling the same way
    for ex, ey, wd, tw_ in ((11, 41, 10, 3), (24, 27, 8, 2)):
        d.polygon([(bx + 1, by + 13), (bx + 1 + ex, by + 13 + ey),
                   (bx + 1 + ex + wd, by + 11 + ey), (bx + 11, by + 11)], fill=tp)
        d.polygon([(bx + 1 + ex, by + 13 + ey), (bx + 1 + ex + wd, by + 11 + ey),
                   (bx + 1 + ex + wd - tw_, by + 17 + ey)], fill=tp2)
    return aged(im, seed=seed, specks=8)

def chip(text, col=INK, bg=CREAM, px=26, pad=(26, 12)):
    """a pill - only ever used inside the phone screen, where a pill is what a real app draws"""
    tmp = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    tw = measure(tmp, text, px)
    w, h = int(tw + pad[0] * 2), int(px * 1.55 + pad[1] * 2)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], h // 2, fill=bg + (255,), outline=(188, 160, 104, 200), width=2)
    draw_runs(d, pad[0], pad[1], text, px, col)
    return im

def phone(screen_rows, hi=None, chip_txt=None, chip_col=None, w=300):
    h = int(w * 2.03)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 28, fill=(26, 24, 23, 255), outline=(78, 70, 62, 255), width=3)
    d.rounded_rectangle([10, 14, w - 11, h - 15], 20, fill=(246, 243, 236, 255))
    d.rounded_rectangle([10, 14, w - 11, 70], 20, fill=(60, 52, 44, 255))
    d.rectangle([10, 52, w - 11, 70], fill=(60, 52, 44, 255))
    tw = measure(d, "\u0b2d\u0b42\u0b2e\u0b3f \u0b24\u0b25\u0b4d\u0b5f", 21)
    draw_runs(d, (w - tw) / 2, 26, "\u0b2d\u0b42\u0b2e\u0b3f \u0b24\u0b25\u0b4d\u0b5f", 21, CREAM)
    d.rounded_rectangle([22, 84, w - 23, 124], 8, fill=(234, 230, 220, 255),
                        outline=(206, 200, 188, 255), width=2)
    d.ellipse([34, 96, 50, 112], outline=(150, 142, 128, 255), width=3)
    d.line([(48, 110), (56, 118)], fill=(150, 142, 128, 255), width=3)
    d.line([(66, 104), (w - 46, 104)], fill=(198, 192, 180, 255), width=3)
    y = 146
    for i, r in enumerate(screen_rows):
        if hi == i:
            d.rounded_rectangle([20, y - 6, w - 21, y + 42], 7, fill=(250, 243, 214, 255),
                                outline=(188, 160, 104, 255), width=2)
        draw_runs(d, 32, y, r, 19, INK if hi != i else (104, 74, 20))
        if i < len(screen_rows) - 1:
            d.line([(32, y + 46), (w - 33, y + 46)], fill=(226, 221, 210, 255), width=2)
        y += 53
    if chip_txt:
        c = chip(chip_txt, col=(60, 48, 30), bg=chip_col or (250, 232, 184), px=17, pad=(15, 8))
        im.alpha_composite(c, (int((w - c.width) / 2), y + 10))
        y += c.height + 16
    # the rest of a real screen: a list that carries on, and a footer
    for i in range(4):
        yy = y + 18 + i * 34
        if yy > h - 110: break
        d.line([(32, yy), (w - 33 - i * 26, yy)], fill=(224, 219, 208, 255), width=5)
    d.line([(10, h - 76), (w - 11, h - 76)], fill=(226, 221, 210, 255), width=2)
    for i in range(3):
        cx_ = int(w * (0.24 + i * 0.26))
        d.rounded_rectangle([cx_ - 13, h - 62, cx_ + 13, h - 40], 6,
                            outline=(188, 182, 170, 255), width=3)
    return im

def folder(label, sub, w=420, h=300):
    """a buff file cover with a tab and a tag - what a mutation case physically is. Square corners
    and a real tab: the rounded version of this read as an app card."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([26, 34, w - 14, h - 14], fill=(244, 239, 224, 255), outline=(206, 194, 170, 255), width=2)
    for i in range(3):
        d.line([(60, 66 + i * 20), (w - 56 - i * 40, 66 + i * 20)], fill=(214, 202, 180, 255), width=3)
    d.polygon([(22, 32), (188, 32), (180, 2), (30, 2)], fill=(204, 174, 124, 255))
    d.line([(22, 32), (30, 2), (180, 2), (188, 32)], fill=(138, 108, 66, 255), width=2)
    d.rectangle([0, 30, w - 32, h - 1], fill=(190, 160, 110, 255), outline=(138, 108, 66, 255), width=2)
    d.line([(2, 33), (w - 34, 33)], fill=(214, 186, 136, 255), width=2)
    d.line([(2, h - 3), (w - 34, h - 3)], fill=(152, 122, 78, 255), width=3)
    cw = w - 32
    tw = measure(d, label, 28)
    draw_runs(d, max(16, (cw - tw) / 2), 68, label, 28, (56, 38, 18))
    ctext(d, cw / 2, 116, sub, F(SER_R, 16), (102, 78, 44), track=2.0)
    d.line([(72, 152), (cw - 56, 152)], fill=(150, 120, 78, 255), width=2)
    for i in range(3):
        d.line([(72, 176 + i * 22), (cw - 56 - i * 40, 176 + i * 22)], fill=(160, 130, 88, 255), width=3)
    d.ellipse([cw - 62, h - 62, cw - 44, h - 44], fill=(124, 96, 56, 255))
    return im

_LG = {}
def logo(px):
    """the page's own mark, from the file the owner has been using since film3"""
    if px in _LG: return _LG[px]
    if not os.path.exists(LOGO): return None
    lg = Image.open(LOGO).convert("RGBA")
    lg = lg.resize((px, int(lg.height * px / lg.width)), Image.LANCZOS)
    _LG[px] = lg
    return lg

def watermark(im, a):
    """small, top right, every frame - the way the owner's own published frames carry it"""
    lg = logo(84)
    if lg is None or a <= 0.01: return
    im.alpha_composite(Image.merge("RGBA", lg.split()[:3] +
                                   (lg.split()[3].point(lambda v: int(v * 0.44 * a)),)),
                       (W - lg.width - 46, 132))

def endcard(k):
    """The real mark, fading up over the land - no white card, and no hand-drawn Odisha, which the
    logo already carries. The elements arrive in order: mark, name, rule, line, button."""
    im = Image.new("RGBA", (900, 820), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    g = ss(0.00, 0.42, k)
    lg = logo(320)
    if lg is not None and g > 0.01:
        im.alpha_composite(Image.merge("RGBA", lg.split()[:3] +
                                       (lg.split()[3].point(lambda v: int(v * g)),)),
                           (int(450 - lg.width / 2), int(26 + 26 * (1 - g))))
    g2 = ss(0.22, 0.62, k)
    if g2 > 0.01:
        f1 = F(SER_B, 80)
        lay = Image.new("RGBA", (900, 130), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ctext(ld, 450, 0, "PropertyKatha", f1, (250, 246, 238))
        lay.putalpha(lay.split()[3].point(lambda v: int(v * g2)))
        im.alpha_composite(lay, (0, int(392 + 16 * (1 - g2))))
    g3 = ss(0.40, 0.76, k)
    if g3 > 0.01:
        lay = Image.new("RGBA", (900, 90), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ld.line([(450 - 150, 10), (450 + 150, 10)], fill=GOLD + (255,), width=2)
        fe = F(LAT_R, 21); sp = 6
        txt = "ODISHA  PROPERTY,  EXPLAINED"
        tw = sum(ld.textlength(c, font=fe) + sp for c in txt) - sp
        x = 450 - tw / 2
        for c in txt:
            ld.text((x, 34), c, font=fe, fill=(222, 210, 190, 255))
            x += ld.textlength(c, font=fe) + sp
        lay.putalpha(lay.split()[3].point(lambda v: int(v * g3)))
        im.alpha_composite(lay, (0, 524))
    g4 = ss(0.58, 0.92, k)
    if g4 > 0.01:
        lay = Image.new("RGBA", (900, 110), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ld.rounded_rectangle([316, 4, 584, 90], 43, fill=(236, 199, 122, 255))
        ctext(ld, 450, 29, "FOLLOW", F(LAT_B, 31), (44, 33, 20), track=2.0)
        lay.putalpha(lay.split()[3].point(lambda v: int(v * g4)))
        im.alpha_composite(lay, (0, 646))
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

def fascia_sign(im, pts):
    """The bank is a veranda counter under a flat RCC canopy, so from this camera it is almost all
    roof and the silhouette reads as a bare concrete slab - the owner could not tell what it was.
    Its fascia is a real flat panel in the Blender scene, so Cycles exports that panel's four
    projected corners and the name is lettered straight onto them. The perspective is therefore
    exact rather than a pasted-on card, it rises with the building, and the cool board is the one
    non-orange note in a very warm frame."""
    try:
        q = [(pts["bkf%d" % i][0] * W, pts["bkf%d" % i][1] * H) for i in range(4)]
    except (KeyError, TypeError, IndexError):
        return
    try:
        k = float(pts.get("bkk", 0.0) or 0.0)
    except (TypeError, ValueError):
        return
    if k < 0.72: return                       # only once the counter has finished rising
    wpx = math.hypot(q[1][0] - q[0][0], q[1][1] - q[0][1])
    hpx = max(math.hypot(q[3][0] - q[0][0], q[3][1] - q[0][1]),
              math.hypot(q[2][0] - q[1][0], q[2][1] - q[1][1]))
    if wpx < 95 or hpx < 7: return            # too small to letter legibly - leave the panel plain
    if max(p[0] for p in q) < -40 or min(p[0] for p in q) > W + 40: return
    if max(p[1] for p in q) < -40 or min(p[1] for p in q) > H + 40: return
    aw = 1200; ah = max(44, min(300, int(aw * hpx / wpx)))
    art = Image.new("RGBA", (aw, ah), (0, 0, 0, 0))
    d = ImageDraw.Draw(art)
    NAVY, CRM = (24, 44, 82), (242, 236, 218)
    d.rectangle([0, 0, aw - 1, ah - 1], fill=NAVY + (255,))
    d.rectangle([0, 0, aw - 1, max(1, int(ah * 0.08))], fill=mix(NAVY, (255, 255, 255), 0.20) + (255,))
    d.rectangle([0, ah - 1 - max(1, int(ah * 0.06)), aw - 1, ah - 1],
                fill=mix(NAVY, (0, 0, 0), 0.35) + (255,))
    # no hairline keyline: at this projected size a 1 px rule aliases into a dotted line and reads
    # as noise. The board is sold by its two edge bands and the word alone.
    ins = max(3, int(ah * 0.10))
    # the panel lands about 370x16 px, so Odia conjuncts would be mush here: one tracked Latin word
    # sized to the board is what a viewer can actually resolve on a phone.
    px = max(12, int(ah * 0.74)); txt = "BANK"
    trk = px * 0.30
    f = F(LAT_B, px)
    tw = sum(d.textlength(c, font=f) for c in txt) + trk * (len(txt) - 1)
    if tw > aw - ins * 7:
        px = max(10, int(px * (aw - ins * 7) / max(tw, 1.0))); trk = px * 0.34
        f = F(LAT_B, px); tw = sum(d.textlength(c, font=f) for c in txt) + trk * (len(txt) - 1)
    tx = (aw - tw) / 2.0; ty = (ah - px * 1.02) / 2.0
    for c in txt:
        d.text((tx, ty), c, font=f, fill=CRM + (255,)); tx += d.textlength(c, font=f) + trk
    try:
        co = find_coeffs(q, [(0, 0), (aw, 0), (aw, ah), (0, ah)])
    except np.linalg.LinAlgError:
        return
    wp = art.transform((W, H), Image.PERSPECTIVE, co, Image.BICUBIC)
    # the board takes the light the canopy is actually under, read off the untouched Cycles frame
    bx0 = max(0, int(min(p[0] for p in q))); bx1 = min(W, int(max(p[0] for p in q)) + 1)
    by0 = max(0, int(min(p[1] for p in q))); by1 = min(H, int(max(p[1] for p in q)) + 1)
    if bx1 - bx0 < 2 or by1 - by0 < 2: return
    src = BASE if BASE is not None else im
    lum = float(np.asarray(src.convert("L").crop((bx0, by0, bx1, by1)), np.float32).mean()) / 255.0
    g = cl(0.40 + lum * 0.78, 0.46, 1.06)
    a = np.asarray(wp, np.float32).copy()
    a[..., :3] *= g
    a[..., 3] *= ss(0.72, 0.90, k)
    im.alpha_composite(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA"))

def ov(im, t, pts):
    # the land as it is before anything of ours touches it. Sheets are lit from this, not from the
    # frame as it stands, so a sheet never picks up the dim drawn under it or an earlier sheet.
    global GQ, BASE
    GQ = perspec(pts)
    BASE = im.copy()
    fascia_sign(im, pts)
    d = ImageDraw.Draw(im)
    # --- the sale deed, flat on the plot
    a = pulse(1.90, 2.16, 3.25, 3.58, t)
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
        _dx = min(max(cx, 700), 742); _dy = min(max(cy, 1040), 1180)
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
    # --- the patta. The owner was right: one sheet repeated six times with only its scale changed
    # is scroll-away material. Every appearance now shows a different moment in the life of the
    # same record - clean, being corrected, small beside the sale board, and finally re-issued -
    # and the beat that used to be the patta a third time is a different sheet altogether.
    def patta_at(cx, cy, a, rows, scale=1.0, seed=0, **kw):
        if a <= 0.01: return
        isnew = rows is NEW_ROWS
        doc = rows_doc("ଅଧିକାର ଅଭିଲେଖ",
                       "RECORD OF RIGHTS", rows, 5, seed=seed,
                       seal=(("ନୂଆ ନାଁ", "NAME UPDATED", SEALGRN) if isnew
                             else ("ପୁରୁଣା ନାଁ", "NAME NOT UPDATED", SEALRED)),
                       mark=(SEALGRN if isnew else SEALRED), **kw)
        if scale != 1.0:
            doc = doc.resize((int(doc.width * scale), int(doc.height * scale)), Image.LANCZOS)
        dim_behind(im, t, cx, cy, doc.width * 1.04, doc.height,
                   a * (0.42 if scale >= 0.95 else 0.24))
        place(im, doc, cx, cy, a, face=0.93, lift=0.10 + 0.45 * (1 - min(1.0, a * 1.15)), seed=seed)
    # A  the record as it stands - the old owner's name in clean ink, the row marked in red pen
    patta_at(540, 1104, pulse(6.40, 6.68, 9.10, 9.60, t), PATTA_ROWS, 1.08, 1)
    # B  what Ram Babu assumed, acted out: a red pen strikes the old name, his own is written in
    #    above it in blue - and then that correction is struck out in turn, because no pen changes
    #    a patta. This is the owner's own idea for the line and it is the best beat in the film.
    a = pulse(11.70, 12.05, 16.00, 16.45, t)
    if a > 0.01:
        off = 1 - ss(15.50, 15.95, t)
        patta_at(540, 1092, a, PATTA_ROWS, 1.02, 2,
                 strike=ss(12.30, 13.20, t) * off,
                 newname="ରାମ ବାବୁ",
                 newk=ss(13.30, 14.30, t) * off,
                 newstrike=ss(14.75, 15.35, t) * off)
    # D  small, upper right, while the hero cutout owns the lower left
    patta_at(756, 884, pulse(35.30, 35.62, 38.60, 39.00, t), PATTA_ROWS, 0.66, 4)
    # E  the re-issued record: green stamp, his name typed in
    patta_at(540, 1090, pulse(52.60, 52.92, 55.10, 55.60, t), NEW_ROWS, 1.08, 5)
    # F  the same record small, beside the deed, at the payoff
    patta_at(818, 1046, pulse(56.50, 56.82, 59.00, 59.50, t), NEW_ROWS, 0.54, 6)
    # --- the deed and the patta side by side at the payoff, with the bridge closing
    a = pulse(56.50, 56.82, 59.00, 59.50, t)
    if a > 0.01:
        dp = paper(236, 168); dd = ImageDraw.Draw(dp)
        ctext(dd, 118, 14, "SALE  DEED", F(SER_B, 19), DOCINK, track=2.0)
        dd.line([(18, 42), (218, 42)], fill=(60, 50, 38), width=2)
        dd.line([(18, 46), (218, 46)], fill=(60, 50, 38), width=1)
        codia(dd, 118, 54, "ବିକ୍ରୟ ଦଲିଲ", 26, DOCINK)
        ctext(dd, 118, 92, "Deed No. ____ / 2026", F(SER_R, 13), DOCSUB)
        for i in range(2):
            dd.line([(18, 118 + i * 16), (140 - i * 28, 118 + i * 16)], fill=(206, 193, 170), width=3)
        office_mark(dp, 180, 128, 30)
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
        fp = paper(250, 178); fd = ImageDraw.Draw(fp)
        ctext(fd, 125, 14, "FORM  3", F(SER_B, 34), DOCINK, track=2.4)
        fd.line([(22, 62), (228, 62)], fill=(60, 50, 38), width=2)
        fd.line([(22, 67), (228, 67)], fill=(60, 50, 38), width=1)
        draw_runs(fd, 22, 78, "ସବ୍-ରେଜିଷ୍ଟ୍ରାର", 16, DOCINK)
        draw_runs(fd, 22, 102, "ତହସିଲଦାରଙ୍କୁ", 16, DOCINK)
        fd.rectangle([150, 78, 228, 124], outline=(176, 162, 136), width=2)
        ctext(fd, 189, 92, "SEAL", F(SER_R, 12), (182, 170, 152), track=1.2)
        for i in range(2):
            fd.line([(22, 138 + i * 18), (196 - i * 38, 138 + i * 18)], fill=(206, 193, 170), width=3)
        fp = aged(fold(fp, 1), seed=4, specks=8)
        place(im, fp, cx, cy, a, rot=-18 + 36 * k, face=0.80, lift=0.85, seed=4)
    # --- the mutation case: the file opens on the tahasil step
    a = pulse(22.30, 22.95, 29.20, 29.60, t)
    if a > 0.01:
        fo = folder("ମ୍ୟୁଟେସନ Case", "CASE OPENED")
        fx = min(max(A(pts, "tah", -300, 230)[0], 250), 430)
        fy = min(max(A(pts, "tah", -300, 230)[1], 840), 1050)
        place(im, fo, fx, fy, a, rot=-3, face=0.86, lift=0.06, seed=3)
    # --- the register entry that case produces: his name, the old name, and a status written in
    a = pulse(24.00, 24.42, 26.50, 26.90, t)
    if a > 0.01:
        dk = docket_doc(seed=13)
        dk = dk.resize((int(dk.width * 0.86), int(dk.height * 0.86)), Image.LANCZOS)
        dim_behind(im, t, 712, 1150, dk.width * 1.04, dk.height, a * 0.34)
        place(im, dk, 712, 1150, a, face=0.92, lift=0.09 + 0.40 * (1 - min(1.0, a * 1.15)), seed=13)
    # --- the objection, and the order that kills the case
    a = pulse(29.40, 29.95, 34.40, 34.80, t)
    if a > 0.01:
        nt = notice_doc(seed=14, kharij=ss(33.55, 34.15, t))
        nt = nt.resize((int(nt.width * 0.90), int(nt.height * 0.90)), Image.LANCZOS)
        dim_behind(im, t, 700, 1172, nt.width * 1.04, nt.height, a * 0.36)
        place(im, nt, 700, 1172, a, face=0.92, lift=0.09 + 0.42 * (1 - min(1.0, a * 1.15)), seed=14)
    # --- month after month, on the wall calendar beside the file
    a = pulse(31.90, 32.45, 33.25, 33.60, t)
    if a > 0.01:
        MON = ["ଜାନୁଆରୀ", "ଫେବୃଆରୀ",
               "ମାର୍ଚ୍ଚ", "ଅପ୍ରେଲ",
               "ମଇ", "ଜୁନ"]
        kk = ss(31.95, 33.25, t) * (len(MON) - 1)
        idx = min(int(kk), len(MON) - 2); u = kk - idx
        base = calsheet(MON[idx + 1])
        pad = 26
        cv = Image.new("RGBA", (base.width + pad * 2, base.height + pad * 2), (0, 0, 0, 0))
        cv.alpha_composite(base, (pad, pad))
        th = max(3, int(base.height * (1 - u * 0.94)))
        top = calsheet(MON[idx]).resize((base.width, th), Image.LANCZOS)
        top.putalpha(top.split()[3].point(lambda v: int(v * (1 - u * 0.70))))
        cv.alpha_composite(top, (pad, pad))
        place(im, cv, 288, 1408, a, rot=-4, face=0.88, lift=0.12, seed=15)
    # --- the sale board's face, pushed back out of the soil
    a = pulse(37.00, 37.60, 38.45, 38.90, t)
    if a > 0.01:
        sg = paper(236, 150); sd = ImageDraw.Draw(sg)
        tw = measure(sd, "ବିକ୍ରୟ ପାଇଁ", 28)
        draw_runs(sd, (236 - tw) / 2, 28, "ବିକ୍ରୟ ପାଇଁ", 28, DOCINK)
        ctext(sd, 118, 80, "FOR  SALE", F(SER_R, 16), DOCSUB, track=1.8)
        k = ss(37.55, 38.15, t)
        if k > 0.02:
            ink_line(sd, 18, 218, 112, k, SEALRED, 9, 3.4)
        sx, sy = A(pts, "sale", 0, -46)
        place(im, sg, min(max(sx, 560), 940), min(max(sy, 1180), 1560), a, rot=-4,
              face=0.80, lift=0.05, seed=7)
    # --- the three numbered slips, pinned into the soil where the steps happen
    for i, (ta, tb, num) in enumerate(((40.55, 45.50, "୧"), (45.58, 50.95, "୨"),
                                      (50.92, 52.60, "୩"))):
        a = pulse(ta, ta + 0.45, tb - 0.30, tb + 0.15, t)
        if a > 0.01:
            cx, cy = A(pts, "s%d" % (2 - i), -196, 28)
            place(im, chit(num, 170, seed=20 + i), cx, cy, a, rot=-5 + i * 4,
                  face=0.58, lift=0.05, seed=20 + i)
    # --- the phone: held square to the lens, so it must not bow and must not take paper grain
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
        place(im, ph, min(max(cx, 380), 820), min(max(cy, 860), 1200), min(1.0, a),
              face=1.0, lift=0.46, seed=5, bow=0.0, grain=0.010, bounce=0.16)
    # --- the deed copy travelling to the tahasil counter
    a = pulse(47.90, 48.40, 50.70, 51.10, t)
    if a > 0.01:
        k = ss(48.30, 50.40, t)
        sx, sy = A(pts, "s1", -120, -60); tx, ty = A(pts, "tah", -195, 120)
        cx = sx + (tx - sx) * k; cy = sy + (ty - sy) * k - 120 * math.sin(math.pi * k)
        # it lands beside the clerk, never on him: his cut-out window starts at x 736
        cx = min(max(cx, 300), 536)
        dp = paper(244, 174); dd = ImageDraw.Draw(dp)
        draw_runs(dd, 20, 14, "ଦଲିଲ କପି", 26, DOCINK)
        dd.text((20, 52), "CERTIFIED  COPY", font=F(SER_R, 14), fill=DOCSUB)
        dd.line([(20, 78), (224, 78)], fill=(60, 50, 38), width=2)
        for i in range(3):
            dd.line([(20, 92 + i * 18), (176 - i * 36, 92 + i * 18)], fill=(206, 193, 170), width=3)
        dp = aged(fold(dp, 1), seed=6, specks=8)
        office_mark(dp, 196, 136, 34)
        place(im, dp, cx, cy, a, rot=-10 + 20 * k, face=0.80, lift=0.80, seed=6)
    # --- save: the file tied shut with red tape, the way a paper you mean to keep is kept
    a = pulse(59.30, 59.95, 62.00, 62.45, t)
    if a > 0.01:
        cx, cy = A(pts, "plot", 0, 40)
        place(im, tied_bundle(470, seed=16), cx, min(cy, 1240), a, rot=-4,
              face=0.74, lift=0.06, seed=16)
    # --- end card
    ek = ss(62.30, 64.20, t)
    if ek > 0.005:
        if not NODIM:
            vg = Image.new("L", (W, H), int(198 * ss(62.30, 63.20, t)))
            im.alpha_composite(Image.merge("RGBA", (Image.new("L", (W, H), 10),) * 3 + (vg,)))
        ec = endcard(ek)
        im.alpha_composite(ec, (int(540 - ec.width / 2), 620))
    # --- "the reason is-": the land dims for a breath and one shaft of light keeps the plot
    dk = 0.0 if NODIM else pulse(6.02, 6.38, 6.68, 7.18, t)
    if dk > 0.01:
        cx, cy = A(pts, "plot", 0, 0)
        g = Image.new("L", (W, H), int(104 * dk)); gd = ImageDraw.Draw(g)
        for rr, vv in ((580, 92), (450, 58), (320, 26), (195, 0)):
            v = int(vv * dk)
            gd.ellipse([cx - rr * 1.12, cy - rr, cx + rr * 1.12, cy + rr], fill=v)
        g = g.filter(ImageFilter.GaussianBlur(110))
        im.alpha_composite(Image.merge("RGBA", (Image.new("L", (W, H), 9),) * 3 + (g,)))

    watermark(im, 1.0 - ss(62.30, 62.95, t))
    # --- captions last, so nothing is ever drawn over a line
    for (t0, t1, od, en) in CAPS:
        if t0 - 0.4 <= t <= t1 + 0.4: caption(im, d, t, od, en, t0, t1)

# Each window's planned cutout, in the pixels of the delivered 1080x1920 frame. The sizes come from
# the owner's own published cut (mid-ground 350-610 px, hero 790 px) - not from where a 1.7 m person
# would actually project, which is about 90 px from this camera.
FIGPLAN = {"A": (0.40, 5.95, 430), "B": (9.70, 11.45, 470), "D": (47.90, 51.00, 340), "E": (56.40, 59.20, 400)}
HERO = (35.00, 39.00, 16, 1118, 500, 1913)

FIGWIN = ((0.30, 6.10), (9.60, 11.60), (34.90, 39.10), (47.80, 51.15), (56.30, 59.35))
def fig_on(t):
    """true while the owner has a cut-out person on screen. Nothing of ours may darken the land
    then: his cutout would stay bright over a dimmed field and read as pasted on."""
    return any(a <= t <= b for a, b in FIGWIN)

def dim_behind(im, t, cx, cy, w_, h_, a):
    if fig_on(t) or NODIM: return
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
    FR = int(os.environ.get("FROM", "-1")); TO = int(os.environ.get("TO", "999999"))
    for p in sorted(glob.glob(os.path.join(src, "f_*.png"))):
        n = int(os.path.basename(p)[2:7]); t = n / 30.0
        if n < FR or n > TO: continue
        jp = p[:-4] + ".json"
        pts = json.load(open(jp)) if os.path.exists(jp) else {}
        im = Image.open(p).convert("RGB")
        if im.size != (W, H): im = im.resize((W, H), Image.LANCZOS)
        im = im.convert("RGBA")
        ov(im, t, pts)
        pools(im, t, pts)
        if MARK: marks(im, t, pts)
        im.convert("RGB").save(os.path.join(dst, os.path.basename(p)))
        if os.environ.get("CONSUME", "0") == "1": os.remove(p)
    print("overlaid", dst)
