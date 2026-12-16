# Drop-in replacement for people.figure_collection that yields real base-mesh characters.
#
# crowd() instances 5 source objects per pose set via geometry nodes, so swapping those 5 upgrades
# every figure in the film at once. Memory stays flat because instances share one mesh.
#
# Strategy: decimate ONCE, rig ONCE, then bake a static posed mesh per variant. Auto-weighting a
# 19k-vert body 25 times would take far longer than the render.
import bpy, math, random, sys
sys.path.insert(0, '/home/user/srimandir')
import basemesh_load, rig as RIG

_CACHE = {}


def _src(decimate=0.18):
    """one decimated, rigged body we can re-pose and bake from"""
    key = ('src', round(decimate, 3))
    if key in _CACHE:
        return _CACHE[key]
    tmp = bpy.data.collections.new('_p2_src')
    # must be in the view layer: rigging uses operators, which need an active object
    bpy.context.scene.collection.children.link(tmp)
    bod, J = basemesh_load.build(tmp, None, height=1.70, name='_p2_body')
    if decimate < 1.0:
        # left unapplied on purpose — _bake evaluates the depsgraph, which applies
        # decimate and the armature together without needing an operator
        dm = bod.modifiers.new('dec', 'DECIMATE')
        dm.ratio = decimate
    ao = RIG.build(tmp, J, [bod])
    _CACHE[key] = (bod, ao, J, tmp)
    return _CACHE[key]


def _garment_geo(h, kind, seed):
    """verts/faces for a crowd garment, in the body's own space"""
    rnd = random.Random(seed)
    if kind == 'sari':
        # Owner 2026-12-10: the garment stopped at .785 of the body - a strapless tube ending at
        # the armpits, so every figure read as bare-shouldered. The sari now carries up over the
        # shoulder (the pallu) and closes at the neck.
        prof = [(.035, .112), (.20, .106), (.40, .103), (.56, .104), (.66, .122),
                (.73, .140), (.778, .152), (.800, .148), (.818, .116), (.832, .058)]
    elif kind == 'kurta':
        # same fault, worse on the men: a kurta that ends below the shoulders is a towel. It now
        # covers the chest and shoulders and closes at the neck, which is what a kurta does.
        prof = [(.28, .122), (.42, .118), (.55, .118), (.66, .132), (.73, .146),
                (.778, .154), (.800, .150), (.818, .118), (.832, .060)]
    else:
        # owner 2026-12-05: the men read as naked. The dhoti ran only from mid-thigh to the waist -
        # it was a pair of shorts. A real dhoti falls below the knee, and that alone is most of
        # the difference between a crowd of people and a crowd of dolls.
        prof = [(.085, .101), (.16, .110), (.26, .115), (.37, .109), (.47, .101), (.565, .092)]
    N = 20
    V, F = [], []
    ph = rnd.uniform(0, 6.28)
    # Owner 2026-12-10, f610: covering the chest fixed the bare torsos but left a SURFACE OF
    # REVOLUTION closing at the neck - a seamless tube dress, which is why the door crowd still
    # read as dolls. Neither garment is a tube: a sari carries a pallu diagonally over the left
    # shoulder, a kurta has sleeves over the upper arm. Both are built here as separate shells
    # joined into the same mesh, so the silhouette breaks and the cloth reads as cloth.
    def _tube(prof_, cx=0., cy=0., sy=0.87, nseg=12):
        base = len(V)
        for (zf_, rf_) in prof_:
            z_ = h * zf_; r_ = h * rf_
            for i in range(nseg):
                a2 = 2 * math.pi * i / nseg
                V.append((cx + r_ * math.cos(a2), cy + r_ * sy * math.sin(a2), z_))
        for sr in range(len(prof_) - 1):
            for i in range(nseg):
                a2 = base + sr * nseg + i; b2 = base + sr * nseg + (i + 1) % nseg
                F.append((a2, b2, b2 + nseg, a2 + nseg))
    for (zf, rf) in prof:
        z = h * zf; r = h * rf
        for i in range(N):
            a_ = 2 * math.pi * i / N
            w = 1.0 + 0.05 * math.cos(7 * a_ + ph)
            V.append((r * w * math.cos(a_), r * w * 0.87 * math.sin(a_), z))
    for srow in range(len(prof) - 1):
        for i in range(N):
            a_ = srow * N + i; b_ = srow * N + (i + 1) % N
            F.append((a_, b_, b_ + N, a_ + N))
    if kind == 'sari':
        # the pallu: a flat band of cloth from the right waist, across the chest, over the LEFT
        # shoulder and down the back, the way an Odia sari is worn. Built as a swept ribbon.
        base = len(V)
        # (z, x, y) of the band's centre line, measured against the body: half-width .104 h in x
        # (left-right) and .090 h front-to-back, so the path sits just outside the cloth below it.
        PAL = [(.555, .108, .050), (.635, .088, .092), (.715, .042, .106),
               (.790, -.028, .086), (.830, -.098, .012), (.800, -.110, -.062),
               (.700, -.090, -.100), (.575, -.062, -.104)]
        for (zf_, xf_, yf_) in PAL:
            for i in range(6):
                a2 = 2 * math.pi * i / 6
                V.append((h * xf_ + h * .072 * math.cos(a2) * .35, h * yf_ + h * .018 * math.sin(a2),
                          h * zf_ + h * .072 * math.cos(a2) * .92))
        for sr in range(len(PAL) - 1):
            for i in range(6):
                a2 = base + sr * 6 + i; b2 = base + sr * 6 + (i + 1) % 6
                F.append((a2, b2, b2 + 6, a2 + 6))
    return V, F


def _head_geo(V, h, kind, seed=0):
    """hair cap, jura and (for men) a beard, measured off the BAKED verts.

    Every crowd figure was bald, beardless and browless: _bake joined body + garment only.
    Faces point -Y, so the crown/nape keep is y > centre and the beard keep is y < centre.
    """
    hv = [v for v in V if v[2] > 0.905 * h]
    if not hv:
        return [], []
    cx = sum(p[0] for p in hv) / len(hv); cy = sum(p[1] for p in hv) / len(hv)
    zlo = min(p[2] for p in hv); zhi = max(p[2] for p in hv)
    rx = max((max(p[0] for p in hv) - min(p[0] for p in hv)) / 2, .02) * 1.05
    ry = max((max(p[1] for p in hv) - min(p[1] for p in hv)) / 2, .02) * 1.05
    cz = zlo + .58 * (zhi - zlo); rz = (zhi - cz) * 1.04
    OV, OF = [], []

    def dome(ox, oy, oz, ax, ay, az, keep=None, nu=16, nv=9):
        base = len(OV); loc = []
        for j in range(nv + 1):
            vv = math.pi * j / nv
            for i in range(nu):
                uu = 2 * math.pi * i / nu
                loc.append((ox + ax * math.sin(vv) * math.cos(uu),
                            oy + ay * math.sin(vv) * math.sin(uu),
                            oz + az * math.cos(vv)))
        ff = []
        for j in range(nv):
            for i in range(nu):
                a = j * nu + i; b = j * nu + (i + 1) % nu
                ff.append((a, b, b + nu, a + nu))
        if keep:
            ff = [f for f in ff if keep(tuple(sum(loc[i][k] for i in f) / 4 for k in range(3)))]
        OV.extend(loc); OF.extend(tuple(i + base for i in f) for f in ff)

    # Owner 2026-12-10, f610: the jura was unconditional, so every man on the steps wore the same
    # woman's bun and the door crowd read as one person repeated. A woman keeps it; a man gets at
    # most a small sikha knot, and only sometimes.
    _rh = random.Random(seed * 13 + 5)
    _cs = _rh.uniform(.965, 1.055)
    dome(cx, cy, cz, rx * _cs, ry * _cs, rz * _cs, keep=lambda c: c[2] > cz + .25 * rz or c[1] > cy - .10 * ry)
    if kind == 'sari':
        dome(cx, cy + .55 * ry, zhi - .02 * rz, .50 * rx, .48 * ry, .44 * rz, nu=12, nv=7)   # jura
    elif _rh.random() < .40:
        dome(cx, cy + .62 * ry, zhi - .06 * rz, .27 * rx, .26 * ry, .24 * rz, nu=10, nv=6)   # sikha
    if kind != 'sari':
        jv = [v for v in V if 0.858 * h < v[2] < 0.905 * h]
        if jv:
            jx = sum(p[0] for p in jv) / len(jv); jy = sum(p[1] for p in jv) / len(jv)
            jz = sum(p[2] for p in jv) / len(jv)
            jrx = max((max(p[0] for p in jv) - min(p[0] for p in jv)) / 2, .02) * 1.02
            jry = max((max(p[1] for p in jv) - min(p[1] for p in jv)) / 2, .02) * 1.02
            dome(jx, jy, jz + .006 * h, jrx, jry, .072 * h,
                 keep=lambda c: c[1] < jy + .15 * jry, nu=14, nv=8)
    else:
        # a long plait down the nape
        dome(cx, cy + .80 * ry, cz - 1.9 * rz, .42 * rx, .40 * ry, 2.1 * rz, nu=10, nv=8)
    return OV, OF


def _bake(bod, name, coll, h, kind, seed, skin, cloth, hair=None):
    """Evaluate the posed body, scale to height, and JOIN the garment into the same mesh.

    The garment cannot be a separate object: crowd() instances the collection with
    'Separate Children', so any extra object becomes another instance choice and ends up
    scattered on the ground on its own.
    """
    dg = bpy.context.evaluated_depsgraph_get()
    ev = bod.evaluated_get(dg)
    src = bpy.data.meshes.new_from_object(ev, depsgraph=dg)

    zs = [v.co.z for v in src.vertices]
    lo, hi = (min(zs), max(zs)) if zs else (0.0, 1.0)
    sf = h / max(hi - lo, 1e-4)
    V = [(v.co.x * sf, v.co.y * sf, (v.co.z - lo) * sf) for v in src.vertices]
    F = [tuple(p.vertices) for p in src.polygons]
    nbody = len(F)

    gv, gf = _garment_geo(h, kind, seed)
    off = len(V)
    V += gv
    F += [tuple(i + off for i in f) for f in gf]
    ncloth = len(F)

    hv, hf = _head_geo(V[:nbody], h, kind, seed)
    off = len(V)
    V += hv
    F += [tuple(i + off for i in f) for f in hf]

    me = bpy.data.meshes.new(name)
    me.from_pydata(V, [], F); me.validate(verbose=False); me.update()
    ob = bpy.data.objects.new(name, me)
    coll.objects.link(ob)
    ob.data.materials.append(skin)
    ob.data.materials.append(cloth)
    ob.data.materials.append(hair or cloth)
    for i, p in enumerate(me.polygons):
        p.use_smooth = True
        if i >= ncloth:
            p.material_index = 2
        elif i >= nbody:
            p.material_index = 1
    bpy.data.meshes.remove(src)
    return ob


def figure_collection(M, name='figures', pose='stand', kinds=('dhoti', 'sari', 'kurta', 'dhoti', 'sari'),
                      decimate=0.18):
    """same signature as people.figure_collection, but every figure is the real base mesh"""
    bod, ao, J, _tmp = _src(decimate)
    RIG.pose(ao, {'stand': 'stand', 'namaste': 'stand', 'walk': 'stand',
                  'pull': 'haul', 'bhoga': 'carry', 'dance': 'stand'}.get(pose, 'stand'))
    bpy.context.view_layer.update()
    c = bpy.data.collections.new(name)      # not linked to the scene: instancing only
    for i, k in enumerate(kinds):
        # NOT hash(): Python randomises str hashing per process, so every render worker would
        # build a differently-proportioned crowd and the figures would pop at every chunk seam.
        nseed = sum((ci + 1) * (j + 3) for j, ci in enumerate(name.encode())) % 97
        h = random.Random(i + nseed).uniform(1.55, 1.78)
        _bake(bod, f'{name}_{k}{i}', c, h, k, i + 7,
              M.get('skin2') or M['skin'], M['garment'], M.get('hair'))
    return c


SKIN_TEX = '/home/user/srimandir/mhskin/skins/young_lightskinned_male_diffuse3.png'


def skin_mat(M):
    """the real CC0 skin photo mapped through the base mesh UVs, with AO/cavity shading over it"""
    m = bpy.data.materials.new('skin2'); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value = .52
    if 'Specular IOR Level' in b.inputs: b.inputs['Specular IOR Level'].default_value = .18
    if 'Subsurface Weight' in b.inputs: b.inputs['Subsurface Weight'].default_value = .04

    import os
    if os.path.exists(SKIN_TEX):
        img = bpy.data.images.load(SKIN_TEX, check_existing=True)
        tex = nt.nodes.new('ShaderNodeTexImage'); tex.image = img
        uv = nt.nodes.new('ShaderNodeUVMap'); uv.uv_map = 'UVMap'
        nt.links.new(uv.outputs['UV'], tex.inputs['Vector'])
        # Owner 2026-12-05: the crowds "look like dolls". The biggest single cause is that every one
        # of ~1000 instances carried the IDENTICAL skin tone - a field of clones reads as plastic no
        # matter how good the mesh is. Tint now varies per instance off Object Info > Random, the
        # same trick the garment colour already uses, across a believable Odia range.
        oi_s = nt.nodes.new('ShaderNodeObjectInfo')
        ramp = nt.nodes.new('ShaderNodeValToRGB'); cr = ramp.color_ramp; cr.interpolation = 'LINEAR'
        tones = [(.99, .93, .87), (.95, .87, .80), (.90, .80, .71), (.84, .73, .63),
                 (.78, .66, .56), (.71, .59, .49), (.64, .52, .43)]
        cr.elements[0].color = (*tones[0], 1); cr.elements[0].position = 0
        for i_, c_ in enumerate(tones[1:], 1): e_ = cr.elements.new(i_ / (len(tones) - 1)); e_.color = (*c_, 1)
        nt.links.new(oi_s.outputs['Random'], ramp.inputs['Fac'])
        tint = nt.nodes.new('ShaderNodeMixRGB'); tint.blend_type = 'MULTIPLY'
        tint.inputs['Fac'].default_value = 1.0
        nt.links.new(ramp.outputs['Color'], tint.inputs['Color2'])
        nt.links.new(tex.outputs['Color'], tint.inputs['Color1'])
        # occlusion and cavity off the mesh, multiplied over the photo
        geo = nt.nodes.new('ShaderNodeNewGeometry')
        ao = nt.nodes.new('ShaderNodeAmbientOcclusion'); ao.samples = 8
        ao.inputs['Distance'].default_value = .07
        cav = nt.nodes.new('ShaderNodeMapRange')
        cav.inputs['From Min'].default_value = .42; cav.inputs['From Max'].default_value = .58
        cav.inputs['To Min'].default_value = .6; cav.clamp = True
        nt.links.new(geo.outputs['Pointiness'], cav.inputs['Value'])
        mul = nt.nodes.new('ShaderNodeMath'); mul.operation = 'MULTIPLY'
        nt.links.new(ao.outputs['AO'], mul.inputs[0]); nt.links.new(cav.outputs['Result'], mul.inputs[1])
        gam = nt.nodes.new('ShaderNodeMath'); gam.operation = 'POWER'; gam.inputs[1].default_value = .45
        nt.links.new(mul.outputs[0], gam.inputs[0])
        sh = nt.nodes.new('ShaderNodeMixRGB'); sh.blend_type = 'MULTIPLY'
        sh.inputs['Fac'].default_value = .55
        nt.links.new(tint.outputs['Color'], sh.inputs['Color1'])
        nt.links.new(gam.outputs[0], sh.inputs['Color2'])
        nt.links.new(sh.outputs['Color'], b.inputs['Base Color'])
    else:
        b.inputs['Base Color'].default_value = (.46, .30, .20, 1)
    M['skin2'] = m
    return m



# ———————— cavalry: small horses and sword riders at the head of every raiding column ————————
# Owner, 2026-12-05: "for the attackers we can show like horses, like small creatures, but small
# horses and sword people coming like that". From this shot's altitude a rider is a few pixels, so
# each horse+rider is one low-poly block; what has to read is the SILHOUETTE — four legs, a neck,
# a head, and a raised curved blade. All of a column's riders merge into one mesh.
def _bx(V, F, x0, y0, z0, x1, y1, z1):
    o = len(V)
    V += [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0),
          (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)]
    F += [(o, o + 1, o + 2, o + 3), (o + 7, o + 6, o + 5, o + 4),
          (o, o + 4, o + 5, o + 1), (o + 1, o + 5, o + 6, o + 2),
          (o + 2, o + 6, o + 7, o + 3), (o + 3, o + 7, o + 4, o)]


def _rod(V, F, p0, p1, r):
    """a 4-sided bar between two points: legs, necks, arms, a sword shaft"""
    import mathutils
    a = mathutils.Vector(p0); b = mathutils.Vector(p1); d = (b - a)
    if d.length < 1e-6: return
    d.normalize()
    u = d.cross(mathutils.Vector((0, 0, 1)))
    if u.length < 1e-5: u = d.cross(mathutils.Vector((1, 0, 0)))
    u.normalize(); w = d.cross(u)
    o = len(V)
    for p in (a, b):
        for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            V.append(tuple(p + u * (r * sx) + w * (r * sy)))
    for i in range(4):
        F.append((o + i, o + (i + 1) % 4, o + (i + 1) % 4 + 4, o + i + 4))
    F += [(o, o + 1, o + 2, o + 3), (o + 7, o + 6, o + 5, o + 4)]


def horse_rider(V, F, ox, oy, yaw, sc, rnd):
    """one horse with a sword rider, baked into V/F at (ox, oy), facing +X (the column's advance)"""
    ca, sa = math.cos(yaw), math.sin(yaw)

    def P(x, y, z):
        return (ox + (x * ca - y * sa) * sc, oy + (x * sa + y * ca) * sc, z * sc)

    def bx(x0, y0, z0, x1, y1, z1):
        o = len(V)
        for (xx, yy, zz) in ((x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0),
                             (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)):
            V.append(P(xx, yy, zz))
        F.extend([(o, o + 1, o + 2, o + 3), (o + 7, o + 6, o + 5, o + 4),
                  (o, o + 4, o + 5, o + 1), (o + 1, o + 5, o + 6, o + 2),
                  (o + 2, o + 6, o + 7, o + 3), (o + 3, o + 7, o + 4, o)])

    def rod(p0, p1, r):
        _rod(V, F, P(*p0), P(*p1), r * sc)

    g = rnd.uniform(0, 6.28)                                    # gallop phase: legs read as motion
    bx(-0.95, -0.25, 0.86, 0.80, 0.25, 1.42)                    # barrel
    bx(0.52, -0.21, 1.18, 0.92, 0.21, 1.50)                     # chest and withers
    rod((0.80, 0, 1.40), (1.24, 0, 1.86), 0.105)                # neck
    bx(1.16, -0.105, 1.74, 1.62, 0.105, 1.98)                   # head
    bx(1.52, -0.07, 1.74, 1.70, 0.07, 1.84)                     # muzzle
    rod((-0.95, 0, 1.34), (-1.30, 0, 0.82), 0.045)              # tail
    for i, (lx, ly) in enumerate(((0.62, -0.20), (0.62, 0.20), (-0.72, -0.20), (-0.72, 0.20))):
        sw = 0.30 * math.sin(g + i * 1.9)                       # mid-gallop, feet off the ground
        rod((lx, ly, 1.00), (lx + sw, ly, 0.06 + 0.14 * abs(sw)), 0.055)
    # the rider
    bx(-0.22, -0.17, 1.42, 0.16, 0.17, 2.04)                    # torso
    bx(-0.10, -0.12, 2.04, 0.14, 0.12, 2.28)                    # head
    for sy in (-1, 1):                                          # thighs down the horse's flanks
        rod((0.00, sy * 0.19, 1.86), (0.30, sy * 0.26, 1.34), 0.055)
    rod((0.08, 0.20, 1.96), (0.40, 0.44, 2.58), 0.055)          # sword arm, raised
    # the blade: a curved strip, the one detail that says "raider" at this distance
    hx, hy, hz = 0.40, 0.46, 2.62
    pts = [(hx + 0.05 * k - 0.016 * k * k, hy + 0.055 * k, hz + 0.145 * k) for k in range(6)]
    o = len(V)
    for k, (px, py, pz) in enumerate(pts):
        wdt = 0.055 * (1.0 - 0.45 * k / 5)
        V.append(P(px, py - wdt, pz)); V.append(P(px, py + wdt, pz))
    for k in range(5):
        F.append((o + 2 * k, o + 2 * k + 1, o + 2 * k + 3, o + 2 * k + 2))
    rod((hx - 0.07, hy - 0.02, hz - 0.08), (hx + 0.07, hy + 0.02, hz + 0.06), 0.035)   # hilt


def army(M, C, PP, hide=None, seed=18, n_col=18):
    """Eighteen raiding columns of real figures.

    The v3 army was a merged mesh of hexagonal posts with a blob head and a box spear — about
    2700 of them. Merging real 3.5k-vert bodies would be 9.4M verts, so each column is an
    instanced crowd on a point grid instead, parented to an animated empty.
    """
    import random as _r
    rnd = _r.Random(seed)
    figs = figure_collection(M, 'figs_army', 'walk',
                             ('dhoti', 'kurta', 'dhoti', 'kurta', 'dhoti'))
    # Raiders read as a mass, not individuals — but a mass of unarmed bodies reads as rocks from
    # the shot's altitude, so each one carries a raised spear.
    for ob in figs.objects:
        me = ob.data
        zs = [v.co.z for v in me.vertices]
        h = (max(zs) - min(zs)) if zs else 1.7
        nv = len(me.vertices)
        sv, sf = [], []
        sx, sy = 0.30 * h / 1.7, -0.06 * h / 1.7
        shaft = [(-.012, -.012), (.012, -.012), (.012, .012), (-.012, .012)]
        for zz in (0.18 * h, 1.95 * h):
            for dx, dy in shaft:
                sv.append((sx + dx, sy + dy, zz))
        for i in range(4):
            sf.append((i, (i + 1) % 4, (i + 1) % 4 + 4, i + 4))
        b0 = len(sv)
        sv += [(sx, sy - .010, 1.95 * h), (sx + .030, sy, 1.95 * h),
               (sx, sy + .010, 1.95 * h), (sx, sy, 2.14 * h)]
        sf += [(b0, b0 + 1, b0 + 3), (b0 + 1, b0 + 2, b0 + 3), (b0 + 2, b0, b0 + 3)]
        me.vertices.add(len(sv))
        for i, co in enumerate(sv):
            me.vertices[nv + i].co = co
        me.update()
        bm_v = [list(p.vertices) for p in me.polygons]
        nvt = [tuple(i + nv for i in f) for f in sf]
        allv = [tuple(v.co) for v in me.vertices]
        mats_ = [p.material_index for p in me.polygons]
        new = bpy.data.meshes.new(ob.name + '_m')
        new.from_pydata(allv, [], bm_v + nvt); new.validate(); new.update()
        for i, p in enumerate(new.polygons):
            p.use_smooth = i < len(bm_v)
        old = ob.data; ob.data = new; bpy.data.meshes.remove(old)
        ob.data.materials.clear()
        ob.data.materials.append(M['dark_army'])
    out = []
    for k in range(n_col):
        # 2026-12-16: the columns used to be strung along a 210 deg arc that ran from +x round to
        # -x, which left the whole -y quadrant - the side the camera watches this beat from - empty.
        # Every column was therefore BEYOND the temple, 300-480 m from the lens and sitting on the
        # horizon line, which is why the sand read as empty. A siege surrounds; they now ring the
        # temple completely, so the near columns pass 120-190 m from the lens and read as ranks.
        ang = math.radians(k * (360.0 / n_col) + rnd.uniform(-5, 5))
        # 2026-12-16, my own finding, which the owner authorised me to act on ("whatever you think
        # invasion in... you can fix that"). The eighteen columns ARE in the shot and converging -
        # but at r 247-265 m they sit on the very edge of a 256 m wide frame at the altitude this
        # beat is shot from, so they read as scrub on the sand rather than as armies. The shot
        # cannot be widened without shrinking the temple to nothing, so the columns come in closer
        # instead: at the line's own seconds they now stand at 170-200 m, well inside the frame and
        # about a third larger, with their 5.2 m banners clear of the ground haze.
        r0 = 720 + rnd.uniform(-60, 60)
        r1 = 150 + rnd.uniform(-10, 25)
        # 2026-12-16, second pass. Closer was not enough: a column 43 m deep and only 11 m wide,
        # with 42 m of bare sand between it and the next one, reads as eighteen smudges and the
        # frame reads as empty desert. An army seen from the air is WIDE, not long. Each column is
        # now a broad rank - 12 ranks deep, up to 22 abreast, 26 m across - so at r 150-195 m the
        # eighteen of them very nearly touch and the ring reads as one dark tide closing in.
        pts = []
        for row in range(12):
            wdt = min(22, 6 + row * 2)
            for col in range(wdt):
                pts.append((-row * 1.8 + rnd.uniform(-.35, .35),
                            (col - (wdt - 1) / 2) * 1.2 + rnd.uniform(-.25, .25), 0.0))
        ob = PP.crowd(f'army{k}', pts, figs, C, bob=.05, face=math.pi / 2, spread=.18)
        ob.rotation_euler = (0, 0, ang + math.pi)
        cx, cy = 25, 0
        d = (math.cos(ang), math.sin(ang))
        fps = bpy.context.scene.render.fps
        for t, r in ((49.0, r0), (53.4, r1 + 45), (56.0, r1)):
            ob.location = (cx + d[0] * r, cy + d[1] * r, .2)
            ob.keyframe_insert('location', frame=int(fps * t))
        if hide: hide(ob, 48.9, 60.2)
        # tall banners: from the camera height of this shot a 1.7 m figure is a few pixels,
        # so the columns need something vertical to read as an advancing army
        bV, bF = [], []
        for row in range(1, 12, 4):
            for sgn in (1, -1):
              for bank in range(3):
                bx, by = -row * 1.8, sgn * (2.4 + bank * 4.6)
                o0 = len(bV)
                bV += [(bx - .05, by - .05, 0), (bx + .05, by - .05, 0), (bx + .05, by + .05, 0), (bx - .05, by + .05, 0),
                       (bx - .05, by - .05, 5.2), (bx + .05, by - .05, 5.2), (bx + .05, by + .05, 5.2), (bx - .05, by + .05, 5.2),
                       (bx + .05, by - .02, 4.0), (bx + 2.0, by - .02, 4.0), (bx + 2.0, by + .02, 5.2), (bx + .05, by + .02, 5.2)]
                bF += [(o0+0,o0+1,o0+5,o0+4),(o0+1,o0+2,o0+6,o0+5),(o0+2,o0+3,o0+7,o0+6),(o0+3,o0+0,o0+4,o0+7),
                       (o0+8,o0+9,o0+10,o0+11)]
        bm = bpy.data.meshes.new(f'army{k}_ban'); bm.from_pydata(bV, [], bF); bm.validate(); bm.update()
        bo = bpy.data.objects.new(f'army{k}_ban', bm); C.objects.link(bo)
        bo.data.materials.append(M['dark_army']); bo.parent = ob
        if hide: hide(bo, 48.9, 60.2)       # hide_render does not pass to children
        # the cavalry rank, out in front of the foot column
        hV, hF = [], []
        for j in range(18):  # a wide vanguard: at 30 m on a 34 mm lens several of them cross the frame
            hx = 2.6 + (j % 3) * 2.7 + rnd.uniform(-.45, .45)
            hy = (-12.0 + (j // 3) * 2.9 + (1.4 if j % 2 else 0)) + rnd.uniform(-.45, .45)
            horse_rider(hV, hF, hx, hy, rnd.uniform(-.13, .13), rnd.uniform(.88, 1.05), rnd)
        hm = bpy.data.meshes.new(f'army{k}_cav'); hm.from_pydata(hV, [], hF); hm.validate(); hm.update()
        ho = bpy.data.objects.new(f'army{k}_cav', hm); C.objects.link(ho)
        ho.data.materials.append(M['dark_army']); ho.parent = ob
        fps_ = bpy.context.scene.render.fps
        for q in range(29):                 # a gallop bob, so the rank is not a sliding decal
            tq = 49.0 + q * 0.25
            ho.location = (0.0, 0.0, 0.085 * math.sin(q * 1.9 + k))
            ho.keyframe_insert('location', frame=int(fps_ * tq))
        if hide: hide(ho, 48.9, 60.2)
        out.append(ob)
    return out
