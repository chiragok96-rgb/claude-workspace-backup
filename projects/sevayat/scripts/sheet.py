# Contact sheet of the turnaround. Run with the PIL venv.
import sys, os
from PIL import Image, ImageDraw, ImageFont
SRC = sys.argv[1]; OUT = sys.argv[2]
ORDER = [("front", "FRONT"), ("q34", "THREE-QUARTER"), ("side", "SIDE"), ("back", "BACK"),
         ("upper", "SHOULDERS"), ("face", "FACE")]
ims = [(Image.open(os.path.join(SRC, n + ".png")).convert("RGB"), t)
       for n, t in ORDER if os.path.exists(os.path.join(SRC, n + ".png"))]
H = 980; PAD = 14; LAB = 34
sc = [(im.resize((max(1, int(im.width * H / im.height)), H), Image.LANCZOS), t) for im, t in ims]
W = sum(i.width for i, _ in sc) + PAD * (len(sc) + 1)
sheet = Image.new("RGB", (W, H + LAB + PAD * 2), (18, 16, 15))
d = ImageDraw.Draw(sheet)
try: f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 19)
except Exception: f = ImageFont.load_default()
x = PAD
for im, t in sc:
    sheet.paste(im, (x, PAD))
    d.text((x + 4, PAD + H + 7), t, font=f, fill=(206, 176, 124))
    x += im.width + PAD
sheet.save(OUT, quality=94)
print("WROTE", OUT, sheet.size)
