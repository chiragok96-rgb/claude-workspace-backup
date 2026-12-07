"""Video 5 ("one land, four measures") caption layer + compositor.
Captions are timed to the measured voice (film6/asr_chunks.txt). Hero band y=360/380; the number
cards live low at y~1150, so the two never meet. Nothing below y ~ 1470.
  python3 cap6.py <out_dir> <frame ranges>         render finished frames
  python3 cap6.py <out_dir> --stills DIR           composite onto storyboard stills"""
import os, sys, json, numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "film2"))
_argv = sys.argv; sys.argv = ["compose", "/tmp/_unused", "0"]
import compose as C
sys.argv = _argv
from compose import Block, blit, ss, cl, eo, W, H, GOLD
import ov6
FPS = 30; RED = (232, 120, 96); NF = 2208                      # 73.6 s
MAXW, MAXL = 950, 900                                          # nothing ever touches the frame edge
def fit(text, size, maxw=MAXW):
    while size > 22 and C.line_mask(text, size)[0].width - int(size * .70) > maxw: size -= 2
    return size
def fitlab(text, size=25):
    while size > 14 and C.label_mask(text, size)[0].width > MAXL: size -= 1
    return size
# ---- end card -----------------------------------------------------------------------------------
# film6's own, larger than the shared one in film2/compose.py, which films 1-4 still use untouched.
# The owner wanted the sign-off to land properly: a wider cream glow, a logo half as big again, the
# name and the follow pill scaled with it, and the whole block sitting on the centre line with the
# screen empty around it.
from PIL import ImageDraw as _ID
_EC_NAME = Block(hero="PropertyKatha", size=104, latin=C.CG6, lscale=1.0, color=(59, 36, 22), dark=True, backing=0)
_EC_SUB = Block(label="ODISHA PROPERTY, EXPLAINED", labcol=(122, 82, 38), labsize=30, dark=True, backing=0)
_EC_FOLLOW = Block(label="FOLLOW", labcol=(240, 217, 160), labsize=33, dark=True, backing=0)
_EC_GY, _EC_GH = 300, 980
_eyy, _exx = np.mgrid[0:_EC_GH, 0:W].astype(np.float32)
_EC_GLOW = np.clip((1 - np.sqrt(((_exx - W / 2) / 760) ** 2 + ((_eyy - _EC_GH * 0.46) / 500) ** 2)) * 1.75, 0, 1) ** 0.85

def end_card6(fr, a):
    if a <= 0: return
    y0 = _EC_GY + (1 - a) * 14
    gl = (_EC_GLOW * 0.985 * a)[..., None]
    sl = fr[int(y0) - 150:int(y0) - 150 + _EC_GH]; n = sl.shape[0]
    sl[...] = sl * (1 - gl[:n]) + np.array([248, 238, 218], np.float32) * gl[:n]
    LS = 290
    lg = Image.open(C.LOGO).convert("RGBA").resize((LS, LS), Image.LANCZOS)
    la = np.asarray(lg).astype(np.float32); lx, ly = W // 2 - LS // 2, int(y0) + 8
    F = fr[ly:ly + LS, lx:lx + LS]; al = la[..., 3:4] / 255 * a
    F[...] = F * (1 - al) + la[..., :3] * al
    ring = Image.new("L", (LS + 16, LS + 16), 0)
    _ID.Draw(ring).ellipse((3, 3, LS + 12, LS + 12), outline=255, width=4)
    ra = np.asarray(ring).astype(np.float32)[..., None] / 255 * a * 0.9
    F2 = fr[ly - 8:ly - 8 + LS + 16, lx - 8:lx - 8 + LS + 16]
    F2[...] = F2 * (1 - ra) + np.array([231, 196, 126], np.float32) * ra
    for blk, by in ((_EC_NAME, int(y0) + 402), (_EC_SUB, int(y0) + 450)):
        blit(fr, blk, W / 2, by, alpha=a)
    pw, ph, py = 300, 82, int(y0) + 486
    pill = Image.new("L", (pw, ph), 0)
    _ID.Draw(pill).rounded_rectangle((0, 0, pw - 1, ph - 1), radius=41, fill=255)
    pa = np.asarray(pill).astype(np.float32)[..., None] / 255 * a
    F3 = fr[py:py + ph, W // 2 - pw // 2:W // 2 + pw // 2]
    F3[...] = F3 * (1 - pa) + np.array([59, 36, 22], np.float32) * pa
    blit(fr, _EC_FOLLOW, W / 2, py + ph / 2, alpha=a)

CAPS = []
def cap(t0, t1, y, mode="sweep", glint=False, din=0.45, dout=0.3, **kw):
    if "hero" in kw: kw["size"] = fit(kw["hero"], kw.get("size", 88))
    if kw.get("label"): kw["labsize"] = fitlab(kw["label"])
    kw.setdefault("backing", 0.0)
    CAPS.append((t0, t1, Block(**kw), y, dict(mode=mode, glint=glint, din=din, dout=dout)))

cap(0.07, 1.90, 360, hero="ଜେଜେ କହୁଥିଲେ ମାଣରେ", size=78, label="GRANDFATHER SAID IT IN MAANA", dout=.14)
cap(2.20, 3.98, 360, hero="ବାପା କହୁଥିଲେ ଗୁଣ୍ଠରେ", size=78, label="FATHER SAID IT IN GUNTHA", din=.35, dout=.14)
cap(4.24, 6.30, 360, hero="Broker କହୁଛନ୍ତି ଡିସିମିଲ୍‌ରେ", size=68, label="THE BROKER SAYS IT IN DECIMAL", din=.35, dout=.14)
cap(6.58, 9.86, 360, hero="ଆଉ Architect ପଚାରୁଛନ୍ତି — Square Feet କେତେ?", size=50,
    label="AND THE ARCHITECT ASKS - HOW MANY SQUARE FEET?", din=.35)
cap(10.26, 12.18, 360, mode="hard", glint=True, hero="ଗୋଟିଏ ଜମି, ଚାରି ହିସାବ!", size=84, color=GOLD,
    label="ONE LAND, FOUR MEASURES")
cap(12.45, 13.34, 360, hero="ଚାଲନ୍ତୁ ବୁଝିବା", size=92, label="LET'S UNDERSTAND IT", dout=.18)
cap(14.40, 18.18, 360, hero="ଏକ ଡିସିମିଲ୍ ମାନେ ପାଖାପାଖି ୪୩୫ Square Feet", size=50,
    label="ONE DECIMAL IS ABOUT 435 SQUARE FEET")
cap(18.50, 20.74, 360, hero="ଏକ ଗୁଣ୍ଠ ମାନେ ଅଢ଼େଇ ଡିସିମିଲ୍", size=62, label="ONE GUNTHA IS TWO AND A HALF DECIMAL", din=.35)
cap(20.99, 23.78, 360, hero="ଆଉ ମାଣର ହିସାବ, ଅଞ୍ଚଳ ଅନୁସାରେ ବଦଳେ", size=52, label="AND MAANA CHANGES FROM REGION TO REGION")
cap(24.08, 28.02, 380, hero="ବାପାଙ୍କ ଦୁଇ ଗୁଣ୍ଠ ଜମିରେ ପୁଅ ଘର କରିବାକୁ ଗଲା", size=48,
    label="A SON GOES TO BUILD ON HIS FATHER'S TWO GUNTHA")
cap(28.15, 30.18, 380, hero="ଦୁଇ ଗୁଣ୍ଠ ମାନେ ପାଞ୍ଚ ଡିସିମିଲ୍", size=66, label="TWO GUNTHA IS FIVE DECIMAL", dout=.14)
cap(30.31, 33.24, 380, glint=True, hero="ଅର୍ଥାତ୍ ଦୁଇ ହଜାର ଏକ ଶହ ଅଠସ୍ତରି Square Feet", size=46, color=GOLD,
    label="THAT IS 2,178 SQUARE FEET", din=.35)
cap(33.63, 35.88, 380, hero="ହେଲେ Architect ଆଉ ଗୋଟେ କଥା ପଚାରିଲେ", size=52, label="BUT THE ARCHITECT ASKED ONE MORE THING")
cap(36.11, 38.34, 380, mode="hard", hero="ଜମିର ଲମ୍ବ ଆଉ ଓସାର କେତେ?", size=64, label="WHAT IS ITS LENGTH AND WIDTH?")
cap(38.56, 40.02, 380, hero="କାହିଁକି? ଦେଖନ୍ତୁ", size=90, label="WHY? LOOK -", dout=.16)
cap(40.20, 43.56, 380, hero="୩୩ ବାଇ ୬୬ ଫୁଟ୍‌ର ଜମି ବି ପାଞ୍ଚ ଡିସିମିଲ୍", size=50, label="A 33 x 66 FT PLOT IS FIVE DECIMAL")
cap(43.96, 47.21, 380, hero="୨୨ ବାଇ ଅନେଶତ ଫୁଟ୍‌ର ଜମି ବି ପାଞ୍ଚ ଡିସିମିଲ୍", size=48, label="A 22 x 99 FT PLOT IS ALSO FIVE DECIMAL")
cap(47.33, 48.48, 380, mode="hard", glint=True, hero="ରକବା ସମାନ", size=98, color=GOLD, label="THE AREA IS THE SAME")
cap(48.68, 50.54, 380, hero="ହେଲେ ଗୋଟିଏରେ ଖୋଲାମେଲା ଘର", size=62, label="BUT ONE GIVES AN OPEN HOUSE", dout=.14)
cap(50.63, 52.69, 380, mode="hard", hero="ଆଉ ଗୋଟିଏରେ ସରୁ ଗଳି ଭଳି ଘର!", size=58,
    label="AND THE OTHER, A HOUSE LIKE A NARROW LANE", labcol=RED)
cap(52.82, 55.02, 380, hero="ତେଣୁ ଜମି କିଣିବା ହେଉ କି ଘର କରିବା", size=56, label="SO WHETHER YOU BUY LAND OR BUILD")
cap(55.11, 56.60, 380, glint=True, hero="ପଟ୍ଟାରେ ରକବା ଦେଖନ୍ତୁ", size=76, color=GOLD, label="CHECK THE AREA ON YOUR PATTA", din=.35)
cap(56.66, 59.56, 380, hero="ଆଉ ଅମିନଙ୍କୁ ଡାକି ଲମ୍ବ-ଓସାର ମାପି ନିଅନ୍ତୁ", size=48,
    label="AND HAVE AN AMIN MEASURE THE LENGTH AND WIDTH")
cap(59.67, 61.99, 380, hero="କାରଣ ରକବା କହେ କେତେ ଜମି", size=66, label="BECAUSE AREA TELLS YOU HOW MUCH LAND")
cap(62.05, 64.17, 380, glint=True, hero="ଲମ୍ବ-ଓସାର କହେ କେମିତି ଘର", size=66, color=GOLD,
    label="LENGTH AND WIDTH TELL YOU WHAT HOUSE", din=.35)
cap(64.43, 68.02, 400, hero="ଆପଣଙ୍କ ଅଞ୍ଚଳରେ ଏକ ମାଣ ମାନେ କେତେ ଗୁଣ୍ଠ?", size=48,
    label="HOW MANY GUNTHA IS ONE MAANA WHERE YOU LIVE?")
cap(68.08, 69.10, 400, hero="Comment ରେ ଜଣାନ୍ତୁ", size=86, label="TELL US IN THE COMMENTS", dout=.2)
cap(69.24, 71.30, 400, hero="Property ବିଷୟରେ ଏମିତି ଜରୁରୀ ତଥ୍ୟ ପାଇଁ Follow କରନ୍ତୁ", size=46,
    label="FOLLOW FOR MORE PROPERTY ESSENTIALS")

_SCRIM = None
def scrim(fr, a=1.0):
    """a soft top gradient so the hero line and its gold label always read against sky or trees"""
    global _SCRIM
    if _SCRIM is None:
        y = np.arange(H, dtype=np.float32)
        k = np.clip((620.0 - y) / 620.0, 0, 1) ** 1.5
        _SCRIM = (k * 0.52)[:, None, None]
    fr *= (1.0 - _SCRIM * a)

def captions(fr, t):
    if CAPS: scrim(fr)
    for t0, t1, blk, y, o in CAPS:
        if t < t0 or t > t1: continue
        aout = 1 - ss(t1 - o["dout"], t1, t)
        if o["mode"] == "hard":
            k = eo((t - t0) / .12); blit(fr, blk, W / 2, y, alpha=k * aout, scale=1.06 - .06 * k)
        else:
            k = eo((t - t0) / o["din"]); g = cl((t - t0 - o["din"]) / .7) if o["glint"] and t - t0 > o["din"] else -1
            blit(fr, blk, W / 2, y, alpha=min(1, k * 1.4) * aout, sweep=k,
                 dy=12 * (1 - k) - 6 * (1 - aout), glint=g if 0 <= g < 1 else -1)
    # the card waits for the last caption to clear: the two never share the screen
    end_card6(fr, ss(71.50, 72.10, t) * (1 - ss(73.52, 73.60, t)))

CYC = os.path.join(HERE, "cycles")
def base(f):
    im = Image.open(os.path.join(CYC, "f_%05d.png" % f)).convert("RGB")
    if im.size != (W, H): im = im.resize((W, H), Image.LANCZOS)   # frames render at 0.62 scale
    fr = C.grade(im, f).astype(np.float32)
    jp = os.path.join(CYC, "f_%05d.json" % f)
    ov6.ov(fr, f / FPS, json.load(open(jp)) if os.path.exists(jp) else {})
    return fr
def frame(f):
    fr = base(f).copy(); captions(fr, f / FPS)
    if f >= NF - 16:                                           # loop: the tail dissolves into frame 0
        f0 = base(0).copy(); captions(f0, 0.0); k = ss(NF - 16.5, NF - 1, f); fr = fr * (1 - k) + f0 * k
    return fr
def one(args):
    outd, f = args; o = os.path.join(outd, "f_%05d.jpg" % f)
    if os.path.exists(o): return
    Image.fromarray(np.clip(frame(f), 0, 255).astype(np.uint8)).save(o, quality=96, subsampling=0)
def still(args):
    outd, sd, name = args
    f = int(name[2:7]); t = f / FPS
    im = Image.open(os.path.join(sd, name)).convert("RGB")
    if im.size != (W, H): im = im.resize((W, H), Image.LANCZOS)
    fr = C.grade(im, 1).astype(np.float32).copy()
    jp = os.path.join(sd, name[:-4] + ".json")
    ov6.ov(fr, t, json.load(open(jp)) if os.path.exists(jp) else {})
    captions(fr, t)
    Image.fromarray(np.clip(fr, 0, 255).astype(np.uint8)).save(os.path.join(outd, name[:-4] + ".jpg"), quality=94, subsampling=0)

if __name__ == "__main__":
    outd = sys.argv[1]; os.makedirs(outd, exist_ok=True)
    from multiprocessing import Pool
    if "--stills" not in sys.argv:
        fs = []
        for part in sys.argv[2].split(","):
            a, b = (part.split("-") + [part])[:2]; fs += range(int(a), int(b) + 1)
        with Pool(4) as p: p.map(one, [(outd, f) for f in fs], chunksize=6)
        print("done", len(fs)); raise SystemExit
    sd = sys.argv[sys.argv.index("--stills") + 1]
    jobs = [(outd, sd, n) for n in sorted(os.listdir(sd)) if n.startswith("f_") and n.endswith(".png")]
    with Pool(4) as p: p.map(still, jobs)
    print("done", len(jobs))
