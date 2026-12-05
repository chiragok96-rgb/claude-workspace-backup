# Sevayat (Puri Jagannath temple servitor), built with MPFB2 under Blender 5.0.1 bpy.
# Body/skin/eyes/teeth/hair come from MPFB CC0 assets; the dhoti, gamuchha, sacred thread,
# tulsi kanthi and chandan tilak are built here in code and projected onto the posed body.
#   /home/user/bpyenv/bin/python -I scripts/sevayat.py <out_dir> <samples> <width> <views>
# views: front,q34,side,back,upper,face   (comma separated)
import bpy, bmesh, sys, os, math, addon_utils
from mathutils import Vector, Matrix

argv = sys.argv[1:]
OUT     = os.path.abspath(argv[0]) if argv else "/home/user/sevayat/renders/test"
SAMPLES = int(argv[1]) if len(argv) > 1 else 24
RESW    = int(argv[2]) if len(argv) > 2 else 540
VIEWS   = argv[3].split(",") if len(argv) > 3 else ["front", "q34", "side", "back", "upper", "face"]
HERE    = os.path.dirname(os.path.abspath(__file__))
TEX     = os.path.join(os.path.dirname(HERE), "tex")
os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, HERE)            # doc_pose.py is vendored next to this script
import doc_pose as D

bpy.ops.wm.read_factory_settings(use_empty=True)
addon_utils.enable("bl_ext.user_default.mpfb", default_set=True)
from bl_ext.user_default.mpfb.services.humanservice import HumanService
from bl_ext.user_default.mpfb.services.faceservice import FaceService
scene = bpy.context.scene
PI = math.pi

# ---------------------------------------------------------------- 1. the man
T = lambda n, v: {"target": n, "value": v}
info = HumanService._create_default_human_info_dict()
# a mature Odia man of about 48: not gaunt, a little soft at the middle, average height
info["phenotype"].update({"gender": 1.0, "age": 0.74, "muscle": 0.46, "weight": 0.57,
                          "height": 0.40, "proportions": 0.55,
                          # colour comes from the skin map, NOT from the race sliders:
                          # MPFB's "asian" axis is an East-Asian face shape and reads wrong here
                          "race": {"caucasian": 0.62, "african": 0.28, "asian": 0.10}})
info["targets"] = [
    T("head-oval", 0.25), T("head-age-incr", 0.30), T("forehead-trans-forward", 0.12),
    T("nose-scale-horiz-incr", 0.34), T("nose-flaring-incr", 0.30), T("nose-point-width-incr", 0.26),
    T("nose-curve-convex", 0.14), T("nose-base-down", 0.12),
    T("l-cheek-bones-incr", 0.26), T("r-cheek-bones-incr", 0.26),
    T("l-cheek-volume-decr", 0.18), T("r-cheek-volume-decr", 0.18),
    T("l-eye-bag-incr", 0.32), T("r-eye-bag-incr", 0.32),
    T("l-eye-scale-incr", 0.12), T("r-eye-scale-incr", 0.12),
    T("chin-width-incr", 0.18), T("chin-prominent-decr", 0.10),
    T("mouth-scale-horiz-incr", 0.14), T("mouth-lowerlip-volume-incr", 0.20),
    T("mouth-laugh-lines-out", 0.35),
]
info["rig"] = "default"
info["eyes"] = "high-poly/high-poly.mhclo"
info["eyebrows"] = "eyebrow007/eyebrow007.mhclo"
info["eyelashes"] = "eyelashes01/eyelashes01.mhclo"
info["teeth"] = "teeth_base/teeth_base.mhclo"
info["tongue"] = "tongue01/tongue01.mhclo"
info["hair"] = "short01/short01.mhclo"
info["clothes"] = []                                  # bare chest: the dhoti is built below
info["skin_mhmat"] = "middleage_caucasian_male/middleage_caucasian_male.mhmat"
info["skin_material_type"] = "ENHANCED_SSS"
st = HumanService.get_default_deserialization_settings(); st["scale"] = 0.1
before = set(bpy.data.objects)
body = HumanService.deserialize_from_dict(info, st)
new  = [o for o in bpy.data.objects if o not in before]
arm  = next(o for o in new if o.type == "ARMATURE")
arm.name = "Sevayat_rig"; body.name = "Sevayat_body"
hair = next((o for o in new if "short01" in o.name), None)

# ---------------------------------------------------------------- 2. skin: Odia brown, matte
skin_img = bpy.data.images.load(os.path.join(TEX, "skin_odia_diffuse.png"), check_existing=True)
def walk(nt, fn):
    for n in nt.nodes:
        fn(n)
        if n.type == "GROUP" and n.node_tree: walk(n.node_tree, fn)
def swap_skin(n):
    if n.type == "TEX_IMAGE" and n.image and "diffuse" in os.path.basename(n.image.filepath).lower():
        n.image = skin_img; print("SKIN TEX ->", skin_img.name)
def matte(n):
    if n.type == "BSDF_PRINCIPLED":
        n.inputs["Roughness"].default_value = max(n.inputs["Roughness"].default_value, 0.52)
        n.inputs["Coat Weight"].default_value = 0.0
for sl in body.material_slots:
    if sl.material and sl.material.node_tree:
        walk(sl.material.node_tree, swap_skin); walk(sl.material.node_tree, matte)

def darken(m, f=(0.16, 0.13, 0.12)):
    """multiply a material's Base Color by f, whether it is textured or flat"""
    if not m or not m.node_tree: return
    nt = m.node_tree
    for n in list(nt.nodes):
        if n.type != "BSDF_PRINCIPLED": continue
        inp = n.inputs["Base Color"]
        if inp.is_linked:
            src = inp.links[0].from_socket
            mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "MULTIPLY"
            mx.inputs["Factor"].default_value = 1.0
            mx.inputs[7].default_value = (*f, 1.0)
            nt.links.new(src, mx.inputs[6]); nt.links.new(mx.outputs[2], inp)
        else:
            inp.default_value = (*f, 1.0)
        n.inputs["Roughness"].default_value = 0.72
if hair:
    for sl in hair.material_slots: darken(sl.material)
brows = next((o for o in new if "eyebrow" in o.name), None)
if brows:
    for sl in brows.material_slots: darken(sl.material, (0.20, 0.15, 0.13))

# body gets one level of subdivision so the face close-up holds up
sub = body.modifiers.new("Sub", "SUBSURF"); sub.levels = 0; sub.render_levels = 1

# ---------------------------------------------------------------- 3. pose, then feet on the floor
bpy.context.view_layer.objects.active = arm
bpy.ops.object.mode_set(mode="POSE")
P = arm.pose.bones
D.relaxed_hands(arm, twist=30)
D.pose_arms(arm, swing_L=5.0, swing_R=3.5, elbow=13.0, shoulder_drop=5.0, out=0.265, fore_out=0.250)
for sd, sx in (("L", 1), ("R", -1)):                   # feet under the hips, not the A-stance
    D.rot_world(arm, P["upperleg01." + sd], Vector((0, 1, 0)), sx * 4.5)
    D.rot_world(arm, P["foot." + sd], Vector((0, 1, 0)), -sx * 4.5)
D.rot_world(arm, P["upperleg01.R"], Vector((1, 0, 0)), -3.0)      # weight on the left leg
D.rot_world(arm, P["spine02"], Vector((0, 0, 1)), 2.0)
D.rot_world(arm, P["neck02"], Vector((1, 0, 0)), 3.0)             # chin a touch down
D.rot_world(arm, P["head"], Vector((0, 0, 1)), -2.5)
bpy.ops.object.mode_set(mode="OBJECT")
bpy.context.view_layer.update()

def evbody():
    bpy.context.view_layer.update()
    return body.evaluated_get(bpy.context.evaluated_depsgraph_get())
be = evbody()
minz = min((body.matrix_world @ v.co).z for v in be.data.vertices)
arm.location.z -= minz
bpy.context.view_layer.update()
be = evbody()
print("HEIGHT", round(max((body.matrix_world @ v.co).z for v in be.data.vertices), 3))

# ---------------------------------------------------------------- 4. surface projection helpers
def cast(p, d, dist=1.4):
    """world ray -> (world point, world normal) on the body, or None"""
    Mi = body.matrix_world.inverted()
    ok, loc, nrm, _ = be.ray_cast(Mi @ Vector(p), (Mi.to_3x3() @ Vector(d)).normalized(), distance=dist)
    if not ok: return None
    return body.matrix_world @ loc, (body.matrix_world.to_3x3() @ nrm).normalized()

def dirxy(deg):                                         # 0=+X (his left), 90=+Y (back), 270=-Y (front)
    a = math.radians(deg); return Vector((math.cos(a), math.sin(a), 0.0))

def onskin(deg, z, off=0.004, r0=0.75):
    """project inward from outside the body at this angle and height"""
    d = dirxy(deg)
    h = cast(Vector((d.x * r0, d.y * r0, z)), -d, r0 + 0.4)
    return None if h is None else h[0] + h[1] * off

def radius(deg, z, r0=0.75):
    d = dirxy(deg)
    h = cast(Vector((d.x * r0, d.y * r0, z)), -d, r0 + 0.4)
    return None if h is None else Vector((h[0].x, h[0].y, 0.0)).length

def mat(name, col, rough=0.6, sheen=0.0, spec=0.3):
    m = bpy.data.materials.new(name); b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1.0)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Specular IOR Level"].default_value = spec
    if sheen:
        b.inputs["Sheen Weight"].default_value = sheen
        b.inputs["Sheen Roughness"].default_value = 0.45
    return m

CREAM  = mat("cotton_cream", (0.685, 0.650, 0.560), 0.86, sheen=0.22, spec=0.20)
MAROON = mat("border_maroon", (0.330, 0.062, 0.050), 0.72, sheen=0.14, spec=0.22)
OCHRE  = mat("border_ochre", (0.470, 0.230, 0.055), 0.74, sheen=0.14, spec=0.22)
THREAD = mat("janeu", (0.720, 0.690, 0.615), 0.70, spec=0.25)
CHANDAN= mat("chandan", (0.840, 0.815, 0.730), 0.68, spec=0.30)
KUMKUM = mat("kumkum", (0.560, 0.120, 0.070), 0.70, spec=0.25)
TULSI  = mat("tulsi_bead", (0.185, 0.120, 0.070), 0.52, spec=0.40)

def weave(m, scale=900.0, strength=0.050, wrinkle=0.30):
    """cotton: a faint weave plus soft creases, so the cloth is not a plastic shell"""
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = scale
    nz.inputs["Detail"].default_value = 4.0; nz.inputs["Roughness"].default_value = 0.6
    wk = nt.nodes.new("ShaderNodeTexNoise"); wk.inputs["Scale"].default_value = 22.0
    wk.inputs["Detail"].default_value = 6.0; wk.inputs["Roughness"].default_value = 0.72
    wb = nt.nodes.new("ShaderNodeBump"); wb.inputs["Strength"].default_value = wrinkle
    wb.inputs["Distance"].default_value = 0.012
    nt.links.new(wk.outputs["Fac"], wb.inputs["Height"])
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = strength
    nt.links.new(nz.outputs["Fac"], bp.inputs["Height"])
    nt.links.new(wb.outputs["Normal"], bp.inputs["Normal"])
    nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
for m in (CREAM, MAROON, OCHRE): weave(m)

def mesh_obj(name, verts, faces, mats, rows=None, bandmat=0):
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.validate()
    for m in mats: me.materials.append(m)
    if rows:
        for pi, r in enumerate(rows):
            me.polygons[pi].material_index = r
    me.shade_smooth()
    ob = bpy.data.objects.new(name, me); scene.collection.objects.link(ob)
    return ob

def curve_obj(name, pts, r, m, radii=None, closed=False, flat=None):
    ctr = Vector((0, 0, 0))
    if flat:
        for q in pts: ctr += Vector(q)
        ctr /= len(pts); pts = [Vector(q) - ctr for q in pts]
    cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "3D"
    cu.bevel_depth = r; cu.bevel_resolution = 4; cu.use_fill_caps = True
    sp = cu.splines.new("POLY"); sp.points.add(len(pts) - 1)
    for i, p in enumerate(pts): sp.points[i].co = (*p, 1)
    if radii:
        for i, v in enumerate(radii): sp.points[i].radius = v
    sp.use_cyclic_u = closed
    ob = bpy.data.objects.new(name, cu); scene.collection.objects.link(ob)
    cu.materials.append(m)
    if flat: ob.location = ctr; ob.scale = flat
    return ob

ACC = []
def to_bone(ob, bone):
    bpy.context.view_layer.update()
    mw = ob.matrix_world.copy()
    ob.parent = arm; ob.parent_type = "BONE"; ob.parent_bone = bone
    bpy.context.view_layer.update(); ob.matrix_world = mw
    ACC.append(ob)

# ---------------------------------------------------------------- 4b. silhouette grids
# Raycasting the whole body puts the dhoti and the thread AROUND the hanging arms.
# So measure the silhouette from the posed vertices of named body parts only.
class Sil:
    def __init__(self, groups, nz=72, nseg=96, zlo=0.0, zhi=1.95):
        gidx = {g.index for g in body.vertex_groups if g.name in groups}
        self.nz, self.nseg, self.zlo, self.zhi = nz, nseg, zlo, zhi
        G = [[0.0] * nseg for _ in range(nz)]
        R = [[0.0] * nseg for _ in range(nz)]
        M = body.matrix_world
        for v in be.data.vertices:
            if not any(g.group in gidx and g.weight > 0.25 for g in v.groups): continue
            w = M @ v.co
            u = (w.z - zlo) / (zhi - zlo)
            if u < 0.0 or u >= 1.0: continue
            zi = int(u * nz)
            si = int((math.atan2(w.y, w.x) % (2 * PI)) / (2 * PI) * nseg) % nseg
            rr = math.hypot(w.x, w.y)
            if rr > G[zi][si]: G[zi][si] = rr
        for zi in range(nz):                                   # close gaps round the ring, then smooth
            row = G[zi]
            if max(row) <= 0.0: continue
            for i in range(nseg):
                if row[i] > 0.0: continue
                for k in range(1, nseg):
                    a, b = row[(i - k) % nseg], row[(i + k) % nseg]
                    if a > 0.0 or b > 0.0: row[i] = max(a, b); break
            R[zi] = list(row)
            G[zi] = [sum(row[(i + j) % nseg] for j in (-2, -1, 0, 1, 2)) / 5.0 for i in range(nseg)]
        full = [zi for zi in range(nz) if max(G[zi]) > 0.0]
        for zi in range(nz):
            if max(G[zi]) <= 0.0:
                j = min(full, key=lambda q: abs(q - zi)); G[zi] = list(G[j]); R[zi] = list(R[j])
        self.G = G; self.R = R
    def rawmax(self, z, deg, win=3):
        u = min(max((z - self.zlo) / (self.zhi - self.zlo), 0.0), 0.99999)
        zi = int(u * self.nz); si = int((deg % 360.0) / 360.0 * self.nseg) % self.nseg
        out = 0.0
        for dz in (-1, 0, 1):
            zz = min(max(zi + dz, 0), self.nz - 1)
            for ds in range(-win, win + 1):
                out = max(out, self.R[zz][(si + ds) % self.nseg])
        return out

    def r(self, z, deg):
        u = min(max((z - self.zlo) / (self.zhi - self.zlo), 0.0), 0.99999)
        t = u * self.nz; i0 = int(t); i1 = min(i0 + 1, self.nz - 1); f = t - i0
        s_ = (deg % 360.0) / 360.0 * self.nseg; s0 = int(s_) % self.nseg; s1 = (s0 + 1) % self.nseg; g = s_ - int(s_)
        a = self.G[i0][s0] * (1 - g) + self.G[i0][s1] * g
        b = self.G[i1][s0] * (1 - g) + self.G[i1][s1] * g
        return a * (1 - f) + b * f
    def p(self, z, deg, off=0.0):
        rr = self.r(z, deg) + off; a = math.radians(deg)
        return Vector((rr * math.cos(a), rr * math.sin(a), z))

LEGS  = Sil({"pelvis.L", "pelvis.R", "spine05", "upperleg01.L", "upperleg01.R", "upperleg02.L",
             "upperleg02.R", "lowerleg01.L", "lowerleg01.R", "lowerleg02.L", "lowerleg02.R"})
TORSO = Sil({"spine01", "spine02", "spine03", "spine04", "spine05", "breast.L", "breast.R",
             "pelvis.L", "pelvis.R", "clavicle.L", "clavicle.R", "neck01", "neck02", "neck03"})

# ---------------------------------------------------------------- 5. the dhoti, draped by simulation
# Hand-shaped folds kept reading as a bucket, so the wrap is a pinned cloth tube dropped on the legs.
HIPZ = (arm.matrix_world @ P["spine05"].head).z
Z_W  = HIPZ + 0.050                                      # the roll sits just above the hip bone
Z_H  = 0.285                                             # hem at mid-shin
NSEG = 64
FRONT = 270.0

coll = body.modifiers.new("Coll", "COLLISION")
body.collision.thickness_outer = 0.007
body.collision.thickness_inner = 0.02
body.collision.damping = 0.9

base = [LEGS.r(Z_W - 0.02, 360.0 * i / NSEG) for i in range(NSEG)]
print("DHOTI waist z", round(Z_W, 3), "half-width", round(max(base), 3),
      "half-depth", round(base[NSEG // 4], 3))

NR = 34
bm = bmesh.new()
grid = []
for ri in range(NR):
    u = ri / (NR - 1)
    z = Z_W + (Z_H - Z_W) * u
    row = []
    for si in range(NSEG):
        deg = 360.0 * si / NSEG
        th = math.radians(deg)
        zf = z - 0.030 * math.cos(math.radians(deg - FRONT)) * (1.0 - u)
        mean = base[si] * (1.0 - 0.185 * u) + 0.015
        r = mean + 0.021 * (0.40 + 0.60 * u) * (0.5 + 0.5 * math.sin(9 * th + 1.1))  # pleats
        row.append(bm.verts.new((r * math.cos(th), r * math.sin(th), zf)))
    grid.append(row)
for ri in range(NR - 1):
    for si in range(NSEG):
        sj = (si + 1) % NSEG
        bm.faces.new((grid[ri][si], grid[ri][sj], grid[ri + 1][sj], grid[ri + 1][si]))
dme = bpy.data.meshes.new("Sevayat_dhoti"); bm.to_mesh(dme); bm.free()
dme.materials.append(CREAM); dme.materials.append(MAROON)
dhoti = bpy.data.objects.new("Sevayat_dhoti", dme); scene.collection.objects.link(dhoti)
vg = dhoti.vertex_groups.new(name="pin")
vg.add([i for i in range(2 * NSEG)], 1.0, "REPLACE")

cmd = dhoti.modifiers.new("Cloth", "CLOTH"); cd_ = cmd.settings
cd_.quality = 8; cd_.mass = 0.30
cd_.tension_stiffness = 14; cd_.compression_stiffness = 11; cd_.shear_stiffness = 4
cd_.bending_stiffness = 0.28
cd_.tension_damping = 8; cd_.compression_damping = 8; cd_.shear_damping = 6; cd_.bending_damping = 0.5
cd_.air_damping = 1.6
cd_.use_pressure = False
cd_.vertex_group_mass = "pin"
cmd.collision_settings.use_self_collision = True
cmd.collision_settings.self_distance_min = 0.005
cmd.collision_settings.distance_min = 0.007
cmd.collision_settings.collision_quality = 6
scene.frame_start = 1; scene.frame_end = 150
for f in range(1, 151): scene.frame_set(f)
print("DHOTI cloth settled at frame", scene.frame_current)
dg = bpy.context.evaluated_depsgraph_get()
baked = bpy.data.meshes.new_from_object(dhoti.evaluated_get(dg))
dhoti.modifiers.remove(cmd)
dhoti.data = baked
dhoti.data.materials.clear(); dhoti.data.materials.append(CREAM); dhoti.data.materials.append(MAROON)
for pi, pl in enumerate(dhoti.data.polygons):          # the cloth keeps its build order
    if pi >= (NR - 3) * NSEG: pl.material_index = 1
dhoti.data.shade_smooth()
sd = dhoti.modifiers.new("Thick", "SOLIDIFY"); sd.thickness = 0.0040; sd.offset = 0.0
scene.frame_set(1)
to_bone(dhoti, "spine05")

# the rolled waist, a tube of cloth round the hips that hides the pinned edge
bm = bmesh.new()
RINGS, CROSS = NSEG, 14
rv = []
for si in range(RINGS):
    deg = 360.0 * si / RINGS; th = math.radians(deg)
    cr = base[si] + 0.018
    cz = Z_W - 0.030 * math.cos(math.radians(deg - FRONT))
    nrm = Vector((math.cos(th), math.sin(th), 0.0))
    row = []
    for ci in range(CROSS):
        a_ = 2 * PI * ci / CROSS
        rr = 0.0135 * (1.0 + 0.14 * math.sin(3 * th + 1.0))
        row.append(bm.verts.new(Vector((cr * math.cos(th), cr * math.sin(th), cz))
                                + nrm * (rr * math.cos(a_)) + Vector((0, 0, rr * math.sin(a_)))))
    rv.append(row)
for si in range(RINGS):
    sj = (si + 1) % RINGS
    for ci in range(CROSS):
        cj = (ci + 1) % CROSS
        bm.faces.new((rv[si][ci], rv[si][cj], rv[sj][cj], rv[sj][ci]))
rme = bpy.data.meshes.new("Sevayat_waistroll"); bm.to_mesh(rme); bm.free(); rme.shade_smooth()
rme.materials.append(CREAM)
roll = bpy.data.objects.new("Sevayat_waistroll", rme); scene.collection.objects.link(roll)
to_bone(roll, "spine05")

# ---------------------------------------------------------------- 6. uttariya sash over the left shoulder
SHZ = (arm.matrix_world @ P["clavicle.L"].head).z
sh = cast(Vector((0.155, 0.0, SHZ + 0.35)), (0, 0, -1), 0.6) or cast(Vector((0.125, 0.0, SHZ + 0.35)), (0, 0, -1), 0.6)
S = sh[0] + sh[1] * 0.013
print("SHOULDER", tuple(round(v, 3) for v in S))

def surf_band(name, path, halfw, m, sil, off=0.015, closed=True):
    """a cloth band that follows the body surface instead of hanging in the air"""
    n = len(path); V, F = [], []
    for i, (deg, z) in enumerate(path):
        p0 = path[(i - 1) % n] if closed else path[max(i - 1, 0)]
        p1 = path[(i + 1) % n] if closed else path[min(i + 1, n - 1)]
        r = max(sil.r(z, deg), 1e-3)
        ddeg = ((p1[0] - p0[0] + 540.0) % 360.0) - 180.0
        tx = math.radians(ddeg) * r; ty = p1[1] - p0[1]
        L = math.hypot(tx, ty) or 1.0
        px, py = -ty / L, tx / L                       # perpendicular, measured along the surface
        dd = math.degrees(px * halfw / r); dz = py * halfw
        o = off + 0.0035 * math.sin(i * 0.8)           # a little rumple
        V.append(sil.p(z - dz, deg - dd, o)); V.append(sil.p(z + dz, deg + dd, o))
    rng = range(n) if closed else range(n - 1)
    for i in rng:
        a0 = 2 * i; a1 = 2 * ((i + 1) % n)
        F.append((a0, a0 + 1, a1 + 1, a1))
    ob = mesh_obj(name, V, F, [m])
    md = ob.modifiers.new("Thick", "SOLIDIFY"); md.thickness = 0.0034; md.offset = 0.0
    sb = ob.modifiers.new("Sub", "SUBSURF"); sb.levels = 0; sb.render_levels = 1
    return ob

# a real cloth drape: a rectangle dropped onto the shoulder and simulated against the body
bm = bmesh.new()
NU, NV = 15, 56                                      # 0.15 m wide, 1.00 m long
gv = []
for j in range(NV):
    row = []
    for i in range(NU):
        row.append(bm.verts.new((S.x - 0.088 + 0.150 * i / (NU - 1),
                                 -0.48 + 1.00 * j / (NV - 1),
                                 S.z + 0.045 + 0.004 * math.sin(i * 1.3 + j * 0.7))))
    gv.append(row)
bm.verts.ensure_lookup_table()
for j in range(NV - 1):
    for i in range(NU - 1):
        bm.faces.new((gv[j][i], gv[j][i + 1], gv[j + 1][i + 1], gv[j + 1][i]))
gme = bpy.data.meshes.new("Sevayat_gamuchha"); bm.to_mesh(gme); bm.free(); gme.shade_smooth()
gme.materials.append(CREAM)
gam = bpy.data.objects.new("Sevayat_gamuchha", gme); scene.collection.objects.link(gam)
gpin = gam.vertex_groups.new(name="pin")                 # the row resting on the shoulder is held
jmid = NV // 2
gpin.add([j * NU + i for j in (jmid - 1, jmid) for i in range(2, NU - 5)], 1.0, "REPLACE")
cm = gam.modifiers.new("Cloth", "CLOTH")
cs = cm.settings
cs.quality = 7; cs.mass = 0.22
cs.tension_stiffness = 12; cs.compression_stiffness = 12; cs.shear_stiffness = 6
cs.bending_stiffness = 0.30
cs.tension_damping = 6; cs.compression_damping = 6; cs.shear_damping = 6; cs.bending_damping = 0.4
cs.air_damping = 1.4
cs.vertex_group_mass = "pin"
cm.collision_settings.use_self_collision = True
cm.collision_settings.self_distance_min = 0.004
cm.collision_settings.distance_min = 0.006
cm.collision_settings.collision_quality = 5
scene.frame_start = 1; scene.frame_end = 110
for f in range(1, 111):
    scene.frame_set(f)
print("CLOTH simulated to frame", scene.frame_current)
dg = bpy.context.evaluated_depsgraph_get()
baked = bpy.data.meshes.new_from_object(gam.evaluated_get(dg))
gam.modifiers.remove(cm)
gam.data = baked; gam.data.shade_smooth()
gam.data.materials.clear(); gam.data.materials.append(CREAM)
sd2 = gam.modifiers.new("Thick", "SOLIDIFY"); sd2.thickness = 0.0030; sd2.offset = 0.0
body.modifiers.remove(coll)
scene.frame_set(1)
to_bone(gam, "spine01")

# ---------------------------------------------------------------- 7. sacred thread, left shoulder -> right hip
path = []
for i in range(120):
    t = i / 120.0
    if t < 0.42:                                          # across the chest
        k = t / 0.42; deg = 322.0 - 116.0 * k; z = (S.z - 0.025) + (Z_W + 0.000 - (S.z - 0.025)) * k
        z -= 0.020 * math.sin(PI * k)                     # the strand sags a little on the chest
    else:                                                 # round the back and up again
        k = (t - 0.42) / 0.58; deg = 206.0 - 248.0 * k; z = (Z_W + 0.000) + ((S.z - 0.025) - (Z_W + 0.000)) * k
    path.append([deg, z])
for _ in range(6):                                        # round off the corner at the hip
    path = [[sum(path[(i + j) % 120][0] + (360.0 if path[(i + j) % 120][0] - path[i][0] < -180 else
                 (-360.0 if path[(i + j) % 120][0] - path[i][0] > 180 else 0.0)) for j in (-2, -1, 0, 1, 2)) / 5.0,
             sum(path[(i + j) % 120][1] for j in (-2, -1, 0, 1, 2)) / 5.0] for i in range(120)]
TP = [TORSO.p(z, deg, 0.0045) for deg, z in path]
TR = [1.0 + 0.20 * math.sin(i * 0.7) for i in range(120)]
to_bone(curve_obj("Sevayat_janeu", TP, 0.0019, THREAD, TR, closed=True), "spine02")

# ---------------------------------------------------------------- 8. tulsi kanthi round the neck
NZ = (arm.matrix_world @ P["neck01"].head).z + 0.030
BP, BR = [], []
for i in range(96):
    deg = 360.0 * i / 96
    dd = abs(((deg - FRONT + 180) % 360) - 180)
    BP.append(TORSO.p(NZ - 0.030 * math.cos(math.radians(dd) * 0.9) ** 2, deg, 0.007))
    BR.append(1.0 if i % 2 == 0 else 0.52)
to_bone(curve_obj("Sevayat_kanthi", BP, 0.0046, TULSI, BR, closed=True), "neck01")

# ---------------------------------------------------------------- 9. chandan tilak on the forehead
eL = arm.matrix_world @ P["eye.L"].head
eR = arm.matrix_world @ P["eye.R"].head
BROW = (eL.z + eR.z) * 0.5 - 0.006
CXM = (eL.x + eR.x) * 0.5
EY = (eL.y + eR.y) * 0.5
def fore(x, z, off=0.0016):
    h = cast(Vector((CXM + x, EY - 0.30, z)), (0, 1, 0), 0.55)
    return None if h is None else h[0] + h[1] * off
U = []
for i in range(9):                                        # down the left arm of the U
    U.append(fore(0.0160, BROW + 0.050 - 0.045 * i / 8))
for i in range(1, 8):                                     # the base, dipping onto the bridge of the nose
    k = i / 8.0; x = 0.0160 - 0.0320 * k
    U.append(fore(x, BROW + 0.005 - 0.012 * math.sin(PI * k)))
for i in range(9):                                        # up the right arm
    U.append(fore(-0.0160, BROW + 0.005 + 0.045 * i / 8))
U = [q for q in U if q]
if len(U) > 10: to_bone(curve_obj("Sevayat_tilak", U, 0.0036, CHANDAN, flat=(1.0, 0.34, 1.0)), "head")
C = [q for q in (fore(0.0, BROW - 0.003 + 0.045 * i / 6) for i in range(7)) if q]
if len(C) > 4: to_bone(curve_obj("Sevayat_tilak_centre", C, 0.0026, KUMKUM, flat=(1.0, 0.30, 1.0)), "head")
print("ACCESSORIES", [o.name for o in ACC])

# ---------------------------------------------------------------- 10. studio: warm stone cyclorama
bgm = mat("Backdrop", (0.195, 0.173, 0.150), 0.95, spec=0.08)
prof = [(0.0, 0.0), (1.4, 0.0), (2.4, 0.0), (3.1, 0.0)]
for i in range(1, 15):                                  # a quarter-round fillet up to the wall
    a_ = PI / 2 * i / 14; prof.append((3.1 + 1.7 * math.sin(a_), 1.7 - 1.7 * math.cos(a_)))
for i in range(1, 7): prof.append((4.8, 1.7 + i * 1.2))
NB = 72
bm = bmesh.new()
rowv = []
for (rr, zz) in prof:
    if rr < 1e-6:
        rowv.append([bm.verts.new((0.0, 0.0, zz))] * NB); continue
    rowv.append([bm.verts.new((rr * math.cos(2 * PI * i / NB), rr * math.sin(2 * PI * i / NB), zz))
                 for i in range(NB)])
for r0, r1 in zip(rowv, rowv[1:]):
    for i in range(NB):
        j = (i + 1) % NB
        vs = [r0[i], r0[j], r1[j], r1[i]]
        if len({v.index if v.index >= 0 else id(v) for v in vs}) < 3: continue
        try: bm.faces.new(vs)
        except ValueError: pass
me = bpy.data.meshes.new("Backdrop"); bm.to_mesh(me); bm.free(); me.shade_smooth()
me.materials.append(bgm)
bd = bpy.data.objects.new("Backdrop", me); scene.collection.objects.link(bd)

def area(name, loc, size, energy, color=(1, 1, 1), aim=Vector((0, 0, 1.05))):
    l = bpy.data.lights.new(name, "AREA"); l.size = size; l.energy = energy; l.color = color
    o = bpy.data.objects.new(name, l); scene.collection.objects.link(o); o.location = loc
    o.rotation_euler = (aim - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    return o
area("Key",  (-1.75, -2.30, 2.55), 1.9, 195, (1.00, 0.885, 0.760))   # temple lamp, his right
area("Fill", ( 2.30, -1.95, 1.35), 2.8,  52, (0.820, 0.900, 1.000))
area("RimR", ( 1.35,  1.90, 2.35), 1.1, 105, (1.00, 0.950, 0.880))
area("RimL", (-1.35,  1.80, 2.10), 1.1,  70, (0.900, 0.950, 1.000))
area("Bnc",  ( 0.00, -1.60, 0.25), 2.4,  26, (1.00, 0.900, 0.800), aim=Vector((0, 0, 0.8)))
area("BgF",  ( 0.00, -0.20, 3.20), 5.0,  95, (1.00, 0.945, 0.880), aim=Vector((0, 2.6, 1.2)))
area("Flr",  ( 0.00,  0.00, 3.40), 7.0, 110, (1.00, 0.930, 0.860), aim=Vector((0, 0, 0)))
w = bpy.data.worlds.new("W"); scene.world = w
w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.150, 0.130, 0.115, 1)
w.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.42

cam_d = bpy.data.cameras.new("Cam"); cam = bpy.data.objects.new("Cam", cam_d)
scene.collection.objects.link(cam); scene.camera = cam

r = scene.render; r.engine = "CYCLES"
scene.cycles.samples = SAMPLES; scene.cycles.use_denoising = True
scene.cycles.use_adaptive_sampling = True; scene.cycles.adaptive_threshold = 0.012
scene.cycles.max_bounces = 8; scene.cycles.transmission_bounces = 6
scene.view_settings.view_transform = "AgX"
scene.view_settings.look = "AgX - Medium High Contrast"
scene.view_settings.exposure = -0.25
r.image_settings.file_format = "PNG"
bpy.ops.wm.save_as_mainfile(filepath="/home/user/sevayat/renders/sevayat.blend")

# ---------------------------------------------------------------- 11. turnaround views
bpy.context.view_layer.update()
be2 = body.evaluated_get(bpy.context.evaluated_depsgraph_get())
TOP = max((body.matrix_world @ v.co).z for v in be2.data.vertices)
HEAD = arm.matrix_world @ P["head"].head
EYEZ = (arm.matrix_world @ P["eye.L"].head).z

def shoot(name, yaw, lens, dist, camz, tgt, rx, ry, dof=None):
    a = math.radians(yaw)
    cam_d.lens = lens
    cam.location = Vector((math.sin(a) * dist, -math.cos(a) * dist, camz))
    cam.rotation_euler = (Vector(tgt) - cam.location).to_track_quat("-Z", "Y").to_euler()
    cam_d.dof.use_dof = dof is not None
    if dof is not None:
        cam_d.dof.focus_distance = (Vector(tgt) - cam.location).length
        cam_d.dof.aperture_fstop = dof
    r.resolution_x = rx; r.resolution_y = ry
    r.filepath = os.path.join(OUT, name + ".png")
    bpy.ops.render.render(write_still=True)
    print("RENDERED", name, flush=True)

H9 = int(RESW * 16 / 9) // 2 * 2
FULL = dict(lens=52, dist=3.55, camz=TOP * 0.56, tgt=(0, 0, TOP * 0.50), rx=RESW, ry=H9)
for v in VIEWS:
    if   v == "front": shoot("front", 0,   **FULL)
    elif v == "q34":   shoot("q34",  -34,  **FULL)
    elif v == "side":  shoot("side", -90,  **FULL)
    elif v == "back":  shoot("back",  180, **FULL)
    elif v == "upper":
        shoot("upper", -28, lens=70, dist=1.75, camz=EYEZ - 0.10,
              tgt=(0, 0, EYEZ - 0.22), rx=RESW, ry=int(RESW * 1.25) // 2 * 2, dof=4.0)
    elif v == "face":
        tz = EYEZ - 0.012
        a = math.radians(-12); d = 1.05
        cam_d.lens = 90
        cam.location = Vector((math.sin(a) * d + HEAD.x, -math.cos(a) * d, tz + 0.02))
        tgt = Vector((HEAD.x * 0.6, 0.02, tz))
        cam.rotation_euler = (tgt - cam.location).to_track_quat("-Z", "Y").to_euler()
        cam_d.dof.use_dof = True
        cam_d.dof.focus_distance = (tgt - cam.location).length
        cam_d.dof.aperture_fstop = 2.8
        r.resolution_x = RESW; r.resolution_y = RESW
        r.filepath = os.path.join(OUT, "face.png")
        bpy.ops.render.render(write_still=True); print("RENDERED face", flush=True)
print("DONE")
