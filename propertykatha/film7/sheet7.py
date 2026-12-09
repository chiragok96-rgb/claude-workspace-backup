#!/usr/bin/env python3
"""Lay the caption and figure layer over the rendered beats and build the storyboard sheet.
   python3 sheet7.py
Reads sb/f_NNNNN.png (Cycles, preview scale) and writes boards/ plus storyboard7.jpg."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
D = os.path.dirname(os.path.abspath(__file__))
FD = os.path.join(D, "..", "film2", "fonts")
OUT = os.path.join(D, "boards"); os.makedirs(OUT, exist_ok=True)

GOLD = (236, 199, 122)
CREAM = (247, 238, 222)
f = lambda p, s: ImageFont.truetype(p, s)
F_OR = os.path.join(FD, "noto-serif-oriya-oriya-700-normal.ttf")
F_IT = os.path.join(FD, "inter-tight-latin-600-normal.ttf")
F_CG = os.path.join(FD, "cormorant-garamond-latin-600-italic.ttf")


def _runs(line):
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


def mixed(d, line, cy, size, fill, shadow=(24, 10, 5)):
    """Odia in Noto Serif Oriya, Latin in gold Cormorant — the house caption style."""
    fo, fe = f(F_OR, size), f(F_CG, int(size * 1.18))
    runs = [(t, o, (fo if o else fe)) for t, o in _runs(line)]
    total = sum(d.textlength(t, font=ft) for t, _, ft in runs)
    x = W / 2 - total / 2
    for t, o, ft in runs:
        dy = 0 if o else int(size * 0.10)
        d.text((x + 2, cy + dy + 3), t, font=ft, fill=shadow)
        d.text((x, cy + dy), t, font=ft, fill=(fill if o else GOLD))
        x += d.textlength(t, font=ft)


def amount(d, text, cx, cy, size=120, col=GOLD):
    ft = f(F_IT, size)
    tw = d.textlength(text, font=ft)
    d.text((cx - tw / 2 + 3, cy + 4), text, font=ft, fill=(30, 13, 7))
    d.text((cx - tw / 2, cy), text, font=ft, fill=col)


def pill(d, text, cx, cy, size=40, pad=32):
    ft = f(F_IT, size)
    tw = d.textlength(text, font=ft)
    d.rounded_rectangle([cx - tw / 2 - pad, cy - 12, cx + tw / 2 + pad, cy + size + 18],
                        radius=(size + 30) / 2, fill=(20, 12, 7), outline=GOLD, width=2)
    d.text((cx - tw / 2, cy), text, font=ft, fill=GOLD)


def logo(im):
    d = ImageDraw.Draw(im)
    d.text((56, 56), "PROPERTY", font=f(F_IT, 22), fill=(252, 244, 228))
    d.text((56, 82), "KATHA", font=f(F_IT, 26), fill=GOLD)


def caption(im, odia, label):
    d = ImageDraw.Draw(im)
    y = 290
    for line in odia.split("|"):
        mixed(d, line, y, 50, CREAM)
        y += 72
    t = " ".join(label.upper())
    ft = f(F_IT, 26)
    d.text((W / 2 - d.textlength(t, font=ft) / 2, y + 10), t, font=ft, fill=GOLD)


# --- per-beat figure layer: typography only, the picture is the render ---
def o_land(d):  amount(d, "Rs 10,00,000", W / 2, 1480, 108); pill(d, "LAND BOUGHT", W / 2, 1640)
def o_shock(d): amount(d, "+ Rs 70,000", W / 2, 1460, 112, (255, 178, 122)); pill(d, "AT THE REGISTRY", W / 2, 1630)
def o_govt(d):  pill(d, "THE MONEY GOES TO THE GOVERNMENT", W / 2, 1600, 32)
def o_why(d):   amount(d, "?", W / 2, 1420, 210)
def o_stamp(d): amount(d, "5%", 250, 1300, 140); amount(d, "Rs 50,000", W / 2, 1520, 104); pill(d, "STAMP DUTY", W / 2, 1680)
def o_reg(d):   amount(d, "2%", 250, 1300, 140); amount(d, "Rs 20,000", W / 2, 1520, 104); pill(d, "REGISTRATION FEE", W / 2, 1680)
def o_cheat(d):
    amount(d, "Rs 6,00,000", W / 2, 1380, 80, (216, 172, 132))
    d.line([290, 1428, 790, 1428], fill=(214, 92, 64), width=11)
    amount(d, "NA", W / 2, 1520, 160, (255, 152, 112))
def o_bench(d): pill(d, "BENCHMARK VALUE", W / 2, 1600, 40)
def o_high(d):
    amount(d, "DEED 6 L", 300, 1420, 54, (216, 172, 132))
    amount(d, "BENCHMARK 10 L", 700, 1390, 54)
    pill(d, "THE HIGHER ONE DECIDES", W / 2, 1620, 34)
def o_save(d):  amount(d, "?", W / 2, 1460, 190)
def o_women(d):
    amount(d, "7%", 300, 1340, 116, (216, 172, 132))
    d.line([250, 1396, 400, 1396], fill=(214, 92, 64), width=10)
    amount(d, "6%", 720, 1310, 160)
    pill(d, "IN HER NAME", W / 2, 1650)
def o_saved(d): amount(d, "Rs 10,000", W / 2, 1460, 118); pill(d, "SAVED", W / 2, 1640)
def o_gift(d):  amount(d, "GIFT DEED", W / 2, 1400, 92); amount(d, "FREE ?", W / 2, 1530, 110, (255, 190, 142))
def o_giftno(d):
    amount(d, "NA", W / 2, 1300, 150, (255, 152, 112))
    amount(d, "SON 7%", 300, 1500, 62); amount(d, "DAUGHTER 6%", 730, 1500, 62)
def o_inh(d):   amount(d, "0%", W / 2, 1380, 180); pill(d, "ONLY MUTATION AT TAHSIL", W / 2, 1620, 32)
def o_igr(d):   pill(d, "IGR ODISHA — CHECK BEFORE REGISTRY", W / 2, 1560, 32)
def o_end(d):   amount(d, "PropertyKatha", W / 2, 1300, 96, CREAM); pill(d, "FOLLOW", W / 2, 1460, 44)


BEATS = [
 ("01", 51, 0.0, 3.40, "ଆପଣ ଦଶ ଲକ୍ଷ ଦେଇ ଜମି କିଣିଲେ", "you bought land for ten lakh", o_land,
  "Open on the marked plot. Price settles in gold.", ""),
 ("02", 201, 3.76, 9.60, "ହେଲେ Registry ବେଳକୁ ଜଣାପଡ଼ିଲା|ଆହୁରି ସତୁରି ହଜାର ଦେବାକୁ ହେବ", "seventy thousand more", o_shock,
  "The deed rises out of the plot. The extra amount slams in on the beat.", "BUYER at lower left, on the soil band"),
 ("03", 330, 9.99, 12.00, "ଏ ଟଙ୍କା ଯିବ ସରକାରଙ୍କୁ", "the money goes to the government", o_govt,
  "Registry building rises; coins travel to it.", ""),
 ("04", 435, 12.53, 16.56, "ହେଲେ କାହିଁକି? ଚାଲନ୍ତୁ ବୁଝିବା", "but why? let us understand", o_why,
  "Building sinks, deed returns. Light flash on the cut.", ""),
 ("05", 645, 16.86, 26.09, "Stamp Duty ମାନେ ଜମି ନିଜ ନାଁରେ|କରିବାର ଖର୍ଚ୍ଚ, ପାଞ୍ଚ ପ୍ରତିଶତ", "stamp duty — five percent", o_stamp,
  "The brass stamp lifts, then presses the deed on the beat.", ""),
 ("06", 858, 26.45, 30.85, "ତା'ପରେ Registration Fee|ଦୁଇ ପ୍ରତିଶତ, କୋଡ଼ିଏ ହଜାର", "registration fee — two percent", o_reg,
  "Stamp sinks, the figures change on the same deed.", ""),
 ("07", 1011, 31.15, 36.33, "ଦଲିଲରେ କମ୍ ଦାମ୍ ଲେଖି|ଟଙ୍କା ବଞ୍ଚାଇହେବ? ନା", "write a lower price? no", o_cheat,
  "Lower figure written, struck through. NA hits hard.", "HAND writing on the deed, right of centre"),
 ("08", 1188, 36.62, 42.73, "ସରକାର ପ୍ରତି ଜମିର ଗୋଟିଏ|ସରକାରୀ ଦାମ୍ ଠିକ୍ କରିଛନ୍ତି", "benchmark value", o_bench,
  "The board rises out of the plot behind the deed.", ""),
 ("09", 1407, 43.03, 50.80, "ଦଲିଲ ଦାମ୍ କମ୍ ହେଲେ ଖର୍ଚ୍ଚ|Benchmark Value ଅନୁସାରେ ଲାଗିବ", "the higher one decides", o_high,
  "Two figures weighed against each other on the board.", ""),
 ("10", 1587, 51.10, 54.75, "ଟଙ୍କା ବଞ୍ଚାଇବାକୁ ଚାହାଁନ୍ତି?", "want to save money?", o_save,
  "Board sinks, coin stacks rise. A breath before the tip.", ""),
 ("11", 1704, 54.75, 58.97, "ଜମି ମା', ପତ୍ନୀ ବା ଝିଅଙ୍କ ନାଁରେ|କିଣନ୍ତୁ, ସାତ ବଦଳରେ ଛଅ ପ୍ରତିଶତ", "seven becomes six percent", o_women,
  "7% struck through, 6% swells beside it.", "MOTHER / WIFE / DAUGHTER, right of the coins"),
 ("12", 1809, 58.97, 61.64, "ମାନେ ଦଶ ଲକ୍ଷରେ ଦଶ ହଜାର ବଞ୍ଚିବ", "ten thousand saved", o_saved,
  "A coin stack grows as the figure counts up.", ""),
 ("13", 1944, 61.90, 67.66, "ବାପା ପୁଅକୁ ଜମି ଦାନ କଲେ|ତାହାକୁ Gift Deed କୁହାଯାଏ, ମାଗଣା?", "gift deed — is it free?", o_gift,
  "Coins sink, the deed returns and turns to face the camera.", "FATHER and SON, either side of the deed"),
 ("14", 2103, 67.90, 72.40, "ନା, ସେଠି ବି ସାତ ପ୍ରତିଶତ|ଝିଅ ବା ବୋହୂଙ୍କୁ ଦେଲେ ଛଅ ପ୍ରତିଶତ", "son seven, daughter six", o_giftno,
  "Two figures on the deed, equal weight.", ""),
 ("15", 2220, 72.40, 75.60, "ଉତ୍ତରାଧିକାରରେ ଜମି ପାଇଲେ Stamp Duty ନାହିଁ|କେବଳ ତହସିଲରେ Mutation ଦରକାର", "inheritance — no stamp duty", o_inh,
  "0% lands clean. The calmest board in the film.", ""),
 ("16", 2334, 75.60, 80.00, "Registry ପୂର୍ବରୁ IGR Odisha ରେ|ନିଜ ଜମିର ଖର୍ଚ୍ଚ ଦେଖିନିଅନ୍ତୁ", "check before you register", o_igr,
  "The deed lifts toward camera to fill the frame.", ""),
 ("17", 2445, 80.00, 83.00, "", "", o_end,
  "End card alone — the last caption has cleared.", ""),
]


def wrap(d, text, ft, w):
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


def build():
    thumbs = []
    for bid, fr, t0, t1, odia, label, ov, note, char in BEATS:
        p = os.path.join(D, "sb", "f_%05d.png" % fr)
        if not os.path.exists(p):
            print("missing", p); continue
        im = Image.open(p).convert("RGB").resize((W, H), Image.LANCZOS)
        d = ImageDraw.Draw(im)
        ov(d)
        if odia:
            caption(im, odia, label)
        logo(im)
        im.save(os.path.join(OUT, "b%s.jpg" % bid), quality=92)
        thumbs.append((bid, t0, t1, im, note, char))

    cw, ch, gap, cap = 300, 533, 26, 118
    cols = 5
    rows = (len(thumbs) + cols - 1) // cols
    SW = cols * cw + (cols + 1) * gap
    SH = rows * (ch + cap) + (rows + 1) * gap + 150
    sheet = Image.new("RGB", (SW, SH), (20, 16, 13))
    sd = ImageDraw.Draw(sheet)
    sd.text((gap, 44), "PROPERTYKATHA  —  VIDEO 6  —  STAMP DUTY & REGISTRATION FEE",
            font=f(F_IT, 34), fill=GOLD)
    sd.text((gap, 90), "17 beats / 80 s voiceover / 1080x1920 / one continuous camera, same light as video 5",
            font=f(F_IT, 22), fill=(190, 170, 146))
    for i, (bid, t0, t1, im, note, char) in enumerate(thumbs):
        r, c = divmod(i, cols)
        x = gap + c * (cw + gap)
        y = 150 + gap + r * (ch + cap + gap)
        sheet.paste(im.resize((cw, ch), Image.LANCZOS), (x, y))
        sd.rectangle([x, y, x + cw - 1, y + ch - 1], outline=(94, 74, 56))
        sd.text((x, y + ch + 10), "%s   %05.2f - %05.2f s" % (bid, t0, t1), font=f(F_IT, 20), fill=GOLD)
        yy = y + ch + 36
        for ln in wrap(sd, note, f(F_IT, 17), cw):
            sd.text((x, yy), ln, font=f(F_IT, 17), fill=(206, 190, 168)); yy += 21
        if char:
            for ln in wrap(sd, "CHARACTER: " + char, f(F_IT, 17), cw):
                sd.text((x, yy), ln, font=f(F_IT, 17), fill=(255, 168, 120)); yy += 21
    sheet.save(os.path.join(D, "storyboard7.jpg"), quality=90)
    print("sheet", sheet.size, len(thumbs), "boards")


if __name__ == "__main__":
    build()
