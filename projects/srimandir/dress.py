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
    kneemid = (lk + rk) * .5
    top = pel.z + h * .060
    bot = min(lk.z, rk.z) + h * .052            # kachha sits above the knee
    N = 56; rows = 22
    rings = []
    for k in range(rows + 1):
        t = k / rows
        z = top - (top - bot) * t
        # follow the thigh line: in a forward crouch the knees travel ahead of the hips, and the
        # cloth rides with them instead of hanging behind as a bustle
        f = (z - pel.z) / (kneemid.z - pel.z) if abs(kneemid.z - pel.z) > 1e-4 else 0.0
        f = max(0.0, min(1.15, f))
        cx = pel.x + (kneemid.x - pel.x) * f
        cy = pel.y + (kneemid.y - pel.y) * f
        # tight at the waist, surplus below: the band cannot grow, so the extra cloth must fold
        r = h * (.086 + .038 * math.sin(min(1.0, t * 1.2) * math.pi * .55))
        wob = (.0 if t < .16 else .030 + .115 * min(1.0, (t - .16) * 1.7))
        rings.append(_ring(cx, cy, z, r, r * .86, N, wob, seed * 1.7))
    V, F = _loft(rings)
    cl = _mk('dhoti', V, F, mats['cloth2'], coll)

    # the reference dhoti is cream with a bold red panel wrapped round one hip and thigh
    if mats.get('dhoti_red') is not None:
        cl.data.materials.append(mats['dhoti_red'])
        zs2 = [v.co.z for v in cl.data.vertices]
        wband = max(zs2) - (max(zs2) - min(zs2)) * .22
        for p in cl.data.polygons:
            c0 = sum((cl.data.vertices[i].co for i in p.vertices), Vector()) / len(p.vertices)
            ang = math.atan2(c0.y - cy, c0.x - cx)
            if -1.95 < ang < -0.45 and c0.z < wband:
                p.material_index = 1

    vg = cl.vertex_groups.new(name='pin')       # the waistband holds it up
    for v in cl.data.vertices:
        if v.co.z > top - h * .052:
            vg.add([v.index], 1.0, 'REPLACE')

    body.modifiers.new('coll', 'COLLISION')
    body.collision.thickness_outer = h * .004
    cm = cl.modifiers.new('cloth', 'CLOTH')
    cs = cm.settings
    cs.quality = 12
    cs.mass = .68
    cs.tension_stiffness = 20; cs.compression_stiffness = 20; cs.shear_stiffness = 20
    cs.bending_stiffness = .16
    cs.use_pressure = False
    for attr in ('vertex_group_mass', 'pin_group'):
        if hasattr(cs, attr):
            setattr(cs, attr, 'pin'); break
    cm.collision_settings.distance_min = h * .0035
    cm.collision_settings.use_self_collision = True
    cm.collision_settings.self_distance_min = h * .005
    sm = cl.modifiers.new('smooth', 'SMOOTH'); sm.factor = .25; sm.iterations = 1
    return cl, settle


def _shell(body, keep, name, mat, coll, grow):
    """grow may be a float or a function of the vertex position"""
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
        g = grow(v.co) if callable(grow) else grow
        V.append(tuple(v.co + v.normal * g))
    F = [tuple(remap[i] for i in p.vertices) for p in faces]
    nm = bpy.data.meshes.new(name); nm.from_pydata(V, [], F); nm.validate(); nm.update()
    ob = bpy.data.objects.new(name, nm); coll.objects.link(ob)
    if mat: ob.data.materials.append(mat)
    for p in nm.polygons: p.use_smooth = True
    sb = ob.modifiers.new('sub', 'SUBSURF'); sb.levels = 1; sb.render_levels = 2
    return ob


def hair(coll, J, mats, h=1.70, body=None):
    """Swept back off the forehead, volume at the back of the skull, gathered into a high jura.
    Observed in the reference: no hairline cap — the mass sits behind and above."""
    hd = Vector(J['head']); h2 = Vector(J['head-2'])
    span = max(h2.z - hd.z, h * .05)
    obs = []
    if body is not None:
        front = hd.z + span * 0.56           # brow line
        back = hd.z - span * 0.55            # length down the nape, not around the jaw
        def _cap(c):
            t = max(0.0, min(1.0, (c.y - hd.y) / (h * .095) + 0.34))
            return c.z > front + (back - front) * t
        def _grow(c):
            # thin over the crown, thick at the back and down the nape where the length gathers
            t = max(0.0, min(1.0, (c.y - hd.y) / (h * .085) + 0.5))
            drop = max(0.0, min(1.0, (hd.z + span * .25 - c.z) / (span * .9)))
            return h * (.004 + .020 * t + .022 * drop)
        cap = _shell(body, _cap, 'hair_cap', mats['hair2'], coll, _grow)
        if cap:
            cap.modifiers.new('sm', 'SMOOTH').iterations = 2
            obs.append(cap)
    # the jura: a round bun high on the crown-back with a small nub above it
    bx, by = hd.x, hd.y + h * .040
    bz = h2.z + h * .004
    br = []
    for k, r in enumerate((.010, .024, .031, .030, .020, .007)):
        br.append(_ring(bx, by, bz + h * (k - 2.4) * .0122, h * r, h * r * 1.06, 16))
    V, F = _loft(br)
    knot = _mk('jura', V, F, mats['hair2'], coll)
    knot.modifiers.new('sub', 'SUBSURF').levels = 1
    obs.append(knot)
    return obs


def brows(coll, J, mats, h=1.70, body=None):
    """eyebrows cut from the brow ridge — the reference has them and a face without them reads dead"""
    if body is None:
        return []
    hd = Vector(J['head']); span = max(Vector(J['head-2']).z - hd.z, h * .05)
    le = Vector(J.get('l-eye', hd))
    bz = le.z + h * .0155
    out = []
    for sg in (1, -1):
        def _b(c, sg=sg):
            dx = sg * (c.x - hd.x)
            return (abs(c.z - bz) < h * .0072 and (c.y - hd.y) < -h * .046
                    and h * .004 < dx < h * .030)
        o = _shell(body, _b, f'brow{sg}', mats['hair2'], coll, h * .0022)
        if o: out.append(o)
    return out


def tilak(coll, J, mats, h=1.70, body=None):
    """Vaishnava urdhva pundra: the vertical U on the forehead and on both upper arms.
    This is the 'he is a Hindu devotee' read in the reference figure."""
    if body is None:
        return []
    hd = Vector(J['head']); span = max(Vector(J['head-2']).z - hd.z, h * .05)
    obs = []
    # forehead: two vertical strokes with the gap between them
    fz0 = hd.z + span * .62; fz1 = hd.z + span * .96
    for sg in (1, -1):
        def _f(c, sg=sg):
            return (fz0 < c.z < fz1 and (c.y - hd.y) < -h * .044
                    and h * .006 < sg * (c.x - hd.x) < h * .015)
        o = _shell(body, _f, f'tilak_f{sg}', mats['tilak'], coll, h * .0016)
        if o: obs.append(o)
    # upper arms, on the outer deltoid
    for side, sg in (('l', 1), ('r', -1)):
        sh = Vector(J.get(f'{side}-shoulder', (0, 0, 0)))
        el = Vector(J.get(f'{side}-elbow', (0, 0, 0)))
        mid = sh * .62 + el * .38
        def _a(c, mid=mid, sg=sg):
            d2 = c - mid
            return (abs(d2.z) < h * .030 and abs(d2.y) < h * .011
                    and sg * d2.x > h * .016)
        o = _shell(body, _a, f'tilak_a{side}', mats['tilak'], coll, h * .0016)
        if o: obs.append(o)
    return obs


def uttariya(coll, J, mats, h=1.70):
    """The cream upper cloth draped over the left shoulder and across the chest."""
    ls = Vector(J['l-shoulder']); nk = Vector(J['neck']); pel = Vector(J['pelvis'])
    pts = [(ls.x + h * .014, ls.y + h * .062, ls.z + h * .010),
           (ls.x + h * .008, ls.y + h * .010, ls.z + h * .018),
           (nk.x - h * .016, nk.y - h * .044, nk.z - h * .070),
           (pel.x - h * .040, pel.y - h * .046, pel.z + h * .105),
           (pel.x - h * .052, pel.y - h * .026, pel.z + h * .048)]
    rings = []
    for k, p in enumerate(pts):
        w = h * (.044, .055, .062, .056, .042)[k]
        rings.append(_ring(p[0], p[1], p[2], w, w * .16, 16))
    V, F = _loft(rings)
    ob = _mk('uttariya', V, F, mats['cloth2'], coll)
    ob.modifiers.new('sub', 'SUBSURF').levels = 1
    return ob


def sash(coll, J, mats, h=1.70):
    """the cream waist band tied over the dhoti"""
    pel = Vector(J['pelvis'])
    rings = []
    for k, (dz, r) in enumerate(((.052, .104), (.030, .110), (.006, .112), (-.018, .107))):
        rings.append(_ring(pel.x, pel.y, pel.z + h * dz, h * r, h * r * .88, 26, .010, 1.1))
    V, F = _loft(rings)
    ob = _mk('sash', V, F, mats['cloth2'], coll)
    ob.modifiers.new('sub', 'SUBSURF').levels = 1
    return ob


def beard(coll, J, mats, h=1.70, body=None):
    """Beard AND moustache, placed from measured surface coordinates.

    The earlier version keyed off the 'mouth' joint, which sits ~10 cm INSIDE the skull
    (y=+0.047) while the face surface is at y=-0.059. Every offset from it landed in the wrong
    place, which is how the moustache ended up covering the nose. These use the eye and jaw
    joints, which are at known heights, with explicit surface depths.
    """
    if body is None:
        return []
    k = h / 1.70                              # the measurements below are for a 1.70 m figure
    le = Vector(J['l-eye']); jw = Vector(J['jaw'])
    out = []

    # beard: jawline and chin
    def _jaw(c):
        ax = abs(c.x)
        # The cheek curves sharply back: the chin sits at y=-0.059 but the ear is at y=+0.072.
        # A fixed depth cut can never reach the ear, so the limit follows the curve of the face.
        ymax = -0.0480 * k + (ax / (0.0700 * k)) * 0.0880 * k
        top = 1.5095 * k + max(0.0, ax - 0.0120 * k) * 0.80
        top = min(top, 1.5390 * k)
        bot = 1.4520 * k + max(0.0, ax - 0.0380 * k) * 0.90
        # leave the lips bare: a full beard frames the mouth, it does not cover it
        if (1.5035 * k < c.z < 1.5300 * k) and ax < 0.0290 * k and c.y < -0.0440 * k:
            return False
        return bot < c.z < top and c.y < ymax and ax < 0.0680 * k

    o = _shell(body, _jaw, 'beard', mats['hair2'], coll, h * .0030)
    if o: out.append(o)

    # moustache: the strip between the nose base and the upper lip, 18 mm tall
    def _mous(c):
        ax = abs(c.x)
        lo = 1.5175 * k - max(0.0, ax - 0.0170 * k) * 0.85
        return (lo < c.z < 1.5310 * k
                and c.y < -0.0385 * k
                and ax < 0.0305 * k)
    o = _shell(body, _mous, 'moustache', mats['hair2'], coll, h * .0034)
    if o: out.append(o)
    return out


def brows(coll, J, mats, h=1.70, body=None):
    """eyebrows, sitting just above the upper lid"""
    if body is None:
        return []
    k = h / 1.70
    out = []
    for sg in (1, -1):
        def _b(c, sg=sg):
            x = sg * c.x
            top = 1.6075 * k - max(0.0, x - 0.0230 * k) * 0.38
            return (1.5955 * k < c.z < top
                    and c.y < -0.0330 * k
                    and 0.0090 * k < x < 0.0455 * k)
        o = _shell(body, _b, f'brow{sg}', mats['hair2'], coll, h * .0026)
        if o: out.append(o)
    return out


def eyes(coll, J, mats, h=1.70):
    """The base mesh ships NO eyeballs — MakeHuman keeps them as a separate asset, which is why
    the sockets were empty. Build sclera, iris and pupil at the measured eye centres."""
    k = h / 1.70
    out = []
    for sg in (1, -1):
        cx = sg * 0.0314 * k
        cz = 1.5768 * k
        # Measured: the eyelid/socket surface around the l-eye joint reaches y=-0.033, so the
        # eyeball centre must sit one radius BEHIND that or the whole sphere bulges out of the face.
        R = 0.0105 * k
        cy = -0.0330 * k + R

        bpy.ops.mesh.primitive_uv_sphere_add(radius=R, segments=32, ring_count=16,
                                             location=(cx, cy, cz))
        sc = bpy.context.object; sc.name = f'sclera{sg}'
        sc.data.materials.append(mats['sclera'])
        for p in sc.data.polygons: p.use_smooth = True
        out.append(sc)

        # iris: a shallow dome on the front of the eye
        bpy.ops.mesh.primitive_uv_sphere_add(radius=R * 0.56, segments=28, ring_count=14,
                                             location=(cx, cy - R * 0.995, cz))
        ir = bpy.context.object; ir.name = f'iris{sg}'
        ir.scale = (1.0, 0.30, 1.0)
        ir.data.materials.append(mats['iris'])
        for p in ir.data.polygons: p.use_smooth = True
        out.append(ir)

        bpy.ops.mesh.primitive_uv_sphere_add(radius=R * 0.26, segments=20, ring_count=10,
                                             location=(cx, cy - R * 1.045, cz))
        pu = bpy.context.object; pu.name = f'pupil{sg}'
        pu.scale = (1.0, 0.26, 1.0)
        pu.data.materials.append(mats['pupil'])
        for p in pu.data.polygons: p.use_smooth = True
        out.append(pu)
    return out
