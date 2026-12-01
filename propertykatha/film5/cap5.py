"""Video 4 (the double sale) caption layer + compositor.
Captions are timed to the measured voice (film5/asr_chunks.txt). Hero band y=360/380, nothing below y~1470.
  python3 cap5.py <out_dir> --stills DIR      composite captions onto storyboard stills (land f_NNNNN.png, desk d_TTTTT.png)
"""
import os, sys, numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "film2"))
_argv = sys.argv; sys.argv = ["compose", "/tmp/_unused", "0"]
import compose as C
sys.argv = _argv
from compose import Block, blit, ss, cl, eo, W, H, CG6I, GOLD, IVORY
FPS = 30; RED = (232, 120, 96); BOT = 1420
CAPS = []
def cap(t0, t1, y, mode="sweep", glint=False, din=0.45, dout=0.3, **kw):
    CAPS.append((t0, t1, Block(**kw), y, dict(mode=mode, glint=glint, din=din, dout=dout)))
cap(0.14, 1.78, 360, hero="ପଚିଶ ଲକ୍ଷର Plot ପାଇଁ", size=86, label="FOR A ₹25 LAKH PLOT", dout=.12)
cap(1.88, 3.38, 360, hero="ପାଞ୍ଚ ଲକ୍ଷ Advance ଦେଲେ", size=82, label="THEY PAID ₹5 LAKH ADVANCE", din=.35, dout=.14)
cap(3.82, 5.26, 360, mode="hard", hero="Registry ଦିନ ଜଣାପଡ଼ିଲା", size=80, label="ON REGISTRY DAY THEY FOUND OUT", dout=.14)
cap(5.50, 6.42, 360, hero="ସେଇ Plot", size=108, label="THAT SAME PLOT", din=.3, dout=.1)
cap(6.47, 8.50, 360, glint=True, hero="ଆଉ ଜଣଙ୍କ ନାଁରେ Register", size=68, color=GOLD,
    label="IS ALREADY REGISTERED IN ANOTHER NAME", din=.35)
cap(8.94, 10.70, 360, hero="ବିକାଳି ଅଧିକ ଟଙ୍କା ପାଇ", size=84, label="THE SELLER TOOK A BIGGER OFFER", dout=.14)
cap(10.88, 12.84, 360, mode="hard", hero="ଲୁଚାଇ ଆଉ ଜଣଙ୍କୁ ବିକିଦେଇଥିଲେ", size=70, label="AND SECRETLY SOLD IT AGAIN", labcol=RED)
cap(13.75, 15.70, 360, hero="Plot ରେ ଦୁଇ କିଣାଳି ମୁହାଁମୁହିଁ", size=68, label="TWO BUYERS, ONE PLOT")
cap(16.02, 17.50, 360, hero="ଜଣଙ୍କ ହାତରେ Agreement", size=78, label="ONE HOLDS AN AGREEMENT", dout=.12)
cap(17.89, 19.52, 360, hero="ଆରଜଣଙ୍କ ହାତରେ Sale Deed", size=74, label="THE OTHER HOLDS A SALE DEED", din=.35)
cap(19.90, 20.95, 360, hero="ଆଉ ଜମି ତାଙ୍କର", size=98, label="AND THE LAND IS THEIRS", dout=.12)
cap(21.16, 23.42, 360, glint=True, hero="ଯାହାଙ୍କ ହାତରେ Registered Sale Deed", size=58, color=GOLD,
    label="WHOEVER HOLDS THE REGISTERED SALE DEED", din=.35)
cap(23.93, 26.02, 380, hero="କାରଣ Agreement ଆଉ Advance", size=70, label="BECAUSE AN AGREEMENT AND AN ADVANCE")
cap(26.17, 27.50, 380, mode="hard", hero="ଆପଣଙ୍କୁ ମାଲିକ କରେନି", size=92, label="DO NOT MAKE YOU THE OWNER", labcol=RED, dout=.14)
cap(28.54, 29.34, 380, hero="ବାକି ରହିଲା—", size=100, label="WHAT IS LEFT IS", dout=.1)
cap(29.57, 32.14, 380, hero="ଟଙ୍କା ଫେରସ୍ତ ପାଇଁ ବର୍ଷ ବର୍ଷର Case", size=62, label="YEARS OF CASE TO GET THE MONEY BACK")
cap(32.45, 33.78, 380, hero="ବଡ଼ Advance ଦେଲେ", size=96, label="IF YOU PAY A BIG ADVANCE", dout=.12)
cap(33.95, 36.06, 380, glint=True, hero="Agreement for Sale ବି Register କରନ୍ତୁ", size=58, color=GOLD,
    label="REGISTER THE AGREEMENT FOR SALE TOO", din=.35)
cap(36.31, 37.56, 380, hero="ପରେ କେହି କିଣିଲେ ବି", size=92, label="EVEN IF SOMEONE BUYS IT LATER", dout=.12)
cap(37.70, 39.38, 380, glint=True, hero="ଆପଣଙ୍କ ଦାବି ଆଗରେ ରହିବ", size=82, label="YOUR CLAIM STAYS AHEAD", din=.35)
cap(39.65, 42.44, 380, hero="Registry ପୂର୍ବରୁ ନୂଆ EC ବାହାର କରନ୍ତୁ", size=58, label="TAKE A FRESH EC BEFORE REGISTRY")
cap(42.57, 45.45, 380, glint=True, hero="ଜମି ଆଗରୁ ବିକା ହୋଇଛି କି, ଦେଖାଯିବ", size=60,
    label="IT SHOWS IF THE LAND WAS ALREADY SOLD", din=.35)
cap(45.83, 48.18, 380, hero="Advance ସବୁବେଳେ Bank Transfer ରେ", size=60, label="ALWAYS PAY THE ADVANCE BY BANK TRANSFER")
cap(48.38, 49.28, 380, mode="hard", hero="Cash ରେ ନୁହେଁ", size=102, label="NEVER IN CASH", labcol=RED, dout=.12)
cap(49.72, 52.32, 400, hero="ଆପଣଙ୍କ ଚିହ୍ନା କେହି ଏମିତି ଫସିଛନ୍ତି କି?", size=58, label="HAS ANYONE YOU KNOW BEEN TRAPPED LIKE THIS?")
cap(52.52, 53.40, 400, hero="Comment ରେ କୁହନ୍ତୁ", size=90, label="TELL US IN THE COMMENTS", dout=.2)
cap(53.71, 56.00, 400, hero="ଜମି କିଣୁଥିବା ବନ୍ଧୁଙ୍କୁ ପଠାନ୍ତୁ", size=66, label="SEND THIS TO A FRIEND BUYING LAND", dout=.22)
cap(56.03, 57.30, 430, hero="ଆଉ Follow କରନ୍ତୁ", size=92, label="AND FOLLOW", dout=.25)

def captions(fr, t):
    for t0, t1, blk, y, o in CAPS:
        if t < t0 or t > t1: continue
        aout = 1 - ss(t1 - o["dout"], t1, t)
        if o["mode"] == "hard":
            k = eo((t - t0) / .12); blit(fr, blk, W / 2, y, alpha=k * aout, scale=1.06 - .06 * k)
        else:
            k = eo((t - t0) / o["din"]); g = cl((t - t0 - o["din"]) / .7) if o["glint"] and t - t0 > o["din"] else -1
            blit(fr, blk, W / 2, y, alpha=min(1, k * 1.4) * aout, sweep=k,
                 dy=12 * (1 - k) - 6 * (1 - aout), glint=g if 0 <= g < 1 else -1)
    if 53.71 <= t < 55.0: C.send_icon(fr, ss(53.71, 54.05, t) * (1 - ss(54.6, 55.0, t)), 540, 300)
    C.end_card(fr, ss(55.55, 56.30, t) * (1 - ss(57.70, 58.00, t)))

CYC = os.path.join(HERE, "cycles"); PAP = os.path.join(HERE, "frames"); NF = 1740
H0, H1 = 697, 709                                  # wet hand-off: the deed's paper becomes the desk
import json, ov5
def load(d, f): return C.grade(Image.open(os.path.join(d, "f_%05d.png" % f)), f).astype(np.float32)
def land(f):
    fr = load(CYC, f)
    try: pts = json.load(open(os.path.join(CYC, "f_%05d.json" % f)))["pts"]
    except Exception: pts = {}
    ov5.ov(fr, f / FPS, pts); return fr
def base(f):
    if f < H0: return land(f)
    if f > H1: return load(PAP, f)
    k = ss(H0, H1, f)
    return C.wet(land(min(f, 705)), load(PAP, max(f, 706)), k)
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
    outd, sd, name, t = args
    im = Image.open(os.path.join(sd, name)).convert("RGB")
    if im.size != (W, H): im = im.resize((W, H), Image.LANCZOS)
    fr = C.grade(im, 1).astype(np.float32).copy()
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
    jobs = []
    for n in sorted(os.listdir(sd)):
        if not n.endswith(".png"): continue
        if n.startswith("f_"): t = int(n[2:7]) / FPS           # land frames, numbered in frames
        elif n.startswith("d_"): t = int(n[2:7]) / 100.0       # desk stills, named in 1/100 s
        else: continue
        jobs.append((outd, sd, n, t))
    with Pool(4) as p: p.map(still, jobs)
    print("done", len(jobs))
