"""PropertyKatha video 3 ("Legal heirs") - Blender/Cycles story segment, frames 0..680 (0-22.7 s) at 30 fps.
  /home/user/bpyenv/bin/python anim4.py <outdir> <frames "a-b,c"> [scale=1] [spp=28]
One continuous shot on the plot from The Gate world (film2/land.py):
  0-6.6   hook: the stalled house (starter bars), a red split-line draws across it, camera sinks into the bar 'cage'
  6.7-7.6 rewind time-lapse: the house un-builds, the sun runs backwards to registry morning
  7.6-11.2 empty plot; 9.5-11.1 the whole plot glows gold ("all mine")
  11.2-14.4 build time-lapse (plinth, columns, brick walls, shuttering); 14.45-15.9 roof pour
  17-22.7 look-down on the drive: a woman's shadow arrives at the gate, raises a paper, the paper flies in and lands,
          the red line splits the drive, camera pushes into the paper (hand-off to the paper section)."""
import os, sys, json, math
os.environ.setdefault("GATE_OPEN", "1"); os.environ.setdefault("HOUSE", "0"); os.environ.setdefault("HAZE", "0")
os.environ.setdefault("SUNROT", "233"); os.environ.setdefault("ELEV", "7")
os.environ.setdefault("CARD", "0"); os.environ.setdefault("FILL", "0.15")
OUT = sys.argv[1]; SPEC = sys.argv[2]
SCALE = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0; SPP = int(sys.argv[4]) if len(sys.argv) > 4 else 28
HERE4 = os.path.dirname(os.path.abspath(__file__)); LAND = os.path.join(HERE4, "..", "film2", "land.py")
sys.argv = [sys.argv[0], "anim", "/dev/null"]
exec(open(LAND).read())
import bpy, bmesh
from mathutils import Vector, Matrix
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

# ---------------------------------------------------------------- clear the old world's props off the site
_tm = bpy.data.objects["terrain"].data                                       # flatten the ground under the site
for v in _tm.vertices:
    if abs(v.co.x) < 7.6 and 39.4 < v.co.y < 58.6: v.co.z = min(v.co.z, 0.0)
_rm = [o for o in PALMS if abs(o.location.x) < 10.5 and 20 < o.location.y < 60]
PALMS = [o for o in PALMS if o not in _rm]
for o in _rm: bpy.data.objects.remove(o)

def boxb(sc, base, m, name="b"):
    """box whose origin sits at the centre of its bottom face (so scale.z grows it upward)"""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=sc, verts=bm.verts)
    bmesh.ops.translate(bm, vec=(0, 0, sc[2] / 2), verts=bm.verts)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m)
    o = bpy.data.objects.new(name, me); B.link(o); o.location = base; return o
def cylb(r, h, base, m, v=10, name="c"):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=v, radius1=r, radius2=r, depth=h)
    bmesh.ops.translate(bm, vec=(0, 0, h / 2), verts=bm.verts)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m)
    o = bpy.data.objects.new(name, me); B.link(o); o.location = base; return o

# ---------------------------------------------------------------- materials
def m_noise(name, c0, c1, scale=7.0, rough=0.9, bump=0.15, rough1=None):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt, ns, L = nodes(m); bs = ns["Principled BSDF"]
    gp = N(nt, "ShaderNodeNewGeometry"); nz = N(nt, "ShaderNodeTexNoise", Scale=scale, Detail=8.0, Roughness=0.6)
    L.new(gp.outputs["Position"], nz.inputs["Vector"])
    c = ramp(nt, [(0.35, c0), (0.7, c1)]); L.new(nz.outputs["Fac"], c.inputs[0]); L.new(c.outputs[0], bs.inputs["Base Color"])
    if rough1 is None: bs.inputs["Roughness"].default_value = rough
    else:
        rg = ramp(nt, [(0.4, (rough, rough, rough)), (0.65, (rough1, rough1, rough1))]); L.new(nz.outputs["Fac"], rg.inputs[0]); L.new(rg.outputs[0], bs.inputs["Roughness"])
    bp = N(nt, "ShaderNodeBump", Strength=bump, Distance=0.01); L.new(nz.outputs["Fac"], bp.inputs["Height"]); L.new(bp.outputs[0], bs.inputs["Normal"])
    return m
def m_brick(name, axis):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt, ns, L = nodes(m); bs = ns["Principled BSDF"]
    gp = N(nt, "ShaderNodeNewGeometry"); sp = N(nt, "ShaderNodeSeparateXYZ"); L.new(gp.outputs["Position"], sp.inputs[0])
    cb = N(nt, "ShaderNodeCombineXYZ"); L.new(sp.outputs[axis], cb.inputs[0]); L.new(sp.outputs[2], cb.inputs[1])
    oi = N(nt, "ShaderNodeObjectInfo")
    br = N(nt, "ShaderNodeTexBrick", Scale=1.0, Bias=0.0)
    br.inputs["Mortar Size"].default_value = 0.012; br.inputs["Brick Width"].default_value = 0.235; br.inputs["Row Height"].default_value = 0.085
    br.offset = 0.5; L.new(cb.outputs[0], br.inputs["Vector"])
    br.inputs["Color1"].default_value = (0.50, 0.17, 0.07, 1); br.inputs["Color2"].default_value = (0.36, 0.11, 0.05, 1)
    br.inputs["Mortar"].default_value = (0.52, 0.48, 0.42, 1)
    L.new(br.outputs["Color"], bs.inputs["Base Color"]); bs.inputs["Roughness"].default_value = 0.92
    bp = N(nt, "ShaderNodeBump", Strength=0.5, Distance=0.01); bp.invert = True; L.new(br.outputs["Fac"], bp.inputs["Height"]); L.new(bp.outputs[0], bs.inputs["Normal"])
    return m
M_CONC = m_noise("conc", (0.36, 0.35, 0.33), (0.50, 0.49, 0.46), scale=9, rough=0.85, bump=0.25)
M_WET = m_noise("wetconc", (0.27, 0.265, 0.25), (0.34, 0.33, 0.31), scale=1.5, rough=0.20, bump=0.01, rough1=0.26)
M_REBAR = m_noise("rebar", (0.07, 0.035, 0.02), (0.20, 0.08, 0.035), scale=30, rough=0.55, bump=0.3)
M_PLY = m_noise("ply", (0.62, 0.44, 0.22), (0.78, 0.60, 0.36), scale=3, rough=0.6, bump=0.05)
M_PROP = B.mat("prop", (0.25, 0.24, 0.22), rough=0.4, metal=0.8)
M_SAND = m_noise("sand", (0.55, 0.42, 0.28), (0.70, 0.56, 0.40), scale=14, rough=1.0, bump=0.4)
M_DIRT = m_noise("dirt", (0.24, 0.11, 0.05), (0.38, 0.19, 0.09), scale=2.5, rough=1.0, bump=0.35)
M_BX = m_brick("brickx", 0); M_BY = m_brick("bricky", 1)
M_SHADOW = B.mat("shadowcaster", (0.02, 0.02, 0.02), rough=1.0)
def emis(name, col, strength):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    bs = nt.nodes["Principled BSDF"]; bs.inputs["Base Color"].default_value = (*col, 1)
    bs.inputs["Emission Color"].default_value = (*col, 1); bs.inputs["Emission Strength"].default_value = strength
    return m
M_RED = emis("splitline", (1.0, 0.16, 0.08), 6.0)
# gold glow over the whole plot (mix transparent <-> emission, factor driven per frame)
M_GLOW = bpy.data.materials.new("glow"); M_GLOW.use_nodes = True
_nt = M_GLOW.node_tree; _nt.nodes.remove(_nt.nodes["Principled BSDF"])
_em = _nt.nodes.new("ShaderNodeEmission"); _em.inputs["Color"].default_value = (1.0, 0.50, 0.10, 1); _em.inputs["Strength"].default_value = 2.0
_tr = _nt.nodes.new("ShaderNodeBsdfTransparent"); _mx = _nt.nodes.new("ShaderNodeMixShader")
_gp = _nt.nodes.new("ShaderNodeNewGeometry"); _nz = _nt.nodes.new("ShaderNodeTexNoise"); _nz.inputs["Scale"].default_value = 0.35
_nt.links.new(_gp.outputs["Position"], _nz.inputs["Vector"])
_ma = _nt.nodes.new("ShaderNodeMapRange"); _ma.inputs[3].default_value = 0.75; _ma.inputs[4].default_value = 1.0; _nt.links.new(_nz.outputs["Fac"], _ma.inputs[0])
_mul = _nt.nodes.new("ShaderNodeMath"); _mul.operation = "MULTIPLY"; _nt.links.new(_ma.outputs[0], _mul.inputs[0]); _mul.inputs[1].default_value = 0.0
GLOW_K = _mul.inputs[1]
_nt.links.new(_mul.outputs[0], _mx.inputs[0]); _nt.links.new(_tr.outputs[0], _mx.inputs[1]); _nt.links.new(_em.outputs[0], _mx.inputs[2])
_nt.links.new(_mx.outputs[0], _nt.nodes["Material Output"].inputs["Surface"])

# ---------------------------------------------------------------- the site
hy = 51.5
SITE = B.box((14.2, 18.2, 0.06), (0, 49.0, 0.02), m=M_DIRT)
for (px, py) in ((-1.9, 40.2), (1.9, 40.2)):                                # the plot's gate pillars
    B.box((0.45, 0.45, 1.55), (px, py, 0.78), m=M_LAT); B.box((0.55, 0.55, 0.08), (px, py, 1.59), m=M_CAP)
B.cone(1.5, 0.15, 1.1, (-4.6, 43.6, 0.55), m=M_SAND)                         # sand pile
for k in range(3):                                                           # brick stacks
    B.box((1.0, 0.7, 0.62), (4.1 + k * 1.15, 43.4, 0.33), m=M_BX)
BUILD = []      # (object, stage_start, stage_len, kind)  kind: 'z' grow in z | 'x' grow in x
PLINTH = boxb((11.6, 7.6, 0.5), (0, hy, 0.0), M_LAT, "plinth"); BUILD.append((PLINTH, 0.0, 1.0, "z"))
CX = (-5.5, -1.85, 1.85, 5.5); CY = (48.0, 51.5, 55.0); ZB = 0.5; ZT = 3.6
COLS = []
for j, y in enumerate(CY):
    for i, x in enumerate(CX):
        c = boxb((0.3, 0.3, ZT - ZB), (x, y, ZB), M_CONC, "col")
        for dx, dy in ((-0.1, -0.1), (0.1, -0.1), (-0.1, 0.1), (0.1, 0.1)):     # starter bars poke 1 m above the slab
            r = cylb(0.013, ZT - ZB + 1.05, (0, 0, 0), M_REBAR, v=8, name="bar"); r.parent = c; r.location = (dx, dy, 0)
        for zz in (0.55, 0.85):                                                  # stirrup rings above the slab
            for (sx, sy, ox, oy) in ((0.22, 0.012, 0, -0.1), (0.22, 0.012, 0, 0.1), (0.012, 0.22, -0.1, 0), (0.012, 0.22, 0.1, 0)):
                r = boxb((sx, sy, 0.012), (0, 0, 0), M_REBAR, "ring"); r.parent = c; r.location = (ox, oy, ZT - ZB + zz)
        COLS.append(c); BUILD.append((c, 1.0 + 0.05 * (i + j), 0.75, "z"))
# brick walls: perimeter bays between columns, with window / door openings; each piece rises with the course height
WALL = []      # (object, z0, h)
def bay(p0, p1, axis, opening):
    """axis 0: wall along x at y=p0[1]; axis 1: wall along y at x=p0[0]. opening = (w, sill, head) or None"""
    a0, a1 = (p0[0], p1[0]) if axis == 0 else (p0[1], p1[1])
    a0 += 0.15; a1 -= 0.15; Hh = ZT - ZB; m = M_BX if axis == 0 else M_BY
    def piece(b0, b1, z0, z1):
        L = b1 - b0; mid = (b0 + b1) / 2
        sc = (L, 0.23, z1 - z0) if axis == 0 else (0.23, L, z1 - z0)
        loc = (mid, p0[1], ZB + z0) if axis == 0 else (p0[0], mid, ZB + z0)
        o = boxb(sc, loc, m, "wall"); WALL.append((o, z0, z1 - z0))
    if not opening: piece(a0, a1, 0, Hh); return
    w, s, hd = opening; m0 = (a0 + a1) / 2 - w / 2; m1 = m0 + w
    piece(a0, m0, 0, Hh); piece(m1, a1, 0, Hh)
    if s > 0: piece(m0, m1, 0, s)
    piece(m0, m1, hd, Hh)
WIN = (1.2, 0.9, 2.15); DOOR = (1.0, 0.0, 2.2)
for i in range(3):
    bay((CX[i], CY[0]), (CX[i + 1], CY[0]), 0, (None, WIN, DOOR)[i] if i != 1 else None)
    bay((CX[i], CY[2]), (CX[i + 1], CY[2]), 0, WIN)
for j in range(2):
    bay((CX[0], CY[j]), (CX[0], CY[j + 1]), 1, WIN); bay((CX[3], CY[j]), (CX[3], CY[j + 1]), 1, WIN)
# shuttering: steel props + plywood deck, then the slab pour (grows along +x)
PROPS = []
for x in (-4.6, -2.8, -0.9, 0.9, 2.8, 4.6):
    for y in (49.2, 50.7, 52.3, 53.8):
        PROPS.append(cylb(0.028, ZT - ZB - 0.03, (x, y, ZB), M_PROP, v=8, name="prop"))
DECK = B.box((11.9, 7.9, 0.03), (0, hy, ZT - 0.015), m=M_PLY)
SLAB = boxb((11.9, 7.9, 0.25), (-5.95, hy, ZT), M_WET, "slab")
sme = SLAB.data; sme.transform(Matrix.Translation((5.95, 0, 0)))            # origin on the -x edge
# the red split-line: gate -> plinth -> up the front wall -> across the slab -> down the back -> rear peg
RP_OLD = [(0.0, 40.45, 0.075), (0.0, 47.68, 0.075), (0.0, 47.68, 0.53), (0.0, 47.86, 0.53), (0.0, 47.86, 3.6),
      (0.0, 47.52, 3.6), (0.0, 47.52, 3.875), (0.0, 55.48, 3.875), (0.0, 55.48, 0.53), (0.0, 57.8, 0.075)]
RP = [(0.0, 40.45, 0.075), (0.0, 57.8, 0.075)]                                 # v3: straight down the middle of the bare plot
RSEG = []
for a, b in zip(RP[:-1], RP[1:]):
    a, b = Vector(a), Vector(b); L = (b - a).length
    o = B.box((0.07, 0.07, 1.0), (0, 0, 0), m=M_RED); o.data.transform(Matrix.Translation((0, 0, 0.5)))
    d = (b - a).normalized(); o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); o.location = a
    RSEG.append((o, L))
RLEN = sum(L for _, L in RSEG)
GLOW = B.box((14.0, 18.0, 0.01), (0, 49.0, 0.065), m=M_GLOW)
M_GOLDE = emis("goldedge", (1.0, 0.55, 0.14), 0.0); GOLD_ES = M_GOLDE.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
EDGE = [B.box((14.1, 0.09, 0.04), (0, yy, 0.09), m=M_GOLDE) for yy in (40.0, 58.0)] + [B.box((0.09, 18.0, 0.04), (xx, 49.0, 0.09), m=M_GOLDE) for xx in (-7.0, 7.0)]
# the woman: shadow-only caster (never seen by the camera), feet at origin, facing +y (towards the house)
WOMAN = bpy.data.objects.new("woman", None); B.link(WOMAN)
SH = [B.cone(0.36, 0.17, 0.95, (0, 0, 0.475), m=M_SHADOW), B.cyl(0.16, 0.5, (0, 0, 1.17), m=M_SHADOW),
      B.box((0.40, 0.2, 0.1), (0, 0, 1.40), m=M_SHADOW), B.cyl(0.05, 0.12, (0, 0, 1.49), m=M_SHADOW),
      B.sph(0.105, (0, 0, 1.60), m=M_SHADOW), B.sph(0.07, (-0.02, -0.11, 1.63), m=M_SHADOW),
      B.box((0.26, 0.03, 0.80), (-0.24, -0.05, 1.03), (0, R(-9), 0), m=M_SHADOW),         # pallu falling off the shoulder
      B.cyl(0.045, 0.6, (-0.22, 0.02, 1.10), (0, R(-5), 0), m=M_SHADOW)]
SH[1].scale = (1.25, 0.8, 1)
ARM = bpy.data.objects.new("arm", None); B.link(ARM); ARM.parent = WOMAN; ARM.location = (0.21, 0.0, 1.40)
_a = B.cyl(0.042, 0.62, (0, 0, -0.31), m=M_SHADOW); SH.append(_a); _a.parent = ARM
for o in SH:
    if o.parent is None: o.parent = WOMAN
    o.visible_camera = False; o.visible_diffuse = False; o.visible_glossy = False; o.visible_transmission = False
    o.hide_render = True           # v2: the woman's shadow is drawn in 2D (compositor), not by this primitive caster
# the court paper (A4), flat plane with the notice texture
bmp = bmesh.new(); bmp.loops.layers.uv.new(); bmesh.ops.create_grid(bmp, x_segments=1, y_segments=1, size=0.5, calc_uvs=True)
bmesh.ops.scale(bmp, vec=(0.21, 0.297, 1), verts=bmp.verts)
PAPER = B._fin(bmp, "paper", (0, 0, 0), (0, 0, 0), m_image("court", os.path.join(HERE4, "tex", "court.png"), rough=0.75))

# ---------------------------------------------------------------- build progress
def build_b(t):
    if t < 6.7: return 5.0 * sm5(3.65, 4.75, t)       # v3: bare land first, the house shoots up on 'ଫସିଗଲେ'
    if t < 7.6: return 5.0 * (1 - sm5(6.7, 7.55, t))
    if t < 11.25: return 0.0
    if t < 14.45: return 4.0 * ss(11.25, 14.35, t)
    return 4.0 + ss(14.45, 15.9, t)
def apply_build(b):
    for o, s0, sl, kind in BUILD:
        k = cl((b - s0) / sl); o.scale = (1, 1, max(k, 1e-3)); o.hide_render = k < 0.002
    H = cl(b - 2.0) * (ZT - ZB)
    for o, z0, h in WALL:
        v = cl(H - z0, 0, h); o.scale = (1, 1, max(v / h, 1e-3)); o.hide_render = v < 0.002
    kp = cl((b - 3.0) * 1.6)
    for i, o in enumerate(PROPS): kk = cl(kp * 1.3 - (i % 6) * 0.05); o.scale = (1, 1, max(kk, 1e-3)); o.hide_render = kk < 0.002
    kd = cl((b - 3.0) * 2.2 - 1.2); DECK.scale = (max(kd, 1e-3), 1, 1); DECK.hide_render = kd < 0.002
    ks = cl(b - 4.0); SLAB.scale = (max(ks, 1e-3), 1, 1); SLAB.hide_render = ks < 0.002

# ---------------------------------------------------------------- camera
K = [(0.0, (0.0, 76.0, 17.0), (0.0, 47.5, 0.0), 30),
     (3.5, (0.0, 69.0, 11.0), (0.0, 49.0, 1.6), 30),
     (6.5, (-1.45, 52.0, 4.3), (-12.0, 41.0, 3.6), 24),
     (7.7, (11.0, 65.0, 17.5), (0.0, 49.0, 0.3), 28),
     (11.2, (8.5, 62.5, 14.5), (0.0, 49.5, 0.6), 28),
     (14.3, (7.0, 41.5, 6.6), (0.0, 51.0, 2.4), 26),
     (15.7, (5.6, 45.8, 7.2), (-1.0, 51.6, 3.6), 26),
     (17.3, (0.45, 46.60, 5.00), (0.30, 44.58, 0.0), 30),
     (20.25, (0.42, 46.45, 4.85), (0.25, 44.50, 0.0), 30),
     (22.7, (-0.35, 44.76, 0.60), (-0.35, 44.633, 0.0), 42)]
HOLD = (1, 2, 7, 8)
def camera_at(t):
    if t <= K[0][0]: k = K[0]; return Vector(k[1]), Vector(k[2]), k[3]
    if t >= K[-1][0]: k = K[-1]; return Vector(k[1]), Vector(k[2]), k[3]
    i = 0
    while t > K[i + 1][0]: i += 1
    a, b = K[i], K[i + 1]; u = (t - a[0]) / (b[0] - a[0])
    u = sm5(0, 1, u) if i in HOLD else (u * u * (3 - 2 * u) * 0.5 + u * 0.5)
    p0 = K[max(i - 1, 0)]; p3 = K[min(i + 2, len(K) - 1)]
    def cr(j):
        P0, P1, P2, P3 = (Vector(p0[j]), Vector(a[j]), Vector(b[j]), Vector(p3[j]))
        if i in HOLD: return P1.lerp(P2, u)     # straight eased move: no overshoot at the reversals
        return 0.5 * ((2 * P1) + (-P0 + P2) * u + (2 * P0 - 5 * P1 + 4 * P2 - P3) * u * u + (-P0 + 3 * P1 - 3 * P2 + P3) * u ** 3)
    loc, tgt = cr(1), cr(2)
    if t < 3.5: loc = loc + Vector((0.04 * math.sin(t * 1.7), 0, 0.03 * math.sin(t * 2.3)))
    return loc, tgt, lerp(a[3], b[3], u)

SCN = bpy.context.scene
cd = bpy.data.cameras.new("cam"); cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 36
CAM = bpy.data.objects.new("cam", cd); B.link(CAM); SCN.camera = CAM
TGT = bpy.data.objects.new("tgt", None); B.link(TGT)
c = CAM.constraints.new('TRACK_TO'); c.target = TGT; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
cd.dof.use_dof = True; cd.dof.aperture_fstop = 5.6

# ---------------------------------------------------------------- woman + paper motion
WX0, WX1, WY = -3.6, 0.35, 39.55
def woman_at(t):
    k = sm5(16.95, 17.95, t); x = lerp(WX0, WX1, k)
    bob = 0.012 * math.sin(k * math.pi * 7) * (1 - k)
    th = lerp(0.18, 1.72, sm5(18.55, 19.25, t)) - 0.25 * sm5(19.5, 19.9, t)
    return (x, WY, bob), th
def paper_at(t):
    (wx, wy, wz), th = woman_at(min(t, 19.55))
    hand = Vector((wx + 0.21 + 0.62 * math.sin(th), wy, 1.40 + wz - 0.62 * math.cos(th)))
    held = hand + Vector((0.05, 0.0, 0.15))
    if t < 19.55: return held, (R(90), 0.0, 0.0)
    s = cl((t - 19.55) / 1.4); e = 1 - (1 - s) ** 2.2
    end = Vector((-0.35, 44.70, 0.075))
    p = held.lerp(end, e)
    p.z = lerp(held.z, end.z, e) + 0.75 * math.sin(math.pi * min(1, e * 1.05)) * (1 - e)
    p.x += 0.40 * math.sin(e * math.pi * 3.0) * (1 - e)
    w = (1 - e)
    rot = (R(90) * (1 - e) + 0.6 * math.sin(e * 11) * w, 0.5 * math.sin(e * 8 + 1) * w, R(180) * e + 0.4 * math.sin(e * 6) * w)
    if s >= 1: rot = (0.0, 0.0, R(180))
    return p, rot

if os.environ.get("CAMDBG"):
    _ca = camera_at
    def camera_at(t): return Vector((0.5, 47.0, 14.0)), Vector((0.3, 41.5, 0.0)), 28
def keyed(t):
    loc, tgt, lens = camera_at(t)
    wp, th = woman_at(t); pp, pr = paper_at(t)
    return loc, tgt, lens, wp, th, pp, pr, build_b(t)
ANIM_OBJS = []
def keyframe_all(fs):
    bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'
    objs = [o for o, *_ in BUILD] + [o for o, *_ in WALL] + PROPS + [DECK, SLAB]
    for f in range(min(fs) - 1, max(fs) + 2):
        loc, tgt, lens, wp, th, pp, pr, b = keyed(f / FPS)
        CAM.location = loc; TGT.location = tgt; cd.lens = lens
        WOMAN.location = wp; ARM.rotation_euler = (0, -th, 0); PAPER.location = pp; PAPER.rotation_euler = pr
        apply_build(b)
        for o in (CAM, TGT, WOMAN, PAPER): o.keyframe_insert("location", frame=f)
        cd.keyframe_insert("lens", frame=f); ARM.keyframe_insert("rotation_euler", frame=f); PAPER.keyframe_insert("rotation_euler", frame=f)
        for o in objs: o.keyframe_insert("scale", frame=f)
    for idb in [CAM, TGT, cd, WOMAN, ARM, PAPER] + objs:
        ad = idb.animation_data
        if ad and ad.action:
            for fc in getattr(ad.action, "fcurves", []):
                for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'

SUN = bpy.data.objects["sun"]; BOUNCE = bpy.data.objects.get("bounce")
SKY = [n for n in SCN.world.node_tree.nodes if n.type == 'TEX_SKY'][0]
CLOUDMAP = [n for n in SCN.world.node_tree.nodes if n.type == 'MAPPING'][0]
DOT = [n for n in SCN.world.node_tree.nodes if n.type == 'VECT_MATH' and n.operation == 'DOT_PRODUCT']
def set_sun(rot, el):
    for n in DOT: n.inputs[1].default_value = B.sky_sun_vector(rot, el)
    SKY.sun_rotation = math.radians(rot); SKY.sun_elevation = math.radians(el)
    SUN.rotation_euler = (math.radians(90 - el), 0, math.radians(188 - rot))
    if BOUNCE: BOUNCE.rotation_euler = (math.radians(118), 0, math.radians(188 - rot))
def sun_at(t):
    if t < 6.7: return 233.0 + 0.4 * t, 11.0, 0.0
    if t < 7.6:
        ph = sm5(6.7, 7.6, t); return 233.0 - 495.0 * ph, lerp(11, 18, ph) + 26 * math.sin(ph * math.pi * 2) ** 2, 3.0 * ph
    if t < 11.25: return 98.0 + 1.5 * (t - 7.6), 18.0 + 0.4 * (t - 7.6), 3.0
    if t < 14.4:
        ph = ss(11.25, 14.35, t); return 103.5 + (556.0 - 103.5) * ph, lerp(19.5, 32.0, ph) + 24 * math.sin(ph * math.pi * 2) ** 2, 3.0 + 4.0 * ph
    return 196.0 + 0.3 * (t - 14.4), 32.0 - 0.15 * (t - 14.4), 7.0

T_BASE = [(o, o.rotation_euler.z, tuple(o.scale)) for o in TUFTS]
P_BASE = [(o, o.rotation_euler.z) for o in PALMS]
POINTS = {"paper_end": (-0.35, 44.70, 0.075), "gate": (0.0, 40.2, 1.0), "slab": (0.0, 51.5, 3.9)}
def state(t):
    loc, tgt, lens = camera_at(t); dist = (tgt - loc).length
    if 3.8 < t < 6.9: cd.dof.focus_distance = lerp(dist, 0.75, ss(3.8, 6.0, t)); cd.dof.aperture_fstop = 2.8
    elif t > 20.25: cd.dof.focus_distance = (Vector(paper_at(t)[0]) - loc).length; cd.dof.aperture_fstop = 4.0
    else: cd.dof.focus_distance = dist; cd.dof.aperture_fstop = 5.6 if dist < 30 else 11
    apply_build(build_b(t))
    rot, el, cm = sun_at(t); set_sun(rot % 360, el); SUN.data.angle = math.radians(2.0 - 1.6 * ss(15.8, 16.6, t))
    CLOUDMAP.inputs["Location"].default_value = (0.02 * t + 0.5 * cm, 0.01 * t, 0)
    for o, rz, sc in T_BASE:
        x, y = o.location.x, o.location.y
        w = 0.07 * math.sin(0.33 * x + 0.11 * y - 2.1 * t) + 0.05 * math.sin(0.9 * y - 1.3 * t + 0.4 * x) + 0.03
        o.rotation_euler = (w * 0.6, w, rz)
    for o, rz in P_BASE:
        x, y = o.location.x, o.location.y
        o.rotation_euler = (0.010 * math.sin(0.7 * t + y * 0.2), 0.014 * math.sin(0.9 * t + x * 0.3), rz)
    # red split-line: draws 2.0-3.4 (hook), retracts 6.7-6.95, draws again 20.3-21.5 along the drive
    if t < 6.95: kr = ss(2.0, 3.4, t) * (1 - ss(6.7, 6.95, t))
    else: kr = 0.0                 # v2: the second split-line is drawn in 2D by the compositor
    Lr = kr * RLEN
    for o, L in RSEG:
        v = cl(Lr, 0, L); Lr -= L; o.scale = (1, 1, max(v, 1e-3)); o.hide_render = v < 0.003
    ge = (1 - ss(3.4, 3.9, t)) if t < 6.0 else (0.0 if t < 9.3 else ss(9.45, 10.0, t) * (1 - ss(11.0, 11.9, t)))
    GOLD_ES.default_value = 9.0 * ge
    for o in EDGE: o.hide_render = ge < 0.002
    GLOW_K.default_value = 0.12 * ss(0.3, 0.9, t) * (1 - ss(1.9, 2.4, t)) if t < 6.0 else 0.0 if t < 9.3 else 0.22 * ss(9.5, 10.4, t) * (1 - ss(11.0, 11.9, t))
    GLOW.hide_render = GLOW_K.default_value < 0.002
    PAPER.hide_render = t < 18.4

SCN.render.engine = 'CYCLES'; SCN.cycles.device = 'CPU'
SCN.cycles.samples = SPP; SCN.cycles.use_adaptive_sampling = True; SCN.cycles.adaptive_threshold = 0.025
SCN.cycles.use_denoising = True
SCN.cycles.max_bounces = 4; SCN.cycles.diffuse_bounces = 2; SCN.cycles.glossy_bounces = 2; SCN.cycles.transmission_bounces = 4
SCN.cycles.transparent_max_bounces = 4; SCN.cycles.seed = 7
SCN.render.use_persistent_data = True
SCN.render.resolution_x = int(1080 * SCALE); SCN.render.resolution_y = int(1920 * SCALE)
SCN.render.image_settings.file_format = 'PNG'; SCN.render.image_settings.color_depth = '8'
SCN.view_settings.view_transform = 'AgX'
for lk in ('AgX - Punchy', 'Punchy'):
    try: SCN.view_settings.look = lk; break
    except Exception: pass
SCN.view_settings.exposure = float(os.environ.get("EXPO", "-0.55"))
SCN.render.use_motion_blur = True; SCN.render.motion_blur_shutter = 0.5

import time
T0 = time.time(); os.makedirs(OUT, exist_ok=True)
FS = frames(SPEC)
keyframe_all(FS)
if os.environ.get("CAMDUMP"):                     # export world->pixel matrices only (for 2D overlays), no render
    import numpy as np
    dg = bpy.context.evaluated_depsgraph_get(); MS = {}
    for f in FS:
        SCN.frame_set(f); state(f / FPS); bpy.context.view_layer.update()
        P = CAM.calc_matrix_camera(bpy.context.evaluated_depsgraph_get(), x=1080, y=1920)
        MS[f] = np.array(P @ CAM.matrix_world.inverted())
        SUNV = B.sky_sun_vector(*[sun_at(f / FPS)[0] % 360, sun_at(f / FPS)[1]])
    np.savez(os.environ["CAMDUMP"], f=np.array(list(MS)), m=np.stack(list(MS.values())))
    print("CAMDUMP", len(MS)); sys.exit(0)
for f in FS:
    t = f / FPS
    path = os.path.join(OUT, "f_%05d.png" % f)
    if os.path.exists(path) and os.path.exists(path[:-4] + ".json"): continue
    SCN.frame_set(f); state(t); bpy.context.view_layer.update()
    pts = {k: list(world_to_camera_view(SCN, CAM, Vector(p))) for k, p in POINTS.items()}
    pts = {k: [v[0], 1 - v[1], v[2]] for k, v in pts.items()}
    SCN.render.filepath = path
    bpy.ops.render.render(write_still=True)
    json.dump({"t": t, "pts": pts}, open(path[:-4] + ".json", "w"))
    print("FRAME", f, "%.1fs" % (time.time() - T0), flush=True); T0 = time.time()
