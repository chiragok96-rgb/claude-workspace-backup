# Night plates (watercolour): Aai's lap and the younger, the lamp, the bhara pole against the wall; plus Aai's hand (RGBA).
import sys, os, numpy as np
sys.path.insert(0, os.path.expanduser('~/.claude/skills/claude-drawing/lib'))
from watercolor import Watercolor, hexc
from core import blob_pts, spline, polygon_mask, blur
from PIL import Image
OUT = os.path.join(os.path.dirname(__file__), '..', 'plates')
W, H, OX, OY = 1300, 2100, 110, 90          # plate covers the frame plus a margin for the camera
C = {k: hexc(v) for k, v in dict(IND='#2b3566', PAY='#3a4256', CRIM='#a8262b', ALIZ='#7c1a2a', OCH='#dca448', SIE='#a4542a', UMB='#4e3424',
     SKIN='#c58e64', SKD='#8a5636', HAIR='#231a1a', CREAM='#e8dcc0', GOLD='#d9a43c').items()}
def sp(pts, per=14): return spline([(x + OX, y + OY) for x, y in pts], per)
def plate(seed):
    p = Watercolor(W, H, seed=seed, paper_tone='#f6eedd'); p.paper(); return p
def dist(p, x, y): return np.hypot(p.XX - (x + OX), p.YY - (y + OY))

p = plate(41)
lamp = (250, 1215)
lit = np.clip(1 - dist(p, *lamp) / 900, 0, 1) ** 1.6
# night wall: indigo, deeper far from the lamp; the lamp's pool left as warm paper
wall = p.shape(sp([(-200, -200), (1300, -200), (1300, 1235), (-200, 1245)], 4), soft=3)
p.glaze(wall * (0.55 + 0.6 * (1 - lit)), C['OCH'], 0.35, edge=0, gran=0.3)
p.glaze(wall * np.clip(1.15 - 1.3 * lit, 0, 1), C['IND'], 0.95, edge=0.3, gran=0.6, bloom=2)
p.glaze(wall * np.clip(1 - 1.6 * lit, 0, 1) * (p.YY < 700 + OY), C['PAY'], 0.6, edge=0, gran=0.5)
# floor: umber, warmer in the lamp's pool
floor = p.shape(sp([(-200, 1235), (1300, 1228), (1300, 2100), (-200, 2100)], 4), soft=3)
p.glaze(floor, C['SIE'], 0.7, edge=0.5, gran=0.5)
p.glaze(floor * np.clip(1.1 - 1.2 * lit, 0, 1), C['UMB'], 0.95, edge=0.2, gran=0.6, bloom=1)
# the window: a small night with the moon
win = p.shape(blob_pts(300 + OX, 470 + OY, 120, 170, rough=0.06, n=120, seed=3), soft=3)
p.glaze(win, C['IND'], 0.55, edge=0.9, gran=0.7); p.lift(p.shape(blob_pts(330 + OX, 400 + OY, 30, 30, rough=0.05, seed=4), soft=2), 0.9)
# the bhara pole leaning on the wall, nodes; its two baskets on the floor
pole = sp([(150, 1250), (260, 900), (390, 520)], 10)
p.glaze(p.band(pole, 24, 1.5), C['OCH'], 0.95, edge=0.9, gran=0.3); p.glaze(p.band(pole, 8, 1) * 1, C['SIE'], 0.35, edge=0, gran=0.2)
for u in (0.18, 0.4, 0.62, 0.84):
    x, y = 150 + (390 - 150) * u, 1250 + (520 - 1250) * u
    p.stroke(sp([(x - 14, y + 4), (x + 14, y - 4)], 4), 5, C['UMB'], 0.8, dry=0.1)
for bx in (70, 360):
    b = p.shape(sp([(bx - 85, 1130), (bx + 85, 1130), (bx + 70, 1220), (bx, 1250), (bx - 70, 1220)], 8), soft=2)
    p.glaze(b, C['OCH'], 0.8, edge=0.8, gran=0.5); p.glaze(b * (p.YY > 1180 + OY), C['SIE'], 0.5, edge=0, gran=0.4)
    for k in range(5): p.stroke(sp([(bx - 80 + k * 4, 1145 + k * 20), (bx + 80 - k * 4, 1145 + k * 20)], 6), 2.2, C['UMB'], 0.45, dry=0.3)
# Aai's lap: the crimson sari falling from the right edge, a gold border along the fold, the pallu up the right side
lap = p.shape(sp([(1300, 640), (1060, 700), (940, 860), (900, 960), (720, 975), (520, 1030), (420, 1110), (430, 1200), (560, 1250), (1300, 1250)], 12), soft=2.5, ragged=0.15)
p.glaze(lap, C['CRIM'], 0.95, edge=0.9, gran=0.35, bloom=1)
p.glaze(lap * np.clip((dist(p, *lamp) - 300) / 700, 0, 1), C['ALIZ'], 0.75, edge=0, gran=0.4)
for f in ([(1240, 760), (1100, 980), (1060, 1240)], [(980, 1000), (900, 1120), (880, 1250)], [(760, 1030), (700, 1140), (690, 1250)]):
    p.glaze(p.band(sp(f, 10), 26, 10), C['ALIZ'], 0.55, edge=0, gran=0.3)
border = p.band(sp([(1300, 660), (1070, 718), (950, 880), (910, 978), (720, 994), (530, 1048), (440, 1120)], 12), 20, 1.6)
p.glaze(border, C['GOLD'], 0.9, edge=0.7, gran=0.3); p.glaze(p.band(sp([(1300, 676), (1076, 734), (958, 894), (916, 994), (724, 1008), (536, 1062), (448, 1132)], 12), 5, 1), C['CRIM'], 0.8, edge=0, gran=0.2)
# the younger: head on her lap, face turned up toward her; a cream kurta shoulder running down to the left
kurta = p.shape(sp([(520, 1030), (440, 1060), (330, 1120), (250, 1190), (270, 1250), (420, 1250), (520, 1150), (560, 1060)], 10), soft=2)
p.glaze(kurta, C['CREAM'], 0.7, edge=0.8, gran=0.3); p.glaze(kurta * np.clip((dist(p, *lamp) - 150) / 500, 0, 1), C['IND'], 0.35, edge=0, gran=0.3)
face = p.shape(sp([(560, 1000), (548, 960), (552, 930), (566, 918), (570, 902), (582, 900), (588, 912), (600, 914), (614, 930), (618, 952), (628, 960), (620, 972), (626, 986), (612, 1004), (586, 1022), (566, 1022)], 8), soft=1.6, ragged=0.1)
p.glaze(face, C['SKIN'], 0.85, edge=0.7, gran=0.25); p.glaze(face * np.clip((p.XX - (575 + OX)) / 60, 0, 1), C['SKD'], 0.5, edge=0, gran=0.2)
hair = p.shape(blob_pts(520 + OX, 958 + OY, 78, 70, rough=0.12, n=140, seed=9, rot=-.3), soft=2.5, ragged=0.3)
hair = np.clip(hair - face, 0, 1)
p.glaze(hair, C['HAIR'], 1.0, edge=0.6, gran=0.5)
for k in range(9): a = -2.4 + k * .22; p.stroke(sp([(520 + 30 * np.cos(a), 958 + 30 * np.sin(a)), (520 + 74 * np.cos(a + .2), 958 + 66 * np.sin(a + .2))], 6), 2, C['PAY'], 0.35, dry=0.4)
p.line(sp([(592, 936), (600, 940)], 4), 1.6, C['SKD'], 0.7)    # closed lash: he is half asleep, still asking
# the lamp: brass diya on the floor (its flame is drawn live)
p.glaze(p.shape(sp([(lamp[0] - 46, lamp[1] - 6), (lamp[0] + 46, lamp[1] - 6), (lamp[0] + 30, lamp[1] + 20), (lamp[0] - 30, lamp[1] + 20)], 6), soft=1.5), C['OCH'], 0.95, edge=0.9, gran=0.3)
p.composite().save(f'{OUT}/night.png')

# Aai's hand (RGBA): forearm from the right, glass and gold bangles, fingers curving over his hair
h = plate(77)
arm = sp([(1300, 820), (1000, 850), (800, 880), (700, 896), (650, 902), (628, 916), (640, 930), (690, 928), (720, 936), (760, 930), (820, 936), (1000, 930), (1300, 930)], 10)
m = h.shape(arm, soft=1.8, ragged=0.12)
h.glaze(m, C['SKIN'], 0.9, edge=0.7, gran=0.25); h.glaze(m * np.clip((h.YY - (880 + OY)) / 50, 0, 1), C['SKD'], 0.55, edge=0, gran=0.2)
for k, col in enumerate(['CRIM', 'GOLD', 'CRIM', 'GOLD', 'GOLD']):
    x = 860 + k * 16; h.glaze(h.band(sp([(x, 840), (x + 6, 950)], 4), 10, 1), C[col], 0.95, edge=0.6, gran=0.2)
for k in range(3): h.line(sp([(660 + k * 22, 906 + k * 3), (672 + k * 22, 926 + k * 2)], 4), 1.6, C['SKD'], 0.6)
sleeve = h.shape(sp([(1300, 790), (1120, 800), (1080, 880), (1110, 960), (1300, 970)], 8), soft=2)
h.glaze(sleeve, C['CRIM'], 0.95, edge=0.9, gran=0.4); h.glaze(h.band(sp([(1124, 800), (1084, 880), (1112, 960)], 8), 12, 1.2), C['GOLD'], 0.9, edge=0.5)
img = np.asarray(h.composite()).astype(np.uint8)
alpha = np.clip(np.maximum(m, sleeve) * 255 * 1.05, 0, 255).astype(np.uint8)
Image.fromarray(np.dstack([img, alpha])).save(f'{OUT}/hand.png')
print('ok')
