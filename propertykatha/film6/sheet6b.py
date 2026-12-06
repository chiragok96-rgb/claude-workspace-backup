"""Contact sheet for video 5: the Cycles beats with the overlay cards composited on, labelled."""
import os, sys, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import ov6
H = os.path.dirname(os.path.abspath(__file__))
SRC = sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, "bl")
B = [(30, "1.0", "The plot, rope and pegs - the family"), (96, "3.2", "The broker arrives - guntha"),
     (165, "5.5", "DECIMAL - the gold survey grid"), (255, "8.5", "SQUARE FEET - blueprint mesh"),
     (345, "11.5", "One land, four measures"), (480, "16.0", "1 decimal = 435 sq ft"),
     (585, "19.5", "1 guntha = 2.5 decimal"), (675, "22.5", "Maana varies by region"),
     (810, "27.0", "The father's 2 guntha"), (945, "31.5", "= 5 decimal = 2,178 sq ft"),
     (1140, "38.0", "The architect: length and width?"), (1260, "42.0", "33 x 66 - open courtyard house"),
     (1380, "46.0", "22 x 99 - the same area, long"), (1440, "48.0", "Same area, different house"),
     (1500, "50.0", "The open house again"), (1560, "52.0", "The narrow corridor house"),
     (1695, "56.5", "Check the area on the patta"), (1815, "60.5", "The amin measures it"),
     (1890, "63.0", "Area is how much, shape is what"), (1995, "66.5", "1 maana = how many guntha?"),
     (2130, "71.0", "Follow - end card")]
TW, TH, PAD, LAB, COLS = 200, 356, 12, 42, 5
F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 12)
FB = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 12)
ims = []
for n, tt, txt in B:
    p = os.path.join(SRC, "f_%05d.png" % n)
    if not os.path.exists(p): print("missing", n); continue
    im = Image.open(p).convert("RGB")
    if im.size != (1080, 1920): im = im.resize((1080, 1920), Image.LANCZOS)
    fr = np.asarray(im).astype(np.float32).copy()
    jp = p[:-4] + ".json"
    ov6.ov(fr, n / 30.0, json.load(open(jp)) if os.path.exists(jp) else {})
    ims.append((Image.fromarray(np.clip(fr, 0, 255).astype(np.uint8)).resize((TW, TH), Image.LANCZOS), tt, txt))
rows = (len(ims) + COLS - 1) // COLS; CW, CH = TW + PAD * 2, TH + LAB + PAD * 2
sh = Image.new("RGB", (CW * COLS, CH * rows), (14, 11, 9)); d = ImageDraw.Draw(sh)
for i, (im, tt, txt) in enumerate(ims):
    x, y = (i % COLS) * CW + PAD, (i // COLS) * CH + PAD
    sh.paste(im, (x, y)); d.text((x, y + TH + 6), "%d   %s s" % (i + 1, tt), font=FB, fill=(226, 184, 102))
    d.text((x, y + TH + 23), txt[:38], font=F, fill=(176, 166, 150))
sh.save(os.path.join(H, "storyboard.jpg"), quality=93); print("storyboard.jpg", sh.size, len(ims))
