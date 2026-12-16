"""film9 2D layer: captions, the patta, Form 3, the case folder, the phone, the stamps and the end card,
composited over the Cycles frames and anchored with the projected points Blender wrote beside each PNG.
  python3 ov9.py <src-dir> <dst-dir>          MARK=1 also draws the green-screen placement marks.
Everything is drawn here, nothing is a pre-baked image, so a line can be re-cut without re-rendering."""
import os, sys, math, json, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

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
ORIYA_B = "/usr/share/fonts/truetype/noto/NotoSansOriya-Bold.ttf"
ORIYA_R = "/usr/share/fonts/truetype/noto/NotoSansOriya-Regular.ttf"
LAT_B   = os.path.join(FD, "inter-tight-latin-600-normal.ttf")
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
    lines, cur = [], []
    for wd, a in words:
        trial = cur + [(wd, a)]
        wtot = sum(measure(d, w_, px) for w_, _ in trial) + (len(trial) - 1) * px * 0.26
        if wtot > maxw and cur:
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
def paper(w, h, radius=10):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius, fill=PAPER + (255,))
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius, outline=(205, 193, 170, 255), width=2)
    return im

def place(im, art, cx, cy, a=1.0, rot=0.0, shadow=True):
    if a <= 0.005: return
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

def rows_doc(title, sub, rows, hi=None, hi_col=None, w=620, rowh=58):
    """the Record of Rights sheet: Odia field name large, English small under it, dashes where empty,
    and at most one row lit. Generic - no emblem, no department name, no URL."""
    h = 150 + rowh * len(rows) + 34
    im = paper(w, h, 8); d = ImageDraw.Draw(im)
    tw = measure(d, title, 34)
    draw_runs(d, (w - tw) / 2, 40, title, 34, INK)
    fe = F(LAT_R, 17); sp = 3
    tw2 = sum(d.textlength(c, font=fe) + sp for c in sub) - sp
    x = (w - tw2) / 2
    for c in sub: d.text((x, 92), c, font=fe, fill=INK2); x += d.textlength(c, font=fe) + sp
    d.line([(48, 124), (w - 48, 124)], fill=(188, 160, 104), width=2)
    y = 150
    for i, (od, en, val) in enumerate(rows):
        if hi == i:
            col = hi_col or (250, 243, 214)
            d.rounded_rectangle([40, y - 6, w - 40, y + rowh - 12], 6, fill=col + (255,),
                                outline=(188, 160, 104, 255), width=2)
        draw_runs(d, 58, y, od, 24, INK if hi != i else INK)
        d.text((58, y + 30), en, font=F(LAT_R, 14), fill=INK2)
        d.line([(w * 0.56, y + 2), (w * 0.56, y + rowh - 20)], fill=(205, 193, 170), width=1)
        if val:
            draw_runs(d, w * 0.60, y + 2, val, 24, INK if hi != i else (124, 46, 28))
        else:
            d.text((w * 0.60, y + 8), "— — —", font=F(LAT_R, 20), fill=(176, 164, 146))
        y += rowh
    return im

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
    pts = [(368, 98), (404, 92), (424, 110), (430, 142), (412, 170), (386, 178), (358, 166), (346, 134), (352, 110)]
    d.polygon(pts, fill=(118, 86, 44, 255))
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
    d = ImageDraw.Draw(im)
    # --- the sale deed, flat on the plot
    a = pulse(2.00, 2.45, 2.95, 3.30, t) + pulse(11.30, 11.70, 16.00, 16.40, t)
    if a > 0.01:
        dp = paper(300, 210, 8); dd = ImageDraw.Draw(dp)
        draw_runs(dd, 26, 24, "ବିକ୍ରୟ ଦଲିଲ", 28, INK)
        dd.text((26, 64), "SALE DEED", font=F(LAT_R, 15), fill=INK2)
        dd.line([(26, 92), (274, 92)], fill=(206, 192, 166), width=2)
        for i in range(3): dd.line([(26, 112 + i * 18), (250 - i * 40, 112 + i * 18)], fill=(214, 202, 180), width=4)
        sk = ss(2.40, 2.90, t)
        if sk > 0.02:
            dd.ellipse([196, 128, 276, 196], outline=(120, 58, 40, int(230 * sk)), width=5)
            dd.ellipse([206, 138, 266, 186], outline=(120, 58, 40, int(110 * sk)), width=2)
        # kept to the right of the plot: the man stands left of centre in both windows this paper is up
        cx, cy = A(pts, "plot", 218, 24)
        place(im, dp, min(cx, 900), min(cy, 1180), min(1.0, a), rot=-6)
    # --- the loan slip, refused
    a = pulse(4.40, 4.85, 6.05, 6.45, t)
    if a > 0.01:
        sp_ = paper(360, 180, 8); sd = ImageDraw.Draw(sp_)
        draw_runs(sd, 26, 22, "ଋଣ ଆବେଦନ", 26, INK)
        sd.text((26, 60), "LOAN APPLICATION", font=F(LAT_R, 14), fill=INK2)
        for i in range(3): sd.line([(26, 96 + i * 20), (300 - i * 50, 96 + i * 20)], fill=(214, 202, 180), width=4)
        st = ss(5.00, 5.45, t)
        if st > 0.02:
            s_ = stamp("ମନା", RED, 40, 250, 90)
            sp_.alpha_composite(Image.merge("RGBA", s_.split()[:3] + (s_.split()[3].point(lambda v: int(v * st)),)),
                                (62, 50))
        bx, by = A(pts, "bank", 0, -150)
        place(im, sp_, bx, max(by, 1240), a, rot=-4)
    # --- the patta
    def patta_at(cx, cy, a, rows, hi, col, scale=1.0, gold_ring=False):
        if a <= 0.01: return
        doc = rows_doc("ଅଧିକାର ଅଭିଲେଖ", "RECORD OF RIGHTS", rows, hi, col)
        if scale != 1.0:
            doc = doc.resize((int(doc.width * scale), int(doc.height * scale)), Image.LANCZOS)
        if gold_ring:
            dd = ImageDraw.Draw(doc)
            y0 = int((150 + 58 * 5 - 8) * scale); y1 = int((150 + 58 * 6 - 14) * scale)
            dd.rounded_rectangle([int(34 * scale), y0, doc.width - int(34 * scale), y1], 8,
                                 outline=(196, 150, 60, 255), width=4)
        place(im, doc, cx, cy, a)
    a = pulse(6.90, 7.60, 9.10, 9.60, t)
    patta_at(540, 1090, a, PATTA_ROWS, 5, (250, 230, 224), 1.0)
    a = pulse(12.60, 13.10, 16.00, 16.40, t)
    patta_at(748, 1030, a, PATTA_ROWS, 5, (250, 230, 224), 0.80)
    a = pulse(24.00, 24.60, 26.20, 26.70, t)
    patta_at(726, 1130, a, PATTA_ROWS, 5, (250, 243, 214), 0.78, gold_ring=True)
    # the hero window: the owner's 790 px cutout owns the lower-left, so the patta goes upper-right
    a = pulse(35.30, 35.95, 38.60, 39.00, t)
    patta_at(762, 876, a, PATTA_ROWS, 5, (250, 230, 224), 0.72)
    a = pulse(52.60, 53.30, 55.10, 55.60, t)
    patta_at(540, 1070, a, NEW_ROWS, 5, (226, 244, 228), 0.98)
    a = pulse(56.50, 57.10, 59.00, 59.50, t)
    patta_at(812, 1046, a, NEW_ROWS, 5, (226, 244, 228), 0.60)
    # --- the deed and the patta side by side at the payoff, with the bridge closing
    a = pulse(56.50, 57.10, 59.00, 59.50, t)
    if a > 0.01:
        dp = paper(230, 160, 8); dd = ImageDraw.Draw(dp)
        draw_runs(dd, 20, 18, "ଦଲିଲ", 26, INK)
        dd.text((20, 54), "DEED", font=F(LAT_R, 13), fill=INK2)
        dd.ellipse([150, 86, 212, 140], outline=(120, 58, 40, 220), width=4)
        place(im, dp, 560, 1058, a, rot=-5)
        k = ss(57.40, 58.40, t)
        if k > 0.02:
            d.line([(678, 1046), (678 + 72 * k, 1046)], fill=GOLD + (int(230 * a),), width=7)
    # --- Form 3 flying from the sub-registrar to the tahasil
    k = ss(20.30, 22.05, t)
    a = pulse(20.25, 20.60, 21.95, 22.35, t)
    if a > 0.01:
        rx, ry = A(pts, "reg", 0, -40); tx, ty = A(pts, "tah", 0, -40)
        cx = rx + (tx - rx) * k; cy = ry + (ty - ry) * k - 150 * math.sin(math.pi * k)
        fp = paper(180, 126, 6); fd = ImageDraw.Draw(fp)
        fd.text((18, 16), "FORM", font=F(LAT_B, 26), fill=INK)
        fd.text((96, 12), "3", font=F(SER_B, 44), fill=(150, 112, 44))
        for i in range(3): fd.line([(18, 70 + i * 16), (150 - i * 30, 70 + i * 16)], fill=(214, 202, 180), width=3)
        place(im, fp, cx, cy, a, rot=-18 + 36 * k)
    # --- the mutation case folder on the tahasil step
    a = pulse(22.30, 22.95, 35.10, 35.50, t)
    if a > 0.01:
        seal = GREEN if t > 51.6 else None
        fo = folder("ମ୍ୟୁଟେସନ Case", "CASE OPENED", seal=seal)
        fx, fy = A(pts, "tah", -30, 190)
        place(im, fo, min(max(fx, 300), 780), min(max(fy, 820), 1180), a, rot=-3)
        # an error page and an objection slip drop onto it
        e = pulse(29.40, 30.10, 33.90, 34.30, t)
        if e > 0.01:
            ep = paper(190, 140, 6); ed = ImageDraw.Draw(ep)
            for i in range(4): ed.line([(18, 30 + i * 22), (160 - i * 20, 30 + i * 22)], fill=(214, 202, 180), width=4)
            ed.ellipse([96, 44, 168, 96], outline=RED + (235,), width=5)
            place(im, ep, min(max(fx, 300), 780) - 150, min(max(fy, 820), 1180) + 30, e, rot=-14)
        o = pulse(30.40, 31.10, 33.90, 34.30, t)
        if o > 0.01:
            c = chip("ଆପତ୍ତି", (132, 40, 30), (250, 228, 222), 24)
            place(im, c, min(max(fx, 300), 780) + 150, min(max(fy, 820), 1180) - 90, o, rot=8)
        s = ss(34.05, 34.45, t) * (1 - ss(35.00, 35.40, t))
        if s > 0.01:
            st_ = stamp("ଖାରଜ", RED, 46, 330, 112)
            place(im, st_, min(max(fx, 300), 780), min(max(fy, 820), 1180), s, rot=-9, shadow=False)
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
        place(im, strip, 540, 700, a, shadow=False)
    # --- the three gold numerals on the slabs
    for i, (ta, tb, num) in enumerate(((40.55, 45.50, "୧"), (45.58, 50.95, "୨"), (50.92, 55.30, "୩"))):
        a = pulse(ta, ta + 0.45, tb - 0.30, tb + 0.15, t)
        if a > 0.01:
            cx, cy = A(pts, "s%d" % (2 - i), 0, 0)
            c = chip(num, (84, 60, 20), (250, 243, 214), 40, (28, 10))
            place(im, c, cx, cy, a)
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
        cx, cy = A(pts, "s0", 0, -210)
        place(im, ph, min(max(cx, 300), 780), min(max(cy, 820), 1180), min(1.0, a))
    # --- the deed copy travelling to the tahasil counter
    a = pulse(47.90, 48.40, 50.70, 51.10, t)
    if a > 0.01:
        k = ss(48.30, 50.40, t)
        sx, sy = A(pts, "s1", -120, -60); tx, ty = A(pts, "tah", -195, 120)
        cx = sx + (tx - sx) * k; cy = sy + (ty - sy) * k - 120 * math.sin(math.pi * k)
        dp = paper(210, 150, 6); dd = ImageDraw.Draw(dp)
        draw_runs(dd, 18, 16, "ଦଲିଲ କପି", 24, INK)
        dd.text((18, 50), "DEED COPY", font=F(LAT_R, 13), fill=INK2)
        for i in range(3): dd.line([(18, 80 + i * 18), (170 - i * 34, 80 + i * 18)], fill=(214, 202, 180), width=4)
        place(im, dp, cx, cy, a, rot=-10 + 20 * k)
    # --- save mark pressed into the land
    a = pulse(59.30, 59.95, 62.00, 62.45, t)
    if a > 0.01:
        c = chip("Save", (84, 60, 20), (250, 243, 214), 34, (34, 14))
        cx, cy = A(pts, "plot", 0, 60)
        place(im, c, cx, min(cy, 1200), a)
    # --- end card
    a = ss(62.30, 63.10, t)
    if a > 0.01:
        place(im, endcard(a), 540, 980, a)
    # --- captions last, so nothing is ever drawn over a line
    for (t0, t1, od, en) in CAPS:
        if t0 - 0.4 <= t <= t1 + 0.4: caption(im, d, t, od, en, t0, t1)

# Each window's planned cutout, in the pixels of the delivered 1080x1920 frame. The sizes come from
# the owner's own published cut (mid-ground 350-610 px, hero 790 px) - not from where a 1.7 m person
# would actually project, which is about 90 px from this camera.
FIGPLAN = {"A": (0.40, 6.90, 430), "B": (9.70, 15.80, 470), "D": (47.90, 51.00, 340), "E": (56.40, 59.20, 400)}
HERO = (35.00, 39.00, 16, 1118, 500, 1913)

def pools(im, t, pts):
    """a soft contact pool under each pasted figure, sized to the cutout rather than to a 1.7 m man,
    so his people sit on the soil instead of hovering over it"""
    for k, (t0, t1, hpx) in FIGPLAN.items():
        a = pulse(t0, t0 + 0.55, t1 - 0.45, t1, t)
        f = pts.get("f_" + k)
        if a <= 0.01 or not f: continue
        fx, fy = f[0] * W, f[1] * H
        wpx = int(hpx * 0.42)
        pool = Image.new("L", (wpx * 2, int(wpx * 0.74)), 0)
        pd = ImageDraw.Draw(pool)
        pd.ellipse([0, 0, pool.width - 1, pool.height - 1], fill=150)
        pool = pool.filter(ImageFilter.GaussianBlur(wpx * 0.17))
        lay = Image.merge("RGBA", (Image.new("L", pool.size, 14), Image.new("L", pool.size, 10),
                                   Image.new("L", pool.size, 8), pool.point(lambda v: int(v * a))))
        # the sun sits behind camera-left, so the pool sits slightly to the lower right of the feet
        im.alpha_composite(lay, (int(fx - pool.width / 2 + wpx * 0.22), int(fy - pool.height / 2 + hpx * 0.045)))

TAG = {"A": "A", "B": "B", "D": "D", "E": "E"}
HEROW = (35.0, 39.0)
def box_for(k, pts):
    t0, t1, hpx = FIGPLAN[k]
    f = pts.get("f_" + k)
    if not f: return None
    fx, fy = f[0] * W, f[1] * H
    wpx = hpx * 0.42
    return (int(fx - wpx / 2), int(fy - hpx), int(fx + wpx / 2), int(fy), int(fx), int(fy), hpx)

def marks(im, t, pts):
    d = ImageDraw.Draw(im, "RGBA")
    for k in TAG:
        t0, t1, hpx = FIGPLAN[k]
        if not (t0 <= t <= t1): continue
        b = box_for(k, pts)
        if not b: continue
        x0, y0, x1, y1, fx, fy, hp = b
        d.rectangle([x0, y0, x1, y1], outline=(255, 214, 92, 230), width=3)
        d.ellipse([fx - 7, fy - 7, fx + 7, fy + 7], fill=(255, 214, 92, 255))
        d.text((x0, y0 - 28), "%s   %d x %d px   feet (%d, %d)" % (k, x1 - x0, hp, fx, fy),
               font=F(LAT_B, 21), fill=(255, 214, 92, 255))
    if HERO[0] <= t <= HERO[1]:
        d.rectangle([HERO[2], HERO[3], HERO[4], HERO[5]], outline=(255, 120, 90, 230), width=4)
        d.text((HERO[2] + 10, HERO[3] - 30), "HERO (to camera)  484 x 795 px  cropped at frame bottom",
               font=F(LAT_B, 21), fill=(255, 150, 110, 255))
    d.rectangle([60, 520, 1020, 1840], outline=(120, 220, 255, 90), width=2)
    d.text((66, 490), "SAFE BOX - nothing of ours leaves this", font=F(LAT_B, 18), fill=(120, 220, 255, 170))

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
