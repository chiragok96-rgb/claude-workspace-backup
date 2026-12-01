"""Document faces for the Blender land section, drawn to match the desk section's papers.
  python3 tex5.py     ->  tex/agr.png, tex/deed.png, tex/name2.png
Generic, fictional forms: no government emblem, no real office name or URL."""
import os, sys, random
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "film2"))
_a = sys.argv; sys.argv = ["compose", "/tmp/_unused", "0"]
import compose as C
sys.argv = _a
W, H = 1024, 1448
INK = (42, 29, 20); RED = (168, 35, 28); SUB = (107, 90, 68)

def base(seed):
    im = Image.new("RGB", (W, H), (239, 230, 208)); d = ImageDraw.Draw(im); r = random.Random(seed)
    for _ in range(14000):
        x, y = r.random() * W, r.random() * H
        d.rectangle([x, y, x + 1.6, y + 1.6], fill=(214, 200, 172))
    return im, d

def _runs(t):
    out = []
    for ch in t:
        k = C.is_odia(ch)
        if out and out[-1][0] == k: out[-1][1] += ch
        else: out.append([k, ch])
    return out

def draw_text(im, s, cx, y, name, size, fill, ls=0):
    """centred mixed Odia/Latin line, drawn with the same families as the captions"""
    d = ImageDraw.Draw(im); runs = _runs(s); fs = []
    for k, t in runs:
        f = C.font(C.OD7 if k else (C.CG6 if name == "ser" else C.IT6), size if k else int(size * (1.0 if name == "ser" else .92)))
        fs.append((f, t, d.textlength(t, font=f) + ls * max(0, len(t) - 1)))
    tot = sum(w for _, _, w in fs); x = cx - tot / 2
    for f, t, w in fs:
        if ls:
            for ch in t:
                d.text((x, y), ch, font=f, fill=fill, anchor="lm"); x += d.textlength(ch, font=f) + ls
        else:
            d.text((x, y), t, font=f, fill=fill, anchor="lm"); x += w
    return im

def rule(d, y, pad=110, w=3, col=(42, 29, 20, 180)):
    d.line([pad, y, W - pad, y], fill=col[:3], width=w)

def lines(d, y0, n, gap=58, pad=120):
    for i in range(n):
        y = y0 + i * gap
        d.line([pad, y, W - pad - (300 if i == n - 1 else 0), y], fill=(150, 132, 108), width=3)

def seal(im, cx, cy, label="REGISTERED"):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    d.ellipse([cx - 250, cy - 150, cx + 250, cy + 150], outline=RED + (235,), width=12)
    d.ellipse([cx - 222, cy - 124, cx + 222, cy + 124], outline=RED + (235,), width=4)
    ov = ov.rotate(9, resample=Image.BICUBIC, center=(cx, cy))
    im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
    im = draw_text(im, label, cx, cy - 6, None, 58, (190, 46, 36), ls=7)
    im = draw_text(im, "SUB-REGISTRAR OFFICE", cx, cy + 56, None, 25, (170, 60, 50), ls=4)
    return im

def doc(title, odia, sub, nlines, seeded, stamp):
    im, d = base(seeded)
    rule(d, 300); rule(d, 312, w=1)
    im = draw_text(im, title, W // 2, 158, "ser", 62, INK, ls=6)
    im = draw_text(im, odia, W // 2, 248, None, 76, (122, 28, 22))
    im = draw_text(im, sub, W // 2, 384, "ser", 34, SUB)
    d = ImageDraw.Draw(im); lines(d, 486, nlines)
    d.line([180, 1066, 560, 1066], fill=(120, 104, 84), width=3)
    im = draw_text(im, "PURCHASER", 370, 1104, None, 27, SUB, ls=4)
    if stamp: im = seal(im, int(W * .60), int(H * .76))
    else:
        d = ImageDraw.Draw(im)
        for i in range(0, 360, 30):
            pass
        d.rectangle([int(W * .40), int(H * .68), int(W * .40) + 340, int(H * .68) + 200], outline=(150, 132, 108), width=5)
        im = draw_text(im, "NO SEAL", int(W * .40) + 170, int(H * .68) + 100, None, 31, (150, 132, 108), ls=6)
    return im

def plate(odia, en, w=512, h=320):
    im = Image.new("RGB", (w, h), (231, 215, 178)); d = ImageDraw.Draw(im)
    d.rectangle([8, 8, w - 9, h - 9], outline=(168, 122, 48), width=10)
    im = draw_text(im, odia, w // 2, int(h * .46), None, 96, (58, 36, 16))
    im = draw_text(im, en, w // 2, int(h * .80), None, 29, (138, 90, 18), ls=5)
    return im

if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "tex"), exist_ok=True)
    doc("AGREEMENT FOR SALE", "ବିକ୍ରୟ ଚୁକ୍ତିନାମା", "Advance paid  ·  balance on registry", 7, 6, False)\
        .save(os.path.join(HERE, "tex", "agr.png"))
    doc("SALE DEED", "ବିକ୍ରୟ ଦଲିଲ", "Executed and registered before the Sub-Registrar", 8, 4, True)\
        .save(os.path.join(HERE, "tex", "deed.png"))
    plate("ଆଉ ଜଣେ", "ALREADY REGISTERED").save(os.path.join(HERE, "tex", "name2.png"))
    plate("୨୫ ଲକ୍ଷ", "PLOT PRICE").save(os.path.join(HERE, "tex", "p25.png"))
    plate("୫ ଲକ୍ଷ", "ADVANCE PAID").save(os.path.join(HERE, "tex", "p5.png"))
    print("ok")
