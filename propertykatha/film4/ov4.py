"""Video 3 v2 overlays on the Blender story, projected with the real per-frame camera (cam4.npz, old render time).
Brass tokens (same family as the desk), plot outline, deed/coin exchange, trapped buyer behind the bars, 'only son' mini tree,
trust spark, dream-house outline, the woman's sari silhouette shadow, the second split line. ov(frame, t_new, s_old)."""
import os, math, numpy as np
from PIL import Image, ImageDraw, ImageFilter
import compose as C
from compose import ss, cl, W, H, OD7, IT6
HERE = os.path.dirname(os.path.abspath(__file__))
_D = np.load(os.path.join(HERE, "cam4.npz")); _F, _M = _D["f"], _D["m"]
def cam(s):
    x = s * 30.0; i = int(np.clip(np.floor(x), _F[0], _F[-1] - 1)); k = float(np.clip(x - i, 0, 1))
    return _M[i - _F[0]] * (1 - k) + _M[i + 1 - _F[0]] * k
def proj(M, P):
    P = np.atleast_2d(np.asarray(P, float)); h = np.c_[P, np.ones(len(P))] @ M.T
    w = h[:, 3]; return np.c_[(h[:, 0] / w + 1) / 2 * W, (1 - h[:, 1] / w) / 2 * H], w
def sm(a, b, x): y = cl((x - a) / (b - a)); return y ** 3 * (y * (6 * y - 15) + 10)

# ---------------------------------------------------------------- brass tokens (match legal.js tokenTex)
_TK = {}
def token_img(od, en, rim=None, S=320):
    k = (od, en, rim)
    if k in _TK: return _TK[k]
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32); r = np.hypot(xx - S * .4, yy - S * .35) / (S * .62)
    c0, c1, c2 = np.array([246, 220, 154.]), np.array([201, 152, 74.]), np.array([122, 85, 32.])
    col = np.where(r[..., None] < .6, c0 + (c1 - c0) * (r[..., None] / .6), c1 + (c2 - c1) * np.clip((r[..., None] - .6) / .4, 0, 1))
    d = np.hypot(xx - S / 2, yy - S / 2); a = np.clip(S / 2 - 2 - d, 0, 1)
    im = Image.fromarray(np.dstack([col, a * 255]).astype(np.uint8), "RGBA"); g = ImageDraw.Draw(im)
    g.ellipse((16, 16, S - 16, S - 16), outline=(70, 45, 15, 150), width=5)
    if rim: g.ellipse((3, 3, S - 3, S - 3), outline=rim + (255,), width=12)
    f = C.font(OD7, int(S * .26)); tw = g.textlength(od, font=f)
    g.text(((S - tw) / 2 + 2, S * .27 + 2), od, font=f, fill=(255, 240, 200, 90)); g.text(((S - tw) / 2, S * .27), od, font=f, fill=(58, 36, 16, 255))
    f2 = C.font(IT6, int(S * .075)); sp = " ".join(en); tw = g.textlength(sp, font=f2); g.text(((S - tw) / 2, S * .66), sp, font=f2, fill=(74, 48, 20, 255))
    arr = np.asarray(im).astype(np.float32); _TK[k] = arr; return arr
def paste(fr, rgba, cx, cy, size, alpha=1.0, mask=None, shadow=True):
    if alpha <= 0.01 or size < 8: return
    im = Image.fromarray(rgba.astype(np.uint8), "RGBA").resize((int(size), int(size)), Image.LANCZOS); a = np.asarray(im).astype(np.float32)
    x0, y0 = int(cx - size / 2), int(cy - size / 2)
    def comp(arr, ox, oy, colr=None, k=1.0):
        h, w = arr.shape[:2]; fx0, fy0, fx1, fy1 = max(0, ox), max(0, oy), min(W, ox + w), min(H, oy + h)
        if fx1 <= fx0 or fy1 <= fy0: return
        sub = arr[fy0 - oy:fy1 - oy, fx0 - ox:fx1 - ox]; al = sub[..., 3:4] / 255 * alpha * k
        if mask is not None: al = al * mask[fy0:fy1, fx0:fx1, None]
        F = fr[fy0:fy1, fx0:fx1]; F[...] = F * (1 - al) + (sub[..., :3] if colr is None else colr) * al
    if shadow:
        sh = np.asarray(Image.fromarray(a[..., 3].astype(np.uint8)).filter(ImageFilter.GaussianBlur(size * .06))).astype(np.float32)
        comp(np.dstack([np.zeros_like(a[..., :3]), sh]), x0 + int(size * .05), y0 + int(size * .08), np.array([20, 10, 4.]), .55)
    comp(a, x0, y0)
def tsize(M, P, r=0.55):
    pts, _ = proj(M, [P, np.add(P, (r, 0, 0)), np.add(P, (0, r, 0)), np.add(P, (0, 0, r))])
    return float(np.clip(2 * max(np.hypot(*(pts[i] - pts[0])) for i in (1, 2, 3)), 60, 230))
def ptoken(fr, x, y, size, od, en, a, rim=None, mask=None):
    paste(fr, token_img(od, en, rim), x, y, size, a, mask)
def token(fr, M, P, od, en, a, rim=None, mask=None, pop=1.0):
    if a <= 0.01: return
    (p,), (w,) = proj(M, [P])
    if w <= 0: return
    paste(fr, token_img(od, en, rim), p[0], p[1], tsize(M, P) * pop, a, mask)

# ---------------------------------------------------------------- glowing lines (world polylines)
def glow_lines(fr, M, segs, col, a, width=4, glow=14, prog=1.0):
    if a <= 0.01: return
    L = Image.new("L", (W, H), 0); d = ImageDraw.Draw(L); tot = sum(np.linalg.norm(np.subtract(q, p)) for p, q in segs); lim = prog * tot; acc = 0
    for p, q in segs:
        l = np.linalg.norm(np.subtract(q, p))
        if acc >= lim: break
        k = min(1, (lim - acc) / l); acc += l; q2 = np.add(p, np.subtract(q, p) * k)
        (pa, pb), w = proj(M, [p, q2])
        if (w > 0).all(): d.line([tuple(pa), tuple(pb)], fill=255, width=width)
    m = np.asarray(L).astype(np.float32) / 255; g = np.asarray(L.filter(ImageFilter.GaussianBlur(glow))).astype(np.float32) / 255
    col = np.array(col, np.float32)
    fr[...] = fr + (col * 0.9)[None, None] * (g * 1.6 * a)[..., None]
    fr[...] = fr * (1 - (m * a)[..., None]) + np.minimum(255, col * 1.15 + 40) * (m * a)[..., None]
def box_edges(x0, x1, y0, y1, z0, z1):
    c = [(x, y, z) for z in (z0, z1) for y in (y0, y1) for x in (x0, x1)]
    E = [(0, 1), (2, 3), (0, 2), (1, 3), (4, 5), (6, 7), (4, 6), (5, 7), (0, 4), (1, 5), (2, 6), (3, 7)]
    return [(c[i], c[j]) for i, j in E]

# ---------------------------------------------------------------- the woman's shadow (sari silhouette, ground-projected)
def sun_vec(s):
    rot = 196.0 + 0.3 * (s - 14.4); el = 40.0; a, e = math.radians(rot - 8), math.radians(el)
    return np.array([math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e)])
def woman(s):
    k = sm(16.95, 17.95, s); x = -3.6 + (0.35 + 3.6) * k; bob = 0.012 * math.sin(k * math.pi * 7) * (1 - k)
    th = 0.18 + (1.72 - 0.18) * sm(18.55, 19.25, s) - 0.25 * sm(19.5, 19.9, s); return x, bob, th
BODY = [(-0.31, 0), (0.31, 0), (0.28, 0.25), (0.23, 0.6), (0.19, 0.86), (0.145, 0.99), (0.165, 1.18), (0.205, 1.35), (0.13, 1.42),
        (0.05, 1.47), (-0.05, 1.47), (-0.13, 1.42), (-0.205, 1.35), (-0.165, 1.18), (-0.145, 0.99), (-0.19, 0.86), (-0.23, 0.6), (-0.28, 0.25)]
def shadow(fr, M, s, a):
    if a <= 0.01: return
    x, bob, th = woman(s); L = sun_vec(s); sw = 0.03 * math.sin(s * 2.3)
    def g(u, h):                     # body-plane point -> ground shadow point (z = 0.06)
        P = np.array([x + u, 40.45, h + bob]); return P - (P[2] - 0.06) / L[2] * L
    drape = [(-0.215, 1.36), (-0.15, 1.52), (-0.115, 1.64), (-0.06, 1.715), (0.0, 1.73), (0.06, 1.715), (0.115, 1.64), (0.13, 1.52),
             (0.21, 1.37), (0.0, 1.30)]                                                     # pallu over the head (ghoomta)
    pallu = [(-0.215, 1.36), (-0.30, 1.12), (-0.37 + sw, 0.80), (-0.42 + 1.4 * sw, 0.50), (-0.29 + sw, 0.47), (-0.24, 0.80), (-0.19, 1.10)]
    polys = [BODY, drape, pallu]
    hx, hh = 0.21 + 0.62 * math.sin(th), 1.40 - 0.62 * math.cos(th)
    ang = math.atan2(hh - 1.37, hx - 0.2); nx, nz = -math.sin(ang) * 0.042, math.cos(ang) * 0.042
    polys.append([(0.2 + nx, 1.37 + nz), (hx + nx, hh + nz), (hx - nx, hh - nz), (0.2 - nx, 1.37 - nz)])                     # raised arm
    if s < 19.55: polys.append([(hx - .055, hh + .0), (hx + .155, hh), (hx + .155, hh + .3), (hx - .055, hh + .3)])         # the court paper
    circ = lambda cu, ch, r, n=20: [(cu + r * math.cos(q), ch + r * 1.12 * math.sin(q)) for q in np.linspace(0, 2 * math.pi, n, endpoint=False)]
    polys += [circ(0, 1.585, 0.10), circ(hx, hh, 0.05, 12)]                                                                # head, bangles
    S2 = 2; Lm = Image.new("L", (W * S2 // 2, H * S2 // 2), 0); d = ImageDraw.Draw(Lm)
    for poly in polys:
        pts, w = proj(M, [g(u, h) for u, h in poly])
        if (w > 0).all(): d.polygon([tuple(p * S2 / 2) for p in pts], fill=255)
    m = np.asarray(Lm.filter(ImageFilter.GaussianBlur(3.5))).astype(np.float32) / 255
    fr[...] = fr * (1 - 0.62 * a * m[..., None]) + np.array([40, 22, 12.]) * (0.10 * a * m[..., None])

# ---------------------------------------------------------------- the plan (new film time t, old render time s)
BHAI, BUYER, SIS, BAPA = ("ଭାଇ", "BROTHER"), ("କ୍ରେତା", "BUYER"), ("ଭଉଣୀ", "SISTER"), ("ବାପା", "FATHER")
RED = (200, 40, 30); GOLDC = (255, 196, 110)
def ov(fr, t, s, raw=None):
    if t >= 24.2: return
    M = cam(s)
    # 0.1-3.6 the deal: plot outline, brother -> deed -> buyer, coins back; sister drops in on "ଭଉଣୀ", the split runs from her
    a = ss(0.10, 0.45, t) * (1 - ss(3.3, 3.75, t))
    if a > 0:
        XB, XY, YT = 300, 780, 1080
        ptoken(fr, XB, YT, 190 * (.85 + .15 * ss(0.3, 0.6, t)), *BHAI, a=a * ss(0.3, 0.55, t))
        ptoken(fr, XY, YT, 190 * (.85 + .15 * ss(0.55, 0.85, t)), *BUYER, a=a * ss(0.55, 0.8, t))
        for t0, x0, x1, kind in ((0.75, XB, XY, "deed"), (0.85, XY, XB, "coin")):
            k = sm(t0, t0 + .75, t)
            if 0 < k < 1:
                x = x0 + (x1 - x0) * k; y = YT - (150 if kind == "deed" else -40) * math.sin(math.pi * k) - 10
                paste(fr, _DEED if kind == "deed" else _COIN, x, y, 96, a)
        ks = sm(2.55, 2.85, t)
        if ks > 0: ptoken(fr, 540, YT - 160 * (1 - ks) + 10, 200 * (1.25 - .25 * ks), *SIS, a=(1 - ss(3.3, 3.75, t)) * ks, rim=RED)
    # 3.65-6.68 trapped: the buyer and his money behind the starter bars (hidden where the dark bars pass in front)
    a = ss(3.85, 4.25, t) * (1 - ss(6.5, 6.75, t))
    if a > 0 and raw is not None:
        lum = (raw @ np.array([.2126, .7152, .0722], np.float32)) / 255; dark = np.clip((.28 - lum) / .12, 0, 1)
        from scipy.ndimage import minimum_filter1d, maximum_filter1d
        wide = maximum_filter1d(minimum_filter1d(dark, 45, axis=1), 45, axis=1)       # dark areas wider than a bar
        mk = 1 - np.clip(dark - wide, 0, 1)                                            # hide only behind thin dark bars
        P = (-6.2, 46.9, 4.5); (pp,), _ = proj(M, [P]); sz = max(150, tsize(M, P) * 1.6); ptoken(fr, pp[0], pp[1], sz, *BUYER, a=a, mask=mk)
        for j in range(3):
            kk = ss(5.4 + j * .12, 5.6 + j * .12, t)
            if kk > 0:
                paste(fr, _COIN, pp[0] + sz * (.42 + .16 * j), pp[1] + sz * (.36 - .1 * j), sz * .36, a * kk, mk)
    # 9.45-12.95 "ମୁଁ ଘରର ଏକା ପୁଅ" -> father with ONE child; on "ଜମି ପୂରା ମୋର" the brother comes down onto the glowing plot
    a = ss(9.45, 9.8, t) * (1 - ss(12.75, 13.05, t))
    if a > 0:
        down = sm(11.2, 12.0, t); (pc,), _ = proj(M, [(0, 49, 0.3)])
        af = a * (1 - ss(11.05, 11.5, t))
        if af > 0:
            L = Image.new("L", (W, H), 0); ImageDraw.Draw(L).line([(540, 1000), (540, 1000 + 80 * sm(10.3, 10.6, t))], fill=255, width=5)
            m = np.asarray(L.filter(ImageFilter.GaussianBlur(1.2))).astype(np.float32) / 255; fr[...] = fr * (1 - (m * af)[..., None]) + np.array(GOLDC, np.float32) * (m * af)[..., None]
            ptoken(fr, 540, 900, 200, *BAPA, a=af)
        x = 540 + (pc[0] - 540) * down; y = 1180 + (pc[1] - 1180) * down
        ptoken(fr, x, y, (190 - 40 * down) * (.85 + .15 * ss(10.4, 10.75, t)), *BHAI, a=a * ss(10.4, 10.7, t))
    # 13.0-14.35 "ଭରସା କରି": the buyer comes to the brother, a quiet gold spark between them
    a = ss(13.0, 13.35, t) * (1 - ss(14.1, 14.45, t))
    if a > 0:
        (pc,), _ = proj(M, [(0, 49, 0.3)]); k = sm(13.0, 13.7, t)
        ptoken(fr, pc[0] - 85, pc[1], 150, *BHAI, a=a); ptoken(fr, pc[0] + 85 + 420 * (1 - k), pc[1], 150, *BUYER, a=a)
        sp = ss(13.65, 13.8, t) * (1 - ss(13.85, 14.3, t))
        if sp > 0:
            yy, xx = np.mgrid[0:H, 0:W]; rr = np.hypot(xx - pc[0], yy - pc[1])
            fr[...] = fr + np.array(GOLDC, np.float32) * (np.exp(-(rr / 70) ** 2) * .8 * sp)[..., None]
    # 14.4-16.3 "ସ୍ୱପ୍ନର ଘର": the finished dream home drawn in gold, then the real walls rise into it
    a = ss(14.4, 14.6, t) * (1 - ss(15.8, 16.4, t))
    if a > 0:
        E = box_edges(-5.9, 5.9, 47.6, 55.4, 0.0, 3.85) + box_edges(-2.9, 5.3, 48.2, 54.8, 3.85, 6.8) + box_edges(-3.3, 5.7, 47.8, 55.2, 6.8, 7.05)
        glow_lines(fr, M, E, GOLDC, a * .75, 3, 9, prog=sm(14.4, 15.2, t))
    # 18.2-22.4 the woman: her sari silhouette shadow (she is just out of frame, at the gate)
    a = (1 - ss(21.8, 22.1, t)) if t > 17.7 else 0
    if a > 0: shadow(fr, M, s, a)
    # 22.0-23.6 "ଏଇଟା ମୋ ବାପାଙ୍କ ଜମି": a red line splits the land; the father's token on her side
    a = ss(22.0, 22.1, t) * (1 - ss(23.35, 23.65, t))
    if a > 0:
        glow_lines(fr, M, [((-4.5, 43.55, .08), (4.5, 43.55, .08))], RED, a, 6, 14, prog=sm(22.0, 22.75, t))
        (pl,), _ = proj(M, [(0, 43.55, .08)]); ptoken(fr, 540, max(760, pl[1] + 260), 170, *BAPA, a=a * ss(22.45, 22.8, t) * .92 * (1 - ss(23.0, 23.35, t)))
def _mk_small():
    S = 200; d = Image.new("RGBA", (S, S), (0, 0, 0, 0)); g = ImageDraw.Draw(d)
    g.rectangle((40, 18, 160, 182), fill=(243, 234, 214, 255), outline=(176, 134, 60, 255), width=6)
    for y in range(52, 170, 18): g.line((58, y, 142, y), fill=(150, 130, 100, 255), width=4)
    c = Image.new("RGBA", (S, S), (0, 0, 0, 0)); h = ImageDraw.Draw(c)
    h.ellipse((14, 14, 186, 186), fill=(222, 178, 92, 255), outline=(130, 92, 34, 255), width=8)
    f = C.font("noto-serif-latin-600-normal", 104); h.text((100 - h.textlength("₹", font=f) / 2, 28), "₹", font=f, fill=(96, 62, 20, 255))
    return np.asarray(d).astype(np.float32), np.asarray(c).astype(np.float32)
_DEED, _COIN = _mk_small()
