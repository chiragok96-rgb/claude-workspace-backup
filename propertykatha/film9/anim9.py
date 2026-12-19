"""film9 ("mutation / patta / bhulekh") - Blender/Cycles on the real land from film2/land.py.
  /home/user/bpyenv/bin/python anim9.py <outdir> <frames "a-b,c"> [scale=1] [spp=28]
One continuous camera arcing over ONE plot of Ram Babu's land for 66.3 s. The story is told by things
arriving on and above that plot - that is the thing that made the four-measures film work, and it is the
only thing carried over from it. Writes f_NNNNN.png and f_NNNNN.json (projected anchors, for ov9.py)."""
import os, sys, json, math
os.environ.setdefault("GATE_OPEN", "1"); os.environ.setdefault("HOUSE", "0"); os.environ.setdefault("HAZE", "1")
os.environ.setdefault("SUNROT", "118"); os.environ.setdefault("ELEV", "37")
os.environ.setdefault("CARD", "0"); os.environ.setdefault("FILL", "0.18")
OUT = sys.argv[1]; SPEC = sys.argv[2]
SCALE = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0; SPP = int(sys.argv[4]) if len(sys.argv) > 4 else 28
HERE9 = os.path.dirname(os.path.abspath(__file__)); LAND = os.path.join(HERE9, "..", "film2", "land.py")
TEX = os.path.join(HERE9, "..", "film6", "tex")
sys.argv = [sys.argv[0], "anim", "/dev/null"]
exec(open(LAND).read())
import bpy, bmesh
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
FPS = 30.0
DUR = 66.30
def frames(spec):
    out = []
    for part in spec.split(","):
        if "-" in part: a, b = map(int, part.split("-")); out += list(range(a, b + 1))
        elif part: out.append(int(part))
    return out
def cl(x, a=0.0, b=1.0): return max(a, min(b, x))
def ss(a, b, t): x = cl((t - a) / (b - a)); return x * x * (3 - 2 * x)
def sm5(a, b, t): x = cl((t - a) / (b - a)); return x ** 3 * (x * (6 * x - 15) + 10)
def lerp(a, b, k): return a + (b - a) * k
def pulse(a, b, c, d, t): return ss(a, b, t) * (1 - ss(c, d, t))

# ------------------------------------------------------------------ the plot
FT = 0.3048
PW, PD = 33 * FT, 66 * FT                       # 10.06 x 20.12 m - the width that is proven to fit 9:16
PX, CY = 10.5, 49.0
HW, HD = PW / 2, PD / 2
_tm = bpy.data.objects["terrain"].data
for v in _tm.vertices:
    if -10 < v.co.x < 28 and CY - 40 < v.co.y < CY + 40: v.co.z = min(v.co.z, 0.02)
# a palm goes if its own shadow lands on the plot - a frond-shaped smear over marked land owns the frame
_sa = math.radians(float(os.environ.get("SUNROT", "118"))) + math.pi
_sx, _sy = math.sin(_sa), math.cos(_sa)
_rl = 12.0 / math.tan(math.radians(float(os.environ.get("ELEV", "37"))))
def _casts_on_plot(o):
    for i in range(13):
        u = i / 12.0
        x, y = o.location.x + _sx * _rl * u, o.location.y + _sy * _rl * u
        if PX - HW - 3 < x < PX + HW + 3 and CY - HD - 4 < y < CY + HD + 4: return True
    return False
_rm = [o for o in PALMS if (-15 < o.location.x < 24 and 16 < o.location.y < 84) or _casts_on_plot(o)]
PALMS = [o for o in PALMS if o not in _rm]
for o in _rm: bpy.data.objects.remove(o)
_rng9 = random.Random(23)
_keep = []
for o in TUFTS:
    x, y = o.location[0], o.location[1]
    d = math.hypot(x - PX, y - CY)
    if y < 16 or y > 108 or x < -28 or x > 50 or (d > 32 and _rng9.random() < 0.22):
        bpy.data.objects.remove(o)
    else: _keep.append(o)
TUFTS = _keep
for o in HOUSE_OBJS + LOCK + BOARD:
    try: o.hide_render = True
    except Exception: pass

# ------------------------------------------------------------------ build helpers
def boxb(sc, base, m, name="b", bev=0.012):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=sc, verts=bm.verts)
    bmesh.ops.translate(bm, vec=(0, 0, sc[2] / 2), verts=bm.verts)
    if bev: bmesh.ops.bevel(bm, geom=list(bm.edges) + list(bm.verts), offset=bev, segments=2, affect='EDGES')
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m)
    o = bpy.data.objects.new(name, me); B.link(o); o.location = base; return o
def plane(w, d, loc, m, name="pl", up=True):
    bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=0.5)
    bmesh.ops.scale(bm, vec=(w, d, 1), verts=bm.verts)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m)
    o = bpy.data.objects.new(name, me); B.link(o); o.location = loc
    if not up: o.rotation_euler = (math.radians(90), 0, 0)
    return o
def cylb(r, h, base, m, v=16, name="c"):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=v, radius1=r, radius2=r * .9, depth=h)
    bmesh.ops.translate(bm, vec=(0, 0, h / 2), verts=bm.verts)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m)
    o = bpy.data.objects.new(name, me); B.link(o); o.location = base; return o

M_WOOD  = B.mat("post9",  (0.20, 0.13, 0.07), rough=0.86)
M_ROPE  = B.mat("rope9",  (0.56, 0.44, 0.25), rough=0.92)
M_PLAS  = B.mat("plas9",  (0.63, 0.57, 0.47), rough=0.90)
M_PLAS2 = B.mat("plas9b", (0.56, 0.50, 0.42), rough=0.92)
M_RCC   = B.mat("rcc9",   (0.27, 0.26, 0.24), rough=0.88)
M_PLIN  = B.mat("plin9",  (0.34, 0.26, 0.19), rough=0.94)
M_TEAK  = B.mat("teak9",  (0.13, 0.07, 0.03), rough=0.52)
M_GLASS = B.mat("glass9", (0.04, 0.05, 0.06), rough=0.16)
M_BAND  = B.mat("band9",  (0.50, 0.36, 0.15), rough=0.55)
M_GOLD  = B.mat("gold9",  (0.74, 0.54, 0.20), rough=0.30, metal=0.90)
M_IRON  = B.mat("iron9",  (0.12, 0.12, 0.13), rough=0.45, metal=0.80)
M_RED   = B.mat("red9",   (0.42, 0.07, 0.05), rough=0.60)
M_CREAM = B.mat("cream9", (0.69, 0.64, 0.54), rough=0.88)
# the roof slab read as a clean light-grey lid from this camera, which is what made the offices
# look like models. A real one is weathered, darker than its walls, and its parapet is plastered.
M_ROOF  = B.mat("roof9",  (0.165, 0.158, 0.145), rough=0.96)
M_COPE  = B.mat("cope9",  (0.40, 0.29, 0.14), rough=0.80)
M_DADO  = B.mat("dado9",  (0.46, 0.31, 0.15), rough=0.86)
M_FRAME = B.mat("frm9",   (0.75, 0.73, 0.69), rough=0.56)
M_STEP  = B.mat("step9",  (0.355, 0.300, 0.238), rough=0.86)

def m_soil():
    """a band of lifted earth: laterite, broken so the top never flattens into a grey lid"""
    m = bpy.data.materials.new("soil9"); m.use_nodes = True; nt, ns, L = nodes(m); bs = ns["Principled BSDF"]
    nz = N(nt, "ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 20.0
    nz.inputs["Detail"].default_value = 5.0; nz.inputs["Roughness"].default_value = 0.65
    rp = ramp(nt, [(0.35, (0.35, 0.165, 0.090)), (0.62, (0.47, 0.250, 0.140)), (1.0, (0.58, 0.345, 0.200))])
    L.new(nz.outputs["Fac"], rp.inputs["Fac"]); L.new(rp.outputs["Color"], bs.inputs["Base Color"])
    bs.inputs["Roughness"].default_value = 0.95
    bm_ = N(nt, "ShaderNodeBump"); bm_.inputs["Strength"].default_value = 0.30
    L.new(nz.outputs["Fac"], bm_.inputs["Height"]); L.new(bm_.outputs["Normal"], bs.inputs["Normal"])
    return m
M_SOIL = m_soil()

# ------------------------------------------------------------------ 1. boundary posts + rope
POSTS, ROPE, POST_XY = [], [], []
for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
    x, y = PX + sx * HW, CY + sy * HD
    POST_XY.append((x, y))
    POSTS.append(cylb(0.085, 1.05, (x, y, 0.0), M_WOOD, name="post"))
for i in range(4):
    x0, y0 = POST_XY[i]; x1, y1 = POST_XY[(i + 1) % 4]
    seg = 7
    for k in range(seg):
        u0, u1 = k / seg, (k + 1) / seg
        ax, ay = lerp(x0, x1, u0), lerp(y0, y1, u0)
        bx, by = lerp(x0, x1, u1), lerp(y0, y1, u1)
        mx, my = (ax + bx) / 2, (ay + by) / 2
        ln = math.hypot(bx - ax, by - ay)
        o = cylb(0.022, ln, (mx, my, 0.80), M_ROPE, v=8, name="rope")
        o.rotation_euler = (math.pi / 2, 0, math.atan2(by - ay, bx - ax) + math.pi / 2)
        o.location = (mx, my, 0.80 - 0.012 * math.sin(math.pi * ((k + .5) / seg)))
        ROPE.append((o, i * seg + k))

# ------------------------------------------------------------------ 2. three stepping slabs
SLABS_ON = False
SLABS, SLAB_CAPS, SLAB_Y = [], [], [CY - 6.4, CY, CY + 6.4]
SLAB_T = 0.40
for i, sy in enumerate(SLAB_Y):
    SLABS.append(boxb((5.6, 3.4, SLAB_T), (PX, sy, 0.0), M_SOIL, name="slab%d" % i, bev=0.03))
    SLAB_CAPS.append(boxb((5.0, 2.8, 0.09), (PX, sy, 0.0), M_STEP, name="slabc%d" % i, bev=0.02))

# ------------------------------------------------------------------ 3. two offices on the land
def office(cx, cy, w, d, h, name, flip=False):
    """a small revenue office read at 60 m: plinth and two steps, an ochre dado, a waist band,
    framed windows with a mullion and a transom, a teak leaf in a door frame, a slab roof on an
    overhang with a parapet, a nameplate on the parapet face, a downpipe at the far corner."""
    objs = []
    sgn = -1 if not flip else 1
    fy = cy + sgn * (d / 2.0)
    objs.append(boxb((w + 0.60, d + 0.60, 0.34), (cx, cy, 0.0), M_PLIN, name=name + "_pl"))
    objs.append(boxb((w, d, h), (cx, cy, 0.34), M_CREAM, name=name + "_w"))
    objs.append(boxb((w + 0.05, d + 0.05, 0.58), (cx, cy, 0.34), M_DADO, name=name + "_dd"))
    objs.append(boxb((w + 0.13, d + 0.13, 0.14), (cx, cy, 0.34 + h - 0.40), M_BAND, name=name + "_bd"))
    objs.append(boxb((w + 0.52, d + 0.52, 0.15), (cx, cy, 0.34 + h), M_ROOF, name=name + "_r"))
    for ux, uy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        if ux:
            objs.append(boxb((0.11, d + 0.44, 0.20), (cx + ux * (w / 2 + 0.20), cy, 0.49 + h), M_CREAM, name=name + "_pa"))
            objs.append(boxb((0.17, d + 0.50, 0.04), (cx + ux * (w / 2 + 0.20), cy, 0.69 + h), M_COPE, name=name + "_pc"))
        else:
            objs.append(boxb((w + 0.48, 0.11, 0.20), (cx, cy + uy * (d / 2 + 0.20), 0.49 + h), M_CREAM, name=name + "_pa"))
            objs.append(boxb((w + 0.54, 0.17, 0.04), (cx, cy + uy * (d / 2 + 0.20), 0.69 + h), M_COPE, name=name + "_pc"))
    objs.append(boxb((w * 0.64, 0.07, 0.17), (cx, fy + sgn * 0.27, 0.52 + h), M_BAND, name=name + "_sg"))
    objs.append(boxb((w + 0.24, 0.46, 0.085), (cx, fy + sgn * 0.19, 2.30), M_CREAM, name=name + "_ch"))
    objs.append(boxb((w + 0.28, 0.07, 0.05), (cx, fy + sgn * 0.40, 2.26), M_COPE, name=name + "_cl"))
    for si in range(2):
        objs.append(boxb((1.80 - si * 0.16, 0.30, 0.115), (cx, fy + sgn * (0.42 - si * 0.17), si * 0.113), M_PLIN, name=name + "_st"))
    for ux in (-1, 1):
        objs.append(boxb((0.10, 0.13, 2.00), (cx + ux * 0.62, fy + sgn * 0.06, 0.34), M_FRAME, name=name + "_dj"))
    objs.append(boxb((1.34, 0.13, 0.11), (cx, fy + sgn * 0.06, 2.34), M_FRAME, name=name + "_dh"))
    objs.append(boxb((1.06, 0.09, 1.98), (cx, fy + sgn * 0.015, 0.34), M_TEAK, name=name + "_d"))
    for ux in (-1, 1):
        wx = cx + ux * (w / 2.0 - 1.02)
        objs.append(boxb((1.00, 0.08, 1.08), (wx, fy + sgn * 0.02, 1.02), M_GLASS, name=name + "_win"))
        for vx in (-1, 1):
            objs.append(boxb((0.09, 0.12, 1.26), (wx + vx * 0.545, fy + sgn * 0.06, 0.93), M_FRAME, name=name + "_wj"))
        objs.append(boxb((1.22, 0.16, 0.09), (wx, fy + sgn * 0.08, 0.93), M_FRAME, name=name + "_ws"))
        objs.append(boxb((1.22, 0.14, 0.09), (wx, fy + sgn * 0.07, 2.10), M_FRAME, name=name + "_wh"))
        objs.append(boxb((0.065, 0.13, 1.08), (wx, fy + sgn * 0.065, 1.02), M_FRAME, name=name + "_wm"))
        objs.append(boxb((1.00, 0.13, 0.065), (wx, fy + sgn * 0.065, 1.52), M_FRAME, name=name + "_wt"))
    objs.append(cylb(0.055, h + 0.26, (cx + (w / 2 - 0.16), cy - sgn * (d / 2 - 0.20), 0.34), M_IRON, v=10, name=name + "_dp"))
    return objs
REG_XY = (PX - 3.7, CY + HD + 2.2)
TAH_XY = (PX + 4.1, CY + HD + 2.4)
REG = office(REG_XY[0], REG_XY[1], 4.0, 3.2, 2.26, "reg")
TAH = office(TAH_XY[0], TAH_XY[1], 4.6, 3.6, 2.26, "tah", flip=False)
REG_B = [tuple(o.location) for o in REG]
TAH_B = [tuple(o.location) for o in TAH]

# ------------------------------------------------------------------ 4. the bank counter at the plot front
BANK = []
_bx, _by = PX, CY - HD - 2.5
BANK.append(boxb((5.2, 1.7, 0.24), (_bx, _by, 0.0), M_PLIN, name="bk_pl"))
BANK.append(boxb((4.7, 1.3, 1.00), (_bx, _by, 0.24), M_PLAS2, name="bk_c"))
BANK.append(boxb((5.0, 1.52, 0.08), (_bx, _by, 1.24), M_TEAK, name="bk_top"))
for i in range(9):
    BANK.append(cylb(0.026, 0.62, (_bx - 2.0 + i * 0.50, _by - 0.52, 1.32), M_IRON, v=8, name="bk_g"))
BANK.append(boxb((4.3, 0.08, 0.09), (_bx, _by - 0.52, 1.94), M_IRON, name="bk_gt"))
# end posts, a canopy and a blank fascia board, so the counter reads as a bank window and not a bench
for ux in (-1, 1):
    BANK.append(boxb((0.14, 0.14, 2.26), (_bx + ux * 2.46, _by - 0.50, 0.24), M_IRON, name="bk_po"))
BANK.append(boxb((5.40, 1.30, 0.13), (_bx, _by - 0.18, 2.26), M_RCC, name="bk_cn"))
BANK.append(boxb((4.90, 0.09, 0.46), (_bx, _by - 0.80, 1.78), M_CREAM, name="bk_fa"))
BANK.append(boxb((5.02, 0.06, 0.07), (_bx, _by - 0.83, 1.74), M_BAND, name="bk_fl"))
BANK_B = [tuple(o.location) for o in BANK]

# ------------------------------------------------------------------ 5. the sale board + chain
SALE = []
for ux in (-1, 1):
    SALE.append(cylb(0.055, 1.9, (PX + 3.2 + ux * 0.85, CY - HD + 1.3, 0.0), M_WOOD, v=10, name="sb_leg"))
SALE.append(boxb((2.3, 0.08, 1.35), (PX + 3.2, CY - HD + 1.3, 1.15), M_PLAS, name="sb_face"))
SALE_B = [tuple(o.location) for o in SALE]
CHAIN = []
for i in range(11):
    o = torus(0.105, 0.028, (PX + 0.4 + i * 0.40, CY - HD - 0.05, 0.10),
              rot=(math.radians(90) if i % 2 else 0, 0, 0), seg=14, sseg=5, m=M_IRON)
    CHAIN.append(o)

# ------------------------------------------------------------------ 6. contact shadows for the pasted people
def m_shadow(name, fn):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt, ns, L = nodes(m); bs = ns["Principled BSDF"]
    tc = N(nt, "ShaderNodeTexCoord"); mp = N(nt, "ShaderNodeMapping")
    im = N(nt, "ShaderNodeTexImage"); im.image = bpy.data.images.load(os.path.join(TEX, fn)); im.extension = 'CLIP'
    L.new(tc.outputs["Object"], mp.inputs["Vector"]); L.new(mp.outputs["Vector"], im.inputs["Vector"])
    mx = N(nt, "ShaderNodeMath", operation="MULTIPLY"); mx.inputs[1].default_value = 0.88
    L.new(im.outputs["Alpha"], mx.inputs[0]); L.new(mx.outputs[0], bs.inputs["Alpha"])
    bs.inputs["Base Color"].default_value = (0.012, 0.009, 0.007, 1.0)
    bs.inputs["Roughness"].default_value = 1.0; bs.inputs["Specular IOR Level"].default_value = 0.0
    return m, mp
SDIR = (_sx, _sy)
FIGL = {}
def shadow(fn, h, name):
    im = bpy.data.images.load(os.path.join(TEX, fn)); asp = im.size[0] / im.size[1]
    bpy.data.images.remove(im)
    d = h / math.tan(math.radians(float(os.environ.get("ELEV", "37")))); w = d * asp
    m, mp = m_shadow("sh_" + name, fn)
    mp.inputs["Scale"].default_value = (1.0 / w, 1.0 / d, 1.0)
    mp.inputs["Location"].default_value = (0.5, 0.5, 0.0)
    o = plane(w, d, (PX, CY, 0.055), m, "sh" + name)
    o.rotation_euler = (0, 0, math.atan2(SDIR[1], SDIR[0]) - math.pi / 2)
    o.visible_shadow = False; o.visible_diffuse = False; o.visible_glossy = False
    FIGL[name] = d; return o
# A..E are the five windows where the owner pastes a green-screen person. The land renders bare except
# for these shadows, so his cutouts sit on the soil instead of hovering over it - the one thing his own
# edit of the last film could not fix from the outside.
HGT = {"A": 1.72, "B": 1.72, "D": 1.74, "E": 1.70}
FIG = {k: shadow("fig_%s_sh.png" % f, HGT[k], k) for k, f in
       (("A", "father"), ("B", "father"), ("D", "arch"), ("E", "amin"))}
FEET, VIS = {}, {}
# feet positions, in metres on the plot. Chosen so no two shadows touch across the sun line, and so the
# person always stands in the half of frame the overlay is not using.
SPOTS = {"A": (PX - 2.4, CY - 3.4), "B": (PX - 2.8, CY - 6.4),
         "D": (PX + 5.4, CY + 1.6), "E": (PX - 5.0, CY - 7.0)}

# ------------------------------------------------------------------ camera: one continuous arc
# 24 m up on a 32 mm lens, riding a shallow arc 22-26 m out, looking at the plot centre. Verified below
# that the plot, both offices, the counter and the slabs stay inside x 70..1010, y 470..1840 throughout.
AZK = [(0.00, 8.4, -12.6), (6.00, 6.6, -12.0), (9.40, 5.0, -11.6), (14.20, 3.0, -11.8),
       (18.60, 1.0, -12.6), (22.10, -1.6, -13.4), (29.20, -3.4, -13.0), (35.20, -5.0, -13.6),
       (40.40, -2.0, -12.2), (45.40, 0.6, -11.8), (50.90, 3.0, -12.2), (55.20, 1.4, -12.8),
       (59.20, -0.6, -13.2), (66.30, -3.0, -15.0)]
AZT = [(t, math.atan2(dy, dx) + math.pi / 2) for (t, dx, dy) in AZK]
RADT = [(0.00, 23.5), (9.40, 22.4), (18.60, 24.6), (22.10, 25.4), (29.20, 24.2), (35.20, 23.0),
        (40.40, 22.6), (50.90, 24.4), (55.20, 25.0), (59.20, 24.0), (66.30, 22.2)]
TZT = [(0.00, 2.6), (9.40, 3.2), (18.60, 2.4), (29.20, 2.2), (40.40, 2.8), (50.90, 2.6),
       (59.20, 3.0), (66.30, 3.0)]
# the look-at drifts a little toward the far edge while the two offices are the subject, then
# eases back to the plot centre. One continuous re-aim, never a cut.
TOFF = [(0.00, 0.0), (15.40, 0.0), (18.60, 1.8), (26.00, 1.8), (33.00, 0.0), (66.30, 0.0)]
SWEEP, CAM_H, CAM_LENS = 0.34, 24.0, 32.0
def _tab(tab, t):
    if t <= tab[0][0]: return tab[0][1]
    if t >= tab[-1][0]: return tab[-1][1]
    i = 0
    while t > tab[i + 1][0]: i += 1
    a, b = tab[i], tab[i + 1]; u = (t - a[0]) / (b[0] - a[0]); u = u * u * (3 - 2 * u)
    return a[1] + (b[1] - a[1]) * u
def camera_at(t):
    a = -math.pi / 2 + _tab(AZT, t) * SWEEP; R_ = _tab(RADT, t)
    loc = Vector((PX + R_ * math.cos(a), CY + R_ * math.sin(a), CAM_H))
    loc += Vector((0.05 * math.sin(t * .5), 0.03 * math.sin(t * .4), 0.03 * math.sin(t * .7)))
    return loc, Vector((PX, CY + _tab(TOFF, t), _tab(TZT, t))), CAM_LENS
SCN = bpy.context.scene
cd = bpy.data.cameras.new("cam"); cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 36
CAM = bpy.data.objects.new("cam", cd); B.link(CAM); SCN.camera = CAM
TGT = bpy.data.objects.new("tgt", None); B.link(TGT)
_c = CAM.constraints.new('TRACK_TO'); _c.target = TGT; _c.track_axis = 'TRACK_NEGATIVE_Z'; _c.up_axis = 'UP_Y'

# ------------------------------------------------------------------ what is on the land at time t
GK = {}          # how far each building has grown out of the soil at time t, 0..1
def grow(objs, base, k, cx, cy):
    """grown out of the soil about its own footprint, never switched on"""
    k = max(k, 1e-3)
    for o, (bx, by, bz) in zip(objs, base):
        o.location = (cx + (bx - cx) * k, cy + (by - cy) * k, bz * k)
        o.scale = (k, k, k)
        o.hide_render = k < 0.02
def state(t):
    # 1. posts and rope snap in, one at a time, over the first line
    for i, p in enumerate(POSTS):
        k = sm5(0.15 + i * 0.16, 0.52 + i * 0.16, t)
        p.hide_render = k < 0.02; p.scale = (1, 1, max(k, 1e-3))
    for o, i in ROPE:
        k = sm5(0.85 + i * 0.022, 1.08 + i * 0.022, t)
        o.hide_render = k < 0.02; o.scale = (max(k, 1e-3), 1, 1)
    # 2. the bank counter: refuses the loan, then returns once at the payoff and sinks
    bk = pulse(3.30, 4.10, 6.20, 6.90, t) + pulse(55.20, 55.90, 56.20, 56.90, t)
    GK["bank"] = cl(bk / 0.7)
    grow(BANK, BANK_B, GK["bank"], _bx, _by)
    # 3. three stepping slabs: the path from registry to a changed name. Slab 2 is missing at 26.4-29.2,
    #    which is the whole point of that line - a case opened is not a name changed.
    gap = pulse(26.30, 26.90, 29.00, 29.50, t)
    for i, s in enumerate(SLABS):
        k = pulse(16.10 + i * 1.95, 16.90 + i * 1.95, 34.50, 34.95, t) + \
            pulse(39.00 + i * 0.10, 39.80 + i * 0.10, 58.80, 59.40, t)
        if i == 1: k *= (1 - gap)
        k = cl(k) if SLABS_ON else 0.0
        s.hide_render = True
        z = -0.34 + 0.46 * k
        s.location = (PX, SLAB_Y[i], z)
        c = SLAB_CAPS[i]; c.hide_render = True; c.location = (PX, SLAB_Y[i], z + SLAB_T)
    # 4. the two offices
    grow(REG, REG_B, cl(pulse(16.30, 17.45, 58.80, 59.60, t) / 0.8), REG_XY[0], REG_XY[1])
    grow(TAH, TAH_B, cl(pulse(18.30, 19.30, 58.80, 59.60, t) / 0.8), TAH_XY[0], TAH_XY[1])
    # 5. the sale board is pushed back out of the soil, and the chain lies across the front rope
    sb = pulse(37.00, 37.70, 38.40, 38.90, t)
    grow(SALE, SALE_B, cl(sb / 0.9), PX + 3.2, CY - HD + 1.3)
    chv = pulse(37.60, 38.20, 40.00, 40.50, t)
    for i, o in enumerate(CHAIN):
        o.hide_render = chv < 0.03
        o.scale = (max(chv, 1e-3),) * 3
    # 6. the five people
    vis = {"A": pulse(0.40, 0.95, 5.60, 5.98, t),
           "B": pulse(9.70, 10.25, 15.60, 16.10, t),
           "D": pulse(47.90, 48.45, 50.80, 51.30, t),
           "E": pulse(56.40, 56.95, 59.00, 59.50, t)}
    for k, o in FIG.items():
        v = min(1.0, vis[k]); VIS[k] = v
        # The owner pastes his cutouts at roughly five times life size - measured off his own published
        # cut, a 1.74 m man lands 460 px tall where the plot is only 52 px/m. A physically correct
        # 1.7 m shadow under a figure that size is invisible. So the proxy renders nothing and only
        # supplies the feet anchor; the contact pool is drawn in ov9.py at the pasted figure's scale.
        o.hide_render = True
        o.scale = (1, max(v, 1e-3), 1)
        xy = SPOTS[k]
        L = FIGL[k] * max(v, 1e-3) / 2.0
        o.location = (xy[0] + SDIR[0] * L, xy[1] + SDIR[1] * L, 0.055)
        FEET[k] = xy

# ------------------------------------------------------------------ anchors for the 2D pass
def anchors():
    out = {}
    pts = {"plot": (PX, CY, 1.2), "hi": (PX, CY, 6.2), "front": (PX, CY - HD + 1.0, 1.0),
           "back": (PX, CY + HD - 1.0, 1.0), "reg": (REG_XY[0], REG_XY[1], 2.9),
           "tah": (TAH_XY[0], TAH_XY[1], 3.0), "bank": (_bx, _by, 1.9),
           "regd": (REG_XY[0], REG_XY[1] - 1.7, 1.3), "tahd": (TAH_XY[0], TAH_XY[1] - 1.9, 1.3),
           "sale": (PX + 3.2, CY - HD + 1.3, 2.2)}
    for i, sy in enumerate(SLAB_Y): pts["s%d" % i] = (PX, sy, 0.40)
    # the four plot corners at two heights give the 2D pass a ground homography, so a sheet of paper
    # can be laid on the land in true perspective instead of pasted on as a flat card.
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
        pts["w%d" % i] = (PX + sx * HW, CY + sy * HD, 0.02)
        pts["v%d" % i] = (PX + sx * HW, CY + sy * HD, 1.52)
    for k, p in pts.items():
        v = world_to_camera_view(SCN, CAM, Vector(p)); out[k] = [round(v.x, 5), round(1.0 - v.y, 5)]
    # The bank is a veranda counter under a flat RCC canopy, so this camera sees mostly its roof and
    # the shape reads as a bare slab. Its fascia (bk_fa) is a real flat panel in the scene; exporting
    # the four corners of that panel's front face lets the 2D pass letter it in true perspective.
    # grow() moves a point about the footprint centre as p -> (cx+(px-cx)k, cy+(py-cy)k, pz*k),
    # so the board follows the building exactly as it rises instead of floating where it will land.
    bkk = GK.get("bank", 0.0)
    if bkk > 0.02:
        for i, (fx, fz) in enumerate(((-2.45, 2.24), (2.45, 2.24), (2.45, 1.78), (-2.45, 1.78))):
            v = world_to_camera_view(SCN, CAM, Vector((_bx + fx * bkk, _by - 0.845 * bkk, fz * bkk)))
            out["bkf%d" % i] = [round(v.x, 5), round(1.0 - v.y, 5)]
    out["bkk"] = round(bkk, 4)
    for k, xy in FEET.items():
        if VIS.get(k, 0.0) < 0.03: continue
        f = world_to_camera_view(SCN, CAM, Vector((xy[0], xy[1], 0.0)))
        hd = world_to_camera_view(SCN, CAM, Vector((xy[0], xy[1], HGT[k])))
        out["f_" + k] = [round(f.x, 5), round(1.0 - f.y, 5)]
        out["h_" + k] = [round(hd.x, 5), round(1.0 - hd.y, 5)]
    return out

SCN.cycles.samples = SPP; SCN.cycles.use_adaptive_sampling = True; SCN.cycles.adaptive_threshold = 0.055
SCN.cycles.use_denoising = True
SCN.cycles.max_bounces = 4; SCN.cycles.diffuse_bounces = 2; SCN.cycles.glossy_bounces = 2
SCN.cycles.transparent_max_bounces = 2; SCN.cycles.seed = 9
SCN.render.use_persistent_data = True
SCN.render.resolution_x = int(1080 * SCALE); SCN.render.resolution_y = int(1920 * SCALE)
SCN.render.image_settings.file_format = 'PNG'
SCN.view_settings.view_transform = 'AgX'
for lk in ('AgX - Punchy', 'Punchy'):
    try: SCN.view_settings.look = lk; break
    except Exception: pass
SCN.view_settings.exposure = float(os.environ.get("EXPO", "0.10"))
SCN.render.use_motion_blur = False

# ------------------------------------------------------------------ FIT=1: prove nothing is truncated
# The owner's standing rule is that nothing may ever run off the frame. Rather than find that out in a
# render, every corner of every object that is on screen at time t is projected here, every 0.1 s, and
# reported against the safe box. Captions own y<500, so content is allowed y 520..1840, x 60..1020.
if os.environ.get("FIT", "0") == "1":
    def bbox(cx, cy, w, d, h):
        return [(cx + sx * w / 2, cy + sy * d / 2, z) for sx in (-1, 1) for sy in (-1, 1) for z in (0.0, h)]
    worst = {}
    bad = []
    t = 0.0
    while t <= DUR + 1e-9:
        loc, tgt, lens = camera_at(t)
        CAM.location = loc; TGT.location = tgt; cd.lens = lens
        state(t); bpy.context.view_layer.update()
        pts = []
        pts += [("plot", (PX + sx * HW, CY + sy * HD, z)) for sx in (-1, 1) for sy in (-1, 1) for z in (0.0, 1.05)]
        for i, sy in enumerate(SLAB_Y):
            if not SLABS[i].hide_render:
                pts += [("slab%d" % i, p) for p in bbox(PX, sy, 5.6, 3.4, 0.52)]
        if not REG[1].hide_render: pts += [("reg", p) for p in bbox(REG_XY[0], REG_XY[1] - 0.16, 4.6, 4.03, 3.00)]
        if not TAH[1].hide_render: pts += [("tah", p) for p in bbox(TAH_XY[0], TAH_XY[1] - 0.16, 5.2, 4.43, 3.00)]
        if not BANK[1].hide_render: pts += [("bank", p) for p in bbox(_bx, _by - 0.05, 5.5, 1.80, 2.42)]
        if not SALE[2].hide_render: pts += [("sale", p) for p in bbox(PX + 3.2, CY - HD + 1.3, 2.3, 0.4, 2.0)]
        for k, v in VIS.items():
            if v > 0.03:
                x, y = SPOTS[k]
                pts += [("fig" + k, (x, y, 0.0)), ("fig" + k, (x, y, HGT[k]))]
        for nm, p in pts:
            v = world_to_camera_view(SCN, CAM, Vector(p))
            px, py = v.x * 1080, (1.0 - v.y) * 1920
            w = worst.setdefault(nm, [9e9, -9e9, 9e9, -9e9])
            w[0] = min(w[0], px); w[1] = max(w[1], px); w[2] = min(w[2], py); w[3] = max(w[3], py)
            if px < 60 or px > 1020 or py < 520 or py > 1840:
                bad.append((round(t, 2), nm, round(px), round(py)))
        t += 0.1
    for nm in sorted(worst):
        w = worst[nm]
        print("%-8s x %6.0f..%6.0f   y %6.0f..%6.0f %s" % (nm, w[0], w[1], w[2], w[3],
              "" if (w[0] >= 60 and w[1] <= 1020 and w[2] >= 520 and w[3] <= 1840) else "  <-- OUT"))
    print("violations", len(bad))
    # which object, and over which seconds - a count alone does not say what to move
    win = {}
    for tt, nm, px, py in bad:
        w = win.setdefault(nm, [tt, tt, 0]); w[1] = tt; w[2] += 1
    for nm in sorted(win):
        print("   %-8s %4d pts over t %.1f .. %.1f" % (nm, win[nm][2], win[nm][0], win[nm][1]))
    # the hero window: the owner pastes a 790 px tall person into the lower-left, so nothing of ours
    # may enter x<540, y>1080 between 35.0 and 39.0
    t = 35.0; clash = []
    while t <= 39.0:
        loc, tgt, lens = camera_at(t)
        CAM.location = loc; TGT.location = tgt; cd.lens = lens
        state(t); bpy.context.view_layer.update()
        ps = []
        for i, sy in enumerate(SLAB_Y):
            if not SLABS[i].hide_render: ps += [("slab%d" % i, p) for p in bbox(PX, sy, 5.6, 3.4, 0.52)]
        if not SALE[2].hide_render: ps += [("sale", p) for p in bbox(PX + 3.2, CY - HD + 1.3, 2.3, 0.4, 2.0)]
        if not BANK[1].hide_render: ps += [("bank", p) for p in bbox(_bx, _by - 0.05, 5.5, 1.80, 2.42)]
        if CHAIN[0].hide_render is False: ps += [("chain", (PX + 0.4 + i * 0.40, CY - HD - 0.05, 0.12)) for i in range(11)]
        for nm, p in ps:
            v = world_to_camera_view(SCN, CAM, Vector(p))
            px, py = v.x * 1080, (1.0 - v.y) * 1920
            if px < 540 and py > 1080: clash.append((round(t, 2), nm, round(px), round(py)))
        t += 0.1
    print("hero-zone clashes", len(clash))
    for c in clash[:12]: print("  ", c)
    for b in bad[:25]: print("  ", b)
    sys.exit(0)

# ANCH=1 writes only the projected anchors for a frame range - no render. The placement sheet needs
# marks every half second across each character window, and rendering those frames just to learn where
# a pair of feet lands would cost an hour for numbers Blender already knows.
if os.environ.get("ANCH", "0") == "1":
    os.makedirs(OUT, exist_ok=True)
    for f in frames(SPEC):
        t = f / FPS
        loc, tgt, lens = camera_at(t)
        CAM.location = loc; TGT.location = tgt; cd.lens = lens
        state(t); bpy.context.view_layer.update()
        json.dump(anchors(), open(os.path.join(OUT, "f_%05d.json" % f), "w"))
    print("anchors", len(frames(SPEC)))
    sys.exit(0)

import time
T0 = time.time(); os.makedirs(OUT, exist_ok=True)
for f in frames(SPEC):
    t = f / FPS
    path = os.path.join(OUT, "f_%05d.png" % f)
    if os.path.exists(path): continue
    loc, tgt, lens = camera_at(t)
    CAM.location = loc; TGT.location = tgt; cd.lens = lens
    state(t); bpy.context.view_layer.update()
    json.dump(anchors(), open(os.path.join(OUT, "f_%05d.json" % f), "w"))
    SCN.render.filepath = path
    bpy.ops.render.render(write_still=True)
    print("FRAME", f, "%.1fs" % (time.time() - T0), flush=True); T0 = time.time()
