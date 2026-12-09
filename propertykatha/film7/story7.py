#!/usr/bin/env python3
"""Image storyboard for film 7 — Stamp Duty & Registration Fee.

Renders one 1080x1920 board per beat into boards/, plus a contact sheet with
the timing, camera and character notes under each board.
"""
import os, math
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1080, 1920
D = os.path.dirname(os.path.abspath(__file__))
FD = os.path.join(D, "..", "film2", "fonts")
OUT = os.path.join(D, "boards"); os.makedirs(OUT, exist_ok=True)

GOLD = (236, 199, 122)
CREAM = (247, 238, 222)
INK = (36, 22, 14)

F_OR = os.path.join(FD, "noto-serif-oriya-oriya-700-normal.ttf")
F_IT = os.path.join(FD, "inter-tight-latin-600-normal.ttf")
F_CG = os.path.join(FD, "cormorant-garamond-latin-600-italic.ttf")
f = lambda p, s: ImageFont.truetype(p, s)


def ground():
    """Warm laterite ground with a raking light shaft — the film's plate look."""
    im = Image.new("RGB", (W, H))
    px = im.load()
    for y in range(H):
        t = y / H
        r = int(118 + 92 * t); g = int(56 + 54 * t); b = int(32 + 32 * t)
        for x in range(W):
            px[x, y] = (r, g, b)
    sh = Image.new("L", (W, H), 0); sd = ImageDraw.Draw(sh)
    sd.polygon([(150, 0), (420, 0), (250, H), (-60, H)], fill=64)
    sd.polygon([(700, 0), (900, 0), (980, H), (640, H)], fill=44)
    im = Image.composite(Image.new("RGB", (W, H), (255, 231, 196)),
                         im, sh.filter(ImageFilter.GaussianBlur(70)))
    vg = Image.new("L", (W, H), 0); vd = ImageDraw.Draw(vg)
    vd.ellipse([-320, -460, W + 320, H + 460], fill=255)
    im = Image.composite(im, Image.new("RGB", (W, H), (46, 20, 12)),
                         vg.filter(ImageFilter.GaussianBlur(190)))
    return im


#: warm ramp — Forma renders cold grey, which fights the laterite plate
RAMP = [(int(38 + 214 * (i / 255) ** 0.88),
         int(20 + 195 * (i / 255) ** 0.95),
         int(12 + 158 * (i / 255) ** 1.05)) for i in range(256)]


def prop(im, name, cx, cy, w, shadow=True, tint=True):
    """Paste a Forma studio render, keying out its pale backdrop."""
    p = os.path.join(D, "props", name + ".png")
    if not os.path.exists(p):
        return
    s = Image.open(p).convert("RGBA")
    px = s.load()
    for y in range(s.height):
        for x in range(s.width):
            r, g, b, a = px[x, y]
            if r > 232 and g > 232 and b > 232:
                px[x, y] = (r, g, b, 0)
    if tint:
        a = s.getchannel("A")
        g = s.convert("L")
        s = Image.merge("RGB", [g.point([c[i] for c in RAMP]) for i in range(3)])
        s = s.convert("RGBA"); s.putalpha(a)
    bb = s.getbbox()
    if bb:
        s = s.crop(bb)
    h = max(1, int(s.height * w / s.width))
    s = s.resize((w, h), Image.LANCZOS)
    if shadow:
        sh = Image.new("RGBA", (w + 120, h + 120), (0, 0, 0, 0))
        sh.paste(Image.new("RGBA", s.size, (30, 12, 6, 120)), (60, 60), s)
        sh = sh.filter(ImageFilter.GaussianBlur(26))
        im.paste(sh, (int(cx - w / 2) - 48, int(cy - h / 2) - 30), sh)
    im.paste(s, (int(cx - w / 2), int(cy - h / 2)), s)


def amount(d, text, cx, cy, size=132, col=GOLD):
    ft = f(F_IT, size)
    tw = d.textlength(text, font=ft)
    for o in ((3, 4), (-3, 4)):
        d.text((cx - tw / 2 + o[0], cy + o[1]), text, font=ft, fill=(40, 18, 10))
    d.text((cx - tw / 2, cy), text, font=ft, fill=col)


def pill(d, text, cx, cy, size=46, pad=34):
    ft = f(F_IT, size)
    tw = d.textlength(text, font=ft)
    d.rounded_rectangle([cx - tw / 2 - pad, cy - 12, cx + tw / 2 + pad, cy + size + 18],
                        radius=(size + 30) / 2, fill=(22, 13, 8), outline=GOLD, width=2)
    d.text((cx - tw / 2, cy), text, font=ft, fill=GOLD)


def _runs(line):
    """Split a line into (text, is_odia) runs — the Oriya font has no Latin glyphs,
    so Latin words must be drawn in Cormorant or they come out as tofu boxes."""
    out, cur, od = [], "", None
    for ch in line:
        o = ("଀" <= ch <= "୿")
        if ch == " " and cur:
            cur += ch; continue
        if od is None or o == od:
            cur += ch; od = o
        else:
            out.append((cur, od)); cur, od = ch, o
    if cur:
        out.append((cur, od))
    return out


def _mixed(d, line, cy, size, fill, shadow=None):
    """Draw one caption line, centred, switching font per script run."""
    fo, fe = f(F_OR, size), f(F_CG, int(size * 1.18))
    runs = [(t, o, (fo if o else fe)) for t, o in _runs(line)]
    total = sum(d.textlength(t, font=ft) for t, _, ft in runs)
    x = W / 2 - total / 2
    for t, o, ft in runs:
        dy = 0 if o else int(size * 0.10)
        if shadow:
            d.text((x + 2, cy + dy + 3), t, font=ft, fill=shadow)
        d.text((x, cy + dy), t, font=ft, fill=(fill if o else GOLD))
        x += d.textlength(t, font=ft)


def caption(im, odia, label):
    """The film's caption block — hero Odia over a small gold latin label."""
    d = ImageDraw.Draw(im)
    fl = f(F_IT, 27)
    y = 300
    for line in odia.split("|"):
        _mixed(d, line, y, 50, CREAM, (28, 12, 6))
        y += 72
    t = " ".join(label.upper())
    tw = d.textlength(t, font=fl)
    d.text((W / 2 - tw / 2, y + 12), t, font=fl, fill=GOLD)


def logo(im):
    d = ImageDraw.Draw(im)
    ft = f(F_IT, 22)
    d.text((56, 56), "PROPERTY", font=ft, fill=(252, 244, 228))
    d.text((56, 82), "KATHA", font=f(F_IT, 26), fill=GOLD)


# beat: (id, t0, t1, odia caption, latin label, builder, note, character)
def b_land(im, d):
    d.rounded_rectangle([210, 980, 880, 1500], radius=10, outline=(236, 222, 200), width=5)
    amount(d, "Rs 10,00,000", W / 2, 1180, 112)
    pill(d, "LAND BOUGHT", W / 2, 1330, 40)

def b_shock(im, d):
    prop(im, "deed", 540, 1120, 520)
    amount(d, "+ Rs 70,000", W / 2, 1450, 118, (255, 176, 120))
    pill(d, "AT THE REGISTRY COUNTER", W / 2, 1610, 36)

def b_govt(im, d):
    prop(im, "govt", 540, 1180, 720)
    for i, x in enumerate((360, 540, 720)):
        d.ellipse([x - 26, 1520 + i * 8, x + 26, 1556 + i * 8], fill=GOLD,
                  outline=(150, 112, 50), width=3)
    pill(d, "THE MONEY GOES TO THE GOVERNMENT", W / 2, 1640, 32)

def b_why(im, d):
    prop(im, "deed", 540, 1150, 500)
    amount(d, "?", W / 2, 1020, 260)

def b_stamp(im, d):
    prop(im, "deed", 540, 1270, 560)
    prop(im, "stamp", 600, 1060, 330)
    amount(d, "5%", 300, 980, 150)
    amount(d, "Rs 50,000", W / 2, 1560, 104)
    pill(d, "STAMP DUTY", W / 2, 1700, 38)

def b_regfee(im, d):
    prop(im, "deed", 540, 1220, 520)
    amount(d, "2%", 300, 960, 150)
    amount(d, "Rs 20,000", W / 2, 1520, 104)
    pill(d, "REGISTRATION FEE", W / 2, 1660, 38)

def b_cheat(im, d):
    prop(im, "deed", 540, 1180, 540)
    amount(d, "Rs 6,00,000", W / 2, 1150, 86, (214, 168, 128))
    d.line([300, 1195, 780, 1195], fill=(214, 92, 64), width=12)
    amount(d, "NA", W / 2, 1520, 170, (255, 150, 110))

def b_bench(im, d):
    prop(im, "board", 540, 1120, 620)
    amount(d, "Rs 10,00,000", W / 2, 1120, 74, INK)
    pill(d, "BENCHMARK VALUE", W / 2, 1520, 38)

def b_higher(im, d):
    d.rounded_rectangle([150, 1080, 500, 1400], radius=12, fill=(60, 30, 18), outline=GOLD, width=3)
    d.rounded_rectangle([580, 980, 930, 1400], radius=12, fill=(96, 58, 28), outline=GOLD, width=5)
    amount(d, "DEED", 325, 1120, 54); amount(d, "6 L", 325, 1210, 86)
    amount(d, "BENCHMARK", 755, 1020, 44); amount(d, "10 L", 755, 1130, 104)
    pill(d, "THE HIGHER ONE DECIDES THE COST", W / 2, 1520, 32)

def b_save(im, d):
    prop(im, "coins", 540, 1180, 420)
    amount(d, "?", W / 2, 1520, 190)

def b_women(im, d):
    prop(im, "deed", 540, 1240, 460)
    amount(d, "7%", 330, 1000, 128, (214, 168, 128))
    d.line([270, 1050, 420, 1050], fill=(214, 92, 64), width=10)
    amount(d, "6%", 740, 980, 168)
    pill(d, "IN HER NAME", W / 2, 1620, 38)

def b_saved(im, d):
    prop(im, "coins", 540, 1140, 400)
    amount(d, "Rs 10,000", W / 2, 1480, 120)
    pill(d, "SAVED", W / 2, 1630, 40)

def b_gift(im, d):
    prop(im, "deed", 540, 1200, 520)
    amount(d, "GIFT DEED", W / 2, 1120, 88)
    amount(d, "FREE ?", W / 2, 1520, 120, (255, 190, 140))

def b_giftno(im, d):
    amount(d, "NA", W / 2, 940, 180, (255, 150, 110))
    d.rounded_rectangle([160, 1180, 520, 1420], radius=12, fill=(70, 36, 20), outline=GOLD, width=3)
    d.rounded_rectangle([560, 1180, 920, 1420], radius=12, fill=(70, 36, 20), outline=GOLD, width=3)
    amount(d, "SON", 340, 1220, 46); amount(d, "7%", 340, 1300, 96)
    amount(d, "DAUGHTER", 740, 1220, 40); amount(d, "6%", 740, 1300, 96)

def b_inherit(im, d):
    prop(im, "deed", 540, 1180, 500)
    amount(d, "0%", W / 2, 1100, 190)
    pill(d, "INHERITED LAND — ONLY MUTATION AT TAHSIL", W / 2, 1560, 30)

def b_igr(im, d):
    d.rounded_rectangle([170, 980, 910, 1420], radius=18, fill=(243, 234, 218), outline=GOLD, width=4)
    amount(d, "CHECK YOUR COST", W / 2, 1090, 60, INK)
    amount(d, "BEFORE REGISTRY", W / 2, 1180, 60, INK)
    pill(d, "IGR ODISHA", W / 2, 1300, 44)

def b_end(im, d):
    d.ellipse([400, 900, 680, 1180], fill=(247, 238, 222), outline=GOLD, width=6)
    amount(d, "PropertyKatha", W / 2, 1250, 96, CREAM)
    pill(d, "FOLLOW", W / 2, 1420, 44)


BEATS = [
 ("01", 0.0, 3.40, "ଆପଣ ଦଶ ଲକ୍ଷ ଦେଇ ଜମି କିଣିଲେ", "you bought land for ten lakh", b_land,
  "Open on the bare plot, same camera as film 6. Price settles in gold.", ""),
 ("02", 3.76, 9.60, "ହେଲେ Registry ବେଳକୁ ଜଣାପଡ଼ିଲା|ଆହୁରି ସତୁରି ହଜାର ଦେବାକୁ ହେବ", "seventy thousand more", b_shock,
  "Push in on the deed. The extra amount slams in on the beat.", "BUYER at the counter, lower left"),
 ("03", 9.99, 12.00, "ଏ ଟଙ୍କା ଯିବ ସରକାରଙ୍କୁ", "the money goes to the government", b_govt,
  "Coins travel from frame bottom up to the building.", ""),
 ("04", 12.53, 16.56, "ହେଲେ କାହିଁକି? ଚାଲନ୍ତୁ ବୁଝିବା", "but why? let us understand", b_why,
  "Question mark blooms, light flash into the next scene.", ""),
 ("05", 16.86, 26.09, "Stamp Duty ମାନେ ଜମି ନିଜ ନାଁରେ|କରିବାର ଖର୍ଚ୍ଚ, ପାଞ୍ଚ ପ୍ରତିଶତ", "stamp duty — five percent", b_stamp,
  "The stamp rises, then strikes the deed. 5% lands, then the rupee figure.", ""),
 ("06", 26.45, 30.85, "ତା'ପରେ Registration Fee|ଦୁଇ ପ୍ରତିଶତ, କୋଡ଼ିଏ ହଜାର", "registration fee — two percent", b_regfee,
  "Receipt prints downward out of the deed.", ""),
 ("07", 31.15, 36.33, "ଦଲିଲରେ କମ୍ ଦାମ୍ ଲେଖି|ଟଙ୍କା ବଞ୍ଚାଇହେବ? ନା", "write a lower price? no", b_cheat,
  "Lower figure written, then struck through. NA hits hard.", "HAND writing on the deed, right side"),
 ("08", 36.62, 42.73, "ସରକାର ପ୍ରତି ଜମିର ଗୋଟିଏ|ସରକାରୀ ଦାମ୍ ଠିକ୍ କରିଛନ୍ତି", "benchmark value", b_bench,
  "Board rises out of the ground on the plot.", ""),
 ("09", 43.03, 50.80, "ଦଲିଲ ଦାମ୍ କମ୍ ହେଲେ ଖର୍ଚ୍ଚ|Benchmark Value ଅନୁସାରେ ଲାଗିବ", "the higher one decides", b_higher,
  "Two cards; the benchmark card grows taller and wins.", ""),
 ("10", 51.10, 54.75, "ଟଙ୍କା ବଞ୍ଚାଇବାକୁ ଚାହାଁନ୍ତି?", "want to save money?", b_save,
  "Coins settle, question mark. Breath before the tip.", ""),
 ("11", 54.75, 58.97, "ଜମି ମା', ପତ୍ନୀ ବା ଝିଅଙ୍କ ନାଁରେ|କିଣନ୍ତୁ, ସାତ ବଦଳରେ ଛଅ ପ୍ରତିଶତ", "seven becomes six percent", b_women,
  "7% struck through, 6% swells beside it.", "MOTHER / WIFE / DAUGHTER, right of centre"),
 ("12", 58.97, 61.64, "ମାନେ ଦଶ ଲକ୍ଷରେ ଦଶ ହଜାର ବଞ୍ଚିବ", "ten thousand saved", b_saved,
  "Coins stack up as the figure counts.", ""),
 ("13", 61.90, 67.66, "ବାପା ପୁଅକୁ ଜମି ଦାନ କଲେ|ତାହାକୁ Gift Deed କୁହାଯାଏ, ମାଗଣା?", "gift deed — is it free?", b_gift,
  "Deed passes from one hand to another.", "FATHER and SON, either side of the deed"),
 ("14", 67.90, 72.40, "ନା, ସେଠି ବି ସାତ ପ୍ରତିଶତ|ଝିଅ ବା ବୋହୂଙ୍କୁ ଦେଲେ ଛଅ ପ୍ରତିଶତ", "son seven, daughter six", b_giftno,
  "Two cards side by side, equal weight.", ""),
 ("15", 72.40, 75.60, "ଉତ୍ତରାଧିକାରରେ ଜମି ପାଇଲେ Stamp Duty ନାହିଁ|କେବଳ ତହସିଲରେ Mutation ଦରକାର", "inheritance — no stamp duty", b_inherit,
  "0% lands clean. Calmest board in the film.", ""),
 ("16", 75.60, 80.00, "Registry ପୂର୍ବରୁ IGR Odisha ରେ|ନିଜ ଜମିର ଖର୍ଚ୍ଚ ଦେଖିନିଅନ୍ତୁ", "check before you register", b_igr,
  "Paper rises to fill half the frame, then the end card.", ""),
 ("17", 80.00, 83.00, "Property ବିଷୟରେ ଜରୁରୀ ତଥ୍ୟ ପାଇଁ|Follow କରନ୍ତୁ", "share and follow", b_end,
  "End card alone — no caption underneath it.", ""),
]


def build():
    thumbs = []
    for bid, t0, t1, odia, label, fn, note, char in BEATS:
        im = ground()
        d = ImageDraw.Draw(im)
        fn(im, d)
        caption(im, odia, label)
        logo(im)
        im.save(os.path.join(OUT, "b%s.jpg" % bid), quality=92)
        thumbs.append((bid, t0, t1, im, note, char))
        print("board", bid)

    # contact sheet: 5 columns, annotated
    cw, ch, gap, cap = 300, 533, 26, 118
    cols = 5
    rows = (len(thumbs) + cols - 1) // cols
    SW = cols * cw + (cols + 1) * gap
    SH = rows * (ch + cap) + (rows + 1) * gap + 150
    sheet = Image.new("RGB", (SW, SH), (22, 17, 14))
    sd = ImageDraw.Draw(sheet)
    sd.text((gap, 46), "PROPERTYKATHA  —  VIDEO 6  —  STAMP DUTY & REGISTRATION FEE",
            font=f(F_IT, 34), fill=GOLD)
    sd.text((gap, 92), "17 beats / 80 s voiceover / 1080x1920 / one continuous camera move",
            font=f(F_IT, 22), fill=(190, 170, 146))
    for i, (bid, t0, t1, im, note, char) in enumerate(thumbs):
        r, c = divmod(i, cols)
        x = gap + c * (cw + gap)
        y = 150 + gap + r * (ch + cap + gap)
        sheet.paste(im.resize((cw, ch), Image.LANCZOS), (x, y))
        sd.rectangle([x, y, x + cw - 1, y + ch - 1], outline=(92, 72, 54))
        sd.text((x, y + ch + 10), "%s   %05.2f - %05.2f s" % (bid, t0, t1),
                font=f(F_IT, 20), fill=GOLD)
        yy = y + ch + 36
        for ln in _wrap(sd, note, f(F_IT, 17), cw):
            sd.text((x, yy), ln, font=f(F_IT, 17), fill=(206, 190, 168)); yy += 21
        if char:
            for ln in _wrap(sd, "CHARACTER: " + char, f(F_IT, 17), cw):
                sd.text((x, yy), ln, font=f(F_IT, 17), fill=(255, 168, 120)); yy += 21
    sheet.save(os.path.join(D, "storyboard7.jpg"), quality=90)
    print("sheet", sheet.size)


def _wrap(d, text, ft, w):
    out, line = [], ""
    for word in text.split():
        t = (line + " " + word).strip()
        if d.textlength(t, font=ft) > w and line:
            out.append(line); line = word
        else:
            line = t
    if line:
        out.append(line)
    return out[:4]


if __name__ == "__main__":
    build()
