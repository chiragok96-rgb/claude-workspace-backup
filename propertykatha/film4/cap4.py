"""Video 3 (Legal heirs) compositor: Cycles story (cycles/, frames 0-695) -> wet hand-off -> three.js desk (frames/, 657-1917),
grade, caption layer (film2/compose.py system), send icon, end card, loop dissolve into frame 0.
  python3 cap4.py <out_dir> <frames "a-b,c"> [--stills DIR]   (stills: s_TTTTT.png named in 1/100 s, composited alone)"""
import os, sys, numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "film2"))
_argv = sys.argv; sys.argv = ["compose", "/tmp/_unused", "0"]
import compose as C
sys.argv = _argv
from compose import Block, blit, ss, cl, eo, W, H, CG6I, GOLD, IVORY
FPS = 30; NF = 1917; CYC = os.path.join(HERE, "cycles"); PAP = os.path.join(HERE, "frames")
import timing4 as TM
import ov4
H0, H1 = TM.HAND0, TM.HAND1                # wet hand-off: court paper on the drive -> the same paper on the desk
RED = (232, 120, 96); BOT = 1420
CAPS = []
def cap(t0, t1, y, mode="sweep", glint=False, din=0.45, dout=0.3, **kw):
    CAPS.append((t0, t1, Block(**kw), y, dict(mode=mode, glint=glint, din=din, dout=dout)))
# times = measured voice (asr_chunks.txt)
cap(0.12, 1.80, 360, hero="ଜମି କିଣିଲେ ଭାଇଠୁ", size=96, label="LAND BOUGHT FROM THE BROTHER", dout=.15)
cap(2.00, 3.50, 360, mode="hard", hero="Case କଲେ ଭଉଣୀ", size=104, label="THE SISTER FILED A CASE", labcol=RED, dout=.15)
cap(3.63, 5.02, 360, hero="ଆଉ ଫସିଗଲେ ସେ", size=92, label="AND THE ONE TRAPPED", dout=.12)
cap(5.06, 6.60, 360, hero="ଯିଏ ଟଙ୍କା ଦେଇଥିଲେ", size=92, label="IS THE ONE WHO PAID", din=.35, dout=.15)
cap(6.66, 9.25, 360, hero="Registry ଦିନ ଭାଇ ହସି ହସି କହିଥିଲେ", size=60, label="ON REGISTRY DAY, THE BROTHER SMILED")
cap(9.43, 11.05, 360, hero="“ମୁଁ ଘରର ଏକା ପୁଅ,", size=84, color=GOLD, label="“I AM THE ONLY SON,")
cap(11.19, 12.85, 360, glint=True, hero="ଜମି ପୂରା ମୋର”", size=96, color=GOLD, label="THE LAND IS ALL MINE.”")
cap(12.99, 14.30, 360, hero="ଭରସା କରି", size=104, label="TRUSTING HIM", dout=.15)
cap(14.38, 16.70, 360, hero="ସ୍ୱପ୍ନର ଘର ତିଆରି ଆରମ୍ଭ କଲେ", size=66, label="THEY STARTED BUILDING THEIR DREAM HOME")
cap(16.89, 18.00, 360, hero="ଛାତ ଢଳେଇ ଦିନ", size=104, label="THE DAY THE ROOF WAS CAST", dout=.12)
cap(18.08, 20.15, BOT, hero="Gate ପାଖରେ ଜଣେ ମହିଳା ଠିଆ ହେଲେ", size=62, label="A WOMAN STOOD AT THE GATE", din=.5)
cap(20.27, 21.85, BOT, hero="ହାତରେ Court କାଗଜ", size=92, label="A COURT PAPER IN HER HAND", dout=.2)
cap(22.00, 23.62, 380, mode="hard", hero="“ଏଇଟା ମୋ ବାପାଙ୍କ ଜମି”", size=80, label="“THIS IS MY FATHER'S LAND.”", labcol=RED, dout=.2)
cap(23.89, 26.85, 380, hero="ଭାଇ ସତରେ ଏକା ପୁଅ ଥିଲେ", size=80, label="HE REALLY WAS THE ONLY SON")
cap(27.02, 29.30, 380, glint=True, hero="କିନ୍ତୁ ଏକା ଉତ୍ତରାଧିକାରୀ ନୁହେଁ", size=72, label="BUT NOT THE ONLY LEGAL HEIR")
cap(29.47, 30.62, 380, hero="ବାହା ହୋଇଗଲେ ବି", size=100, label="EVEN AFTER SHE MARRIES", dout=.12)
cap(30.68, 31.90, 380, hero="ବାପାଙ୍କ ଜମିରେ", size=100, label="IN THE FATHER'S LAND", dout=.12)
cap(31.92, 34.00, 380, glint=True, hero="ଝିଅର ପୁଅପରି ସମାନ ଅଧିକାର", size=74, color=GOLD, label="A DAUGHTER HAS THE SAME RIGHT AS A SON", din=.35)
cap(34.23, 36.95, 380, hero="ତେଣୁ Advance ଆଗରୁ ବିକାଳିଙ୍କୁ ପଚାରନ୍ତୁ", size=58, label="SO BEFORE ANY ADVANCE, ASK THE SELLER")
cap(37.13, 38.78, 380, hero="“ଏ ଜମି ନିଜେ କିଣିଥିଲେ,", size=80, label="“DID YOU BUY THIS LAND YOURSELF,", dout=.12)
cap(38.84, 40.48, 380, hero="ନା ବାପାଙ୍କଠୁ ପାଇଛନ୍ତି?”", size=76, label="OR INHERIT IT FROM YOUR FATHER?”", din=.35)
cap(40.58, 42.52, 380, hero="ଉତ୍ତର ଯଦି “ବାପାଙ୍କଠୁ”", size=80, label="IF THE ANSWER IS “FROM MY FATHER”")
cap(42.62, 45.70, 400, glint=True, hero="Legal Heir Certificate", size=100, latin=CG6I, lscale=1.0, color=GOLD, label="ASK FOR IT · ISSUED BY THE TAHASIL")
cap(45.84, 48.22, 380, hero="ଦେଖନ୍ତୁ: ମା, ଭାଇ, ଭଉଣୀ", size=80, label="CHECK: MOTHER, BROTHER, SISTER", dout=.12)
cap(48.28, 49.85, 380, hero="ସମସ୍ତଙ୍କ ନାଁ ଅଛି ତ?", size=84, label="IS EVERY HEIR NAMED?")
cap(50.13, 52.95, 380, hero="ପ୍ରତ୍ୟେକଙ୍କ ଦସ୍ତଖତ Sale Deed ରେ", size=66, label="EVERY HEIR SIGNS THE SALE DEED")
cap(53.12, 56.10, 380, glint=True, hero="ନ ହେଲେ Registered ତ୍ୟାଗପତ୍ର", size=70, label="OR A REGISTERED RELEASE DEED FROM EACH")
cap(56.36, 58.58, 400, hero="ଘରେ କେହି ଜମି କିଣିବାକୁ ଭାବୁଛନ୍ତି?", size=62, label="SOMEONE AT HOME PLANNING TO BUY LAND?", dout=.25)
cap(58.69, 59.80, 430, hero="ତାଙ୍କୁ ପଠାନ୍ତୁ", size=84, label="SEND THIS TO THEM", dout=.25)
cap(60.05, 63.45, 820, hero="ଜରୁରୀ ତଥ୍ୟ ପାଇଁ Follow କରନ୍ତୁ", size=58, label="MORE PROPERTY ESSENTIALS, EVERY WEEK", din=.6, dout=.4)

def captions(fr, t):
    for t0, t1, blk, y, o in CAPS:
        if t < t0 or t > t1: continue
        aout = 1 - ss(t1 - o["dout"], t1, t)
        if o["mode"] == "hard":
            k = eo((t - t0) / .12); blit(fr, blk, W / 2, y, alpha=k * aout, scale=1.06 - .06 * k)
        else:
            k = eo((t - t0) / o["din"]); g = cl((t - t0 - o["din"]) / .7) if o["glint"] and t - t0 > o["din"] else -1
            blit(fr, blk, W / 2, y, alpha=min(1, k * 1.4) * aout, sweep=k, dy=12 * (1 - k) - 6 * (1 - aout), glint=g if 0 <= g < 1 else -1)
    if 58.69 <= t < 59.8: C.send_icon(fr, ss(58.69, 59.0, t) * (1 - ss(59.5, 59.8, t)), 540, 300)
    C.end_card(fr, ss(59.85, 60.4, t) * (1 - ss(63.3, 63.75, t)))

def load(d, f): return C.grade(Image.open(os.path.join(d, "f_%05d.png" % f)), f).astype(np.float32)
def raw(f): return np.asarray(Image.open(os.path.join(CYC, "f_%05d.png" % f)).convert("RGB")).astype(np.float32)
def story(f):
    """Blender story at new time t: time-warped (blend of the two nearest rendered frames), graded, with overlays."""
    t = f / FPS; s = TM.wb(t); x = min(s * FPS, 695.0); i = int(np.floor(x)); k = x - i; j = min(i + 1, 695)
    fr = load(CYC, i) if k < 0.02 or i == j else load(CYC, i) * (1 - k) + load(CYC, j) * k
    rw = raw(i) if (3.7 < t < 6.8) else None
    ov4.ov(fr, t, s, rw); return fr
def base(f):
    t = f / FPS
    if t < H0: return story(f)
    if t <= H1: return C.wet(story(f), load(PAP, f), ss(H0, H1, t))
    return load(PAP, f)
def frame(f):
    fr = base(f).copy(); captions(fr, f / FPS)
    if f >= NF - 16:                                          # loop: the last frames dissolve into frame 0
        f0 = base(0).copy(); captions(f0, 0.0); k = ss(NF - 16.5, NF - 1, f); fr = fr * (1 - k) + f0 * k
    return fr
def one(args):
    outd, f = args; o = os.path.join(outd, "f_%05d.jpg" % f)
    if os.path.exists(o): return
    Image.fromarray(np.clip(frame(f), 0, 255).astype(np.uint8)).save(o, quality=96, subsampling=0)
def still(args):
    outd, sd, name = args; t = int(name[2:7]) / 100
    fr = C.grade(Image.open(os.path.join(sd, name)), 1).astype(np.float32).copy(); captions(fr, t)
    Image.fromarray(np.clip(fr, 0, 255).astype(np.uint8)).save(os.path.join(outd, name[:-4] + ".jpg"), quality=92)

if __name__ == "__main__":
    from multiprocessing import Pool
    outd = sys.argv[1]; os.makedirs(outd, exist_ok=True)
    with Pool(4) as p:
        if "--stills" in sys.argv:
            sd = sys.argv[sys.argv.index("--stills") + 1]; names = sorted(n for n in os.listdir(sd) if n.startswith("s_") and n.endswith(".png"))
            p.map(still, [(outd, sd, n) for n in names])
        else:
            fs = []
            for part in sys.argv[2].split(","):
                a, b = (part.split("-") + [part])[:2]; fs += range(int(a), int(b) + 1)
            p.map(one, [(outd, f) for f in fs], chunksize=6)
    print("done")
