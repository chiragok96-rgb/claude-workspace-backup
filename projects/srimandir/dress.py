# Clothing and hair for the posed base mesh. The dhoti is simulated, not modelled: a cylinder of cloth
# is pinned at the waist and dropped onto the already-posed body, so it drapes over the actual legs.
import bpy, math
from mathutils import Vector


def _ring(cx, cy, z, rx, ry, n, wob=0.0, ph=0.0):
    return [(cx + rx * (1 + wob * math.cos(7 * 2 * math.pi * i / n + ph)) * math.cos(2 * math.pi * i / n),
             cy + ry * (1 + wob * math.cos(7 * 2 * math.pi * i / n + ph)) * math.sin(2 * math.pi * i / n),
             z) for i in range(n)]


def _loft(rings):
    n = len(rings[0]); V = []; F = []
    for r in rings:
        V += list(r)
    for s in range(len(rings) - 1):
        for i in range(n):
            a = s * n + i; b = s * n + (i + 1) % n
            F.append((a, b, b + n, a + n))
    return V, F


def _mk(name, V, F, mat, coll):
    me = bpy.data.meshes.new(name); me.from_pydata(V, [], F); me.validate(); me.update()
    ob = bpy.data.objects.new(name, me); coll.objects.link(ob)
    if mat: ob.data.materials.append(mat)
    for p in me.polygons: p.use_smooth = True
    return ob


def dhoti(coll, body, J, mats, h=1.70, settle=110, seed=0):
    """A cloth cylinder pinned at the waist and dropped onto the posed body."""
    pel = Vector(J['pelvis']); lk = Vector(J['l-knee']); rk = Vector(J['r-knee'])
    cx, cy = pel.x, pel.y
    top = pel.z + h * .055
    bot = min(lk.z, rk.z) - h * .055            # just below the knee
    N = 40; rows = 16
    rings = []
    for k in range(rows + 1):
        t = k / rows
        z = top - (top - bot) * t
        r = h * (.098 + .052 * t)               # flares toward the hem
        rings.append(_ring(cx, cy, z, r, r * .88, N, .012, seed * 1.7))
    V, F = _loft(rings)
    cl = _mk('dhoti', V, F, mats['cloth2'], coll)

    if mats.get('border') is not None:          # woven hem band
        cl.data.materials.append(mats['border'])
        zs = [v.co.z for v in cl.data.vertices]
        band = min(zs) + (max(zs) - min(zs)) * .13
        for p in cl.data.polygons:
            if sum(cl.data.vertices[i].co.z for i in p.vertices) / len(p.vertices) < band:
                p.material_index = 1

    vg = cl.vertex_groups.new(name='pin')       # the waistband holds it up
    for v in cl.data.vertices:
        if v.co.z > top - h * .028:
            vg.add([v.index], 1.0, 'REPLACE')

    body.modifiers.new('coll', 'COLLISION')
    body.collision.thickness_outer = h * .004
    cm = cl.modifiers.new('cloth', 'CLOTH')
    cs = cm.settings
    cs.quality = 10
    cs.mass = .34
    cs.tension_stiffness = 20; cs.compression_stiffness = 20; cs.shear_stiffness = 20
    cs.bending_stiffness = 2.6
    cs.use_pressure = False
    for attr in ('vertex_group_mass', 'pin_group'):
        if hasattr(cs, attr):
            setattr(cs, attr, 'pin'); break
    cm.collision_settings.distance_min = h * .0035
    cm.collision_settings.use_self_collision = True
    cm.collision_settings.self_distance_min = h * .005
    sm = cl.modifiers.new('smooth', 'SMOOTH'); sm.factor = .4; sm.iterations = 2
    return cl, settle


def _shell(body, keep, name, mat, coll, grow):
    """Copy the part of the body mesh selected by keep(co) and push it out along its normals.
    Derived from the real head geometry, so hair and beard always fit the skull exactly."""
    me = body.data
    idx = {v.index for v in me.vertices if keep(v.co)}
    faces = [p for p in me.polygons if all(i in idx for i in p.vertices)]
    if not faces:
        return None
    used = sorted({i for p in faces for i in p.vertices})
    remap = {o: n for n, o in enumerate(used)}
    V = []
    for o in used:
        v = me.vertices[o]
        V.append(tuple(v.co + v.normal * grow))
    F = [tuple(remap[i] for i in p.vertices) for p in faces]
    nm = bpy.data.meshes.new(name); nm.from_pydata(V, [], F); nm.validate(); nm.update()
    ob = bpy.data.objects.new(name, nm); coll.objects.link(ob)
    if mat: ob.data.materials.append(mat)
    for p in nm.polygons: p.use_smooth = True
    return ob


def hair(coll, J, mats, h=1.70, body=None):
    """skull cap taken from the head geometry itself, plus a topknot"""
    hd = Vector(J['head']); h2 = Vector(J['head-2'])
    span = max(h2.z - hd.z, h * .05)
    top = hd.z + span
    obs = []
    if body is not None:
        # Measured on this mesh: head joint z=.909h sits at the BACK of the skull, eyes at .928h,
        # crown at .995h. Hairline runs above the brow at the front and drops to the nape behind.
        front = hd.z + span * 0.52          # just above the brow
        back = hd.z + span * 0.10           # nape
        def _cap(c):
            t = max(0.0, min(1.0, (c.y - hd.y) / (h * .090) + 0.72))
            return c.z > front + (back - front) * t
        cap = _shell(body, _cap, 'hair_cap', mats['hair2'], coll, h * .0045)
        if cap: obs.append(cap)
    bz = h2.z + h * .010
    br = []
    for k, r in enumerate((.009, .020, .025, .020, .008)):
        br.append(_ring(hd.x, hd.y + h * .004, bz + h * (k - 2) * .012, h * r, h * r, 14))
    V, F = _loft(br)
    knot = _mk('topknot', V, F, mats['hair2'], coll)
    knot.modifiers.new('sub', 'SUBSURF').levels = 1
    obs.append(knot)
    return obs


def beard(coll, J, mats, h=1.70, body=None):
    """short beard taken from the jaw and chin surface of the head itself"""
    if body is None:
        return []
    hd = Vector(J['head']); h2 = Vector(J['head-2'])
    span = max(h2.z - hd.z, h * .05)
    jw = Vector(J['jaw'])
    def _b(c):
        dy = c.y - hd.y
        if dy > -h * .052 or abs(c.x - hd.x) > h * .044:
            return False
        lo = jw.z - h * .016
        hi = jw.z + h * .020 - abs(c.x - hd.x) * .35      # rises a little toward the sideburn
        return lo < c.z < hi
    ob = _shell(body, _b, 'beard', mats['hair2'], coll, h * .0028)
    return [ob] if ob else []
