"""PropertyKatha video 4 ("ଦୁଇ କିଣାଳି" / the double sale) - Blender/Cycles section, 0 .. 23.5 s at 30 fps.
  /home/user/bpyenv/bin/python anim5.py <outdir> <frames "a-b,c"> [scale=1] [spp=28]
ONE continuous camera, no cuts: it starts high and symmetric over the bare plot and descends all the way to the
ground, then flies forward over the near buyer and into the registered deed (hand-off to the paper section at 23.5).
  0.1-1.7   the plot; its true boundary ignites gold; a brass 25,00,000 slab lies at the centre
  1.9-3.4   a fifth of the slab breaks off and slides to the near buyer's coin: the advance
  3.4-5.5   registry day: the sun sweeps up and cools, shadows rake across the land
  5.5-8.5   the GHOST boundary ignites, offset behind the real one, with a second name slab inside it
  8.9-12.8  two cash stacks rise in the north, the taller one wins; the plot card is handed over a second time
  13.7-15.8 pull-down to the face-off: the two coins, mirrored, across the red split line
  16.0-19.5 the near coin's agreement (thin, translucent) and the far coin's deed (thick, sealed)
  19.9-22.4 the seal flares; its light burns the ghost boundary away and the gold snaps to the far half
  22.4-23.5 push past the near coin into the deed's paper
POINTS (written per frame) anchor the 2D overlay labels; see ov5.py."""
import os, sys, json, math
os.environ.setdefault("GATE_OPEN", "1"); os.environ.setdefault("HOUSE", "0"); os.environ.setdefault("HAZE", "0")
os.environ.setdefault("SUNROT", "233"); os.environ.setdefault("ELEV", "11")
os.environ.setdefault("CARD", "0"); os.environ.setdefault("FILL", "0.15")
OUT = sys.argv[1]; SPEC = sys.argv[2]
SCALE = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0; SPP = int(sys.argv[4]) if len(sys.argv) > 4 else 28
HERE5 = os.path.dirname(os.path.abspath(__file__)); LAND = os.path.join(HERE5, "..", "film2", "land.py")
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

# ---------------------------------------------------------------- the site: flat, bare, no palms in the way
PX, PY0, PY1 = 4.5, 40.0, 58.0                        # the plot: 9 m x 18 m, x in -4.5..4.5
SPLIT = 49.0                                          # the red line, exactly down the middle
_tm = bpy.data.objects["terrain"].data
for v in _tm.vertices:
    if abs(v.co.x) < PX + 1.4 and PY0 - 1.4 < v.co.y < PY1 + 1.4: v.co.z = min(v.co.z, 0.0)
_rm = [o for o in PALMS if abs(o.location.x) < 11.0 and 20 < o.location.y < 62]
PALMS = [o for o in PALMS if o not in _rm]
for o in _rm: bpy.data.objects.remove(o)
for o in HOUSE_OBJS + LOCK + BOARD:
    try: o.hide_render = True
    except Exception: pass

# ---------------------------------------------------------------- primitives
def boxb(sc, base, m, name="b"):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=sc, verts=bm.verts)
    bmesh.ops.translate(bm, vec=(0, 0, sc[2] / 2), verts=bm.verts)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m)
    o = bpy.data.objects.new(name, me); B.link(o); o.location = base; return o
def disc(r, h, base, m, rot=(0, 0, 0), v=48, name="d"):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=v, radius1=r, radius2=r, depth=h)
    bmesh.ops.bevel(bm, geom=list(bm.edges) + list(bm.verts), offset=min(h * 0.22, r * 0.05), segments=3, affect='EDGES')
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m)
    o = bpy.data.objects.new(name, me); B.link(o); o.location = base; o.rotation_euler = rot; return o
def bar(p0, p1, w, h, m, name="bar"):
    """emissive strip from p0 to p1; origin at p0, local +x along the run, so scale.x reveals it from that end"""
    L = math.dist(p0[:2], p1[:2])
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    bmesh.ops.scale(bm, vec=(L, w, h), verts=bm.verts); bmesh.ops.translate(bm, vec=(L / 2, 0, 0), verts=bm.verts)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m)
    o = bpy.data.objects.new(name, me); B.link(o)
    o.location = p0; o.rotation_euler = (0, 0, math.atan2(p1[1] - p0[1], p1[0] - p0[0])); return o

# ---------------------------------------------------------------- materials
def m_emit(name, col, st=1.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt, ns, L = nodes(m)
    for n in list(ns):
        if n.type != 'OUTPUT_MATERIAL': ns.remove(n)
    e = N(nt, "ShaderNodeEmission", Color=(*col, 1.0), Strength=st)
    L.new(e.outputs[0], [n for n in ns if n.type == 'OUTPUT_MATERIAL'][0].inputs["Surface"])
    return m, e.inputs["Strength"], e.inputs["Color"]
def m_glass(name, col=(0.93, 0.90, 0.82)):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt, ns, L = nodes(m); bs = ns["Principled BSDF"]
    bs.inputs["Base Color"].default_value = (*col, 1.0); bs.inputs["Roughness"].default_value = 0.42
    for k, v in (("Transmission Weight", 0.78), ("IOR", 1.32), ("Alpha", 1.0)):
        if k in bs.inputs: bs.inputs[k].default_value = v
    return m
M_BR = B.mat("brass5", (0.88, 0.62, 0.24), rough=0.50, metal=0.25)
M_CO = B.mat("coin5", (0.90, 0.66, 0.28), rough=0.40, metal=0.70)
M_BRD = B.mat("brassd", (0.54, 0.36, 0.14), rough=0.58, metal=0.45)
M_PAP = B.mat("paper5", (0.94, 0.91, 0.83), rough=0.68)
M_INK = B.mat("ink5", (0.11, 0.09, 0.08), rough=0.55)
M_AGR = B.mat("agr5", (0.72, 0.71, 0.68), rough=0.86)
M_RED = B.mat("red5", (0.52, 0.06, 0.04), rough=0.38)
TEX = os.path.join(HERE5, "tex")
def m_doc(name, path, w, h, rough=0.70):
    """image mapped by object coordinates onto the -Y face of a boxb(w, thin, h): no UVs needed"""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt, ns, L = nodes(m); bs = ns["Principled BSDF"]
    tc = N(nt, "ShaderNodeTexCoord"); mp = N(nt, "ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (1.0 / w, 1.0, 1.0 / h)
    mp.inputs["Rotation"].default_value = (-math.pi / 2, 0.0, 0.0)
    mp.inputs["Location"].default_value = (0.5, 0.0, 0.0)
    im = N(nt, "ShaderNodeTexImage"); im.image = bpy.data.images.load(path); im.extension = 'EXTEND'
    L.new(tc.outputs["Object"], mp.inputs["Vector"]); L.new(mp.outputs["Vector"], im.inputs["Vector"])
    L.new(im.outputs["Color"], bs.inputs["Base Color"])
    bs.inputs["Roughness"].default_value = rough
    return m
M_AGRF = m_doc("agrf", os.path.join(TEX, "agr.png"), 2.42, 3.42, 0.72)
M_DEEDF = m_doc("deedf", os.path.join(TEX, "deed.png"), 2.48, 3.50, 0.66)
M_N2 = m_doc("n2f", os.path.join(TEX, "name2.png"), 3.0, 1.88, 0.55)
def m_ghost(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt, ns, L = nodes(m); bs = ns["Principled BSDF"]
    bs.inputs["Base Color"].default_value = (0.82, 0.88, 0.98, 1.0)
    bs.inputs["Roughness"].default_value = 0.22
    for k, v in (("Transmission Weight", 0.55), ("IOR", 1.15)):
        if k in bs.inputs: bs.inputs[k].default_value = v
    return m, bs.inputs["Alpha"]
M_GSL, GSL_A = m_ghost("gslab")
M_GLD, GLD_S, _ = m_emit("edge5", (1.0, 0.44, 0.05), 0.0)
M_GHO, GHO_S, _ = m_emit("ghost5", (0.84, 0.87, 0.96), 0.0)
M_RL, RL_S, _ = m_emit("rline5", (1.0, 0.16, 0.10), 0.0)
M_SEAL, SEAL_S, _ = m_emit("seal5", (1.0, 0.22, 0.12), 0.0)
M_SNAP, SNAP_S, _ = m_emit("snap5", (1.0, 0.74, 0.30), 0.0)      # the gold fill on the winning half

# ---------------------------------------------------------------- the two boundaries
EW, EH = 0.26, 0.055
def ring(x0, x1, y0, y1, m, z=0.0, tag="e"):
    c = [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)]
    return [bar(c[i], c[(i + 1) % 4], EW, EH, m, tag + str(i)) for i in range(4)]
EDGE = ring(-PX, PX, PY0, PY1, M_GLD, 0.005, "edge")                       # the real boundary
GZ = 0.95                                                                  # the ghost plot floats just above the real one
GSLAB = boxb((2 * PX, PY1 - PY0, 0.17), (1.9, (PY0 + PY1) / 2 + 1.6, GZ), M_GSL, "gslab")
GHO = ring(-PX + 1.9, PX + 1.9, PY0 + 1.6, PY1 + 1.6, M_GHO, GZ + 0.17, "gho")   # its outline, on its own surface
SNAP = ring(-PX, PX, SPLIT, PY1, M_SNAP, 0.085, "snap")       # the gold re-draws around the winning half
RLINE = bar((-PX, SPLIT, 0.07), (PX, SPLIT, 0.07), 0.14, 0.05, M_RL, "rline")

# ---------------------------------------------------------------- money, coins, papers
SLAB = boxb((2.45, 2.45, 2.60), (0.0, SPLIT, 0.0), M_BR, "slab25")        # the price, as a brass tower
ADV = boxb((2.45, 2.45, 0.52), (0.0, SPLIT, 2.08), M_BR, "adv5")          # the fifth that breaks off: the advance
NAME2 = boxb((3.0, 1.88, 0.14), (1.9, SPLIT + 1.6, GZ + 0.17), M_N2, "name2")   # the other name, on the ghost
TKN, TKF = (-1.1, 45.5), (1.1, 52.5)                                        # near buyer / far buyer, mirrored
COINN = disc(1.55, 0.26, (TKN[0], TKN[1], 1.55), M_CO, (math.radians(90), 0, 0), name="coinN")
COINF = disc(1.55, 0.26, (TKF[0], TKF[1], 1.55), M_CO, (math.radians(90), 0, 0), name="coinF")
RINGN = disc(1.12, 0.30, (TKN[0], TKN[1], 1.55), M_BRD, (math.radians(90), 0, 0), name="rN")
RINGF = disc(1.12, 0.30, (TKF[0], TKF[1], 1.55), M_BRD, (math.radians(90), 0, 0), name="rF")
CASH = []
for i, (x, n) in enumerate(((-2.6, 5), (2.6, 11))):                         # the bigger offer is the taller tower
    for j in range(n):
        CASH.append((boxb((1.95, 1.95, 0.21), (x, 55.8, 0.225 * j), M_BR, "cash"), i, j))
CARD = boxb((1.42, 1.0, 0.055), (0.0, SPLIT, 0.0), M_PAP, "card")           # the plot card, handed over twice
CARD2 = boxb((1.42, 1.0, 0.055), (0.0, SPLIT, 0.0), M_PAP, "card2")         # ... and the copy it leaves behind
AGR = boxb((2.42, 0.022, 3.42), (TKN[0], TKN[1], 2.95), M_AGRF, "agr")    # the unstamped agreement
DEED = boxb((2.48, 0.11, 3.50), (TKF[0], TKF[1], 2.90), M_DEEDF, "deed")  # the registered deed, thick and sealed
SEAL = disc(0.52, 0.06, (TKF[0] + 0.66, TKF[1] - 0.09, 3.90), M_SEAL, (math.radians(90), 0, 0), name="seal")
SEALR = disc(0.60, 0.04, (TKF[0] + 0.66, TKF[1] - 0.07, 3.90), M_RED, (math.radians(90), 0, 0), name="sealr")
PROPS5 = [SLAB, ADV, NAME2, GSLAB, COINN, COINF, RINGN, RINGF, CARD, CARD2, AGR, DEED, SEAL, SEALR, RLINE] \
         + EDGE + GHO + SNAP + [c for c, _, _ in CASH]

# ---------------------------------------------------------------- camera: one descending approach, then one push in
K = [(0.00, (0.0, 76.0, 26.0), (0.0, 49.5, 0.60), 36),
     (1.85, (0.0, 73.5, 23.5), (0.0, 49.5, 1.00), 35),
     (3.40, (0.0, 70.0, 20.5), (0.0, 49.5, 1.10), 33),
     (5.50, (0.0, 64.0, 17.0), (0.0, 49.5, 1.20), 32),
     (8.50, (0.0, 55.0, 14.0), (0.0, 50.0, 1.40), 33),
     (11.00, (0.0, 44.0, 12.6), (0.0, 52.0, 1.80), 34),
     (13.70, (0.0, 34.5, 11.8), (0.0, 50.2, 2.30), 34),
     (15.80, (0.0, 36.0, 12.4), (0.0, 49.6, 2.80), 33),
     (17.60, (0.0, 37.4, 13.4), (0.0, 46.4, 3.60), 31),
     (19.70, (0.0, 39.6, 12.6), (0.0, 51.0, 3.80), 29),
     (21.40, (0.0, 43.0, 10.6), (0.0, 52.5, 4.10), 27),
     (22.50, (0.0, 46.6, 8.20), (0.0, 52.5, 4.35), 30),
     (23.50, (0.0, 50.0, 5.90), (0.0, 52.5, 4.50), 38)]
HOLD = (6, 7)
def camera_at(t):
    if t <= K[0][0]: k = K[0]; return Vector(k[1]), Vector(k[2]), k[3]
    if t >= K[-1][0]: k = K[-1]; return Vector(k[1]), Vector(k[2]), k[3]
    i = 0
    while t > K[i + 1][0]: i += 1
    a, b = K[i], K[i + 1]; u = (t - a[0]) / (b[0] - a[0])
    u = sm5(0, 1, u) if i in HOLD else (u * u * (3 - 2 * u) * 0.5 + u * 0.5)
    p0 = K[max(i - 1, 0)]; p3 = K[min(i + 2, len(K) - 1)]
    def cr(j):
        P0, P1, P2, P3 = Vector(p0[j]), Vector(a[j]), Vector(b[j]), Vector(p3[j])
        if i in HOLD: return P1.lerp(P2, u)
        return 0.5 * ((2 * P1) + (-P0 + P2) * u + (2 * P0 - 5 * P1 + 4 * P2 - P3) * u * u + (-P0 + 3 * P1 - 3 * P2 + P3) * u ** 3)
    loc, tgt = cr(1), cr(2)
    loc = loc + Vector((0.035 * math.sin(t * 0.61), 0, 0.04 * math.sin(t * 0.83)))      # a slow hand-held drift
    return loc, tgt, lerp(a[3], b[3], u)

SCN = bpy.context.scene
cd = bpy.data.cameras.new("cam"); cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 36
CAM = bpy.data.objects.new("cam", cd); B.link(CAM); SCN.camera = CAM
TGT = bpy.data.objects.new("tgt", None); B.link(TGT)
_c = CAM.constraints.new('TRACK_TO'); _c.target = TGT; _c.track_axis = 'TRACK_NEGATIVE_Z'; _c.up_axis = 'UP_Y'
cd.dof.use_dof = True; cd.dof.aperture_fstop = 5.0

# ---------------------------------------------------------------- the sun: dusk -> registry morning -> raking dusk
SUN = bpy.data.objects["sun"]; BOUNCE = bpy.data.objects.get("bounce")
SKY = [n for n in SCN.world.node_tree.nodes if n.type == 'TEX_SKY'][0]
DOT = [n for n in SCN.world.node_tree.nodes if n.type == 'VECT_MATH' and n.operation == 'DOT_PRODUCT']
def set_sun(rot, el):
    for n in DOT: n.inputs[1].default_value = B.sky_sun_vector(rot, el)
    SKY.sun_rotation = math.radians(rot); SKY.sun_elevation = math.radians(el)
    SUN.rotation_euler = (math.radians(90 - el), 0, math.radians(188 - rot))
    if BOUNCE: BOUNCE.rotation_euler = (math.radians(118), 0, math.radians(188 - rot))
def sun_at(t):
    k1 = ss(3.40, 5.60, t)                       # registry day: the sun climbs and cools
    k2 = ss(8.60, 11.60, t)                      # and sinks again, raking long shadows for the face-off
    k3 = ss(15.6, 18.6, t)
    rot = lerp(lerp(lerp(233.0, 288.0, k1), 246.0, k2), 214.0, k3)
    el = lerp(lerp(lerp(11.0, 29.0, k1), 13.0, k2), 17.5, k3)
    return rot, el
def sun_col(t):
    k1 = ss(3.40, 5.60, t); k2 = ss(8.60, 11.60, t)
    warm = (1.0, 0.62, 0.32); cold = (0.96, 0.88, 0.80)
    c = [lerp(lerp(warm[i], cold[i], k1), warm[i], k2) for i in range(3)]
    return c, lerp(lerp(6.5, 4.6, k1), 7.2, k2)

# ---------------------------------------------------------------- animation
def state(t):
    rot, el = sun_at(t); set_sun(rot % 360, el)
    c, e = sun_col(t); SUN.data.color = c; SUN.data.energy = e
    SUN.data.angle = math.radians(lerp(2.2, 1.1, ss(3.4, 5.6, t)))
    SCN.view_settings.exposure = -0.72 + 0.14 * ss(8.6, 11.6, t)
    # the real boundary: ignites corner by corner 0.30-1.35, holds, then only the north half stays lit
    for i, o in enumerate(EDGE):
        k = sm5(0.30 + i * 0.26, 1.05 + i * 0.26, t)
        o.scale = (max(k, 1e-3), 1, 1); o.hide_render = k < 0.004
    GLD_S.default_value = lerp(1.25, 0.95, ss(3.4, 5.6, t)) * (1 - 0.55 * ss(21.6, 22.3, t)) \
        + 2.6 * ss(21.55, 21.95, t) * (1 - ss(22.1, 22.9, t))
    # the ghost: a second identical plot, offset. Ignites 5.6-7.4, flickers, burns away 21.6-22.4
    gk = sm5(5.60, 7.40, t) * (1 - sm5(21.60, 22.40, t))
    fl = 1.0 + 0.16 * math.sin(t * 13.3) * ss(5.6, 7.4, t) * (1 - ss(20.0, 21.6, t))
    for i, o in enumerate(GHO):
        kk = gk * sm5(5.60 + i * 0.22, 6.70 + i * 0.22, t) if t < 21.6 else gk
        o.scale = (max(kk, 1e-3), 1, 1); o.hide_render = kk < 0.004
    GHO_S.default_value = 0.62 * fl
    GSLAB.hide_render = True
    GSLAB.location = (1.9, (PY0 + PY1) / 2 + 1.6, lerp(0.22, GZ, sm5(5.60, 7.40, t)))
    GSLAB.scale = (1, 1, max(1 - sm5(21.60, 22.40, t), 1e-3))
    GSL_A.default_value = 0.34 * gk * (1 if t < 21.6 else 1.0)
    NAME2.hide_render = t < 6.1 or gk < 0.02
    NAME2.location = (1.9, SPLIT + 1.6, GSLAB.location[2] + 0.17)
    NAME2.scale = (1, 1, max(sm5(6.1, 7.0, t) * (1 - sm5(21.7, 22.3, t)), 1e-3))
    # the red split line draws across on "two buyers face off", then burns hot under the seal
    rk = sm5(13.60, 15.10, t)
    RLINE.scale = (max(rk, 1e-3), 1, 1); RLINE.hide_render = rk < 0.004
    RL_S.default_value = 1.5 * rk * (1 - 0.4 * ss(21.6, 22.4, t))
    # the money
    gr = sm5(0.45, 1.25, t)                                      # the price rises out of the plot
    SLAB.hide_render = gr < 0.02 or t > 8.8
    SLAB.scale = (1, 1, max(gr * (1 - 0.2 * sm5(1.90, 2.45, t)), 1e-3))
    SLAB.location = (0.0, SPLIT, 0.0)
    a = sm5(1.95, 3.30, t)
    ADV.hide_render = t < 1.90 or t > 8.8
    ADV.location = (lerp(0.0, TKN[0], a), lerp(SPLIT, TKN[1] + 2.1, a),
                    lerp(2.08, 0.0, a) + 1.5 * math.sin(math.pi * a))
    ADV.rotation_euler = (0, 0, math.radians(26 * math.sin(math.pi * a)))
    for o, i, j in CASH:
        t0 = 8.95 + i * 0.55 + j * 0.085
        kc = sm5(t0, t0 + 0.65, t) * (1 - sm5(12.9, 13.6, t))
        o.scale = (1, 1, max(kc, 1e-3)); o.hide_render = kc < 0.01
    # the plot card is handed over twice: once openly, once in the dark
    def card(o, t0, t1, dst, hide_after):
        k = sm5(t0, t1, t)
        o.hide_render = t < t0 - 0.05 or (hide_after is not None and t > hide_after)
        o.location = (lerp(0.0, dst[0], k), lerp(SPLIT - 2.2, dst[1], k), 0.08 + 0.55 * math.sin(math.pi * k))
        o.rotation_euler = (0, 0, math.radians(14 * math.sin(math.pi * k)))
    card(CARD, 1.95, 3.30, (TKN[0], TKN[1] - 1.5), 13.4)
    card(CARD2, 11.00, 12.75, (TKF[0], TKF[1] - 1.5), 13.4)
    # the coins: the near buyer lands on 'advance', the far one on the second sale
    for o, r, t0 in ((COINN, RINGN, 1.95), (COINF, RINGF, 11.05)):
        k = sm5(t0, t0 + 0.95, t); z = lerp(5.5, 1.02, k) if k < 1 else 1.02
        o.location = (o.location[0], o.location[1], z); r.location = (r.location[0], r.location[1], z)
        o.hide_render = r.hide_render = k < 0.02
    # the papers
    ak = sm5(15.95, 16.80, t)
    AGR.hide_render = ak < 0.02
    lo = sm5(19.90, 21.30, t)
    AGR.location = (lerp(TKN[0], TKN[0] - 2.1, lo), TKN[1], lerp(2.35, 2.95, ak) - 3.2 * lo)
    AGR.rotation_euler = (math.radians(3.5 * math.sin(t * 0.7)), math.radians(2.5 * math.sin(t * 0.5)), math.radians(5 * math.sin(t * 0.33)))
    dk = sm5(17.85, 18.70, t)
    DEED.hide_render = dk < 0.02
    SEALR.hide_render = True
    SEAL.hide_render = t < 20.95 or t > 23.6
    SEAL.scale = (0.62, 0.62, 0.62)
    wn = sm5(19.70, 21.40, t)
    DEED.location = (lerp(TKF[0], 0.0, wn), TKF[1], lerp(2.30, 2.90, dk) + 1.15 * sm5(20.9, 22.3, t))
    DEED.rotation_euler = (math.radians(2 * math.sin(t * 0.6)), math.radians(1.6 * math.sin(t * 0.44)), math.radians(3 * math.sin(t * 0.29)))
    for o, dy in ((SEAL, -0.09), (SEALR, -0.07)):
        o.location = (DEED.location[0] + 0.66, TKF[1] + dy, DEED.location[2] + 1.00)
    SEAL_S.default_value = 0.8 + 13.0 * ss(21.30, 21.85, t) * (1 - 0.72 * ss(22.1, 23.0, t))
    # the gold fills the winning half as the ghost dies
    snk = ss(21.75, 22.55, t)
    for i, o in enumerate(SNAP):
        kk = sm5(21.75 + i * 0.12, 22.35 + i * 0.12, t)
        o.scale = (max(kk, 1e-3), 1, 1); o.hide_render = kk < 0.01
    SNAP_S.default_value = 1.5 * snk
POINTS = {"cN": (TKN[0], TKN[1], 3.2), "cF": (TKF[0], TKF[1], 3.2), "slab": (0.0, SPLIT, 0.2),
          "adv": (TKN[0], TKN[1] + 1.35, 0.2), "c1": (-2.0, 56.0, 0.3), "c2": (2.0, 56.0, 0.6),
          "g": (PX + 1.9 - 3.0, PY1 + 1.6, 0.1), "pN": (TKN[0], TKN[1], 4.6), "pF": (TKF[0], TKF[1], 4.6),
          "mid": (0.0, SPLIT, 0.1), "n0": (-PX, SPLIT, 0.1), "n1": (PX, SPLIT, 0.1)}

ANIM = PROPS5 + [CAM, TGT]
def keyframe_all(fs):
    bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'
    for f in range(min(fs) - 1, max(fs) + 2):
        t = f / FPS
        loc, tgt, lens = camera_at(t)
        CAM.location = loc; TGT.location = tgt; cd.lens = lens
        state(t)
        for o in ANIM:
            o.keyframe_insert("location", frame=f); o.keyframe_insert("scale", frame=f)
            o.keyframe_insert("rotation_euler", frame=f)
        cd.keyframe_insert("lens", frame=f)
    for idb in ANIM + [cd]:
        ad = idb.animation_data
        if ad and ad.action:
            for fc in getattr(ad.action, "fcurves", []):
                for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'

SCN.cycles.samples = SPP; SCN.cycles.use_adaptive_sampling = True; SCN.cycles.adaptive_threshold = 0.025
SCN.cycles.use_denoising = True
SCN.cycles.max_bounces = 4; SCN.cycles.diffuse_bounces = 2; SCN.cycles.glossy_bounces = 2; SCN.cycles.transmission_bounces = 6
SCN.cycles.transparent_max_bounces = 6; SCN.cycles.seed = 11
SCN.render.use_persistent_data = True
SCN.render.resolution_x = int(1080 * SCALE); SCN.render.resolution_y = int(1920 * SCALE)
SCN.render.image_settings.file_format = 'PNG'; SCN.render.image_settings.color_depth = '8'
SCN.view_settings.view_transform = 'AgX'
for lk in ('AgX - Punchy', 'Punchy'):
    try: SCN.view_settings.look = lk; break
    except Exception: pass
SCN.render.use_motion_blur = True; SCN.render.motion_blur_shutter = 0.5

import time
T0 = time.time(); os.makedirs(OUT, exist_ok=True)
FS = frames(SPEC)
keyframe_all(FS)
if os.environ.get("CAMDUMP"):
    import numpy as np
    MS = {}
    for f in FS:
        SCN.frame_set(f); state(f / FPS); bpy.context.view_layer.update()
        P = CAM.calc_matrix_camera(bpy.context.evaluated_depsgraph_get(), x=1080, y=1920)
        MS[f] = np.array(P @ CAM.matrix_world.inverted())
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
