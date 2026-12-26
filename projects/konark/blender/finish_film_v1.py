# finish_film.py <frames_dir> <ext> <out.mp4> <frame_step 1|2> <WxH> [t0 t1]   caption + finish the film, then mux with out/mix.wav
# Same caption system as Srimandir (functions lifted from its finish.py): major Odia words in gold on top, English gloss below.
import os, sys, ast, math, subprocess
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = '/home/user/srimandir/finish.py'; FF = '/home/user/tools/ffmpeg/bin/ffmpeg'
WANT = ['od', 'cg', 'cgn', 'cgr', 'parts_of', 'draw_line', '_sub_words', '_sub_font', '_sub_w', '_sub_lay', '_sub_draw', 'subtitle', 'ss']
G = {'os': os, 'sys': sys, 'math': math, 'Image': Image, 'ImageDraw': ImageDraw, 'ImageFont': ImageFont, 'ImageFilter': ImageFilter, 'np': np, 'FD': '/home/user/srimandir/fonts', 'GOLD': (240, 198, 104), 'SUB_TRACK': 1.7, 'SUB_SZ': 54, 'SUB_W': 900, 'SUB_CREAM': (249, 243, 233), 'SUB_GOLD': (240, 198, 114)}
for nd in ast.parse(open(SRC).read()).body:
    if isinstance(nd, ast.FunctionDef) and nd.name in WANT: exec(compile(ast.Module([nd], []), SRC, 'exec'), G)
tr = ast.parse(open(os.path.join(HERE, 'finish_sb_v7.py')).read()); od = G['od']
for nd in tr.body:
    if isinstance(nd, ast.FunctionDef) and nd.name == 'end_title': G2 = dict(G); exec(compile(ast.Module([nd], []), 'sb', 'exec'), G2)
SUB = [(0.10, 3.55, 'If you were to build the Sun God a temple on the *Chandrabhaga* shore,'), (3.88, 5.35, 'why build an *ordinary* temple?'), (5.66, 7.75, 'The Sun God rides in a *chariot*.'), (8.04, 11.6, 'So build the whole temple as a *chariot of stone*.'),
 (11.78, 15.2, 'But there is no stone here. Only *sand*.'), (15.48, 18.5, 'So bring stone from far away, by *river*, on boats.'), (18.75, 21.6, 'But on sand, a heavy chariot will *sink*.'), (21.77, 25.3, 'So on *deep foundations*, raise a high stone platform.'),
 (25.47, 27.93, 'Carve *twenty-four wheels* along its two sides,'), (28.06, 29.95, 'and set *seven stone horses* in front.'), (30.14, 32.38, 'But are the wheels only for *show*?'), (32.55, 35.88, 'No. Make the wheel itself a *sundial*.'), (36.06, 37.8, 'Its *shadow* tells the time.'),
 (38.02, 40.72, 'But where on the chariot will the *Sun God* sit?'), (40.84, 44.36, 'So behind it, raise a spire of about *230 feet*.'), (44.51, 46.08, 'This is the *Rekha Deula*.'), (46.23, 49.88, 'Sailors far out at sea call it the *Black Pagoda*.'), (50.08, 52.55, 'But where will the devotees *gather*?'),
 (52.72, 56.28, 'So in front, add a vast hall with *tiered roofs*.'), (56.42, 57.85, 'This is the *Jagamohana*.'), (58.05, 60.85, 'But who will hold up such a *heavy roof*?'), (61.01, 63.4, 'So hammer small pieces of *iron* into one,'), (63.52, 65.68, 'and forge beams *thirty-five feet* long.'),
 (65.82, 69.52, 'Last, at the very top, set the crown stone: the *Dadhinauti*.'), (69.68, 73.18, 'It is said that twelve-year-old *Dharmapada* set this stone,'), (73.31, 74.68, 'and by giving his own *life*,'), (74.80, 76.84, 'saved *twelve hundred* artisans.'), (77.0, 79.32, 'Even today, *time* still moves on that wheel.'),
 (79.46, 82.98, 'Congratulations. You have built *Konark’s Sun Temple*.'), (83.25, 85.72, 'Which *temple* shall we build next?')]
#      from   to     text   x    y    size
TOP = [(0.35, 1.9, 'ଚନ୍ଦ୍ରଭାଗା *କୂଳ*', 770, 330, 54), (9.88, 11.55, 'ପଥରର *ରଥ*', 540, 352, 74), (12.35, 15.1, 'ଖାଲି *ବାଲି*', 540, 352, 74), (25.5, 27.92, '*୨୪* ଚକ', 540, 352, 84), (28.1, 29.95, '*୭* ପଥର ଘୋଡ଼ା', 540, 352, 74), (33.98, 37.75, '*ସୂର୍ଯ୍ୟଘଡ଼ି*', 540, 352, 74),
 (41.6, 44.3, '*୨୩୦ ଫୁଟ* ଶିଖର', 540, 330, 70), (44.55, 46.05, '*ରେଖ* ଦେଉଳ', 540, 330, 84), (47.3, 49.85, '“*Black Pagoda*”', 540, 352, 84), (56.46, 57.85, '*ଜଗମୋହନ*', 540, 330, 84), (63.62, 65.6, '*୩୫ ଫୁଟ* ଲୁହା ବରଗା', 540, 352, 70), (67.0, 69.45, '*ଦଧିନଉତି*', 540, 330, 80),
 (70.95, 73.12, '*ଧର୍ମପଦ*', 780, 330, 80), (75.05, 76.75, '*୧୨୦୦* ଶିଳ୍ପୀ', 540, 352, 74)]
W, H = 1080, 1920
def layer(fn): im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); fn(im); return np.asarray(im, np.float32)
def title(im):               # big, on the open sky right of the tower; a soft dark halo keeps gold readable on pale cloud
    t = Image.new('RGBA', (W, H), (0, 0, 0, 0)); G['draw_line'](t, 'ଆପଣ ତୋଳିଦେଲେ', 775, 298, 1.0, 46); G['draw_line'](t, '*କୋଣାର୍କ*', 775, 440, 1.0, 124); G['draw_line'](t, 'ସୂର୍ଯ୍ୟ ମନ୍ଦିର', 775, 530, 1.0, 54); g = t.getchannel('A')
    for r, k in ((30, .8), (8, .7)): al = np.clip(np.asarray(g.filter(ImageFilter.GaussianBlur(r)), np.float32) * k, 0, 170); im.alpha_composite(Image.merge('RGBA', [Image.new('L', (W, H), v) for v in (24, 14, 8)] + [Image.fromarray(al.astype(np.uint8))]))
    im.alpha_composite(t)
def cta(im): G['draw_line'](im, 'ଏଥର କେଉଁ *ମନ୍ଦିର*', 762, 372, 1.0, 62); G['draw_line'](im, 'ଗଢ଼ିବା?', 762, 456, 1.0, 62); G['draw_line'](im, 'କମେଣ୍ଟରେ ଲେଖନ୍ତୁ', 762, 532, 1.0, 34)
def shade(im): yy = np.arange(H, dtype=np.float32); al = np.exp(-((yy - 1415) / 130) ** 2) * .11 * 255; im.alpha_composite(Image.merge('RGBA', [Image.new('L', (W, H), v) for v in (14, 9, 6)] + [Image.fromarray(np.repeat(al[:, None], W, 1).astype(np.uint8))]))
DX_ = {'It is said that': -180}      # keep the line off Dharmapada, who climbs on the right
def sub(im, x):              # the owner wants no plate: a tight dark edge and a wide soft one, both cast by the letters themselves
    t = Image.new('RGBA', (W, H), (0, 0, 0, 0)); G['SUB_SZ'] = 47 if x.startswith('It is said that') else 54; G['subtitle'](t, x, 1.0); q = np.asarray(t, np.float32); g = Image.fromarray(np.where((q[..., :3].max(2) > 110), q[..., 3], 0).astype(np.uint8)); shade(im)
    for r, k in ((26, 1.5), (9, 1.5), (3, 1.25)): al = np.clip(np.asarray(g.filter(ImageFilter.GaussianBlur(r)), np.float32) * k, 0, 215); im.alpha_composite(Image.merge('RGBA', [Image.new('L', (W, H), v) for v in (16, 9, 5)] + [Image.fromarray(al.astype(np.uint8))]))
    im.alpha_composite(t)
def moved(im, x): d = next((v for k, v in DX_.items() if x.startswith(k)), 0); t = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sub(t, x); im.paste(t, (d, 0))
CARDS = [(a, z, layer(lambda im, x=x: moved(im, x)), 0) for a, z, x in SUB] + [(a, z, layer(lambda im, q=(x, cx, y, s): G['draw_line'](im, q[0], q[1], q[2], 1.0, q[3])), 14) for a, z, x, cx, y, s in TOP] + [(80.5, 83.0, layer(title), 14), (83.35, 85.7, layer(cta), 14)]
def box(a): m = a[..., 3] > 0; r = np.nonzero(m.any(1))[0]; c = np.nonzero(m.any(0))[0]; return (r[0], r[-1] + 1, c[0], c[-1] + 1) if len(r) else (0, 1, 0, 1)
CARDS = [(a, z, (lambda q, b_: (q[b_[0]:b_[1], b_[2]:b_[3]], b_))(l, box(l)), rise) for a, z, l, rise in CARDS]
yy, xx = np.mgrid[0:H, 0:W]; VIG = np.clip(1 - .22 * (((xx - W / 2) / (W / 1.25)) ** 2 + ((yy - H * .45) / (H / 1.15)) ** 2), .6, 1)[..., None].astype(np.float32); ss = G['ss']
def one(a):
    p, t = a; im = Image.open(p).convert('RGB'); im = im.resize((W, H), Image.LANCZOS) if im.size != (W, H) else im
    s = im.resize((W // 8, H // 8), Image.BILINEAR); g = np.asarray(s, np.float32); hi = np.clip(g - 205, 0, 50) * 2.2; bl = np.asarray(Image.fromarray(np.clip(hi, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(5)).resize((W, H), Image.BICUBIC), np.float32) * np.float32((1, .86, .66))
    f = np.asarray(im, np.float32); f = 255 - (255 - f) * (255 - bl * .55) / 255; m = f.mean(2, keepdims=True); f = m + (f - m) * 1.07; hot = float(ss((float(np.percentile(g.mean(2), 35)) - 150) / 70)) if 73.9 < t < 75.2 or 76.7 < t < 77.4 else 0.; f = f * (VIG + (1 - VIG) * hot)
    if hot > 0: wm = np.clip((f.min(2, keepdims=True) - 150) / 90, 0, 1) * hot; f = f * (1 - wm * (1 - np.float32((1, .925, .76))))   # a full white-out is warm sunlight, never grey
    for a_, z, (l, (y0, y1, x0, x1)), rise in CARDS:
        if not a_ <= t <= z: continue
        k = ss((t - a_) / .22) * ss((z - t) / .18); k = k * (1 - hot); dy = int(round(rise * (1 - ss((t - a_) / .35)))); al = l[..., 3:] / 255 * k; f[y0 + dy:y1 + dy, x0:x1] = f[y0 + dy:y1 + dy, x0:x1] * (1 - al) + l[..., :3] * al
    return np.clip(f, 0, 255).astype(np.uint8)
def small(a): return np.asarray(Image.fromarray(one(a[:2])).resize(a[2], Image.LANCZOS)).tobytes() if a[2] != (W, H) else one(a[:2]).tobytes()
if __name__ == '__main__':
    fd, ext, out, st = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]); wh = tuple(map(int, sys.argv[5].split('x'))); t0, t1 = (float(sys.argv[6]), float(sys.argv[7])) if len(sys.argv) > 7 else (0, 86.0); fps = 24 // st
    L = []; last = None
    for f in range(int(t0 * fps), int(round(t1 * fps))):
        p = '%s/f_%05d.%s' % (fd, f, ext); 
        if os.path.exists(p): last = p
        elif last is None or '--holes' not in os.environ.get('KF', '--holes'): sys.exit('missing ' + p)
        L.append((last, f / fps, wh))
    miss = sum(1 for i, x in enumerate(L) if i and x[0] == L[i - 1][0]); print('frames', len(L), 'missing', miss, flush=True)
    if st == 1 and miss: sys.exit('REFUSING: the final film has missing frames')
    P = subprocess.Popen([FF, '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % wh, '-r', str(fps), '-i', '-', '-ss', str(t0), '-t', str(t1 - t0), '-i', os.path.join(HERE, 'out/mix.wav'), '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '12' if st == 1 else '21', '-preset', 'medium' if st == 1 else 'veryfast', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'pcm_s16le' if out.endswith('.mov') else 'aac', '-b:a', '256k', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    with Pool(int(os.environ.get('NP', '4'))) as pool:
        for b in pool.imap(small, L, chunksize=4): P.stdin.write(b)
    P.stdin.close(); P.wait(); print('wrote', out, os.path.getsize(out) // 1000, 'kB')
