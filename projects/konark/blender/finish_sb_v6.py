# Konark storyboard v6 finishing — the SAME caption system as the finished Srimandir film:
#   · top (y 352): the Odia key word, only on the big beats (draw_line, one *gold* accent)
#   · on the structure: its Odia name in gold foil with a tapered hairline (name_label)
#   · bottom: a concise English gloss of the voice line, Cormorant roman, tracked, *gold italic* accent (subtitle)
# The functions are lifted verbatim from /home/user/srimandir/finish.py (by name, through ast), so the two films
# share one typographic voice. Run: python3 finish_sb_v6.py → out_v6/fin/k_*.jpg + out_v6/storyboard_v6_sheet.jpg
import os, sys, math, ast
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'out_v6'); FIN = os.path.join(OUT, 'fin'); os.makedirs(FIN, exist_ok=True)
SRC = '/home/user/srimandir/finish.py'
WANT = ['od', 'cg', 'cgn', 'cgr', '_rule', '_tracked', 'name_label', 'parts_of', 'draw_line', '_sub_words', '_sub_font', '_sub_w', '_sub_lay', '_sub_draw', 'subtitle', 'ss']
tree = ast.parse(open(SRC).read())
G = {'os': os, 'sys': sys, 'math': math, 'Image': Image, 'ImageDraw': ImageDraw, 'ImageFont': ImageFont, 'ImageFilter': ImageFilter, 'np': np,
     'FD': '/home/user/srimandir/fonts', 'GOLD': (240, 198, 104), 'SUB_TRACK': 1.7, 'SUB_SZ': 46, 'SUB_W': 880, 'SUB_CREAM': (249, 243, 233), 'SUB_GOLD': (240, 198, 114)}
for node in tree.body:
    if isinstance(node, ast.FunctionDef) and node.name in WANT:
        exec(compile(ast.Module([node], []), SRC, 'exec'), G)
missing = [w for w in WANT if w not in G]; assert not missing, missing
od, draw_line, name_label, subtitle = G['od'], G['draw_line'], G['name_label'], G['subtitle']
GOLD = G['GOLD']

# id: (VO s, English gloss of the voice line, top Odia card or None, name-on-structure key or None)
SB = {
 '01': (0.4,  'If you were to build the Sun God a temple on the *Chandrabhaga* shore,', None, None),
 '02': (2.4,  'If you were to build the Sun God a temple on the *Chandrabhaga* shore,', None, None),
 '03': (4.5,  'why make it an *ordinary* temple?', None, None),
 '04': (6.6,  'The Sun God rides across the sky in a *chariot*.', None, None),
 '05': (10.0, 'So build the whole temple as a *chariot of stone*.', 'ପଥରର *ରଥ*', None),
 '06': (13.8, 'But there is no stone here. *Only sand.*', None, None),
 '07': (16.6, 'So bring the stone from far away, by *river*, on boats.', None, None),
 '08': (20.3, 'But on sand, a heavy chariot will *sink*.', None, None),
 '09': (23.3, 'So raise a *high stone platform* on deep foundations.', None, None),
 '10': (26.6, 'Carve *twenty-four wheels* along its two sides,', '*୨୪* ଚକ', None),
 '11': (29.0, 'and set *seven stone horses* in front.', '*୭* ପଥର ଘୋଡ଼ା', None),
 '12': (31.2, 'But are the wheels only *decoration*?', None, None),
 '13': (35.4, 'No. Make each wheel a *sundial*: its shadow tells the time.', '*ସୂର୍ଯ୍ୟଘଡ଼ି*', None),
 '14': (39.2, 'But where will the *Sun God* sit on this chariot?', None, None),
 '15': (44.6, 'So raise a *230-foot* spire behind it: the *Rekha Deula*.', None, 'ରେଖ ଦେଉଳ'),
 '16': (48.9, 'Sailors far out at sea called it the “*Black Pagoda*”.', '“*Black Pagoda*”', None),
 '17': (51.2, 'But where will the devotees *gather*?', None, None),
 '18': (56.5, 'So add a vast hall of *tiered roofs* in front: the *Jagamohana*.', None, 'ଜଗମୋହନ'),
 '19': (59.4, 'But who will hold up such a *heavy roof*?', None, None),
 '20': (63.4, 'So forge small pieces of iron into *35-foot beams*.', '*୩୫ ଫୁଟ* ଲୁହା ବରଗା', None),
 '21': (67.6, 'Last, crown the spire with the *Dadhinauti* stone.', '*ଦଧିନଉତି*', None),
 '22': (71.0, 'It is said twelve-year-old Dharmapada set it, and by giving his life saved *1,200 artisans*.', None, None),
 '23': (74.2, 'It is said twelve-year-old Dharmapada set it, and by giving his life saved *1,200 artisans*.', '*ଧର୍ମପଦ*', None),
 '24': (78.0, 'Even today, *time* still moves on those wheels.', None, None),
 '25': (81.0, 'Congratulations. You have built *Konark’s Sun Temple*.', None, None),
}

def glow(im):
    g = im.convert('L').point(lambda v: 255 if v > 236 else 0)
    hi = Image.composite(im, Image.new('RGB', im.size), g).filter(ImageFilter.GaussianBlur(im.width / 60))
    return ImageChops.screen(im, hi.point(lambda v: int(v * .9)))

def sun_rays(im):
    L = im.convert('L'); px = L.load(); W, H = im.size; best = (0, W // 2, H // 2)
    for y in range(0, H, 6):
        for x in range(0, W, 6):
            if px[x, y] > best[0]: best = (px[x, y], x, y)
    _, cx, cy = best
    lay = Image.new('RGB', im.size, (0, 0, 0)); d = ImageDraw.Draw(lay); R0, R1 = W * .07, W * .55
    for k in range(24):
        a = k / 24 * 2 * math.pi + .1; wdt = .022 if k % 2 == 0 else .011
        pts = [(cx + R0 * math.cos(a - wdt * 3), cy + R0 * math.sin(a - wdt * 3)), (cx + R1 * math.cos(a), cy + R1 * math.sin(a)), (cx + R0 * math.cos(a + wdt * 3), cy + R0 * math.sin(a + wdt * 3))]
        d.polygon(pts, fill=(255, 205, 120) if k % 2 == 0 else (200, 150, 80))
    for r, wd in ((W * .075, 6), (W * .11, 3)): d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(255, 220, 150), width=wd)
    return ImageChops.screen(im, lay.filter(ImageFilter.GaussianBlur(3)))

def grade(im):
    """a light filmic finish: a gentle vignette"""
    W, H = im.size; yy, xx = np.mgrid[0:H, 0:W]
    v = 1 - .28 * (((xx - W / 2) / (W / 1.25)) ** 2 + ((yy - H * .45) / (H / 1.15)) ** 2)
    a = np.asarray(im, np.float32) * np.clip(v, .6, 1)[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

def height_ruler(im, x, y_top, y_bot, label):
    """a fine gold measuring line beside the spire: end caps, ten ticks, the figure in Cormorant"""
    d = ImageDraw.Draw(im); A = 235
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    ds.line((x, y_top, x, y_bot), fill=(0, 0, 0, 170), width=6); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(4)))
    d.line((x, y_top, x, y_bot), fill=(*GOLD, A), width=2)
    for y in (y_top, y_bot): d.line((x - 16, y, x + 16, y), fill=(*GOLD, A), width=2)
    for k in range(1, 10):
        y = y_bot + (y_top - y_bot) * k / 10; d.line((x - 6, y, x + 6, y), fill=(*GOLD, 160), width=1)
    f = G['cg'](64, 600); ym = (y_top + y_bot) / 2
    t = Image.new('RGBA', im.size, (0, 0, 0, 0)); dt = ImageDraw.Draw(t)
    dt.text((x - 26, ym), label, font=f, fill=(0, 0, 0, 200), anchor='rm'); im.alpha_composite(t.filter(ImageFilter.GaussianBlur(8)))
    d.text((x - 26, ym), label, font=f, fill=(250, 238, 214, 255), anchor='rm')

def end_title(im):
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); dl, ds = ImageDraw.Draw(layer), ImageDraw.Draw(sh)
    f1, f2, f3 = od(40, 500), od(118, 700), od(46, 600)
    dl.text((540, 400), 'ଆପଣ ତୋଳିଦେଲେ', font=f1, fill=(236, 214, 170, 255), anchor='ms'); ds.text((540, 403), 'ଆପଣ ତୋଳିଦେଲେ', font=f1, fill=(8, 5, 3, 200), anchor='ms')
    dl.rectangle((540 - 340, 390, 540 - 190, 391), fill=(227, 197, 138, 220)); dl.rectangle((540 + 190, 390, 540 + 340, 391), fill=(227, 197, 138, 220))
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).text((540, 560), 'କୋଣାର୍କ', font=f2, fill=255, anchor='ms')
    grad = Image.new('RGBA', im.size); gd = ImageDraw.Draw(grad)
    for y in range(420, 600):
        u = (y - 430) / 150; c = (248, 231, 178) if u < .35 else ((220, 174, 88) if u < .62 else (168, 119, 42)); gd.line((0, y, 1080, y), fill=(*c, 255))
    ds.text((540, 566), 'କୋଣାର୍କ', font=f2, fill=(8, 5, 3, 210), anchor='ms')
    gold = Image.new('RGBA', im.size, (0, 0, 0, 0)); gold.paste(grad, (0, 0), m)
    dl.rectangle((540 - 222, 612, 540 - 22, 613), fill=(227, 197, 138, 230)); dl.rectangle((540 + 22, 612, 540 + 222, 613), fill=(227, 197, 138, 230))
    dl.regular_polygon((540, 613, 8), 4, fill=(227, 197, 138, 240))
    dl.text((540, 684), 'ସୂର୍ଯ୍ୟମନ୍ଦିର', font=f3, fill=(243, 233, 216, 255), anchor='ms'); ds.text((540, 687), 'ସୂର୍ଯ୍ୟମନ୍ଦିର', font=f3, fill=(8, 5, 3, 200), anchor='ms')
    sh = sh.filter(ImageFilter.GaussianBlur(10)); im.alpha_composite(sh); im.alpha_composite(gold); im.alpha_composite(layer)

def stamp(im, k, t):
    d = ImageDraw.Draw(im); f = G['cgn'](26, 500)
    d.text((40, 1880), '%s · %.1f s' % (k, t), font=f, fill=(255, 255, 255, 120), anchor='ls')

# per-shot placements measured on the renders (1080x1920 px): name label anchor (x, y_top, y_bot), height ruler
LOC = {
 '15': {'label': (520, 700, 1000), 'ruler': (985, 426, 1462, '230 ft')},
 '18': {'label': (560, 820, 1100)},
}
ims = []
for k in sorted(SB):
    p = os.path.join(OUT, 'sb_%s.jpg' % k)
    if not os.path.exists(p): continue
    t, eng, top, lab = SB[k]
    im = Image.open(p).convert('RGB').resize((1080, 1920), Image.LANCZOS)
    im = glow(im)
    if k == '04': im = sun_rays(im)
    im = grade(im).convert('RGBA')
    ex = LOC.get(k, {})
    if 'ruler' in ex: height_ruler(im, *ex['ruler'])
    if lab and 'label' in ex: name_label(im, (0, 0, (), lab, '', ''), ex['label'], 1.0, 1.0)
    if top: draw_line(im, top, 540, 352, 1.0, 82 if 'Pagoda' in top else 60)
    if k == '25': end_title(im)
    # a soft shade under the subtitle, only as strong as the picture needs it
    band = np.asarray(im.convert('L'), np.float32)[1330:1490, 100:980]; need = min(1, max(0, (band.mean() - 40) / 110) + band.std() / 90) * .42
    yy = np.arange(1920, dtype=np.float32); al = np.exp(-((yy - 1412) / 135) ** 2) * need * 255
    im.alpha_composite(Image.merge('RGBA', [Image.new('L', im.size, v) for v in (14, 9, 6)] + [Image.fromarray(np.repeat(al[:, None], 1080, 1).astype(np.uint8))]))
    subtitle(im, eng, 1.0)
    stamp(im, k, t)
    im = im.convert('RGB'); im.save(os.path.join(FIN, 'k_%s.jpg' % k), quality=91); ims.append(im)
if ims:
    tw, th = 300, int(300 * 1920 / 1080); cols = 7; rows = (len(ims) + cols - 1) // cols
    sheet = Image.new('RGB', (tw * cols, th * rows), (12, 10, 8))
    for i, im in enumerate(ims): sheet.paste(im.resize((tw, th), Image.LANCZOS), ((i % cols) * tw, (i // cols) * th))
    sheet.save(os.path.join(OUT, 'storyboard_v6_sheet.jpg'), quality=88)
print('finished', len(ims))
