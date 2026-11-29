"""Court notice paper texture (fictional, generic: no emblem, no real court name)."""
import os, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
H = os.path.dirname(os.path.abspath(__file__)); FD = os.path.join(H, "..", "film2", "fonts")
def F(n, s): return ImageFont.truetype(os.path.join(FD, n + ".ttf"), s, layout_engine=ImageFont.Layout.RAQM)
W, Hh = 1240, 1754
rng = np.random.default_rng(3)
base = np.ones((Hh, W, 3)) * np.array([238, 229, 208]) + rng.normal(0, 3, (Hh, W, 1))
yy, xx = np.mgrid[0:Hh, 0:W]; v = ((xx - W / 2) / W) ** 2 + ((yy - Hh / 2) / Hh) ** 2
base *= (1 - 0.18 * v[..., None])
im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
ink = (38, 30, 26)
def c(y, txt, f, col=ink): w = d.textlength(txt, font=f); d.text(((W - w) / 2, y), txt, font=f, fill=col)
c(120, "IN THE COURT OF THE CIVIL JUDGE", F("noto-serif-latin-600-normal", 44))
c(190, "( Senior Division )", F("cormorant-garamond-latin-600-italic", 40))
d.line((140, 270, W - 140, 270), fill=ink, width=3); d.line((140, 280, W - 140, 280), fill=ink, width=1)
c(330, "NOTICE", F("noto-serif-latin-600-normal", 120))
c(500, "ବଣ୍ଟନ ମାମଲା", F("noto-serif-oriya-oriya-700-normal", 92), (120, 22, 18))
c(640, "Partition Suit  No.  ____ / 2026", F("noto-serif-latin-600-normal", 40))
f2 = F("noto-serif-latin-600-normal", 34)
for i, ln in enumerate(["Plaintiff :  Daughter of the late land-owner", "Defendant :  Son  &  the purchaser",
                        "Schedule :  the suit land and the house", "               being built thereon"]):
    d.text((170, 760 + i * 66, ), ln, font=f2, fill=ink)
for i in range(7):
    y = 1060 + i * 58; d.line((170, y, W - 170 - (260 if i == 6 else 0), y), fill=(150, 140, 125), width=3)
# red seal (generic ring + text, no emblem)
s = Image.new("RGBA", (420, 420), (0, 0, 0, 0)); sd = ImageDraw.Draw(s); red = (168, 30, 26, 215)
sd.ellipse((10, 10, 410, 410), outline=red, width=12); sd.ellipse((48, 48, 372, 372), outline=red, width=5)
fs = F("noto-serif-latin-600-normal", 54); t = "STAY"; w = sd.textlength(t, font=fs); sd.text((210 - w / 2, 150), t, font=fs, fill=red)
fs2 = F("noto-serif-latin-600-normal", 30); t = "ORDER  ON  SALE"; w = sd.textlength(t, font=fs2); sd.text((210 - w / 2, 228), t, font=fs2, fill=red)
s = s.rotate(-14, resample=Image.BICUBIC).filter(ImageFilter.GaussianBlur(1.1))
im.paste(s, (720, 1240), s)
d.text((170, 1560), "By order", font=F("cormorant-garamond-latin-600-italic", 46), fill=ink)
d.line((170, 1640, 520, 1640), fill=ink, width=2)
im.save(os.path.join(H, "tex", "court.png")); print("ok")
