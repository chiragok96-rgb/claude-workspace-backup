"""Build the film9 image storyboard: one numbered panel per beat, with its time and what it shows.
  python3 sheet9.py <panel-dir> <out.jpg>"""
import os, sys, glob
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
FD = os.path.join(HERE, "..", "film2", "fonts")
LAT_B = os.path.join(FD, "inter-tight-latin-600-normal.ttf")
LAT_R = os.path.join(FD, "inter-tight-latin-500-normal.ttf")
SER   = os.path.join(FD, "cormorant-garamond-latin-600-normal.ttf")
GOLD, INK, BG = (236, 199, 122), (232, 226, 214), (16, 13, 11)

BEATS = [
 (0.11, 1.74, "posts and rope snap in, one by one", "A"),
 (2.03, 2.95, "sale deed falls flat, seal presses in", ""),
 (3.34, 4.21, "the bank counter rises at the front edge", ""),
 (4.43, 6.02, "loan slip slides out, refusal stamps across it", ""),
 (6.33, 6.81, "everything dims, one shaft picks out a spot", ""),
 (7.07, 9.24, "the PATTA rises - the name row is the old owner's", "A"),
 (9.64, 10.94, "a line of light runs from the man to the paper", "B"),
 (11.33, 12.66, "the sealed deed lifts and glows", "B"),
 (12.87, 14.22, "arrow deed-to-patta; the name flashes, stays old", "B"),
 (14.53, 15.85, "the arrow snaps and both halves fall", "B"),
 (16.14, 17.76, "the deed becomes slab ONE of three", ""),
 (18.02, 18.55, "slab two begins to lift", ""),
 (18.75, 20.15, "the sub-registrar office rises", ""),
 (20.31, 22.09, "FORM 3 flies across to the tahasil", ""),
 (22.37, 23.91, "the mutation case folder opens", ""),
 (24.16, 26.16, "the patta beside it, name row ringed gold", ""),
 (26.39, 29.16, "slab two is missing: case open is not name changed", ""),
 (29.42, 31.94, "an error page and an objection slip drop on it", ""),
 (32.13, 33.75, "months run past; the folder does not move", ""),
 (33.99, 35.09, "KHARAJ slams across the folder", ""),
 (35.38, 36.95, "patta returns, his name still absent", "HERO"),
 (37.11, 38.78, "the sale board is pushed back out; chain on the rope", "HERO"),
 (39.02, 40.31, "the three slabs clear and relight", ""),
 (40.61, 41.13, "slab one, gold numeral ONE", ""),
 (41.33, 42.06, "a phone rises out of slab one", ""),
 (42.22, 44.01, "the menu resolves to Mutation Case Status", ""),
 (44.17, 45.33, "the row expands: case no., date, status", ""),
 (45.63, 46.17, "slab two, gold numeral TWO", ""),
 (46.61, 47.75, "the status chip turns amber", ""),
 (47.96, 50.80, "a deed copy travels to the tahasil counter", "D"),
 (50.98, 51.44, "slab three, gold numeral THREE", ""),
 (51.67, 52.52, "the folder closes, a green seal lands", ""),
 (52.67, 55.05, "the NEW patta - his own name, in gold", ""),
 (55.34, 56.28, "the bank counter returns, dim, and sinks", ""),
 (56.52, 59.03, "deed and patta side by side, bridge closing", "E"),
 (59.36, 62.07, "a save mark presses into the land", ""),
 (62.32, 65.96, "the end card rises", ""),
]
TW, TH, PAD, LAB, COLS = 208, 370, 14, 64, 5
def font(p, px):
    try: return ImageFont.truetype(p, px)
    except Exception: return ImageFont.load_default()
def wrap(d, s, f, w):
    out, cur = [], ""
    for word in s.split():
        t = (cur + " " + word).strip()
        if d.textlength(t, font=f) > w and cur: out.append(cur); cur = word
        else: cur = t
    if cur: out.append(cur)
    return out[:3]
if __name__ == "__main__":
    src, out = sys.argv[1], sys.argv[2]
    ps = sorted(glob.glob(os.path.join(src, "f_*.png")))
    rows = (len(BEATS) + COLS - 1) // COLS
    W = COLS * TW + PAD * (COLS + 1)
    H = rows * (TH + LAB) + PAD * (rows + 1) + 92
    S = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(S)
    d.text((PAD + 2, 22), "PropertyKatha - Mutation / Patta / Bhulekh", font=font(SER, 46), fill=GOLD)
    d.text((PAD + 4, 72), "one shot, no cut - 66.3 s - Blender / Cycles on the laterite land",
           font=font(LAT_R, 19), fill=(150, 142, 130))
    fn, ft, fd_ = font(LAT_B, 26), font(LAT_B, 17), font(LAT_R, 15)
    for i, (a, b, desc, who) in enumerate(BEATS):
        r, c = divmod(i, COLS)
        x = PAD + c * (TW + PAD); y = 92 + PAD + r * (TH + LAB + PAD)
        if i < len(ps):
            im = Image.open(ps[i]).convert("RGB").resize((TW, TH), Image.LANCZOS)
            S.paste(im, (x, y))
        else:
            d.rectangle([x, y, x + TW, y + TH], fill=(30, 26, 22))
        d.rectangle([x, y, x + TW - 1, y + TH - 1], outline=(62, 54, 44))
        d.text((x + 2, y + TH + 4), "%02d" % (i + 1), font=fn, fill=GOLD)
        d.text((x + 38, y + TH + 11), "%05.2f - %05.2f" % (a, b), font=ft, fill=(206, 196, 180))
        if who:
            col = (255, 150, 110) if who == "HERO" else (255, 214, 92)
            tw = d.textlength(who, font=ft)
            d.rounded_rectangle([x + TW - tw - 16, y + TH + 8, x + TW - 2, y + TH + 30], 6, outline=col)
            d.text((x + TW - tw - 8, y + TH + 11), who, font=ft, fill=col)
        for j, ln in enumerate(wrap(d, desc, fd_, TW - 6)):
            d.text((x + 2, y + TH + 32 + j * 17), ln, font=fd_, fill=(176, 168, 156))
    S.save(out, quality=92)
    print("storyboard", out, S.size)
