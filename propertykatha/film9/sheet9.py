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
 (0.93, 1.74, "he is standing on the land he has just bought", "A"),
 (2.50, 3.20, "the sale deed, registered: the seal presses in", "A"),
 (3.77, 4.40, "the bank counter at the near edge of the plot", "A"),
 (5.23, 6.02, "the loan application, refused - LOAN DECLINED", "A"),
 (6.57, 7.40, "the record of rights rises off the soil", ""),
 (8.17, 9.40, "the owner row, in red pen: the old owner's name", ""),
 (10.30, 11.40, "he looks down at the papers he is holding", "B"),
 (12.00, 13.00, "a red pen strikes the old name out", ""),
 (13.53, 14.40, "his own name written in above it, in blue ink", ""),
 (15.20, 16.00, "that correction struck out: no pen changes a patta", ""),
 (16.97, 18.00, "the sub-registrar office rises out of the ground", ""),
 (18.30, 19.20, "the tahasil rises beside it", ""),
 (19.47, 20.40, "Form 3 lifts off the sub-registrar's step", ""),
 (21.20, 22.10, "and lands at the tahasil", ""),
 (23.13, 24.00, "the mutation case file opens on the step", ""),
 (25.17, 26.40, "the case register: old name, new name, status", ""),
 (27.77, 29.20, "the case is open - the name is still not changed", ""),
 (30.67, 31.80, "an objection is filed before the tahasildar", ""),
 (32.93, 33.50, "month after month; the file does not move", ""),
 (34.53, 35.20, "CASE REJECTED pressed across the notice", ""),
 (36.17, 37.00, "the patta again, small: his name still absent", "HERO"),
 (37.93, 38.80, "a red line through FOR SALE - he cannot sell either", "HERO"),
 (39.67, 40.40, "the land clears: so, after the registry", ""),
 (40.87, 41.60, "slip ONE goes into the soil", ""),
 (41.70, 42.60, "a phone comes up over it", ""),
 (43.10, 44.00, "the menu resolves to Mutation Case Status", ""),
 (44.73, 45.40, "the case screen: number, date, status running", ""),
 (45.90, 46.60, "slip TWO", ""),
 (47.17, 47.90, "the status now reads stalled", ""),
 (49.37, 50.80, "a certified copy of the deed goes to the counter", "D"),
 (51.20, 51.90, "slip THREE", ""),
 (52.10, 52.60, "the third step begins", ""),
 (53.87, 55.10, "the new record of rights - his name, green stamp", ""),
 (55.80, 56.40, "check the patta after the registry, not at loan time", ""),
 (57.77, 59.00, "deed and patta side by side, the gap closing", "E"),
 (60.70, 62.00, "the file tied shut with tape: keep this", ""),
 (64.13, 66.00, "the end card", ""),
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
