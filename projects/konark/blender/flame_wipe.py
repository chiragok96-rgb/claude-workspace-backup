# flame_wipe.py <clean_dir> <out_dir> [pct]: a lamp's flame licks up through the frame and hides the change of place at 76.95
import sys, os, math, numpy as np; from PIL import Image, ImageFilter
src, out = sys.argv[1:3]; pc = float(sys.argv[3]) if len(sys.argv) > 3 else 1; os.makedirs(out, exist_ok=True); F0, F1, FPS = 1840, 1855, 24
rng = np.random.default_rng(7); TI = [rng.random((64, 64)) for _ in range(5)]
def noise(x, y, k):      # smooth tiling value noise
    g = TI[k % 5]; xi, yi = np.floor(x).astype(int), np.floor(y).astype(int); fx, fy = x - xi, y - yi; fx = fx * fx * (3 - 2 * fx); fy = fy * fy * (3 - 2 * fy); a = lambda i, j: g[(yi + j) % 64, (xi + i) % 64]
    return (a(0, 0) * (1 - fx) + a(1, 0) * fx) * (1 - fy) + (a(0, 1) * (1 - fx) + a(1, 1) * fx) * fy
def fbm(x, y, k, o=4): return sum(noise(x * 2 ** i, y * 2 ** i, k + i) * .5 ** i for i in range(o)) / sum(.5 ** i for i in range(o))
ss = lambda a, b, x: (lambda u: u * u * (3 - 2 * u))(np.clip((x - a) / (b - a), 0, 1))
RAMP = np.array([(0, 0, 0, 0), (.16, .30, .03, 0), (.36, .86, .20, .015), (.58, 1, .47, .06), (.80, 1, .76, .26), (1, 1, .93, .66)])
BODY = np.array([(0, .62, .13, .008), (.26, .88, .27, .025), (.46, 1, .50, .08), (.66, 1, .74, .24), (.84, 1, .90, .52), (1, 1, .97, .80)])
def body(f, x, y):       # inside the flame: tongues that stretch upward and stream past the lens, gold heart, orange veins
    t = f / FPS; X_, Y_ = x * 3.4 + 7, y * 1.25 - t * 3.0 + 20; w = fbm(X_ * .9, Y_ * 1.3, 0, 3) - .5; n = fbm(X_ * 1.5 + w * 1.7, Y_ * .8 + w * .8, 1, 4); r = 1 - np.abs(2 * fbm(X_ * 1.1 - w * 1.4, Y_ * .62, 2, 3) - 1)
    v = np.clip(.10 + 1.15 * (n - .22) + .42 * (r - .55) + .26 * np.exp(-(x / .20) ** 2), 0, 1); return np.stack([np.interp(v, BODY[:, 0], BODY[:, i]) for i in (1, 2, 3)], 2)
def flame(f, W, H):
    """one diya flame, calm and rounded, brought up to the lens: f 1842..1846 it nears, 1847..1855 its light ebbs off the stone"""
    t = f / FPS; y, x = np.mgrid[0:H, 0:W].astype(float); x = (x / W - .5) * 9 / 16; y = 1 - y / H; warm = np.array([1, .80, .42])
    if f <= 1846:
        u = (f + .5 - F0) / (1847 - F0); S = .20 * (17 ** (u ** 1.08)); by = -.30 + .34 * ss(0, .5, u) - .55 * S * ss(.35, 1, u) + .05      # size of the flame (frame heights) and the height of its foot
        s = (y - by) / S; sway = .035 * math.sin(t * 9) * np.clip(s, 0, 1) ** 1.5; w = .23 * np.sin(math.pi * np.clip(s, 0, 1) ** .60) ** .85 + 1e-6; r = np.abs(x / S - sway) / w
        soft = .16 + .10 * u; ins = (1 - ss(1 - soft * 2.2, 1 + soft, r)) * ss(-.02, .10, s) * (1 - ss(.90, 1.02, s)); h = ins * (1.12 - .42 * r ** 1.6 - .30 * np.clip(s - .45, 0, 1)); full = ss(.74, .93, u)
        h = np.clip(h, 0, 1); al = np.clip(ss(.02, .42, h), 0, 1); c = np.stack([np.interp(h, RAMP[:, 0], RAMP[:, i]) for i in (1, 2, 3)], 2); FULL_[0] = full; c = c * (1 - full) + full * body(f, x, y); al = al + (1 - al) * full; return c, al[..., None]
    u = (f - 1846.6) / 8.6; e = -.42 + 1.75 * u ** 1.15; n = fbm(x * 5.5 + 3, y * 1.7 - t * 3.0 + 20, 3, 3) - .5; d = y - e + .95 * n - .9 * np.abs(x) * u; al = ss(-.10, .30, d) * (1 - ss(.80, 1.0, u)); c = body(f, x, y); lo = (1 - ss(.0, .55, d))[..., None] * .55; c = c * (1 - lo) + np.array([1, .42, .05]) * lo; return c, al[..., None]      # the tongues lift off the lens and go up
FULL_ = [0.]
if __name__ == '__main__':
    for f in range(F0, F1 + 1):
        im = Image.open('%s/f_%05d.png' % (src, f)).convert('RGB'); im = im.resize((int(im.width * pc), int(im.height * pc)), Image.LANCZOS) if pc != 1 else im; W, H = im.size; a = np.asarray(im, float) / 255
        c, al = flame(f, W // 2, H // 2); up = lambda z: np.stack([np.asarray(Image.fromarray(z[..., i].astype('f')).resize((W, H), Image.BICUBIC)) for i in range(z.shape[2])], 2); c, al = np.clip(up(c), 0, 1), np.clip(up(al), 0, 1)
        if f <= 1846:      # so near the lens it is out of focus
            uu = (f + .5 - F0) / (1847 - F0); rd = H / 8 * (.010 + .055 * uu); pm = np.concatenate([c * al, al], 2); pm = np.stack([np.asarray(Image.fromarray((pm[..., i] * 255).astype('uint8')).resize((W // 4, H // 4), Image.BOX).filter(ImageFilter.GaussianBlur(rd * 2)).resize((W, H), Image.BICUBIC), float) / 255 for i in range(4)], 2); al = pm[..., 3:]; c0 = c; c = np.stack([np.interp(al[..., 0], (0, .35, .7, 1), v) for v in ((1, 1, 1, 1), (.26, .42, .70, .93), (.02, .05, .20, .62))], 2); bk = body(f, *(lambda q: ((q[1] / W - .5) * 9 / 16, 1 - q[0] / H))(np.mgrid[0:H:4, 0:W:4].astype(float))); bk = np.stack([np.asarray(Image.fromarray(bk[..., i].astype('f')).resize((W, H), Image.BICUBIC)) for i in range(3)], 2); kb = float(ss(.25, .80, uu)) * .85; c = c * (1 - kb) + np.clip(bk, 0, 1) * kb; c = c * (1 - FULL_[0]) + c0 * FULL_[0]
        g = Image.fromarray((np.clip(c * al, 0, 1) * 255).astype('uint8')).resize((W // 8, H // 8), Image.BOX).filter(ImageFilter.GaussianBlur(W // 8 * .09)).resize((W, H), Image.BICUBIC); g = np.asarray(g, float) / 255      # its light on everything around it
        b = 1 - (1 - a) * (1 - .75 * g); r = 1 - (1 - b * (1 - .75 * al)) * (1 - np.clip(c * al, 0, 1)) if f < 1846 else b * (1 - al) + c * al; r += np.random.default_rng(f).normal(0, .008, (H, W, 1)); Image.fromarray((np.clip(r, 0, 1) * 255).round().astype('uint8')).save('%s/f_%05d.png' % (out, f))
