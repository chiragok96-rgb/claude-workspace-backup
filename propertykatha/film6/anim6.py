"""Video 5 ("one land, four measures") - Blender/Cycles on the real land from film2/land.py.
  /home/user/bpyenv/bin/python anim6.py <outdir> <frames "a-b,c"> [scale=1] [spp=28]
One continuous camera over one plot: the four ways of measuring it, the conversions as slabs of earth,
then the same five decimal built as 33x66 and as 22x99 with real walls."""
import os, sys, json, math
os.environ.setdefault("GATE_OPEN", "1"); os.environ.setdefault("HOUSE", "0"); os.environ.setdefault("HAZE", "1")
os.environ.setdefault("SUNROT", "243"); os.environ.setdefault("ELEV", "13")
os.environ.setdefault("CARD", "0"); os.environ.setdefault("FILL", "0.18")
OUT = sys.argv[1]; SPEC = sys.argv[2]
SCALE = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0; SPP = int(sys.argv[4]) if len(sys.argv) > 4 else 28
HERE6 = os.path.dirname(os.path.abspath(__file__)); LAND = os.path.join(HERE6, "..", "film2", "land.py")
sys.argv = [sys.argv[0], "anim", "/dev/null"]
exec(open(LAND).read())
import bpy, bmesh
from mathutils import Vector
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

# ---------------------------------------------------------------- the plot, in metres (33 x 66 ft)
FT = 0.3048
PW, PD = 33 * FT, 66 * FT                      # 10.06 x 20.12 m
PW2, PD2 = 22 * FT, 99 * FT                    # the same area, long and narrow
CY = 49.0                                      # the plot sits in the middle of the land asset
_tm = bpy.data.objects["terrain"].data
for v in _tm.vertices:
    if abs(v.co.x) < 18 and CY - 32 < v.co.y < CY + 32: v.co.z = min(v.co.z, 0.02)
_rm = [o for o in PALMS if abs(o.location.x) < 13 and 24 < o.location.y < 74]
PALMS = [o for o in PALMS if o not in _rm]
for o in _rm: bpy.data.objects.remove(o)
for o in HOUSE_OBJS + LOCK + BOARD:
    try: o.hide_render = True
    except Exception: pass

def boxb(sc, base, m, name="b"):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=sc, verts=bm.verts)
    bmesh.ops.translate(bm, vec=(0, 0, sc[2] / 2), verts=bm.verts)
    bmesh.ops.bevel(bm, geom=list(bm.edges) + list(bm.verts), offset=0.012, segments=2, affect='EDGES')
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m)
    o = bpy.data.objects.new(name, me); B.link(o); o.location = base; return o
def cyl(r, h, base, m, v=14, name="c"):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=v, radius1=r, radius2=r * .88, depth=h)
    bmesh.ops.translate(bm, vec=(0, 0, h / 2), verts=bm.verts)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m)
    o = bpy.data.objects.new(name, me); B.link(o); o.location = base; return o

M_WOOD = B.mat("post6", (0.20, 0.13, 0.07), rough=0.86)
M_ROPE = B.mat("rope6", (0.52, 0.40, 0.22), rough=0.92)
M_STEEL = B.mat("steel6", (0.44, 0.46, 0.49), rough=0.36, metal=0.9)
M_WALL = B.mat("wall6", (0.46, 0.38, 0.29), rough=0.93)
M_PLINTH = B.mat("plinth6", (0.33, 0.27, 0.20), rough=0.94)
M_SOILUP = B.mat("soilup", (0.30, 0.20, 0.12), rough=0.95)
TEX = os.path.join(HERE6, "tex")
def m_img(name, fn, w, h, emit=0.0, alpha=True):
    """image mapped by object coordinates onto a flat plane of size w x h, with alpha"""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt, ns, L = nodes(m); bs = ns["Principled BSDF"]
    tc = N(nt, "ShaderNodeTexCoord"); mp = N(nt, "ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (1.0 / w, 1.0 / h, 1.0)
    mp.inputs["Location"].default_value = (0.5, 0.5, 0.0)
    im = N(nt, "ShaderNodeTexImage"); im.image = bpy.data.images.load(os.path.join(TEX, fn)); im.extension = 'CLIP'
    L.new(tc.outputs["Object"], mp.inputs["Vector"]); L.new(mp.outputs["Vector"], im.inputs["Vector"])
    L.new(im.outputs["Color"], bs.inputs["Base Color"])
    if alpha: L.new(im.outputs["Alpha"], bs.inputs["Alpha"])
    bs.inputs["Roughness"].default_value = 0.85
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

# ---------------------------------------------------------------- boundary: posts and a strung rope
POSTS, ROPES = [], []
def edge_points(w, d, n=5):
    pts = []
    for i in range(n + 1):
        u = i / n
        pts += [(-w / 2 + w * u, CY - d / 2), (-w / 2 + w * u, CY + d / 2)]
    for i in range(1, n):
        u = i / n
        pts += [(-w / 2, CY - d / 2 + d * u), (w / 2, CY - d / 2 + d * u)]
    return pts
for (x, y) in edge_points(PW, PD, 4):
    POSTS.append(cyl(0.055, 1.05, (x, y, 0.0), M_WOOD, name="post"))
def rope_seg(a, b):
    L = math.dist(a, b)
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=8, radius1=0.022, radius2=0.022, depth=L)
    me = bpy.data.meshes.new("rope"); bm.to_mesh(me); bm.free(); me.materials.append(M_ROPE)
    o = bpy.data.objects.new("rope", me); B.link(o)
    o.location = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 0.88)
    o.rotation_euler = (math.radians(90), 0, math.atan2(b[1] - a[1], b[0] - a[0]) + math.radians(90))
    return o
C4 = [(-PW / 2, CY - PD / 2), (PW / 2, CY - PD / 2), (PW / 2, CY + PD / 2), (-PW / 2, CY + PD / 2)]
for i in range(4): ROPES.append(rope_seg(C4[i], C4[(i + 1) % 4]))

# ---------------------------------------------------------------- five decimal: slabs of earth that lift
SLABS = []
for i in range(5):
    z0 = CY - PD / 2 + PD / 5 * (i + 0.5)
    SLABS.append(boxb((PW - 0.10, PD / 5 - 0.10, 0.22), (0.0, z0, 0.0), M_SOILUP, "slab%d" % i))

GRID = plane(PW, PD, (0, CY, 0.035), m_img("gridm", "grid.png", PW, PD, 1.1), "grid")
MESH = plane(PW, PD, (0, CY, 0.050), m_img("meshm", "mesh.png", PW, PD, 0.5), "mesh")
PATTA = plane(1.30, 1.85, (-0.55, CY - 6.4, 0.030), m_img("pattam", "patta.png", 1.30, 1.85), "patta")
PATTA.rotation_euler = (0, 0, math.radians(-7))
SIGNS = {}
for key, (w, h) in {"s435": (2.3, .97), "sgun": (2.3, .97), "smaa": (2.3, .97), "s2g": (2.3, .97),
                    "s2178": (2.5, 1.06), "s3366": (2.5, 1.06), "s2299": (2.5, 1.06), "sq": (2.3, .97)}.items():
    o = plane(w, h, (0, CY - 11.5, 1.55), m_img("m_" + key, key + ".png", w, h), key, up=False)
    legs = [cyl(0.035, 1.1, (dx, CY - 11.5, 0.0), M_WOOD, name="leg") for dx in (-w * .35, w * .35)]
    SIGNS[key] = (o, legs)

# ---------------------------------------------------------------- the two houses, as real walls on a plinth
def house(spec, w, d, tag):
    objs = [boxb((w, d, 0.09), (0.0, CY, 0.0), M_PLINTH, tag + "pl")]
    for (x, y, sx, sy) in spec:
        objs.append(boxb((sx * FT, sy * FT, 2.05), (x * FT, CY + y * FT, 0.09), M_WALL, tag + "w"))
    return objs
WIDE = [(-12, -26, 10, .7), (2, -26, 12, .7), (-16, -20, .7, 13), (16, -20, .7, 13), (-16, -2, .7, 14),
        (16, -2, .7, 14), (-16, 26, .7, 13), (16, 26, .7, 13), (-6, 32, 20, .7), (-12, 6, 9, .7),
        (6, 6, 9, .7), (-2, -13, .7, 9), (-2, 13, .7, 9)]
NARROW = [(-10, -44, .7, 100), (10, -44, .7, 100), (-1, -46, 18, .7), (-1, -28, 18, .7), (-1, -10, 18, .7),
          (-1, 8, 18, .7), (-1, 26, 18, .7), (-1, 44, 18, .7)]
HW = house(WIDE, PW, PD, "hw")
HN = house(NARROW, PW2, PD2, "hn")

# ---------------------------------------------------------------- camera: one low continuous move
K = [(0.00, (0.0, CY - 30.0, 7.4), (0.0, CY + 2.0, 1.1), 34),
     (6.00, (0.0, CY - 27.0, 6.4), (0.0, CY + 1.0, 1.1), 34),
     (10.30, (0.0, CY - 24.0, 5.6), (0.0, CY + 0.5, 1.2), 34),
     (14.50, (0.0, CY - 24.0, 6.6), (0.0, CY + 0.0, 1.2), 36),
     (21.00, (0.0, CY - 23.0, 6.3), (0.0, CY + 0.5, 1.1), 36),
     (28.20, (0.0, CY - 24.5, 7.0), (0.0, CY + 1.0, 1.1), 36),
     (36.20, (0.0, CY - 23.0, 6.4), (0.0, CY + 1.0, 1.3), 36),
     (40.30, (0.0, CY - 24.0, 7.2), (0.0, CY + 1.5, 1.4), 36),
     (44.00, (0.0, CY - 36.0, 15.0), (0.0, CY + 11.0, 1.4), 36),
     (47.40, (0.0, CY - 33.0, 13.0), (0.0, CY + 6.0, 1.4), 36),
     (52.90, (0.0, CY - 21.0, 5.4), (0.0, CY + 0.5, 1.2), 34),
     (62.10, (0.0, CY - 24.0, 6.2), (0.0, CY + 0.5, 1.2), 34),
     (73.60, (0.0, CY - 31.0, 8.2), (0.0, CY + 1.0, 1.1), 34)]
def camera_at(t):
    if t <= K[0][0]: k = K[0]; return Vector(k[1]), Vector(k[2]), k[3]
    if t >= K[-1][0]: k = K[-1]; return Vector(k[1]), Vector(k[2]), k[3]
    i = 0
    while t > K[i + 1][0]: i += 1
    a, b = K[i], K[i + 1]; u = (t - a[0]) / (b[0] - a[0]); u = u * u * (3 - 2 * u)
    loc = Vector(a[1]).lerp(Vector(b[1]), u); tgt = Vector(a[2]).lerp(Vector(b[2]), u)
    loc += Vector((0.05 * math.sin(t * .5), 0.03 * math.sin(t * .4), 0.03 * math.sin(t * .7)))
    return loc, tgt, lerp(a[3], b[3], u)

SCN = bpy.context.scene
cd = bpy.data.cameras.new("cam"); cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 36
CAM = bpy.data.objects.new("cam", cd); B.link(CAM); SCN.camera = CAM
TGT = bpy.data.objects.new("tgt", None); B.link(TGT)
_c = CAM.constraints.new('TRACK_TO'); _c.target = TGT; _c.track_axis = 'TRACK_NEGATIVE_Z'; _c.up_axis = 'UP_Y'
cd.dof.use_dof = True; cd.dof.aperture_fstop = 3.2; cd.dof.focus_object = TGT

def show(o, v):
    o.hide_render = not v
def sign_at(key, on, y=None):
    o, legs = SIGNS[key]; show(o, on)
    for l in legs: show(l, on)
    if y is not None:
        o.location = (o.location[0], y, o.location[2])
        for i, l in enumerate(legs): l.location = (l.location[0], y, 0.0)
def state(t):
    for k in SIGNS: sign_at(k, False)
    rk = sm5(0.15, 1.75, t)
    for i, p in enumerate(POSTS):
        k = sm5(0.15 + i * 0.045, 0.55 + i * 0.045, t)
        p.hide_render = k < 0.02; p.scale = (1, 1, max(k, 1e-3))
    for i, r in enumerate(ROPES):
        k = sm5(0.5 + i * 0.28, 1.2 + i * 0.28, t); r.hide_render = k < 0.02; r.scale = (1, max(k, 1e-3), 1)
    five = ss(28.3, 29.4, t) * (1 - ss(39.0, 39.8, t))
    one = ss(14.6, 15.4, t) * (1 - ss(18.4, 18.9, t))
    for i, s in enumerate(SLABS):
        k = max(one if i == 2 else 0.0, five * ss(28.4 + i * .42, 29.0 + i * .42, t))
        s.hide_render = k < 0.02; s.location = (0.0, s.location[1], 0.02 + 0.30 * k)
    GRID.hide_render = not (4.35 < t < 13.9)
    MESH.hide_render = not (6.7 < t < 13.9)
    PATTA.hide_render = not (55.1 < t < 60.0)
    if 14.6 < t < 18.6: sign_at("s435", True, CY - 11.5)
    elif 18.7 < t < 21.0: sign_at("sgun", True, CY - 11.5)
    elif 21.2 < t < 24.0: sign_at("smaa", True, CY - 11.5)
    elif 24.4 < t < 28.3: sign_at("s2g", True, CY - 11.5)
    elif 28.4 < t < 33.5: sign_at("s2178", True, CY - 11.5)
    elif 40.4 < t < 43.7: sign_at("s3366", True, CY - 12.5)
    elif 44.3 < t < 47.6: sign_at("s2299", True, CY - 17.0)
    elif 64.6 < t < 68.2: sign_at("sq", True, CY - 11.5)
    hw = ss(40.4, 41.6, t) * (1 - ss(43.6, 44.3, t)) + ss(48.8, 49.8, t) * (1 - ss(50.7, 51.3, t)) + ss(62.2, 63.0, t) * (1 - ss(64.2, 64.9, t))
    hn = ss(44.3, 45.5, t) * (1 - ss(47.6, 48.2, t)) + ss(50.8, 51.8, t) * (1 - ss(52.5, 53.2, t))
    for o in HW: o.hide_render = hw < 0.03
    for o in HN: o.hide_render = hn < 0.03
    for o in HW[1:]: o.scale = (1, 1, max(min(1.0, hw * 1.3), 1e-3))
    for o in HN[1:]: o.scale = (1, 1, max(min(1.0, hn * 1.3), 1e-3))

SCN.cycles.samples = SPP; SCN.cycles.use_adaptive_sampling = True; SCN.cycles.adaptive_threshold = 0.03
SCN.cycles.use_denoising = True
SCN.cycles.max_bounces = 4; SCN.cycles.diffuse_bounces = 2; SCN.cycles.glossy_bounces = 2
SCN.cycles.transparent_max_bounces = 4; SCN.cycles.seed = 5
SCN.render.use_persistent_data = True
SCN.render.resolution_x = int(1080 * SCALE); SCN.render.resolution_y = int(1920 * SCALE)
SCN.render.image_settings.file_format = 'PNG'
SCN.view_settings.view_transform = 'AgX'
for lk in ('AgX - Punchy', 'Punchy'):
    try: SCN.view_settings.look = lk; break
    except Exception: pass
SCN.view_settings.exposure = float(os.environ.get("EXPO", "-0.35"))
SCN.render.use_motion_blur = True; SCN.render.motion_blur_shutter = 0.5

import time
T0 = time.time(); os.makedirs(OUT, exist_ok=True)
for f in frames(SPEC):
    t = f / FPS
    path = os.path.join(OUT, "f_%05d.png" % f)
    if os.path.exists(path): continue
    loc, tgt, lens = camera_at(t)
    CAM.location = loc; TGT.location = tgt; cd.lens = lens
    state(t); bpy.context.view_layer.update()
    SCN.render.filepath = path
    bpy.ops.render.render(write_still=True)
    print("FRAME", f, "%.1fs" % (time.time() - T0), flush=True); T0 = time.time()
