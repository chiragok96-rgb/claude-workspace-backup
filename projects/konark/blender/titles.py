# Top titles of the Konark film: polished gold lettering that is lit, not just coloured.
# Anek Odia (all conjuncts right; Alkatra and Noto Serif Oriya break some), a bevelled gold face, a dark cut edge, a warm glow, a glint that travels once, a wheel ornament.
import numpy as np, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F2 = '/home/user/konark/fonts2/'; FD = '/home/user/srimandir/fonts/'; W, H = 1080, 1920
def ss(a, b, t): u = min(1, max(0, (t - a) / (b - a))); return u * u * (3 - 2 * u)
def odf(sz, w=620, wd=112): f = ImageFont.truetype(F2 + 'AnekOdia.ttf', sz, layout_engine=ImageFont.Layout.RAQM); f.set_variation_by_axes([w, wd]); return f
def enf(sz, w=700): f = ImageFont.truetype(F2 + 'Cinzel.ttf', sz); f.set_variation_by_axes([w]); return f
def runs(s): return [(p, i % 2 == 1) for i, p in enumerate(s.split('*')) if p]
def width(s, f): return sum(f.getlength(p) for p, _ in runs(s))
GOLDR = [(0, (255, 250, 226)), (.30, (253, 222, 140)), (.50, (236, 176, 74)), (.56, (176, 104, 26)), (.66, (222, 152, 52)), (.86, (255, 226, 146)), (1, (255, 244, 206))]
PEARL = [(0, (255, 255, 252)), (.34, (255, 249, 236)), (.52, (240, 224, 196)), (.58, (206, 182, 146)), (.70, (238, 220, 188)), (1, (255, 252, 242))]
def ramp(stops, n): x = np.linspace(0, 1, n); return np.stack([np.interp(x, [s[0] for s in stops], [s[1][c] for s in stops]) for c in range(3)], 1)
def blur(a, r): return np.asarray(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), np.float32)
def wheel(d, cx, cy, r, w):       # the Konark wheel, small: rim, hub, eight broad spokes and eight thin ones
    S = 4; q = lambda k: [S * (cx - k), S * (cy - k), S * (cx + k), S * (cy + k)]; d.ellipse(q(r), outline=255, width=int(S * w * 1.5)); d.ellipse(q(r * .76), outline=255, width=int(S * w * .6)); d.ellipse(q(r * .20), fill=255)
    for i in range(16):
        a = math.pi * i / 8 + .0; k = 1.15 if i % 2 == 0 else .5; d.line([S * (cx + math.cos(a) * r * .15), S * (cy + math.sin(a) * r * .15), S * (cx + math.cos(a) * r * .78), S * (cy + math.sin(a) * r * .78)], fill=255, width=max(1, int(S * w * k)))
        if i % 2 == 0: m = r * .5; e = r * .085; d.ellipse([S * (cx + math.cos(a) * m - e), S * (cy + math.sin(a) * m - e), S * (cx + math.cos(a) * m + e), S * (cy + math.sin(a) * m + e)], fill=255)
class Title:
    """lines: (text, centre x, baseline y, size, 'od'|'en'); orn: (cx, y, half width) or None"""
    dk = 1
    def __init__(s, lines, orn=None, small=0):
        M = np.zeros((H, W), np.float32); col = np.zeros((H, W, 3), np.float32)
        for tx, cx, by, sz, kind in lines:
            f = odf(sz) if kind == 'od' else enf(sz); x = cx - width(tx, f) / 2; up, dn = (int(sz * .80), int(sz * .16)) if kind == 'od' else (int(sz * .74), 2); two = len(runs(tx)) > 1 or '*' not in tx
            for p, au in runs(tx):
                l = Image.new('L', (W, H)); ImageDraw.Draw(l).text((x, by), p, font=f, fill=255, anchor='ls'); a = np.asarray(l, np.float32); x += f.getlength(p); g = ramp(GOLDR if au else PEARL, up + dn); full = np.empty((H, 3), np.float32); full[:by - up] = g[0]; full[by - up:by + dn] = g; full[by + dn:] = g[-1]
                k = a[..., None] / 255; col = col * (1 - k) + full[:, None] * k; M = np.maximum(M, a)
        if orn:
            cx, y, hw = orn; l = Image.new('L', (W * 4, 80 * 4)); d = ImageDraw.Draw(l); wheel(d, cx, 40, 25, 2.3)
            for sg in (-1, 1):
                for i in range(60): u = i / 60; q = 2.3 * (1 - u) ** .7; x0 = cx + sg * (38 + (hw - 38) * u); x1 = cx + sg * (38 + (hw - 38) * (u + 1 / 60)); d.rectangle([4 * min(x0, x1), 4 * (40 - q), 4 * max(x0, x1), 4 * (40 + q)], fill=255)
                x0 = cx + sg * 34; d.polygon([(4 * (x0 + sg * 9), 160), (4 * x0, 4 * 36), (4 * (x0 - sg * 1), 160), (4 * x0, 4 * 44)], fill=255)
            a = np.zeros((H, W), np.float32); a[y - 40:y + 40] = np.asarray(l.resize((W, 80), Image.LANCZOS), np.float32); k = a[..., None] / 255; col = col * (1 - k) + np.float32((255, 226, 150)) * k; M = np.maximum(M, a)
        r = np.nonzero(M.max(1) > 0)[0]; c = np.nonzero(M.max(0) > 0)[0]; pad = 90; s.y0, s.y1, s.x0, s.x1 = max(0, r[0] - pad), min(H, r[-1] + pad), max(0, c[0] - pad), min(W, c[-1] + pad); sl = (slice(s.y0, s.y1), slice(s.x0, s.x1)); M = M[sl]; col = col[sl]
        h = blur(M, 2.2); gy, gx = np.gradient(h); li = np.clip((-gx * .55 - gy * .85) / 26, -1, 1)[..., None]          # light from the upper left on a rounded edge
        core = col * (1 + .0 * li); core = np.where(li > 0, core + (255 - core) * li * .85, core * (1 + li * .55)); s.m = M / 255; s.c = np.clip(core, 0, 255)
        solid = np.clip(blur(np.minimum(M * 1.4, 255), 1.6) * 1.9, 0, 255); s.edge = solid / 255; s.sh = np.clip(blur(M, 7) * 1.25, 0, 200) / 255; s.sh2 = np.clip(blur(M, 26) * 1.35, 0, 130) / 255; s.gl = (blur(M, 13) * .9 + blur(M, 34) * 1.3) / 255; s.xx = np.arange(s.x1 - s.x0, dtype=np.float32)[None]; s.yy = np.arange(s.y1 - s.y0, dtype=np.float32)[:, None]; s.w = s.x1 - s.x0; s.ed = np.clip(np.hypot(gx, gy) / 30, 0, 1)
    def draw(s, f, t, a, z):
        """light writes the letters from left to right, a glint crosses once, at the end they dim together"""
        if not a <= t <= z: return
        out = ss(z, z - .24, t) if z < 85.9 else 1; u = (t - a) / .55; front = -60 + (s.w + 160) * (1 - (1 - min(1, max(0, u))) ** 1.7); q = np.clip((front - s.xx - .22 * s.yy) / 90, 0, 1); q = q * q * (3 - 2 * q) * out
        hot = np.exp(-((s.xx + .22 * s.yy - front) / 46) ** 2) * (1 - ss(.75, 1.1, u)) * out
        gt = (t - a - .75) / .9; gx = -120 + (s.w + 240) * gt; glint = (np.exp(-((s.xx + .45 * s.yy - gx) / 20) ** 2) + .35 * np.exp(-((s.xx + .45 * s.yy - gx + 44) / 9) ** 2)) * out if -.1 < gt < 1.1 else 0
        r = f[s.y0:s.y1, s.x0:s.x1]; al = lambda k: (k * q)[..., None]
        r = r * (1 - al(np.clip(s.sh2 * (.34 if s.dk == 1 else .95), 0, 1)) * np.float32((.72, .80, .90))); r = r * (1 - al(s.sh * .80)) + np.float32((34, 16, 6)) * al(s.sh * .80); r = r * (1 - al(s.edge * .92)) + np.float32((48, 23, 7)) * al(s.edge * .92)
        br = .52 + .55 * math.exp(-max(0, t - a - .3) * 1.6) + .05 * math.sin(t * 2.6); g = (np.clip(s.gl, 0, 1.2) * (br * q + hot * .9))[..., None] * np.float32((255, 168, 62)); r = 255 - (255 - r) * (1 - np.clip(g / 255, 0, 1) * .75)
        c = s.c + (255 - s.c) * np.clip(hot * .9 + glint * .95, 0, 1)[..., None] if not isinstance(glint, int) else s.c + (255 - s.c) * np.clip(hot * .9, 0, 1)[..., None]
        k = al(s.m); r = r * (1 - k) + c * k; f[s.y0:s.y1, s.x0:s.x1] = np.clip(r, 0, 255)
def T(text, cx, by, sz, kind='od'):
    f = odf(sz) if kind == 'od' else enf(sz); hw = min(330, max(170, width(text, f) / 2 * .92)); return Title([(text, cx, by, sz, kind)], (cx, by + int(sz * .16) + 52, hw))
TOP = [(0.35, 1.95, ('ଚନ୍ଦ୍ରଭାଗା *କୂଳ*', 770, 336, 62)), (9.88, 11.58, ('ପଥରର *ରଥ*', 540, 350, 96)), (12.35, 15.0, ('ଖାଲି *ବାଲି*', 540, 350, 96)), (25.5, 27.94, ('*୨୪* ଚକ', 540, 350, 104)), (28.1, 30.0, ('*୭* ପଥର ଘୋଡ଼ା', 540, 350, 92)), (33.98, 37.75, ('*ସୂର୍ଯ୍ୟଘଡ଼ି*', 540, 350, 96)),
 (41.6, 44.3, ('*୨୩୦ ଫୁଟ* ଶିଖର', 540, 336, 86)), (44.55, 46.1, ('*ରେଖା* ଦେଉଳ', 540, 336, 98)), (47.3, 49.88, ('*BLACK* PAGODA', 540, 326, 78, 'en')), (56.46, 57.9, ('*ଜଗମୋହନ*', 540, 336, 98)), (63.62, 65.6, ('*୩୫ ଫୁଟ* ଲୁହା ବରଗା', 540, 350, 82)), (67.0, 69.45, ('*ଦଧିନଉତି*', 755, 336, 86)),
 (70.95, 73.15, ('*ଧର୍ମପଦ*', 770, 336, 94)), (75.05, 76.75, ('*୧୨୦୦* ଶିଳ୍ପୀ', 540, 350, 92))]
CARD_T = [(a, z, T(*q)) for a, z, q in TOP] + [(80.5, 83.05, Title([('ଆପଣ ତୋଳିଦେଲେ', 775, 300, 46, 'od'), ('*କୋଣାର୍କ*', 768, 432, 126, 'od'), ('ସୂର୍ଯ୍ୟ ମନ୍ଦିର', 775, 526, 58, 'od')], (775, 590, 235))), (83.35, 85.75, Title([('ଏଥର କେଉଁ *ମନ୍ଦିର*', 764, 366, 60, 'od'), ('ଗଢ଼ିବା?', 764, 456, 70, 'od'), ('କମେଣ୍ଟରେ ଲେଖନ୍ତୁ', 764, 590, 38, 'od')], (764, 516, 200)))]
for a_, z_, q_ in CARD_T:
    if a_ in (56.46, 63.62, 67.0): q_.dk = 2          # these stand over stone or iron, not sky
