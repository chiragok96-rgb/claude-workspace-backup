"""Silhouette figures for video 5. Eight-head human proportions, built from a skeleton with tapered
capsules, each person given their own stance so they do not read as the same mannequin.
Writes tex/fig_*.png - soft black alpha masks used as upright, sun-shadowing planes in the Blender land."""
import os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); TEX = os.path.join(HERE, "tex")
os.makedirs(TEX, exist_ok=True)
W, H = 900, 1500
Y0, YH = 50, H - 100                      # crown to sole

def cap(d, p0, p1, r0, r1, n=24):
    (x0, y0), (x1, y1) = p0, p1
    a = math.atan2(y1 - y0, x1 - x0); pts = []
    for i in range(n + 1):
        th = a + math.pi / 2 + math.pi * i / n; pts.append((x0 + r0 * math.cos(th), y0 + r0 * math.sin(th)))
    for i in range(n + 1):
        th = a - math.pi / 2 + math.pi * i / n; pts.append((x1 + r1 * math.cos(th), y1 + r1 * math.sin(th)))
    d.polygon(pts, fill=255)
def blob(d, c, rx, ry, rot=0.0, n=44):
    pts = []
    for i in range(n):
        th = 2 * math.pi * i / n; x, y = rx * math.cos(th), ry * math.sin(th)
        pts.append((c[0] + x * math.cos(rot) - y * math.sin(rot), c[1] + x * math.sin(rot) + y * math.cos(rot)))
    d.polygon(pts, fill=255)

# the standing skeleton, in fractions of total height from the crown
BASE = {"head": (.000, .064), "neck": (.000, .148), "shL": (.086, .190), "shR": (-.086, .188),
        "chest": (.000, .280), "hip": (.000, .470), "hipL": (.044, .472), "hipR": (-.044, .470),
        "kneeL": (.048, .720), "ankL": (.054, .955), "kneeR": (-.044, .722), "ankR": (-.052, .957),
        "elL": (.112, .395), "haL": (.116, .530), "elR": (-.112, .397), "haR": (-.116, .532)}
# these read as a cast shadow seen from above, so the limbs carry real mass: wire-thin arms and legs
# were what made the first pass look like a stick figure.
R = {"head_x": .053, "head_y": .068, "neck": .032, "chest": .076, "waist": .058, "yoke": .036,
     "uarm": .034, "farm": .026, "hand": .026, "thigh": .052, "calf": .037}

def draw(d, over=None, lean=0.0, b=1.0, hair=None, prop=None):
    S = dict(BASE)
    if over: S.update(over)
    def P(k):
        x, y = S[k]; return (W / 2 + (x + lean * (0.47 - y)) * YH, Y0 + y * YH)
    r = {k: v * YH for k, v in R.items()}
    for s, h, k, a, th in (("hipR", "hipR", "kneeR", "ankR", 1), ("hipL", "hipL", "kneeL", "ankL", 1)):
        cap(d, P(h), P(k), r["thigh"] * b, r["calf"] * b); cap(d, P(k), P(a), r["calf"] * b, r["calf"] * .52)
        ax, ay = P(a); sg = 1 if S[a][0] >= 0 else -1
        d.polygon([(ax - 14, ay - 8), (ax + 30 * sg, ay - 2), (ax + 32 * sg, ay + 16), (ax - 16, ay + 16)], fill=255)
    cap(d, P("hip"), P("chest"), r["waist"] * b, r["chest"] * b)        # the trunk
    cap(d, P("shR"), P("shL"), r["yoke"] * b, r["yoke"] * b)            # shoulders, sloped by the pose
    cap(d, P("chest"), P("neck"), r["chest"] * b, r["neck"])
    blob(d, P("head"), r["head_x"], r["head_y"])
    if hair: hair(d, P)
    for s, e, h in (("shR", "elR", "haR"), ("shL", "elL", "haL")):
        cap(d, P(s), P(e), r["uarm"] * b + 6, r["uarm"]); cap(d, P(e), P(h), r["uarm"], r["farm"])
        blob(d, P(h), r["hand"] * .8, r["hand"])
    if prop: prop(d, P, r)

FIGS = {}
def F(n):
    def deco(fn): FIGS[n] = fn; return fn
    return deco

@F("fig_grand")              # stooped on a stick, dhoti, weight on the stick side
def _(d):
    def hair(d, P):
        hx, hy = P("head"); blob(d, (hx - 30, hy - 26), 26, 18, -.35)
    def prop(d, P, r):
        hx, hy = P("hip")
        d.polygon([(hx - 70, hy - 20), (hx + 66, hy - 26), (hx + 86, hy + 210), (hx - 92, hy + 214)], fill=255)
        sx, sy = P("haL"); d.line([(sx + 4, sy - 26), (sx + 38, sy + 430)], fill=255, width=26)
    draw(d, {"head": (.052, .074), "neck": (.034, .156), "shL": (.100, .204), "shR": (-.058, .196),
             "chest": (.022, .280), "hip": (-.016, .474), "hipL": (.028, .476), "hipR": (-.058, .474),
             "kneeL": (.040, .724), "ankL": (.050, .957), "kneeR": (-.070, .726), "ankR": (-.082, .958),
             "elL": (.132, .386), "haL": (.132, .522), "elR": (-.084, .404), "haR": (-.070, .536)},
         lean=.115, b=.88, hair=hair, prop=prop)

@F("fig_father")             # upright, weight on one leg, a gamcha over the shoulder, one hand out
def _(d):
    def prop(d, P, r):
        sx, sy = P("shL")
        d.polygon([(sx - 6, sy - 34), (sx + 30, sy - 30), (sx + 22, sy + 250), (sx - 16, sy + 244)], fill=255)
    draw(d, {"shL": (.088, .182), "shR": (-.084, .196), "hip": (.012, .470), "hipL": (.056, .470), "hipR": (-.034, .474),
             "kneeL": (.062, .722), "ankL": (.066, .956), "kneeR": (-.056, .726), "ankR": (-.070, .958),
             "elL": (.128, .370), "haL": (.188, .436), "elR": (-.102, .400), "haR": (-.098, .534)},
         b=1.04, prop=prop)

@F("fig_broker")             # a phone at the ear, a case hanging from the other hand
def _(d):
    def prop(d, P, r):
        hx, hy = P("haR")
        d.rounded_rectangle([hx - 52, hy + 24, hx + 50, hy + 146], 10, fill=255)
        d.rounded_rectangle([hx - 12, hy + 2, hx + 8, hy + 30], 6, fill=255)
    draw(d, {"shL": (.084, .194), "shR": (-.082, .186), "hip": (-.010, .470), "hipL": (.034, .472), "hipR": (-.052, .470),
             "kneeL": (.044, .722), "ankL": (.050, .956), "kneeR": (-.058, .722), "ankR": (-.064, .956),
             "elL": (.122, .352), "haL": (.056, .206), "elR": (-.100, .398), "haR": (-.098, .530)},
         b=.94, prop=prop)

@F("fig_arch")               # hard hat, a rolled drawing under one arm, the other hand reading the plot
def _(d):
    def hair(d, P):
        hx, hy = P("head"); blob(d, (hx, hy - 30), 62, 42)
        d.polygon([(hx - 70, hy - 22), (hx + 78, hy - 28), (hx + 82, hy - 6), (hx - 72, hy + 0)], fill=255)
    def prop(d, P, r):
        rx, ry = P("haR"); cap(d, (rx - 76, ry - 72), (rx + 30, ry + 24), 16, 16)
    draw(d, {"shL": (.090, .186), "shR": (-.088, .192), "hipL": (.044, .472), "hipR": (-.050, .470),
             "kneeL": (.050, .722), "ankL": (.058, .956), "kneeR": (-.058, .724), "ankR": (-.068, .957),
             "elL": (.128, .356), "haL": (.172, .290), "elR": (-.098, .392), "haR": (-.072, .486)},
         b=1.06, hair=hair, prop=prop)

@F("fig_amin")               # a cap and a ranging rod, leaning in over the ground
def _(d):
    def hair(d, P):
        hx, hy = P("head")
        d.polygon([(hx - 60, hy - 34), (hx + 62, hy - 42), (hx + 66, hy - 18), (hx - 60, hy - 12)], fill=255)
    def prop(d, P, r):
        rx, ry = P("haL"); d.rectangle([rx - 9, ry - 420, rx + 10, ry + 350], fill=255)
    draw(d, {"head": (.034, .070), "neck": (.020, .152), "shL": (.096, .192), "shR": (-.072, .190),
             "hipL": (.044, .472), "hipR": (-.050, .470), "kneeL": (.054, .722), "ankL": (.060, .956),
             "kneeR": (-.062, .724), "ankR": (-.074, .957),
             "elL": (.124, .372), "haL": (.122, .512), "elR": (-.104, .396), "haR": (-.102, .532)},
         lean=.05, b=.98, hair=hair, prop=prop)

for name, fn in FIGS.items():
    im = Image.new("L", (W, H), 0); fn(ImageDraw.Draw(im))
    im = im.filter(ImageFilter.GaussianBlur(1.3))
    bb = im.getbbox()
    if bb: im = im.crop(bb)
    rgba = Image.new("RGBA", im.size, (7, 6, 5, 0)); rgba.putalpha(im)
    rgba.save(os.path.join(TEX, name + ".png")); print(name, rgba.size)
    # The cast-shadow decal. A real shadow is sharp where the body touches the ground and softens and
    # weakens the further it is thrown, so the penumbra is graded along the length instead of one flat
    # blur: the feet stay crisp and the head end melts into the soil.
    pad = Image.new("L", (im.width + 150, im.height + 150), 0); pad.paste(im, (75, 75))
    hgt = pad.height
    ramp = np.linspace(1.0, 0.0, hgt, dtype=np.float32)[:, None]      # 1 at the head end, 0 at the feet
    acc = np.zeros((hgt, pad.width), np.float32)
    wsum = np.zeros((hgt, 1), np.float32)
    for lo, hi, rad in ((0.00, 0.30, 2.5), (0.22, 0.58, 7.0), (0.50, 0.84, 15.0), (0.76, 1.01, 26.0)):
        w = np.clip((ramp - lo) / (hi - lo), 0, 1) * np.clip((hi - ramp) / (hi - lo) + 1, 0, 1)
        w = np.clip(np.minimum(w, 1.0), 0, 1)
        acc += np.asarray(pad.filter(ImageFilter.GaussianBlur(rad)), np.float32) * w
        wsum += w
    sh = acc / np.maximum(wsum, 1e-3)
    sh *= (1.0 - 0.26 * ramp ** 1.6)                                   # and it fades as it is thrown
    out = Image.new("RGBA", pad.size, (3, 2, 2, 0))
    out.putalpha(Image.fromarray(np.clip(sh, 0, 255).astype(np.uint8), "L"))
    out.save(os.path.join(TEX, name + "_sh.png"))
