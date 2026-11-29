# Watercolour plates for the dawn field (the uncle's walk) and the enduri macro. Layers are RGBA so the camera can parallax.
import sys, os, numpy as np
sys.path.insert(0, os.path.expanduser('~/.claude/skills/claude-drawing/lib'))
from watercolor import Watercolor, hexc
from core import blob_pts, spline, blur
from PIL import Image
OUT = '/home/user/prathamashtami2/plates4'; W, H = 1400, 2100
C = {k: hexc(v) for k, v in dict(SKY='#8fa6c8', PEACH='#f2b98a', GOLD='#f0c46a', IND='#4a5680', SAP='#5f8a3a', OLIVE='#7a8a3a', OCH='#d9a448', SIE='#a4542a', LEAF='#4f8a34', LEAFD='#2f5a24', TEAL='#5a8a90', CREAM='#f3ead6', UMB='#5a3a24', BRASS='#c8962e').items()}
def save(p, m, name):
    img = np.asarray(p.composite()).astype(np.uint8)
    Image.fromarray(np.dstack([img, (np.clip(m, 0, 1) * 255).astype(np.uint8)]) if m is not None else img).save(f'{OUT}/{name}.png')
def new(seed): p = Watercolor(W, H, seed=seed, paper_tone='#f8f1e2'); p.paper(); return p
# sky
p = new(11)
p.gradient_wash(0, 1100, C['SKY'], C['PEACH'], strength=.75, soft_bottom=120)
p.gradient_wash(700, 1250, C['PEACH'], C['GOLD'], strength=.55, soft_bottom=80)
p.lift(p.shape(blob_pts(900, 820, 70, 70, rough=.04, n=120, seed=3), soft=8), .85)
for k in range(5): p.glaze(p.shape(blob_pts(200 + k * 260, 300 + 90 * (k % 2), 180, 34, rough=.3, seed=20 + k), soft=14, ragged=.4), C['PEACH'], .35, edge=.4, gran=.3)
save(p, None, 'sky')
# far: palms, village roofs, a small temple spire on the horizon
p = new(12); m = np.zeros((H, W), np.float32)
hz = 1080
band = p.shape([(0, hz - 30), (W, hz - 40), (W, hz + 60), (0, hz + 60)], soft=10, ragged=.3); p.glaze(band, C['IND'], .45, edge=.3, gran=.5); m = np.maximum(m, band)
for x, h in [(120, 260), (220, 210), (330, 280), (990, 240), (1080, 300), (1190, 220), (1300, 260)]:
    tr = p.band(spline([(x, hz), (x + 8, hz - h * .5), (x + 20, hz - h)], 10), 9, 1.5); fr = np.zeros_like(m)
    for a in np.linspace(-3.05, -.1, 11): fr = np.maximum(fr, p.shape(Watercolor.petal_pts(x + 20, hz - h, a, 120, 9, curl=(.55 if a < -1.57 else -.55)), soft=1.6))
    mm = np.maximum(tr, fr); p.glaze(mm, C['IND'], .7, edge=.6, gran=.4); m = np.maximum(m, mm)
roofs = p.shape([(430, hz), (470, hz - 50), (520, hz - 52), (560, hz), (600, hz - 40), (660, hz - 44), (700, hz)], soft=3); p.glaze(roofs, C['IND'], .6, edge=.6); m = np.maximum(m, roofs)
sp_ = p.shape([(820, hz), (826, hz - 90), (840, hz - 150), (852, hz - 90), (858, hz)], soft=2); p.glaze(sp_, C['IND'], .7, edge=.6); m = np.maximum(m, sp_)
save(p, m, 'far')
# field: rice paddies in rows, a water channel catching the sky, the raised bund path curving toward us
p = new(13); m = np.zeros((H, W), np.float32)
fld = p.shape([(0, 1100), (W, 1100), (W, H), (0, H)], soft=4); p.glaze(fld, C['OLIVE'], .55, edge=.2, gran=.5); m = np.maximum(m, fld)
for k in range(26):
    y = 1110 + (k ** 1.6) * 6.2
    if y > H: break
    p.stroke(spline([(-20, y), (W / 2, y + 4 + k * .6), (W + 20, y)], 10), 2 + k * .7, C['SAP'], .25, dry=.6)
wat = p.shape([(0, 1180), (W, 1168), (W, 1205), (0, 1222)], soft=3); p.glaze(wat, C['TEAL'], .35, edge=.7); p.lift(wat * (p.XX > 700) * (p.XX < 1100), .5)
bund = p.shape(spline([(560, 1100), (600, 1300), (520, 1560), (420, 1800), (300, 2100), (720, 2100), (720, 1800), (690, 1560), (660, 1300), (590, 1100)], 14), soft=3, ragged=.2)
p.glaze(bund, C['OCH'], .7, edge=.7, gran=.6); p.glaze(bund * (p.YY > 1600), C['SIE'], .35, edge=0, gran=.5)
save(p, m, 'field')
# foreground turmeric plants: big lanceolate leaves rising from the bottom edge
p = new(14); m = np.zeros((H, W), np.float32)
rng = np.random.default_rng(5)
for i in range(16):
    x = rng.uniform(-60, W + 60); a = -np.pi / 2 + rng.uniform(-.6, .6); L = rng.uniform(420, 700); w = rng.uniform(70, 110)
    lf = p.shape(Watercolor.petal_pts(x, H + 40, a, L, w, curl=rng.uniform(-.25, .25)), soft=2.2, ragged=.15)
    p.glaze(lf, C['LEAF'] if i % 3 else C['SAP'], 1.0, edge=.8, gran=.3, bloom=1 if i % 4 == 0 else 0); p.glaze(lf * (p.YY > H - 500), C['LEAFD'], .45, edge=0, gran=.3)
    tip = (np.cos(a) * L, np.sin(a) * L); p.stroke(spline([(x, H + 40), (x + tip[0] * .5, H + 40 + tip[1] * .5), (x + tip[0] * .95, H + 40 + tip[1] * .95)], 8), 3, C['LEAFD'], .5, dry=.2)
    m = np.maximum(m, lf)
save(p, m, 'fg')
# the enduri macro: a brass plate, two turmeric-leaf parcels, one opened on its white rice cake
p = Watercolor(1300, 2100, seed=15, paper_tone='#f6eedd'); p.paper()
p.gradient_wash(0, 2100, hexc('#e8d6b4'), hexc('#c9a878'), strength=.5)
plate = p.shape(blob_pts(650, 1040, 520, 190, rough=.02, n=200, seed=1), soft=2); p.glaze(plate, C['BRASS'], .8, edge=.9, gran=.3); p.lift(p.shape(blob_pts(560, 990, 330, 90, rough=.05, seed=2), soft=30), .35)
inner = p.shape(blob_pts(650, 1040, 440, 150, rough=.02, n=200, seed=3), soft=3); p.glaze(inner, C['OCH'], .35, edge=.6)
for (cx, cy, rot, open_) in [(460, 980, -.25, False), (800, 1010, .15, True)]:
    lf = p.shape(Watercolor.petal_pts(cx - 260 * np.cos(rot), cy - 260 * np.sin(rot), rot, 520, 150, curl=.05), soft=2.4)
    p.glaze(lf, C['LEAF'], .85, edge=.9, gran=.35, bloom=1); p.stroke(spline([(cx - 250 * np.cos(rot), cy - 250 * np.sin(rot)), (cx + 250 * np.cos(rot), cy + 250 * np.sin(rot))], 6), 3, C['LEAFD'], .55)
    for k in range(-6, 7):
        bx, by = cx + k * 34 * np.cos(rot), cy + k * 34 * np.sin(rot); p.line(spline([(bx, by), (bx + 40 * np.cos(rot - 1.1), by + 40 * np.sin(rot - 1.1) + 30)], 4), 1.4, C['LEAFD'], .35)
    if open_:
        cake = p.shape(blob_pts(cx + 10, cy - 10, 170, 66, rough=.06, n=140, seed=8, rot=rot), soft=2.5); p.lift(cake, .9); p.glaze(cake, C['CREAM'], .5, edge=.5, gran=.5)
        p.glaze(p.shape(blob_pts(cx + 30, cy + 10, 120, 30, rough=.1, seed=9, rot=rot), soft=14), C['OCH'], .25, edge=0)
        p.splatter(C['UMB'], n=26, box=(cx - 120, cy - 50, cx + 140, cy + 30), size=(1.5, 3), strength=.5)
    else:
        p.glaze(p.shape(blob_pts(cx, cy, 200, 56, rough=.05, seed=10, rot=rot), soft=8), C['LEAFD'], .35, edge=0)
save(p, None, 'enduri')
print('ok')
