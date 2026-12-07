"""Video 5 ("one land, four measures") - Blender/Cycles on the real land from film2/land.py.
  /home/user/bpyenv/bin/python anim6.py <outdir> <frames "a-b,c"> [scale=1] [spp=28]
One continuous camera that arcs across the front of one plot: the four ways of measuring it, the
conversions as lit bands of earth, then the same five decimal built as a 33x66 house and a 22x99 house.
Writes f_NNNNN.png and f_NNNNN.json (projected anchor points, so ov6.py can paste the figures on top)."""
import os, sys, json, math
os.environ.setdefault("GATE_OPEN", "1"); os.environ.setdefault("HOUSE", "0"); os.environ.setdefault("HAZE", "1")
os.environ.setdefault("SUNROT", "118"); os.environ.setdefault("ELEV", "37")   # mid-morning: a shadow about 1.3x body length, which reads as a person rather than a streak
os.environ.setdefault("CARD", "0"); os.environ.setdefault("FILL", "0.18")
OUT = sys.argv[1]; SPEC = sys.argv[2]
SCALE = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0; SPP = int(sys.argv[4]) if len(sys.argv) > 4 else 28
HERE6 = os.path.dirname(os.path.abspath(__file__)); LAND = os.path.join(HERE6, "..", "film2", "land.py")
sys.argv = [sys.argv[0], "anim", "/dev/null"]
exec(open(LAND).read())
import bpy, bmesh
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
FPS = 30.0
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

# ------------------------------------------------- the plot, set off the road so the road never owns the frame
FT = 0.3048
PW, PD = 33 * FT, 66 * FT                      # 10.06 x 20.12 m
PW2, PD2 = 22 * FT, 99 * FT                    # the same five decimal, long and narrow
PX, CY = 10.5, 49.0                            # the plot centre; the laterite road runs at x ~ 0
_tm = bpy.data.objects["terrain"].data
for v in _tm.vertices:
    if -6 < v.co.x < 22 and CY - 36 < v.co.y < CY + 36: v.co.z = min(v.co.z, 0.02)
# Palms standing clear of the plot still threw 13 m shadows across it from this higher camera, and a
# frond-shaped smear lying over the marked land is the first thing the eye goes to. So a palm goes if its
# own shadow touches the plot, not merely if it stands near it - distant palms stay, for the skyline.
_sa = math.radians(float(os.environ.get("SUNROT", "118")) ) + math.pi
_sx, _sy = math.sin(_sa), math.cos(_sa)
_rl = 12.0 / math.tan(math.radians(float(os.environ.get("ELEV", "37"))))      # a 12 m palm's shadow
def _casts_on_plot(o):
    for i in range(13):
        u = i / 12.0
        x, y = o.location.x + _sx * _rl * u, o.location.y + _sy * _rl * u
        if 2.0 < x < 19.0 and CY - 14.0 < y < CY + 14.0: return True
    return False
_rm = [o for o in PALMS if (-13 < o.location.x < 20 and 18 < o.location.y < 80) or _casts_on_plot(o)]
PALMS = [o for o in PALMS if o not in _rm]
for o in _rm: bpy.data.objects.remove(o)
# the land ships ~22k grass and paddy tufts spread over 300 m; this camera never leaves one plot,
# so everything outside its working volume is deleted and the far field thinned - it is most of the render cost
_rng6 = random.Random(7)
_keep = []
for o in TUFTS:
    x, y = o.location[0], o.location[1]
    d = math.hypot(x - PX, y - CY)
    if y < 20 or y > 104 or x < -24 or x > 46 or (d > 30 and _rng6.random() < 0.22):
        bpy.data.objects.remove(o)
    else: _keep.append(o)
TUFTS = _keep
for o in HOUSE_OBJS + LOCK + BOARD:
    try: o.hide_render = True
    except Exception: pass

def boxb(sc, base, m, name="b", bev=0.012):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=sc, verts=bm.verts)
    bmesh.ops.translate(bm, vec=(0, 0, sc[2] / 2), verts=bm.verts)
    if bev: bmesh.ops.bevel(bm, geom=list(bm.edges) + list(bm.verts), offset=bev, segments=2, affect='EDGES')
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m)
    o = bpy.data.objects.new(name, me); B.link(o); o.location = base; return o
def cyl(r, h, base, m, v=14, name="c"):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=v, radius1=r, radius2=r * .88, depth=h)
    bmesh.ops.translate(bm, vec=(0, 0, h / 2), verts=bm.verts)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m)
    o = bpy.data.objects.new(name, me); B.link(o); o.location = base; return o

M_WOOD = B.mat("post6", (0.20, 0.13, 0.07), rough=0.86)
M_ROPE = B.mat("rope6", (0.56, 0.44, 0.25), rough=0.92)
M_PLAS = B.mat("plaster6", (0.63, 0.57, 0.47), rough=0.90)       # cream plaster
M_PLAS2 = B.mat("plaster6b", (0.55, 0.47, 0.38), rough=0.92)     # a second coat, for the narrow house
M_RCC = B.mat("rcc6", (0.26, 0.25, 0.23), rough=0.88)            # the roof slab
M_PLINTH = B.mat("plinth6", (0.34, 0.26, 0.19), rough=0.94)
M_TEAK = B.mat("teak6", (0.13, 0.07, 0.03), rough=0.52)
M_GLASS = B.mat("glass6", (0.04, 0.05, 0.06), rough=0.16)
M_BAND = B.mat("band6", (0.52, 0.38, 0.16), rough=0.55)
M_GOLD = B.mat("gold6", (0.74, 0.54, 0.20), rough=0.30, metal=0.90)
def m_soil():
    """a band of lifted earth: laterite, broken up by noise so the top never flattens into a grey lid"""
    m = bpy.data.materials.new("soilup"); m.use_nodes = True; nt, ns, L = nodes(m); bs = ns["Principled BSDF"]
    tc = N(nt, "ShaderNodeTexCoord")
    nz = N(nt, "ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 20.0
    nz.inputs["Detail"].default_value = 5.0; nz.inputs["Roughness"].default_value = 0.65
    rp = N(nt, "ShaderNodeValToRGB")
    rp.color_ramp.elements[0].color = (0.168, 0.078, 0.034, 1.0)
    rp.color_ramp.elements[1].color = (0.355, 0.182, 0.086, 1.0)
    rp.color_ramp.elements[0].position = 0.30; rp.color_ramp.elements[1].position = 0.72
    bp = N(nt, "ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.30
    L.new(tc.outputs["Object"], nz.inputs["Vector"]); L.new(nz.outputs["Fac"], rp.inputs["Fac"])
    L.new(rp.outputs["Color"], bs.inputs["Base Color"])
    L.new(nz.outputs["Fac"], bp.inputs["Height"]); L.new(bp.outputs["Normal"], bs.inputs["Normal"])
    bs.inputs["Roughness"].default_value = 0.97
    return m
M_SOILUP = m_soil()
TEX = os.path.join(HERE6, "tex")
def m_img(name, fn, w, h, emit=0.0, alpha=True, shadow=True):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt, ns, L = nodes(m); bs = ns["Principled BSDF"]
    tc = N(nt, "ShaderNodeTexCoord"); mp = N(nt, "ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (1.0 / w, 1.0 / h, 1.0)
    mp.inputs["Location"].default_value = (0.5, 0.5, 0.0)
    im = N(nt, "ShaderNodeTexImage"); im.image = bpy.data.images.load(os.path.join(TEX, fn)); im.extension = 'CLIP'
    L.new(tc.outputs["Object"], mp.inputs["Vector"]); L.new(mp.outputs["Vector"], im.inputs["Vector"])
    L.new(im.outputs["Color"], bs.inputs["Base Color"])
    if alpha: L.new(im.outputs["Alpha"], bs.inputs["Alpha"])
    bs.inputs["Roughness"].default_value = 0.88
    if emit:
        bs.inputs["Emission Color"].default_value = (1.0, 0.72, 0.28, 1.0)
        bs.inputs["Emission Strength"].default_value = emit
    return m
def plane(w, d, loc, m, name="pl", up=True):
    bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=0.5)
    bmesh.ops.scale(bm, vec=(w, d, 1), verts=bm.verts)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m)
    o = bpy.data.objects.new(name, me); B.link(o); o.location = loc
    if not up: o.rotation_euler = (math.radians(90), 0, 0)
    return o

# ------------------------------------------------- boundary: timber posts and a strung rope
POSTS, ROPES = [], []
def edge_points(w, d, n=4):
    pts = []
    for i in range(n + 1):
        u = i / n; pts += [(PX - w / 2 + w * u, CY - d / 2), (PX - w / 2 + w * u, CY + d / 2)]
    for i in range(1, n):
        u = i / n; pts += [(PX - w / 2, CY - d / 2 + d * u), (PX + w / 2, CY - d / 2 + d * u)]
    return pts
for (x, y) in edge_points(PW, PD):
    POSTS.append(cyl(0.055, 1.05, (x, y, 0.0), M_WOOD, name="post"))
def rope_seg(a, b):
    L = math.dist(a, b)
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=8, radius1=0.022, radius2=0.022, depth=L)
    me = bpy.data.meshes.new("rope"); bm.to_mesh(me); bm.free(); me.materials.append(M_ROPE)
    o = bpy.data.objects.new("rope", me); B.link(o)
    o.location = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 0.88)
    o.rotation_euler = (math.radians(90), 0, math.atan2(b[1] - a[1], b[0] - a[0]) + math.radians(90))
    return o
C4 = [(PX - PW / 2, CY - PD / 2), (PX + PW / 2, CY - PD / 2), (PX + PW / 2, CY + PD / 2), (PX - PW / 2, CY + PD / 2)]
for i in range(4): ROPES.append(rope_seg(C4[i], C4[(i + 1) % 4]))

# ------------------------------------------------- five decimal: lit bands of earth with a gold rim
SLABS, RIMS = [], []
for i in range(5):
    y0 = CY - PD / 2 + PD / 5 * (i + 0.5)
    SLABS.append(boxb((PW - 0.10, PD / 5 - 0.12, 0.22), (PX, y0, 0.0), M_SOILUP, "slab%d" % i, bev=0.02))
    g = []
    for (sx, sy, dx, dy) in ((PW - 0.10, 0.035, 0, (PD / 5 - 0.12) / 2), (PW - 0.10, 0.035, 0, -(PD / 5 - 0.12) / 2),
                             (0.035, PD / 5 - 0.12, (PW - 0.10) / 2, 0), (0.035, PD / 5 - 0.12, -(PW - 0.10) / 2, 0)):
        g.append(boxb((sx, sy, 0.022), (PX + dx, y0 + dy, 0.0), M_GOLD, "rim", bev=0))
    RIMS.append(g)

# the survey grid and the blueprint mesh are thin bars of real geometry, not alpha planes:
# a transparent plane this size costs minutes a frame in shadow rays, and bars read crisper anyway
M_LINEG = B.mat("lineg", (0.78, 0.57, 0.22), rough=0.34, metal=0.70)
M_LINEB = B.mat("lineb", (0.74, 0.80, 0.86), rough=0.42)
def bars(nx, ny, wdt, hgt, m, tag):
    out = []
    for i in range(nx + 1):
        x = PX - PW / 2 + PW * i / nx
        out.append(boxb((wdt, PD, hgt), (x, CY, 0.0), m, tag, bev=0))
    for j in range(ny + 1):
        y = CY - PD / 2 + PD * j / ny
        out.append(boxb((PW, wdt, hgt), (PX, y, 0.0), m, tag, bev=0))
    return out
GRID = bars(1, 5, 0.075, 0.030, M_LINEG, "grid")
def patch(n, cell, wdt, hgt, m, tag):
    """a small block of squares at the near corner - 'we are counting square feet' without tiling the whole
    plot, which reads as a sports court rather than land"""
    x0, y0 = PX - PW / 2, CY - PD / 2
    out, span = [], n * cell
    for i in range(n + 1):
        out.append(boxb((wdt, span, hgt), (x0 + i * cell, y0 + span / 2, 0.0), m, tag, bev=0))
        out.append(boxb((span, wdt, hgt), (x0 + span / 2, y0 + i * cell, 0.0), m, tag, bev=0))
    return out
MESH = patch(6, 3 * FT, 0.022, 0.014, M_LINEG, "mesh")

# ------------------------------------------------- the two houses: plaster walls, openings, a roof
HT, TH = 10 * FT, 0.70 * FT
SILL, HEAD, DOORH = 2.6 * FT, 6.4 * FT, 7.0 * FT
def wseg(a, b, z0, z1, m, objs):
    if z1 - z0 < 1e-3: return
    cx, cy = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    if abs(b[0] - a[0]) >= abs(b[1] - a[1]): sx, sy = abs(b[0] - a[0]) + TH, TH
    else: sx, sy = TH, abs(b[1] - a[1]) + TH
    objs.append(boxb((sx, sy, z1 - z0), (cx, cy, z0), m, "w", bev=0.006))
def run(a, b, gaps, m, objs):
    """a wall from a to b with openings; gaps are (u0, u1, 'w'|'d') fractions along the run"""
    L = lambda u: (lerp(a[0], b[0], u), lerp(a[1], b[1], u))
    cuts = [0.0]
    for (u0, u1, k) in gaps: cuts += [u0, u1]
    cuts.append(1.0)
    for i in range(0, len(cuts) - 1, 2):
        if cuts[i + 1] - cuts[i] > 1e-3: wseg(L(cuts[i]), L(cuts[i + 1]), 0, HT, m, objs)
    for (u0, u1, k) in gaps:
        p, q = L(u0), L(u1)
        if k == 'w':
            wseg(p, q, 0, SILL, m, objs); wseg(p, q, HEAD, HT, m, objs)
            cx, cy = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
            if abs(q[0] - p[0]) >= abs(q[1] - p[1]): sx, sy = abs(q[0] - p[0]), TH * .3
            else: sx, sy = TH * .3, abs(q[1] - p[1])
            objs.append(boxb((sx, sy, HEAD - SILL), (cx, cy, SILL), M_GLASS, "gl", bev=0))
        else:
            wseg(p, q, DOORH, HT, m, objs)
            cx, cy = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
            if abs(q[0] - p[0]) >= abs(q[1] - p[1]): sx, sy = abs(q[0] - p[0]), TH * .35
            else: sx, sy = TH * .35, abs(q[1] - p[1])
            objs.append(boxb((sx, sy, DOORH), (cx, cy, 0), M_TEAK, "dr", bev=0))
def blk(x0, y0, x1, y1, open_sides, m, objs, roof=True):
    """a room block in plot-local feet; open_sides maps 'S','N','E','W' to a list of gaps"""
    A = lambda fx, fy: (PX + fx * FT, CY + fy * FT)
    S, N = (A(x0, y0), A(x1, y0)), (A(x0, y1), A(x1, y1))
    Wv, Ev = (A(x0, y0), A(x0, y1)), (A(x1, y0), A(x1, y1))
    for k, (p, q) in (("S", S), ("N", N), ("W", Wv), ("E", Ev)):
        run(p, q, open_sides.get(k, []), m, objs)
    if roof:
        cx, cy = A((x0 + x1) / 2, (y0 + y1) / 2)
        w, d = (x1 - x0) * FT + 1.4 * FT, (y1 - y0) * FT + 1.4 * FT
        objs.append(boxb((w, d, 0.42 * FT), (cx, cy, HT), M_RCC, "roof", bev=0.01))
        objs.append(boxb((w + .1 * FT, d + .1 * FT, 1.5 * FT), (cx, cy, HT + 0.42 * FT), M_PLAS, "par", bev=0.01))
        objs.append(boxb((w - 1.2 * FT, d - 1.2 * FT, 1.7 * FT), (cx, cy, HT + 0.42 * FT), M_RCC, "pin", bev=0))
def plinth(w, d, objs, m=M_PLINTH):
    objs.append(boxb((w + 0.5 * FT, d + 0.5 * FT, 1.1 * FT), (PX, CY, 0.0), m, "pl", bev=0.01))

# 33 x 66: two roofed blocks around an open courtyard - it breathes
HW = []
plinth(PW, PD, HW)
blk(-14, -27, 14, -3, {"S": [(.40, .60, 'd'), (.10, .26, 'w'), (.74, .90, 'w')],
                       "W": [(.22, .40, 'w'), (.62, .80, 'w')], "E": [(.22, .40, 'w'), (.62, .80, 'w')]}, M_PLAS, HW)
blk(-14, 9, 14, 27, {"S": [(.30, .46, 'd'), (.62, .82, 'w')],
                     "W": [(.30, .62, 'w')], "E": [(.30, .62, 'w')]}, M_PLAS, HW)
for (fx0, fy0, fx1, fy1) in ((-14, -3, -14, 9), (14, -3, 14, 9)):     # the courtyard's low side walls
    a = (PX + fx0 * FT, CY + fy0 * FT); b = (PX + fx1 * FT, CY + fy1 * FT)
    wseg(a, b, 0, 5.2 * FT, M_PLAS, HW)
HW.append(boxb((PW - 1.2 * FT, 11.4 * FT, 0.12 * FT), (PX, CY + 3 * FT, 1.1 * FT), M_BAND, "court", bev=0))

# 22 x 99: one long roofed strip chopped into a row of small rooms - it runs away from you
HN = []
plinth(PW2, PD2, HN)
for i in range(6):
    y0 = -45 + i * 15
    blk(-8, y0, 8, y0 + 14, {"S": [(.42, .58, 'd')] if i else [(.42, .58, 'd'), (.10, .28, 'w')],
                             "W": [(.34, .62, 'w')], "E": [(.34, .62, 'w')]}, M_PLAS2, HN)

# Where every part of a house rests when it is whole. A house is grown out of the plot rather than
# switched on, and the only honest way to do that is to scale the whole thing about the middle of its
# plot at ground level: scaling each piece in place does not work, because a roof's origin sits at
# roof height, so squashing it leaves a full-size slab hanging in the air - which is exactly what
# popped on and off ten times through the comparison.
HW_BASE = [tuple(o.location) for o in HW]
HN_BASE = [tuple(o.location) for o in HN]

# ------------------------------------------------- the people, as the shadows they cast on the land
SUNAZ = math.radians(float(os.environ.get("SUNROT", "243")))
SUNEL = math.radians(float(os.environ.get("ELEV", "13")))
SDIR = (math.sin(SUNAZ + math.pi), math.cos(SUNAZ + math.pi))      # the way a shadow falls
STRETCH = 1.0 / math.tan(SUNEL)                                    # the true length, so it matches every other shadow on the land
def m_shadow(name, fn):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt, ns, L = nodes(m); bs = ns["Principled BSDF"]
    tc = N(nt, "ShaderNodeTexCoord"); mp = N(nt, "ShaderNodeMapping")
    im = N(nt, "ShaderNodeTexImage"); im.image = bpy.data.images.load(os.path.join(TEX, fn)); im.extension = 'CLIP'
    L.new(tc.outputs["Object"], mp.inputs["Vector"]); L.new(mp.outputs["Vector"], im.inputs["Vector"])
    mx = N(nt, "ShaderNodeMath", operation="MULTIPLY"); mx.inputs[1].default_value = 0.92
    L.new(im.outputs["Alpha"], mx.inputs[0]); L.new(mx.outputs[0], bs.inputs["Alpha"])
    bs.inputs["Base Color"].default_value = (0.012, 0.009, 0.007, 1.0)
    bs.inputs["Roughness"].default_value = 1.0; bs.inputs["Specular IOR Level"].default_value = 0.0
    return m, mp
FIGL = {}
def shadow(fn, h, name):
    """a soft silhouette lying on the soil, stretched away from the low sun - the person is only their shadow"""
    im = bpy.data.images.load(os.path.join(TEX, fn)); asp = im.size[0] / im.size[1]
    bpy.data.images.remove(im)
    w, d = h * asp, h * STRETCH
    m, mp = m_shadow("sh_" + name, fn)
    mp.inputs["Scale"].default_value = (1.0 / w, 1.0 / d, 1.0)
    mp.inputs["Location"].default_value = (0.5, 0.5, 0.0)
    o = plane(w, d, (PX, CY, 0.055), m, "sh" + name)
    o.rotation_euler = (0, 0, math.atan2(SDIR[1], SDIR[0]) - math.pi / 2)
    o.visible_shadow = False; o.visible_diffuse = False; o.visible_glossy = False
    FIGL[name] = d; return o
# dist/lat are chosen so that, measured across the sun line, no two people stand within 1.8 m:
# their shadows run parallel and never touch
# closer to the lens than the first pass: from a high camera a shadow far up the plot is only a mark, and
# the lateral offsets keep each one clear of the next across the sun line
PLACE = {"grand": [(0.30, 13.3, 6.5, 6.6, 1.5), (20.9, 24.1, 22.4, 7.0, 1.8)],
         "father": [(1.45, 13.3, 7.0, 8.4, 2.3), (24.3, 34.0, 29.0, 7.8, 2.1)],
         "broker": [(3.95, 13.3, 8.0, 10.4, 1.1)],
         "arch": [(33.5, 40.7, 37.0, 7.8, 2.4), (61.8, 69.2, 65.0, 7.4, 2.5)],
         "amin": [(56.5, 61.8, 58.5, 7.1, 2.3)]}
def spot(ref, dist, lat):
    loc, tgt, _ = camera_at(ref)
    d = (Vector((tgt.x - loc.x, tgt.y - loc.y))).normalized()
    p = Vector((loc.x, loc.y)) + d * dist + Vector((d.y, -d.x)) * lat
    return (min(max(p.x, PX - PW / 2 + .5), PX + PW / 2 - .5), min(max(p.y, CY - PD / 2 + .5), CY + PD / 2 - .5))
STAND = os.environ.get("STAND", "0") == "1"
SHADOW = os.environ.get("SHADOW", "0") == "1"   # the people are pasted in afterwards; the plot renders bare
VIS = {}
PERH = {}
def person(fn, h, name):
    """an upright silhouette, used only when STAND=1: the figure itself stands on the plot and casts its
    own matching ground shadow, so the people are visible rather than implied"""
    im = bpy.data.images.load(os.path.join(TEX, fn)); asp = im.size[0] / im.size[1]
    bpy.data.images.remove(im)
    w = h * asp
    m, mp = m_shadow("pe_" + name, fn)
    mp.inputs["Scale"].default_value = (1.0 / w, 1.0 / h, 1.0)
    mp.inputs["Location"].default_value = (0.5, 0.5, 0.0)
    m.node_tree.nodes["Math"].inputs[1].default_value = 0.96
    o = plane(w, h, (PX, CY, h / 2), m, "pe" + name, up=False)
    o.visible_shadow = False; o.visible_diffuse = False; o.visible_glossy = False
    PERH[name] = h; return o
HGT = {"grand": 1.62, "father": 1.74, "broker": 1.76, "arch": 1.78, "amin": 1.75}
FEET = {}
PER = {k: person("fig_%s.png" % k, h, k) for k, h in HGT.items()} if STAND else {}
# the people are present the way they are on real land in the sun - a shape lying on the soil - which
# keeps the land, the markings and the captions unobstructed.
FIG = {"grand": shadow("fig_grand_sh.png", 1.62, "grand"),
       "father": shadow("fig_father_sh.png", 1.74, "father"),
       "broker": shadow("fig_broker_sh.png", 1.76, "broker"),
       "arch": shadow("fig_arch_sh.png", 1.78, "arch"),
       "amin": shadow("fig_amin_sh.png", 1.75, "amin")}

# ------------------------------------------------- camera: one continuous arc across the front of the plot
# the arc rides high and looks down: a shadow lying on soil only reads from above, and from here the whole
# plot, every marking and the caption band stay inside frame at every key.
# The plot is 10 x 20 m and the long comparison plot is 30 m deep. From the old 12 m, 32 mm position
# none of that ever fitted a 9:16 frame - the land ran off both edges in every frame of the film. The
# only geometry that holds all of it is a high three-quarter view: 24 m up, 32 mm, looking at the plot
# centre, riding a shallow arc 22-25 m out. Verified every 0.25 s against the fenced plot, the 22 x 99
# plot and both houses: nothing crosses x 70..1010 or y 470..1840 at any time.
AZK = [(0.00, 9.5, -13.0), (6.00, 8.0, -12.2), (10.30, 6.3, -11.4), (14.50, 4.4, -11.8),
       (21.00, 2.2, -12.4), (28.20, 0.0, -14.0), (36.20, -2.2, -13.0), (40.30, -3.8, -13.6),
       (44.00, -8.0, -21.0), (47.40, -6.5, -19.0), (52.90, -3.6, -12.0), (62.10, -1.6, -12.4),
       (73.60, 2.6, -15.0)]
AZT = [(t, math.atan2(dy, dx) + math.pi / 2) for (t, dx, dy) in AZK]   # swing either side of straight-on
RADT = [(0.00, 22.5), (28.20, 22.5), (36.20, 22.5), (41.00, 25.0), (53.50, 25.5),
        (60.00, 24.5), (66.00, 24.0), (73.60, 21.5)]
# the aim point lifts while only land is on screen, which drops the plot into the lower two thirds and
# leaves a clean band under the captions for the number cards; it settles back for the houses, which are
# tall and long and need the whole frame.
TZT = [(0.00, 3.0), (36.20, 3.0), (40.00, 1.0), (64.80, 1.0), (66.50, 3.0), (73.60, 3.0)]
SWEEP, CAM_H, CAM_LENS = 0.34, 24.0, 32.0

def _tab(tab, t):
    if t <= tab[0][0]: return tab[0][1]
    if t >= tab[-1][0]: return tab[-1][1]
    i = 0
    while t > tab[i + 1][0]: i += 1
    a, b = tab[i], tab[i + 1]; u = (t - a[0]) / (b[0] - a[0]); u = u * u * (3 - 2 * u)
    return a[1] + (b[1] - a[1]) * u

def camera_at(t):
    a = -math.pi / 2 + _tab(AZT, t) * SWEEP; R = _tab(RADT, t)
    loc = Vector((PX + R * math.cos(a), CY + R * math.sin(a), CAM_H))
    loc += Vector((0.05 * math.sin(t * .5), 0.03 * math.sin(t * .4), 0.03 * math.sin(t * .7)))
    return loc, Vector((PX, CY, _tab(TZT, t))), CAM_LENS

SCN = bpy.context.scene
cd = bpy.data.cameras.new("cam"); cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 36
CAM = bpy.data.objects.new("cam", cd); B.link(CAM); SCN.camera = CAM
TGT = bpy.data.objects.new("tgt", None); B.link(TGT)
_c = CAM.constraints.new('TRACK_TO'); _c.target = TGT; _c.track_axis = 'TRACK_NEGATIVE_Z'; _c.up_axis = 'UP_Y'
cd.dof.use_dof = True; cd.dof.aperture_fstop = 3.6; cd.dof.focus_object = TGT

def state(t):
    for i, p in enumerate(POSTS):
        k = sm5(0.15 + i * 0.045, 0.55 + i * 0.045, t)
        p.hide_render = k < 0.02; p.scale = (1, 1, max(k, 1e-3))
    for i, r in enumerate(ROPES):
        k = sm5(0.5 + i * 0.28, 1.2 + i * 0.28, t); r.hide_render = k < 0.02; r.scale = (1, max(k, 1e-3), 1)
    five = ss(28.3, 29.4, t) * (1 - ss(39.0, 39.8, t))
    one = ss(14.6, 15.4, t) * (1 - ss(18.4, 18.9, t))
    two = ss(24.5, 25.4, t) * (1 - ss(28.3, 28.6, t))
    for i, s in enumerate(SLABS):
        k = max(one if i == 2 else 0.0, two if i in (1, 3) else 0.0, five * ss(28.4 + i * .42, 29.0 + i * .42, t))
        s.hide_render = k < 0.02; s.location = (PX, s.location[1], 0.02 + 0.22 * k)
        for g in RIMS[i]:
            g.hide_render = k < 0.02; g.location = (g.location[0], g.location[1], 0.24 + 0.22 * k)
    for o in GRID: o.hide_render = not (4.30 < t < 13.85)
    for o in MESH: o.hide_render = not (6.65 < t < 13.85)
    hw = ss(40.4, 41.6, t) * (1 - ss(43.6, 44.3, t)) + ss(48.8, 49.8, t) * (1 - ss(50.7, 51.3, t)) + ss(62.2, 63.0, t) * (1 - ss(64.2, 64.9, t))
    hn = ss(44.3, 45.5, t) * (1 - ss(47.6, 48.2, t)) + ss(50.8, 51.8, t) * (1 - ss(52.5, 53.2, t))
    for o in HW: o.hide_render = hw < 0.03
    for o in HN: o.hide_render = hn < 0.03
    # A house is GROWN out of its plot here, never switched on: the whole structure scales up about
    # the middle of the plot at ground level, so it rises from a point in the earth and settles into
    # its footprint. It is whole well before the shot holds on it, so only the shoulders move.
    for L, BASE, v in ((HW, HW_BASE, hw), (HN, HN_BASE, hn)):
        k = max(cl(v / 0.55), 1e-3)
        for o, (bx, by, bz) in zip(L, BASE):
            o.location = (PX + (bx - PX) * k, CY + (by - CY) * k, bz * k)
            o.scale = (k, k, k)
    vis = {"grand": ss(0.35, 0.85, t) * (1 - ss(12.8, 13.3, t)) + ss(21.0, 21.5, t) * (1 - ss(23.7, 24.1, t)),
           "father": ss(1.50, 2.00, t) * (1 - ss(12.8, 13.3, t)) + ss(24.4, 24.9, t) * (1 - ss(33.5, 34.0, t)),
           "broker": ss(4.00, 4.50, t) * (1 - ss(12.8, 13.3, t)),
           "arch": ss(33.6, 34.2, t) * (1 - ss(40.2, 40.7, t)) + ss(61.9, 62.4, t) * (1 - ss(68.7, 69.2, t)),
           "amin": ss(56.6, 57.1, t) * (1 - ss(61.3, 61.8, t))}
    for k, o in FIG.items():
        v = min(1.0, vis[k]); VIS[k] = v
        o.hide_render = v < 0.03 or not SHADOW            # SHADOW=0: the land stays clean for pasted art
        o.scale = (1, max(v, 1e-3), 1)                     # the shadow grows out of the feet
        xy = (o.location[0], o.location[1])
        for (a, b, ref, dist, lat) in PLACE[k]:
            if a - .3 <= t <= b + .3: xy = spot(ref, dist, lat); break
        L = FIGL[k] * max(v, 1e-3) / 2.0
        o.location = (xy[0] + SDIR[0] * L, xy[1] + SDIR[1] * L, 0.055)
        FEET[k] = xy
        if STAND:
            p = PER[k]; p.hide_render = v < 0.03
            p.scale = (1, max(v, 1e-3), 1)
            p.location = (xy[0], xy[1], PERH[k] * max(v, 1e-3) / 2)
            p.rotation_euler = (math.radians(90), 0, math.radians(-14 if k in ("grand", "arch") else 12))

ANCH = {}
def anchors():
    sc = bpy.context.evaluated_depsgraph_get()
    out = {}
    pts = {"plot": (PX, CY, 1.3), "front": (PX, CY - PD / 2 + 1.0, 1.2), "band": (PX, CY, 1.0),
           "house": (PX, CY, 3.6), "long": (PX, CY, 3.2), "deep": (PX, CY + 12.0, 2.4),
           "lo": (PX, CY - PD / 2 - 1.5, 0.6)}
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
        pts["w%d" % i] = (PX + sx * 16.5 * FT, CY + sy * 33.0 * FT, 0.02)
        pts["n%d" % i] = (PX + sx * 11.0 * FT, CY + sy * 49.5 * FT, 0.02)
    for k, p in pts.items():
        v = world_to_camera_view(SCN, CAM, Vector(p)); out[k] = [round(v.x, 5), round(1.0 - v.y, 5)]
    # where each character stands, for artwork pasted in afterwards: the feet point and the point directly
    # above it at that person's height, so both the position and the on-screen scale are known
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
SCN.cycles.transparent_max_bounces = 2; SCN.cycles.seed = 5
SCN.render.use_persistent_data = True
SCN.render.resolution_x = int(1080 * SCALE); SCN.render.resolution_y = int(1920 * SCALE)
SCN.render.image_settings.file_format = 'PNG'
SCN.view_settings.view_transform = 'AgX'
for lk in ('AgX - Punchy', 'Punchy'):
    try: SCN.view_settings.look = lk; break
    except Exception: pass
SCN.view_settings.exposure = float(os.environ.get("EXPO", "0.10"))
SCN.render.use_motion_blur = False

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
