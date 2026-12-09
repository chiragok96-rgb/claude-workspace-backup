"""Video 6 ("stamp duty & registration fee") - Blender/Cycles on the same land as film 6.
  /home/user/bpyenv/bin/python anim7.py <outdir> <frames "a-b,c"> [scale=1] [spp=28]
One continuous camera over the same plot. Each beat lifts a different object out of the ground -
the deed, the stamp, the coin stacks, the benchmark board, the registry building - so the film keeps
film 6's light and ground while every line gets its own picture.
Writes f_NNNNN.png and f_NNNNN.json (projected anchors, so the caption layer can sit clear of them)."""
import os, sys, json, math
os.environ.setdefault("GATE_OPEN", "1"); os.environ.setdefault("HOUSE", "0"); os.environ.setdefault("HAZE", "1")
os.environ.setdefault("SUNROT", "118"); os.environ.setdefault("ELEV", "37")   # same key as film 6, so pasted figures match
os.environ.setdefault("CARD", "0"); os.environ.setdefault("FILL", "0.18")
OUT = sys.argv[1]; SPEC = sys.argv[2]
SCALE = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0; SPP = int(sys.argv[4]) if len(sys.argv) > 4 else 28
HERE7 = os.path.dirname(os.path.abspath(__file__)); LAND = os.path.join(HERE7, "..", "film2", "land.py")
sys.argv = [sys.argv[0], "anim", "/dev/null"]
exec(open(LAND).read())
import bpy, bmesh
from mathutils import Vector, Matrix
from bpy_extras.object_utils import world_to_camera_view
FPS = 30.0


def frames(spec):
    out = []
    for p in spec.split(","):
        p = p.strip()
        if not p: continue
        if "-" in p:
            a, b = p.split("-"); out += list(range(int(a), int(b) + 1))
        else:
            out.append(int(p))
    return out


def cl(x, a=0.0, b=1.0): return max(a, min(b, x))
def ss(a, b, t): x = cl((t - a) / (b - a)); return x * x * (3 - 2 * x)
def lerp(a, b, k): return a + (b - a) * k

FT = 0.3048
PX, CY = 10.5, 49.0
_tm = bpy.data.objects["terrain"].data
for v in _tm.vertices:
    if -6 < v.co.x < 22 and CY - 36 < v.co.y < CY + 36: v.co.z = min(v.co.z, 0.02)

# Palms whose shadow would fall across the plot are removed, exactly as in film 6.
_sa = math.radians(float(os.environ.get("SUNROT", "118"))) + math.pi
_sx, _sy = math.sin(_sa), math.cos(_sa)
_rl = 12.0 / math.tan(math.radians(float(os.environ.get("ELEV", "37"))))
def _casts_on_plot(o):
    for i in range(13):
        u = i / 12.0
        x, y = o.location.x + _sx * _rl * u, o.location.y + _sy * _rl * u
        if 2.0 < x < 19.0 and CY - 14.0 < y < CY + 14.0: return True
    return False
_rm = [o for o in PALMS if (-13 < o.location.x < 20 and 18 < o.location.y < 80) or _casts_on_plot(o)]
PALMS = [o for o in PALMS if o not in _rm]
for o in _rm: bpy.data.objects.remove(o)

_rng7 = random.Random(7); _keep = []
for o in TUFTS:
    x, y = o.location[0], o.location[1]
    d = math.hypot(x - PX, y - CY)
    if y < 20 or y > 104 or x < -24 or x > 46 or (d > 30 and _rng7.random() < 0.22):
        bpy.data.objects.remove(o)
    else: _keep.append(o)
TUFTS = _keep
for o in HOUSE_OBJS + LOCK + BOARD:
    try: o.hide_render = True
    except Exception: pass

# ------------------------------------------------------------------ materials
M_SOIL7 = B.mat("soil7", (0.30, 0.148, 0.070), rough=0.97)
M_PAPER = B.mat("paper7", (0.84, 0.79, 0.68), rough=0.88)
M_INK = B.mat("ink7", (0.10, 0.07, 0.05), rough=0.80)
M_TEAK = B.mat("teak7", (0.13, 0.07, 0.03), rough=0.52)
M_BRASS = B.mat("brass7", (0.68, 0.48, 0.16), rough=0.28, metal=0.92)
M_GOLD = B.mat("gold7", (0.78, 0.58, 0.22), rough=0.24, metal=0.95)
M_STONE = B.mat("stone7", (0.74, 0.70, 0.62), rough=0.72)
M_RED = B.mat("red7", (0.46, 0.12, 0.08), rough=0.55)


def boxb(sc, base, m, name="b", bev=0.014):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=sc, verts=bm.verts)
    bmesh.ops.translate(bm, vec=(0, 0, sc[2] / 2), verts=bm.verts)
    bmesh.ops.bevel(bm, geom=list(bm.verts) + list(bm.edges) + list(bm.faces),
                    offset=bev, segments=2, affect='EDGES')
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m)
    o = bpy.data.objects.new(name, me); B.link(o); o.location = base
    for p in me.polygons: p.use_smooth = False
    return o


def cyl(r, h, base, m, v=20, name="c"):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=v,
                          radius1=r, radius2=r, depth=h)
    bmesh.ops.translate(bm, vec=(0, 0, h / 2), verts=bm.verts)
    bmesh.ops.bevel(bm, geom=list(bm.verts) + list(bm.edges) + list(bm.faces),
                    offset=min(0.01, r * 0.08), segments=2, affect='EDGES')
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m)
    o = bpy.data.objects.new(name, me); B.link(o); o.location = base
    return o


def ball(r, base, m, name="s"):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=22, v_segments=12, radius=r)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m)
    o = bpy.data.objects.new(name, me); B.link(o); o.location = base
    for p in me.polygons: p.use_smooth = True
    return o


def grp(objs):
    """One empty that moves a whole prop, so a beat is a single z-lift.

    The parent inverse is written out by hand: the empty's matrix_world is still
    stale right after it is created, so reading it back here parents every child
    at twice the plot offset and the props end up far up-field."""
    e = bpy.data.objects.new("g", None); B.link(e); e.location = (PX, CY, 0)
    inv = Matrix.Translation((-PX, -CY, 0.0))
    for o in objs:
        o.parent = e
        o.matrix_parent_inverse = inv
    return e


# ------------------------------------------------------------------ the props
# THE DEED: a paper slab standing clear of the grass, with ruled ink and a red seal
_d = []
_d.append(boxb((7.0, 9.2, 0.13), (PX, CY, 0.55), M_PAPER, "deed"))
for i in range(6):
    _d.append(boxb((4.5, 0.20, 0.014), (PX, CY - 2.7 + i * 1.12, 0.69), M_INK, "ln"))
_d.append(cyl(0.82, 0.035, (PX + 2.0, CY + 3.2, 0.69), M_RED, 24, "seal"))
DEED = grp(_d)

# THE STAMP: teak handle over a brass die
_s = [cyl(1.55, 0.52, (PX, CY, 0.0), M_BRASS, 28, "die"),
      cyl(0.52, 0.98, (PX, CY, 0.52), M_TEAK, 20, "neck"),
      ball(0.80, (PX, CY, 2.22), M_TEAK, "knob")]
STAMP = grp(_s)

# COIN STACKS
_c = []
for k, (ox, oy, n) in enumerate(((-1.6, -0.6, 9), (0.0, 0.5, 13), (1.7, -0.4, 7))):
    for i in range(n):
        _c.append(cyl(0.98, 0.14, (PX + ox, CY + oy, i * 0.14), M_GOLD, 26, "coin"))
COINS = grp(_c)

# THE BENCHMARK BOARD: two posts and a panel
_b = [boxb((0.20, 0.20, 3.1), (PX - 2.9, CY, 0.0), M_TEAK, "post"),
      boxb((0.20, 0.20, 3.1), (PX + 2.9, CY, 0.0), M_TEAK, "post"),
      boxb((6.6, 0.16, 3.0), (PX, CY - 0.02, 2.3), M_PAPER, "panel")]
BOARD7 = grp(_b)

# THE REGISTRY BUILDING: plinth, body, columns, pediment
_g = [boxb((7.2, 4.4, 0.45), (PX, CY, 0.0), M_STONE, "plinth"),
      boxb((5.8, 3.2, 2.5), (PX, CY + 0.3, 0.45), M_STONE, "body")]
for i in range(4):
    _g.append(cyl(0.26, 2.5, (PX - 2.4 + i * 1.6, CY - 1.4, 0.45), M_STONE, 16, "col"))
_g.append(boxb((6.4, 3.6, 0.30), (PX, CY, 2.95), M_STONE, "arch"))
_g.append(boxb((4.4, 2.0, 0.55), (PX, CY, 3.25), M_STONE, "ped"))
GOVT = grp(_g)

# A LIFTED BAND OF EARTH that marks the plot itself
PLOT = boxb((10.06, 20.12, 0.16), (PX, CY, 0.0), M_SOIL7, "plot")

PROPS = {"deed": DEED, "stamp": STAMP, "coins": COINS, "board": BOARD7, "govt": GOVT}
for p in PROPS.values():
    p.location = (PX, CY, -14.0)                     # parked below ground until its beat
PLOT.location = (PX, CY, -4.0)

# ------------------------------------------------------------------ camera: one continuous arc
AZK = [(0.0, 9.0, -13.0), (12.0, 6.0, -12.0), (26.0, 2.0, -12.5), (43.0, -2.0, -13.0),
       (62.0, -5.0, -13.5), (83.0, -8.0, -14.5)]
AZT = [(t, math.atan2(dy, dx) + math.pi / 2) for (t, dx, dy) in AZK]
RADT = [(0.0, 19.5), (26.0, 18.6), (50.0, 19.4), (83.0, 20.4)]
SWEEP, CAM_H, CAM_LENS = 0.30, 19.0, 32.0


def _tab(tab, t):
    if t <= tab[0][0]: return tab[0][1]
    if t >= tab[-1][0]: return tab[-1][1]
    i = 0
    while t > tab[i + 1][0]: i += 1
    a, b = tab[i], tab[i + 1]; u = (t - a[0]) / (b[0] - a[0]); u = u * u * (3 - 2 * u)
    return a[1] + (b[1] - a[1]) * u


SCN = bpy.context.scene
cd = bpy.data.cameras.new("cam"); cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 36
CAM = bpy.data.objects.new("cam", cd); B.link(CAM); SCN.camera = CAM
TGT = bpy.data.objects.new("tgt", None); B.link(TGT)
_tc = CAM.constraints.new('TRACK_TO'); _tc.target = TGT
_tc.track_axis = 'TRACK_NEGATIVE_Z'; _tc.up_axis = 'UP_Y'
cd.dof.use_dof = True; cd.dof.aperture_fstop = 3.6; cd.dof.focus_object = TGT


def camera_at(t):
    a = -math.pi / 2 + _tab(AZT, t) * SWEEP; R = _tab(RADT, t)
    loc = Vector((PX + R * math.cos(a), CY + R * math.sin(a), CAM_H))
    loc += Vector((0.05 * math.sin(t * .5), 0.03 * math.sin(t * .4), 0.03 * math.sin(t * .7)))
    return loc, Vector((PX, CY, 1.9)), CAM_LENS


# ------------------------------------------------------------------ what stands when
RISE = 14.0          # how far a prop travels up into place
SUNK = -14.0


def up(prop, a, b, t, out=None, z=0.0):
    """Lift a prop out of the ground over a..b, and drop it again over out (if given)."""
    k = ss(a, b, t)
    if out:
        k *= 1.0 - ss(out[0], out[1], t)
    prop.location = (PX, CY, SUNK + (RISE + z) * k)


def state(t):
    up(DEED, 3.8, 5.2, t, (74.0, 76.0))
    up(STAMP, 17.0, 18.6, t, (25.0, 26.4), z=1.6)
    up(GOVT, 10.0, 11.4, t, (12.6, 13.8))
    up(COINS, 51.2, 52.6, t, (62.0, 63.4))
    up(BOARD7, 36.8, 38.4, t, (50.6, 52.0))
    PLOT.location = (PX, CY, -4.0 + 3.95 * ss(0.4, 2.2, t))
    # the stamp presses down onto the deed on the beat, then lifts
    if 18.6 < t < 26.0:
        d = ss(18.8, 19.6, t) * (1 - ss(21.4, 23.0, t))
        STAMP.location = (PX, CY, SUNK + RISE + 1.6 - 1.45 * d)


def anchors():
    out = {}
    for k, o in (("plot", PLOT), ("deed", DEED), ("stamp", STAMP),
                 ("coins", COINS), ("board", BOARD7), ("govt", GOVT)):
        w = o.matrix_world.translation
        f = world_to_camera_view(SCN, CAM, Vector(w))
        out[k] = [round(f.x, 5), round(1.0 - f.y, 5), round(w.z, 3)]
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
for fr in frames(SPEC):
    t = fr / FPS
    path = os.path.join(OUT, "f_%05d.png" % fr)
    if os.path.exists(path): continue
    loc, tgt, lens = camera_at(t)
    CAM.location = loc; TGT.location = tgt; cd.lens = lens
    state(t); bpy.context.view_layer.update()
    json.dump(anchors(), open(os.path.join(OUT, "f_%05d.json" % fr), "w"))
    SCN.render.filepath = path
    bpy.ops.render.render(write_still=True)
    print("FRAME", fr, "%.1fs" % (time.time() - T0), flush=True); T0 = time.time()
