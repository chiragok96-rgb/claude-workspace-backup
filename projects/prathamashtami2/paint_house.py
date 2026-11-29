# The family's mud house, in watercolour: identical geometry in a night and a dawn variant (same seeds), layered as RGBA plates.
import sys, os, numpy as np
sys.path.insert(0, os.path.expanduser('~/.claude/skills/claude-drawing/lib'))
from watercolor import Watercolor, hexc
from core import blob_pts, spline
from PIL import Image
OUT = '/home/user/prathamashtami2/plates4'; K = 1.2; W, H = int(1080 * K), int(1920 * K)
C = {k: hexc(v) for k, v in dict(SKYT='#9bb0cf', PEACH='#f4b88a', GOLD='#f4c870', IND='#2c3768', DEEP='#1c2250', VIO='#5a4a86', OCH='#d9a448', SIE='#a4542a', MUD='#c98a52', MUDD='#8a5230',
  STRAW='#cfa44e', STRAWD='#8a6428', UMB='#4a2a18', SAP='#6a8a3a', OLIVE='#8a9a46', IND2='#47528a', CREAM='#f6efdc').items()}
S = lambda pts: [(x * K, y * K) for x, y in pts]
def new(seed, tone='#f8f1e2'): p = Watercolor(W, H, seed=seed, paper_tone=tone); p.paper(); return p
def save(p, mask, name):
    img = np.asarray(p.composite()).astype(np.uint8)
    Image.fromarray(np.dstack([img, (np.clip(mask, 0, 1) * 255).astype(np.uint8)]) if mask is not None else img).save(f'{OUT}/{name}.png')
def night(p, strength=.8, c='IND'): p.glaze(np.ones((H, W), np.float32), C[c], strength, edge=0, gran=.25, variation=.2)
# skies
p = new(21); p.gradient_wash(0, 1250 * K, C['SKYT'], C['PEACH'], strength=.8, soft_bottom=120); p.gradient_wash(800 * K, 1300 * K, C['PEACH'], C['GOLD'], strength=.6, soft_bottom=90)
for k in range(5): p.glaze(p.shape(S(spline([(100 + k * 230, 330 + 70 * (k % 3)), (260 + k * 230, 310 + 70 * (k % 3)), (420 + k * 230, 335 + 70 * (k % 3))], 8)), soft=14, ragged=.4), C['PEACH'], .3, edge=.3, gran=.3)
p.lift(p.shape(blob_pts(800 * K, 1090 * K, 90 * K, 90 * K, rough=.03, n=120, seed=4), soft=10), .8); save(p, None, 'sky_dawn')
p = new(22); p.gradient_wash(0, 1250 * K, C['DEEP'], C['IND2'], strength=.95, soft_bottom=120); p.gradient_wash(900 * K, 1300 * K, C['IND2'], C['VIO'], strength=.6, soft_bottom=80)
p.splatter(hexc('#fff2c8'), n=70, box=(0, 0, W, 900 * K), size=(1.2, 3.2), strength=.9); p.lift(p.shape(blob_pts(220 * K, 300 * K, 46 * K, 46 * K, rough=.02, n=120, seed=5), soft=4), .95)
p.glaze(p.shape(blob_pts(244 * K, 286 * K, 42 * K, 42 * K, rough=.02, n=120, seed=6), soft=4), C['DEEP'], .75, edge=0, gran=.2); save(p, None, 'sky_night')
# back: far palms and the field and the courtyard
def back(v):
    p = new(23); m = np.zeros((H, W), np.float32); hz = 1190
    for x, h in [(60, 330), (150, 260), (950, 300), (1030, 360), (130, 220), (990, 230)]:
        tr = p.band(S(spline([(x, hz), (x + 8, hz - h * .5), (x + 20, hz - h)], 10)), 9 * K, 1.5); fr = np.zeros_like(m)
        for a in np.linspace(-3.05, -.1, 11): fr = np.maximum(fr, p.shape(S([(0, 0)]) and [(x * K + 20 * K + np.cos(a) * 0, 0)] and Watercolor.petal_pts((x + 20) * K, (hz - h) * K, a, 120 * K, 9 * K, curl=(.55 if a < -1.57 else -.55)), soft=1.6))
        mm = np.maximum(tr, fr); p.glaze(mm, C['IND2'], .75, edge=.6, gran=.4); m = np.maximum(m, mm)
    fld = p.shape(S([(0, hz), (1080, hz), (1080, 1920), (0, 1920)]), soft=4); p.glaze(fld, C['OLIVE'], .6, edge=.2, gran=.5); m = np.maximum(m, fld)
    for k in range(18):
        y = (hz + 6 + k ** 1.5 * 4.2) * K
        if y > 1280 * K: break
        p.stroke(S(spline([(-20, y / K), (540, y / K + 3), (1100, y / K)], 8)), 2 + k * .5, C['SAP'], .28, dry=.6)
    yard = p.shape(S(spline([(-40, 1250), (200, 1236), (540, 1230), (880, 1236), (1120, 1250), (1120, 1960), (-40, 1960)], 10)), soft=3, ragged=.2); p.glaze(yard, C['MUD'], .75, edge=.5, gran=.55); m = np.maximum(m, yard)
    for k in range(10): p.stroke(S(spline([(-20, 1300 + k * 52), (540, 1296 + k * 52 + 8), (1100, 1300 + k * 52)], 8)), 5, C['MUDD'], .16, dry=.7)
    if v == 'night': night(p, .78)
    save(p, m, 'back_' + v)
def house(v):
    # walls
    p = new(24); wall = p.shape(S([(200, 770), (880, 770), (884, 1252), (196, 1252)]), soft=2, ragged=.12); win = np.zeros((H, W), np.float32)
    p.glaze(wall, C['MUD'], .85, edge=.7, gran=.6, bloom=2); p.glaze(wall * (p.YY > 1090 * K), C['SIE'], .4, edge=0, gran=.5)
    plinth = p.shape(S([(170, 1222), (910, 1222), (916, 1262), (164, 1262)]), soft=2); p.glaze(plinth, C['MUDD'], .6, edge=.8, gran=.5)
    door = p.shape(S([(330, 960), (440, 960), (444, 1224), (326, 1224)]), soft=1.6); p.glaze(door, C['UMB'], .95, edge=.5, gran=.3)
    wf = p.shape(S([(572, 892), (708, 892), (708, 1050), (572, 1050)]), soft=1.4); p.glaze(wf, C['UMB'], .9, edge=.6, gran=.3)
    hole = np.clip(p.shape(S([(584, 904), (696, 904), (696, 1038), (584, 1038)]), soft=1.2), 0, 1)
    dots = np.zeros((H, W), np.float32)
    for (x0, y0, x1, y1) in [(300, 930, 470, 1224), (546, 866, 734, 1072)]:
        pts = [(x, y0) for x in np.arange(x0, x1, 22)] + [(x1, y) for y in np.arange(y0, y1, 22)] + [(x0, y) for y in np.arange(y0, y1, 22)]
        for (x, y) in pts: dots = np.maximum(dots, p.shape(blob_pts(x * K, y * K, 4.4 * K, 4.4 * K, rough=.05, n=20, seed=int(x + y)), soft=.8))
    p.lift(dots, .9)
    if v == 'night': night(p, .7)
    # key the walls
    alpha = np.maximum(wall, np.maximum(plinth, np.maximum(door, wf))) * (1 - hole); save(p, alpha, 'wall_' + v)
    # roof (thatch, hip)
    p = new(25); roof = p.shape(S([(110, 808), (330, 520), (750, 520), (970, 808)]), soft=2, ragged=.2)
    p.glaze(roof, C['STRAW'], .85, edge=.7, gran=.6, bloom=2); p.glaze(roof * (p.YY > 740 * K), C['STRAWD'], .5, edge=0, gran=.4)
    for k in range(70):
        x = 120 + k * 12.4; xt = 340 + (x - 110) * .48 if x < 540 else 540 + (x - 540) * .48
        p.stroke(S(spline([(x, 806), ((x + xt) / 2, 670), (xt, 530)], 6)), 2.4, C['STRAWD'], .28, dry=.5)
    eave = p.shape(S([(112, 780), (968, 780), (972, 818), (108, 818)]), soft=2); p.glaze(eave, C['UMB'], .5, edge=.5, gran=.5)
    if v == 'night': night(p, .72)
    save(p, np.maximum(roof, eave), 'roof_' + v)
for v in ('dawn', 'night'): back(v); house(v)
print('ok')
