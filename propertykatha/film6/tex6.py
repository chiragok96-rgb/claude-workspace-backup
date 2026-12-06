"""Video 5 plate art: the number cards that get composited over the land, the survey grid, the
blueprint mesh and the record-of-rights extract. Ivory card, gold rule, Odia hero line, small gold label."""
import os, sys, math
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "film2"))
_a = sys.argv; sys.argv = ["compose", "/tmp/_unused", "0"]
import compose as C
sys.argv = _a
TEX = os.path.join(HERE, "tex"); os.makedirs(TEX, exist_ok=True)
INK, GOLD, SUB = (44, 32, 18), (168, 123, 44), (120, 102, 76)

def runs(s):
    out = []
    for ch in s:
        k = C.is_odia(ch)
        if out and out[-1][0] == k: out[-1][1] += ch
        else: out.append([k, ch])
    return out
def line(d, s, cx, cy, size, fill, ls=0, latin=C.IT6, odia=C.OD7):
    fs = []
    for k, t in runs(s):
        f = C.font(odia if k else latin, size if k else int(size * .94))
        fs.append((f, t, d.textlength(t, font=f) + ls * max(0, len(t) - 1)))
    x = cx - sum(w for _, _, w in fs) / 2
    for f, t, w in fs:
        if ls:
            for ch in t: d.text((x, cy), ch, font=f, fill=fill, anchor="lm"); x += d.textlength(ch, font=f) + ls
        else: d.text((x, cy), t, font=f, fill=fill, anchor="lm"); x += w

def card(od, en, fn, w=1400, h=560, big=None):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([8, 8, w - 9, h - 9], 20, fill=(243, 236, 221, 251), outline=(188, 150, 82, 255), width=7)
    d.rounded_rectangle([26, 26, w - 27, h - 27], 12, outline=(205, 173, 115, 120), width=2)
    line(d, od, w // 2, int(h * .40), big or 92, INK)
    d.line([(w * .34, h * .60), (w * .66, h * .60)], fill=GOLD + (190,), width=3)
    line(d, en, w // 2, int(h * .745), 38, GOLD, ls=8)
    im.save(os.path.join(TEX, fn + ".png")); print(fn, im.size)

card("୧ ଡିସିମିଲ୍ = ୪୩୫ ବର୍ଗଫୁଟ", "1 DECIMAL = 435 SQ FT", "s435")
card("୧ ଗୁଣ୍ଠ = ଅଢ଼େଇ ଡିସିମିଲ୍", "1 GUNTHA = 2.5 DECIMAL", "sgun")
card("ମାଣ ଅଞ୍ଚଳ ଅନୁସାରେ ବଦଳେ", "MAANA VARIES BY REGION", "smaa")
card("ବାପାଙ୍କ ୨ ଗୁଣ୍ଠ", "THE FATHER'S 2 GUNTHA", "s2g")
card("୫ ଡିସିମିଲ୍ = ୨,୧୭୮ ବର୍ଗଫୁଟ", "2 GUNTHA = 5 DECIMAL", "s2178")
card("୩୩ × ୬୬ ଫୁଟ", "33 x 66 FT - OPEN COURTYARD", "s3366", big=118)
card("୨୨ × ୯୯ ଫୁଟ", "22 x 99 FT - A LONG CORRIDOR", "s2299", big=118)
card("ଉଭୟ ହେଉଛି ୫ ଡିସିମିଲ୍", "SAME AREA, DIFFERENT HOUSE", "sboth")
card("ଏକ ମାଣ = କେତେ ଗୁଣ୍ଠ ?", "COMMENT YOUR DISTRICT", "sq", big=100)
card("ପଟ୍ଟାରେ ରକବା ଦେଖନ୍ତୁ", "CHECK THE AREA ON YOUR PATTA", "spatta")
card("ଅମିନ ଡାକି ମାପି ନିଅନ୍ତୁ", "HAVE AN AMIN MEASURE IT", "samin")
card("କ୍ଷେତ୍ରଫଳ = କେତେ · ଆକାର = କେଉଁ ଘର", "AREA IS HOW MUCH, SHAPE IS WHAT", "sshape", big=66)

# ---- the survey grid: five decimal bands across the plot, gold on transparent -------------------
def grid(fn="grid.png", w=1024, h=2048, rows=5, cols=1):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i in range(rows + 1):
        y = h * i / rows; d.line([(0, y), (w, y)], fill=(236, 198, 120, 236), width=9 if i in (0, rows) else 6)
    for i in range(cols + 1):
        x = w * i / cols; d.line([(x, 0), (x, h)], fill=(236, 198, 120, 236), width=9)
    im.save(os.path.join(TEX, fn)); print(fn, im.size)
def mesh(fn="mesh.png", w=1024, h=2048, nx=11, ny=22):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i in range(nx + 1): d.line([(w * i / nx, 0), (w * i / nx, h)], fill=(214, 226, 236, 150), width=3)
    for i in range(ny + 1): d.line([(0, h * i / ny), (w, h * i / ny)], fill=(214, 226, 236, 150), width=3)
    d.rectangle([2, 2, w - 3, h - 3], outline=(228, 238, 246, 215), width=8)
    im.save(os.path.join(TEX, fn)); print(fn, im.size)
grid(); mesh()

# ---- the patta: a record-of-rights extract with the area row picked out -------------------------
def patta(fn="patta.png", w=1000, h=1320):
    im = Image.new("RGBA", (w, h), (238, 231, 214, 255)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w - 1, h - 1], outline=(176, 158, 124, 255), width=6)
    line(d, "ଅଧିକାର ଅଭିଲେଖ", w // 2, 96, 62, INK)
    line(d, "RECORD OF RIGHTS", w // 2, 158, 30, GOLD, ls=8)
    d.line([(70, 196), (w - 70, 196)], fill=(176, 150, 100, 220), width=3)
    rows = [("ଜିଲ୍ଲା", "DISTRICT"), ("ତହସିଲ", "TAHASIL"), ("ମୌଜା", "MOUZA"), ("ଖତିଆନ ନଂ", "KHATA NO"),
            ("ପ୍ଲଟ୍ ନଂ", "PLOT NO"), ("ରକବା", "AREA"), ("କିସମ", "KISAM")]
    y = 260
    for i, (od, en) in enumerate(rows):
        hot = od == "ରକବା"
        if hot: d.rectangle([54, y - 44, w - 54, y + 52], fill=(250, 240, 206, 255), outline=(198, 158, 80, 255), width=4)
        f = C.font(C.OD7, 46 if hot else 38); d.text((92, y), od, font=f, fill=INK, anchor="lm")
        g = C.font(C.IT6, 21); d.text((92, y + 38), en, font=g, fill=SUB if not hot else GOLD, anchor="lm")
        d.line([(w * .50, y - 30), (w * .50, y + 40)], fill=(190, 172, 140, 160), width=2)
        v = "୦.୦୫୦ ଏକର" if hot else "— — —"
        h2 = C.font(C.OD7 if hot else C.IT6, 44 if hot else 30)
        d.text((w * .54, y + 2), v, font=h2, fill=INK if hot else (150, 138, 116), anchor="lm")
        y += 128
    im = im.filter(ImageFilter.GaussianBlur(0.4))
    im.save(os.path.join(TEX, fn)); print(fn, im.size)
patta()
