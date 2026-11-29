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
H0, H1 = 22.5, 23.05                       # the hand-off: court paper on the drive -> the same paper on the desk
RED = (232, 120, 96)
CAPS = []
def cap(t0, t1, y, mode="sweep", glint=False, din=0.45, dout=0.3, **kw):
    CAPS.append((t0, t1, Block(**kw), y, dict(mode=mode, glint=glint, din=din, dout=dout)))
cap(0.10, 1.95, 360, hero="ଜମି କିଣିଲେ ଭାଇଠୁ", size=96, label="LAND BOUGHT FROM THE BROTHER", dout=.12)
cap(2.00, 3.62, 360, mode="hard", hero="Case କଲେ ଭଉଣୀ", size=104, label="THE SISTER FILED A CASE", labcol=RED, dout=.12)
cap(3.68, 6.60, 360, hero="ଫସିଗଲେ ସେ, ଯିଏ ଟଙ୍କା ଦେଇଥିଲେ", size=66, label="AND THE ONE WHO PAID IS TRAPPED", dout=.15)
cap(6.70, 9.40, 360, hero="Registry ଦିନ ଭାଇ ହସି ହସି କହିଥିଲେ", size=60, label="ON REGISTRY DAY THE BROTHER SMILED")
cap(9.46, 11.15, 360, glint=True, hero="“ମୁଁ ଘରର ଏକା ପୁଅ, ଜମି ପୂରା ମୋର”", size=62, color=GOLD, label="“I AM THE ONLY SON. IT IS ALL MINE.”")
cap(11.22, 14.35, 360, hero="ଭରସା କରି, ସ୍ୱପ୍ନର ଘର ଆରମ୍ଭ", size=70, label="TRUSTING HIM, THE DREAM HOME BEGAN")
cap(14.41, 16.40, 360, hero="ଛାତ ଢଳେଇ ଦିନ", size=104, label="THE DAY THE ROOF WAS CAST", dout=.15)
cap(16.91, 18.55, 380, hero="Gate ପାଖରେ ଜଣେ ମହିଳା", size=80, label="A WOMAN STOOD AT THE GATE", din=.6)
cap(18.60, 20.15, 380, hero="ହାତରେ Court କାଗଜ", size=92, label="A COURT PAPER IN HER HAND")
cap(20.30, 21.90, 380, mode="hard", hero="“ଏଇଟା ମୋ ବାପାଙ୍କ ଜମି”", size=80, label="“THIS IS MY FATHER'S LAND.”", labcol=RED, dout=.2)
cap(22.02, 23.85, 380, hero="ଭାଇ ସତରେ ଏକା ପୁଅ ଥିଲେ", size=80, label="HE REALLY WAS THE ONLY SON")
cap(23.92, 26.95, 380, glint=True, hero="କିନ୍ତୁ ଏକା ଉତ୍ତରାଧିକାରୀ ନୁହେଁ", size=72, label="BUT NOT THE ONLY LEGAL HEIR")
cap(27.04, 29.10, 380, hero="ବାହା ହୋଇଗଲେ ବି", size=100, label="EVEN AFTER SHE MARRIES")
cap(29.15, 31.85, 380, glint=True, hero="ଝିଅର ପୁଅପରି ସମାନ ଅଧିକାର", size=74, color=GOLD, label="A DAUGHTER HAS THE SAME RIGHT AS A SON")
cap(31.95, 34.15, 380, hero="Advance ଆଗରୁ ପଚାରନ୍ତୁ", size=86, label="BEFORE ANY ADVANCE, ASK THE SELLER")
cap(34.25, 38.75, 380, hero="ନିଜେ କିଣିଥିଲେ, ନା ବାପାଙ୍କଠୁ ପାଇଛନ୍ତି?", size=58, label="BOUGHT IT HIMSELF, OR INHERITED IT?")
cap(38.87, 40.52, 380, hero="ଉତ୍ତର ଯଦି “ବାପାଙ୍କଠୁ”", size=80, label="IF THE ANSWER IS “FROM MY FATHER”")
cap(40.61, 42.58, 400, glint=True, hero="Legal Heir Certificate", size=100, latin=CG6I, lscale=1.0, color=GOLD, label="ASK FOR IT · ISSUED BY THE TAHASIL")
cap(42.64, 46.45, 380, hero="ମା, ଭାଇ, ଭଉଣୀ: ସମସ୍ତଙ୍କ ନାଁ ଅଛି ତ?", size=60, label="MOTHER, BROTHER, SISTER: ALL NAMED?")
cap(46.56, 50.05, 380, hero="ପ୍ରତ୍ୟେକଙ୍କ ଦସ୍ତଖତ Sale Deed ରେ", size=66, label="EVERY HEIR SIGNS THE SALE DEED")
cap(50.16, 53.70, 380, glint=True, hero="ନ ହେଲେ Registered ତ୍ୟାଗପତ୍ର", size=70, label="OR A REGISTERED RELEASE DEED FROM EACH")
cap(53.80, 56.32, 400, hero="ଘରେ କେହି ଜମି କିଣିବାକୁ ଭାବୁଛନ୍ତି?", size=62, label="SOMEONE AT HOME PLANNING TO BUY LAND?", dout=.25)
cap(56.39, 58.62, 430, hero="ତାଙ୍କୁ ପଠାନ୍ତୁ", size=84, label="SEND THIS TO THEM", dout=.3)
cap(59.10, 63.40, 820, hero="ଜରୁରୀ ତଥ୍ୟ ପାଇଁ Follow କରନ୍ତୁ", size=58, label="MORE PROPERTY ESSENTIALS, EVERY WEEK", din=.6, dout=.4)

def captions(fr, t):
    for t0, t1, blk, y, o in CAPS:
        if t < t0 or t > t1: continue
        aout = 1 - ss(t1 - o["dout"], t1, t)
        if o["mode"] == "hard":
            k = eo((t - t0) / .12); blit(fr, blk, W / 2, y, alpha=k * aout, scale=1.06 - .06 * k)
        else:
            k = eo((t - t0) / o["din"]); g = cl((t - t0 - o["din"]) / .7) if o["glint"] and t - t0 > o["din"] else -1
            blit(fr, blk, W / 2, y, alpha=min(1, k * 1.4) * aout, sweep=k, dy=12 * (1 - k) - 6 * (1 - aout), glint=g if 0 <= g < 1 else -1)
    if 56.39 <= t < 58.62: C.send_icon(fr, ss(56.39, 56.7, t) * (1 - ss(58.3, 58.62, t)), 540, 300)
    C.end_card(fr, ss(58.71, 59.25, t) * (1 - ss(63.3, 63.75, t)))

def load(d, f): return C.grade(Image.open(os.path.join(d, "f_%05d.png" % f)), f).astype(np.float32)
def base(f):
    t = f / FPS
    if t < H0: return load(CYC, f)
    if t <= H1: return C.wet(load(CYC, f), load(PAP, f), ss(H0, H1, t))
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
