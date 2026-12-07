# assets2: rebuilt characters. The v3 figures were separate tapered tubes with visible joins, which read as clay.
# These are lofted as ONE continuous surface per body and subdivided, so there are no seams at shoulder/hip/neck.
import bpy, math, random
from mathutils import Vector


def _ring(c, rx, ry, n=16, folds=0, amp=0.0, phase=0.0):
    """one cross-section. folds/amp add radial pleats so cloth reads as cloth and not as a bucket."""
    out = []
    for i in range(n):
        a = 2 * math.pi * i / n
        k = 1.0 + amp * math.cos(folds * a + phase) if folds else 1.0
        out.append((c[0] + rx * k * math.cos(a), c[1] + ry * k * math.sin(a), c[2]))
    return out


def _oval(c, rx, ryf, ryb, n=24, bumps=()):
    """A cross-section with a different radius front (+y) and back (-y), plus local bumps.
    A circle cannot make a chin, a brow or a chest; this can. bumps = ((angle, size, width), ...)."""
    out = []
    for i in range(n):
        a = 2 * math.pi * i / n
        ca, sa = math.cos(a), math.sin(a)
        ry = ryf if sa >= 0 else ryb
        x, y = rx * ca, ry * sa
        for (ba, amt, w) in bumps:
            d = abs((a - ba + math.pi) % (2 * math.pi) - math.pi)
            g = math.exp(-(d / w) ** 2)
            x += amt * g * math.cos(ba); y += amt * g * math.sin(ba)
        out.append((c[0] + x, c[1] + y, c[2]))
    return out


FRONT = math.pi / 2
# head cross-sections from chin (t=0) to crown (t=1): rx, ry-front, ry-back, nose size
HEAD = [(.00, .020, .028, .028, .000), (.10, .032, .040, .038, .000), (.22, .039, .046, .045, .004),
        (.34, .042, .047, .049, .013), (.44, .044, .044, .052, .017), (.55, .046, .042, .055, .009),
        (.66, .046, .043, .056, .002), (.78, .044, .045, .055, .000), (.89, .038, .042, .049, .000),
        (1.0, .014, .016, .018, .000)]


def _loft(rings, cap_lo=True, cap_hi=True):
    """skin a stack of equal-length rings into one closed surface"""
    n = len(rings[0]); V = []; F = []
    for r in rings: V += list(r)
    for s in range(len(rings) - 1):
        for i in range(n):
            a = s * n + i; b = s * n + (i + 1) % n
            F.append((a, b, b + n, a + n))
    if cap_lo: F.append(tuple(range(n))[::-1])
    if cap_hi: F.append(tuple(range(len(V) - n, len(V))))
    return V, F


def _tube(pts, radii, n=12):
    """a smooth tube through a polyline, each point with its own radius — used for limbs"""
    rings = []
    for i, (p, r) in enumerate(zip(pts, radii)):
        p = Vector(p)
        d = (Vector(pts[min(i + 1, len(pts) - 1)]) - Vector(pts[max(i - 1, 0)]))
        if d.length < 1e-6: d = Vector((0, 0, 1))
        z = d.normalized()
        x = z.cross(Vector((0, 0, 1)) if abs(z.z) < .92 else Vector((1, 0, 0))).normalized()
        y = z.cross(x)
        rings.append([tuple(p + x * (r * math.cos(2 * math.pi * k / n)) + y * (r * math.sin(2 * math.pi * k / n))) for k in range(n)])
    return _loft(rings)


def _obj(name, V, F, mat, coll, subsurf=2, smooth=True):
    me = bpy.data.meshes.new(name); me.from_pydata(V, [], F); me.validate(); me.update()
    ob = bpy.data.objects.new(name, me); coll.objects.link(ob)
    if mat: ob.data.materials.append(mat)
    if smooth:
        for p in me.polygons: p.use_smooth = True
    if subsurf:
        m = ob.modifiers.new('sub', 'SUBSURF'); m.levels = subsurf; m.render_levels = subsurf
    return ob


def _join(name, parts, mat, coll, subsurf=2):
    V = []; F = []
    for v, f in parts:
        o = len(V); V += v; F += [tuple(i + o for i in t) for t in f]
    return _obj(name, V, F, mat, coll, subsurf)


# ───────────────────────── the body ─────────────────────────
# proportions in head-heights: total 7.4 heads, shoulders 2 heads, hips 1.5 heads
def torso_rings(h, kind, bend=0.0):
    H = h / 7.4                                  # one head height
    s = lambda z: z * h                          # fraction of total height
    # (z fraction, half-width x, half-depth y). Real adult proportions: 0.40 m shoulders and a 0.15 m wide head
    # on a 1.70 m figure. v3's torso was half again too wide, which is most of why the figures read as blobs.
    # (z, half-width, depth FORWARD, depth BACK). Front/back differ: the chest sits forward,
    # the buttocks back. A symmetric circle at every height is exactly what made v3 read as a mannequin.
    prof = [(.455, .086, .046, .066), (.500, .081, .044, .058), (.545, .072, .040, .048),
            (.590, .071, .042, .046), (.635, .076, .047, .048), (.675, .083, .053, .050),
            (.715, .090, .059, .051), (.755, .096, .061, .052), (.790, .101, .056, .050),
            (.812, .089, .049, .045), (.832, .064, .039, .039), (.846, .040, .034, .034)]
    if kind == 'sari':
        prof = [(z, rx * (1.04 if z < .62 else .92), f * (1.03 if z < .62 else .98), b) for z, rx, f, b in prof]
    rings = []
    for z, rx, f, b in prof:
        yb = bend * (z - .47) ** 2 * 2.2
        bumps = ()
        bl = []
        if .70 <= z <= .80:      # pectoral / bust
            bl.append((FRONT, (.012 if kind != 'sari' else .024) * h, .80))
        if .755 <= z <= .815:    # deltoid caps
            bl += [(0.0, .019 * h, .44), (math.pi, .019 * h, .44)]
        if .60 <= z <= .715:     # lat flare
            bl += [(0.0, .013 * h, .56), (math.pi, .013 * h, .56)]
        if .635 <= z <= .76:     # the furrow of the spine
            bl.append((-FRONT, -.009 * h, .30))
        if .50 <= z <= .60:      # obliques
            bl += [(0.0, .008 * h, .62), (math.pi, .008 * h, .62)]
        if .545 <= z <= .65:     # abdominal centre line
            bl.append((FRONT, -.005 * h, .26))
        bumps = tuple(bl)
        rings.append(_oval((0, yb, s(z)), rx * h, f * h, b * h, 24, bumps))
    return rings, H


def human(name, mats, coll, h=1.70, kind='dhoti', pose='stand', seed=0, cloth_mat=None, lean=None, sim=False):
    """one continuous lofted body + separately lofted limbs, all subdivided. No tube joins."""
    rnd = random.Random(seed)
    rings, H = torso_rings(h, kind)
    # neck, then a real head: brow, nose, chin. Built from HEAD, spanning .872 -> 1.0 of height.
    rings += [_oval((0, .004 * h, h * .852), h * .040, h * .038, h * .041, 24)]
    z0, z1 = .860, 1.0
    for t, rx, ryf, ryb, nose in HEAD:
        z = z0 + (z1 - z0) * t
        bumps = []
        if nose: bumps.append((FRONT, nose * h, .30))                       # the nose
        if .30 <= t <= .52: bumps.append((FRONT, .004 * h, .55))            # upper lip / philtrum
        if .60 <= t <= .72:                                                  # brow ridge, left and right
            bumps += [(FRONT + .52, .005 * h, .34), (FRONT - .52, .005 * h, .34)]
        if .46 <= t <= .60:                                                  # ears
            bumps += [(0.0, .007 * h, .26), (math.pi, .007 * h, .26)]
        rings.append(_oval((0, .004 * h * (1 - t), h * z), rx * h, ryf * h, ryb * h, 24, tuple(bumps)))
    P = POSE2.get(pose, POSE2['stand'])
    LEAN = P.get('lean', 0.0) if lean is None else lean
    piv = (0.0, 0.0, h * .462)                      # the hip joint

    def pitch(pt):
        if not LEAN: return pt
        y, z = pt[1] - piv[1], pt[2] - piv[2]
        c, sn = math.cos(-LEAN), math.sin(-LEAN)
        return (pt[0], piv[1] + y * c - z * sn, piv[2] + y * sn + z * c)

    rings = [[pitch(q) for q in r] for r in rings]
    body = _loft(rings)
    parts = [body]
    for sgn in (1, -1):
        sh = pitch((sgn * h * .085, 0, h * .792))
        el, wr = P['arm']
        el = pitch((sgn * el[0] * h, el[1] * h, el[2] * h)); wr = pitch((sgn * wr[0] * h, wr[1] * h, wr[2] * h))
        hnd = (wr[0] + sgn * .005 * h, wr[1] + .030 * h, wr[2] - .030 * h)
        mid = lambda a, b, f: tuple(a[i] + (b[i] - a[i]) * f for i in range(3))
        parts.append(_tube([sh, mid(sh, el, .20), mid(sh, el, .55), el,
                            mid(el, wr, .35), wr, hnd],
                           [h * .026, h * .030, h * .025, h * .019,
                            h * .021, h * .015, h * .013], 12))
        # a hand with actual fingers
        d = Vector(hnd) - Vector(wr); d = d.normalized() if d.length > 1e-6 else Vector((0, 0, -1))
        side = d.cross(Vector((0, 0, 1)))
        side = side.normalized() if side.length > 1e-6 else Vector((1, 0, 0))
        up = side.cross(d).normalized()
        P0 = Vector(hnd)
        # palm
        parts.append(_loft([_oval((P0 + d * (.004 * h)).to_tuple(), h * .014, h * .016, h * .011, 12),
                            _oval((P0 + d * (.024 * h)).to_tuple(), h * .019, h * .021, h * .013, 12),
                            _oval((P0 + d * (.044 * h)).to_tuple(), h * .018, h * .019, h * .012, 12)]))
        knuck = P0 + d * (.046 * h)
        CURL = P.get('curl', .35)
        for fi in range(4):                                   # index .. little
            off = (fi - 1.5) * .0098 * h
            ln = (.030, .033, .031, .025)[fi] * h
            base = knuck + side * off
            a1 = base + d * (ln * .42) + up * (-CURL * ln * .30)
            a2 = a1 + d * (ln * .34) + up * (-CURL * ln * .70)
            a3 = a2 + d * (ln * .26) + up * (-CURL * ln * .95)
            parts.append(_tube([base.to_tuple(), a1.to_tuple(), a2.to_tuple(), a3.to_tuple()],
                               [h * .0068, h * .0062, h * .0054, h * .0044], 8))
        tb = P0 + d * (.020 * h) + side * (-.019 * h)         # thumb
        t1 = tb + d * (.020 * h) + side * (-.011 * h) + up * (-CURL * .012 * h)
        t2 = t1 + d * (.018 * h) + side * (.004 * h) + up * (-CURL * .018 * h)
        parts.append(_tube([tb.to_tuple(), t1.to_tuple(), t2.to_tuple()],
                           [h * .0078, h * .0064, h * .0046], 8))
        hp = (sgn * h * .044, 0, h * .462)
        kn, an = P['leg'] if sgn > 0 else P.get('leg2', P['leg'])
        kn = (sgn * kn[0] * h, kn[1] * h, kn[2] * h); an = (sgn * an[0] * h, an[1] * h, an[2] * h)
        mid2 = lambda a, b, f: tuple(a[i] + (b[i] - a[i]) * f for i in range(3))
        parts.append(_tube([hp, mid2(hp, kn, .30), mid2(hp, kn, .75), kn,
                            mid2(kn, an, .30), mid2(kn, an, .70), an],
                           [h * .041, h * .044, h * .034, h * .027,
                            h * .031, h * .022, h * .016], 12))
        # a foot: heel behind the ankle, toes forward, flat on the ground
        fz = h * .013
        parts.append(_loft([_oval((an[0], an[1] - .022 * h, an[2]), h * .020, h * .019, h * .020, 12),
                            _oval((an[0], an[1] - .018 * h, fz * 1.9), h * .022, h * .032, h * .023, 12),
                            _oval((an[0], an[1] + .030 * h, fz), h * .023, h * .042, h * .022, 12),
                            _oval((an[0], an[1] + .074 * h, fz * .7), h * .018, h * .016, h * .018, 12)]))
    skin = mats['skin2']
    # A loft cannot express a shoulder, an armpit or a crotch — those are branch junctions, which is why
    # stacked cross-sections always read as a dummy. Overlap the parts generously, weld them into one mesh,
    # then voxel-remesh so every junction becomes a single organic surface, and relax it.
    ob = _join(name, parts, skin, coll, subsurf=0)
    rm = ob.modifiers.new('remesh', 'REMESH')
    rm.mode = 'VOXEL'; rm.voxel_size = h * 0.0062; rm.adaptivity = 0.0
    sm = ob.modifiers.new('smooth', 'SMOOTH'); sm.factor = .22; sm.iterations = 2
    sub = ob.modifiers.new('sub', 'SUBSURF'); sub.levels = 1; sub.render_levels = 1
    # cloth: dhoti as a draped truncated cone, sari adds a shoulder drape — separate object so it takes a cloth shader
    cm = cloth_mat or mats['cloth2']
    ph = rnd.uniform(0, 6.28)
    # cloth hangs from the hips, so it takes a share of the lean rather than all of it
    def pitch_c(pt):
        if not LEAN: return pt
        y, z = pt[1], pt[2] - h * .50
        a = -LEAN * .55
        c_, s_ = math.cos(a), math.sin(a)
        return (pt[0], y * c_ - z * s_, h * .50 + y * s_ + z * c_)
    if kind == 'sari':   # ankle-length, pleats deepening toward the hem, plus a drape over the left shoulder
        cr = [_ring((0, 0, h * .040), h * .104, h * .090, 28, 9, .090, ph),
              _ring((0, 0, h * .20), h * .100, h * .086, 28, 9, .072, ph),
              _ring((0, 0, h * .38), h * .097, h * .083, 28, 9, .050, ph),
              _ring((0, 0, h * .50), h * .095, h * .081, 28, 9, .030, ph),
              _ring((0, 0, h * .575), h * .088, h * .076, 28, 6, .014, ph)]
    else:                # dhoti: knotted at the waist, hanging to mid-calf, pleats falling open at the hem
        hipy = pitch((0, 0, h * .500))[1]        # the waist travels forward with the lean
        cr = [_ring((0, hipy * .18, h * .205), h * .112, h * .098, 32, 7, .055, ph),
              _ring((0, hipy * .32, h * .272), h * .107, h * .094, 32, 7, .046, ph),
              _ring((0, hipy * .50, h * .340), h * .101, h * .088, 32, 7, .036, ph),
              _ring((0, hipy * .70, h * .405), h * .095, h * .083, 32, 7, .026, ph),
              _ring((0, hipy * .86, h * .462), h * .090, h * .079, 32, 7, .016, ph),
              _ring((0, hipy * .95, h * .498), h * .090, h * .079, 32, 5, .010, ph),
              _ring((0, hipy, h * .516), h * .092, h * .081, 32, 4, .014, ph),
              _ring((0, hipy, h * .528), h * .086, h * .076, 32, 3, .008, ph)]
    cparts = [_loft(cr, cap_lo=False, cap_hi=False)]
    if kind == 'sari':   # a flat sheet of cloth over the left shoulder, not a tube
        dz = [(.560, .104, .030), (.650, .098, .040), (.730, .086, .046), (.800, .066, .044), (.846, .040, .034)]
        dr = []
        for z, rx, ry in dz:
            r = _oval((0, 0, h * z), h * rx * 1.04, h * ry * 1.06, h * ry * 1.06, 24)
            # keep only the left-front arc so it reads as a draped sheet, not a second skin
            dr.append([p_ if (p_[0] < h * .012) else (h * .012, p_[1] * .55, p_[2]) for p_ in r])
        cparts.append(_loft(dr, cap_lo=False, cap_hi=False))
    cparts = [([pitch_c(q) for q in v], f) for v, f in cparts]
    cl = _join(name + '_cloth', cparts, cm, coll, subsurf=1)
    bm = mats.get('border')
    if bm is not None:
        cl.data.materials.append(bm)
        zs = [v.co.z for v in cl.data.vertices]
        lo = min(zs); band = lo + (max(zs) - lo) * .14      # the hem band
        for poly in cl.data.polygons:
            if sum(cl.data.vertices[i].co.z for i in poly.vertices) / len(poly.vertices) < band:
                poly.material_index = 1
    if sim:
        # Hand-built cloth always reads as a bucket. Let the solver drape it over the body instead.
        ob.modifiers.new('coll', 'COLLISION')
        ob.collision.thickness_outer = .006
        cm_ = cl.modifiers.new('cloth', 'CLOTH')
        cs = cm_.settings
        cs.quality = 8
        cs.mass = .40
        cs.tension_stiffness = 22; cs.compression_stiffness = 22; cs.shear_stiffness = 22
        cs.bending_stiffness = 3.2
        cs.use_pressure = False
        cm_.collision_settings.distance_min = .004
        cm_.collision_settings.use_self_collision = True
        cm_.collision_settings.self_distance_min = .008
        cs.use_internal_springs = False
        # pin the waistband so the cloth hangs from the hips instead of falling off
        vg = cl.vertex_groups.new(name='pin')
        zs = [v.co.z for v in cl.data.vertices]
        top = max(zs); lo = min(zs)
        for v in cl.data.vertices:
            if v.co.z > top - (top - lo) * .10: vg.add([v.index], 1.0, 'REPLACE')
        for attr in ('vertex_group_mass', 'pin_group'):
            if hasattr(cs, attr): setattr(cs, attr, 'pin'); break
    if not sim:
        sol = cl.modifiers.new('sol', 'SOLIDIFY'); sol.thickness = .006
    cl.parent = ob
    # hair: a shaped cap, plus a bun for sari / topknot for dhoti
    # hair sits just proud of the skull and starts behind the hairline, so it reads as hair and not a headband
    # hair caps the skull from the hairline back; the front radius stays small so the face is not buried
    hr = [_oval((0, -.003 * h, h * .934), h * .0475, h * .016, h * .0585, 20),
          _oval((0, -.002 * h, h * .952), h * .0485, h * .026, h * .0595, 20),
          _oval((0, -.002 * h, h * .968), h * .0475, h * .034, h * .0585, 20),
          _oval((0, -.001 * h, h * .982), h * .0440, h * .040, h * .0540, 20),
          _oval((0, 0, h * .994), h * .0330, h * .033, h * .0410, 20),
          _oval((0, 0, h * 1.002), h * .0120, h * .012, h * .0150, 20)]
    hv, hf = _loft([[pitch(q) for q in r] for r in hr], cap_lo=False)
    # face: eyes, brows and a mouth. A blank face is the single thing that most makes a figure read as a dummy.
    def _sph(c0, r, n=9):
        c = pitch(c0)
        rs = []
        for k in range(n):
            t_ = math.pi * k / (n - 1)
            rr = max(r * math.sin(t_), 1e-5)
            rs.append(_oval((c[0], c[1], c[2] + r * math.cos(t_)), rr, rr, rr, 10))
        return _loft(rs)

    dark = []; white = []
    ez = h * .9485; ey = h * .0292; ex = h * .0172
    PP = lambda vf: ([pitch(q) for q in vf[0]], vf[1])
    for sg in (1, -1):
        white.append(_sph((sg * ex, ey, ez), h * .0079))              # sclera
        dark.append(_sph((sg * ex, ey + h * .0042, ez), h * .0044))   # iris set into the white
        bz_ = h * .9625                                               # brow
        dark.append(PP(_loft([_oval((sg * (ex - h * .013), ey, bz_), h * .0045, h * .0040, h * .0040, 8),
                           _oval((sg * (ex + h * .003), ey + h * .005, bz_ + h * .0022), h * .0058, h * .0050, h * .0050, 8),
                           _oval((sg * (ex + h * .017), ey - h * .003, bz_ - h * .0012), h * .0038, h * .0034, h * .0034, 8)])))
    # a moustache: the reference figure has one, and facial hair reads as a face faster than any other detail
    mu = h * .9230
    dark.append(PP(_loft([_oval((-h * .019, ey - h * .003, mu - h * .002), h * .005, h * .005, h * .004, 8),
                       _oval((-h * .008, ey + h * .006, mu + h * .002), h * .008, h * .008, h * .006, 8),
                       _oval((h * .008, ey + h * .006, mu + h * .002), h * .008, h * .008, h * .006, 8),
                       _oval((h * .019, ey - h * .003, mu - h * .002), h * .005, h * .005, h * .004, 8)])))
    # beard following the jawline, as in the reference figure
    for sg in (1, -1):
        dark.append(PP(_loft([
            _oval((sg * h * .0315, ey - h * .0225, h * .9105), h * .0040, h * .0040, h * .0040, 8),
            _oval((sg * h * .0275, ey - h * .0120, h * .9010), h * .0046, h * .0046, h * .0046, 8),
            _oval((sg * h * .0180, ey - h * .0035, h * .8945), h * .0050, h * .0050, h * .0050, 8),
            _oval((sg * h * .0060, ey + h * .0010, h * .8920), h * .0050, h * .0050, h * .0050, 8)])))
    mz = h * .9035
    dark.append(PP(_loft([_oval((-h * .013, ey - h * .003, mz), h * .0035, h * .0035, h * .0035, 8),
                       _oval((0, ey + h * .003, mz - h * .002), h * .0062, h * .0050, h * .0050, 8),
                       _oval((h * .013, ey - h * .003, mz), h * .0035, h * .0035, h * .0035, 8)])))
    face = _join(name + '_face', dark, mats['dark2'], coll, subsurf=1); face.parent = ob
    eyes = _join(name + '_eyes', white, mats['eyew'], coll, subsurf=1); eyes.parent = ob
    bz = h * (.962 if kind == 'sari' else .998); by = -h * (.054 if kind == 'sari' else .040)
    br = [_ring((0, by, bz - h * .020), h * .010, h * .010, 12), _ring((0, by, bz - h * .009), h * .022, h * .021, 12),
          _ring((0, by, bz + h * .002), h * .026, h * .025, 12), _ring((0, by, bz + h * .014), h * .021, h * .020, 12),
          _ring((0, by, bz + h * .023), h * .009, h * .009, 12)]
    bv, bf = _loft([[pitch(q) for q in r] for r in br])
    hair = _join(name + '_hair', [(hv, hf), (bv, bf)], mats['hair2'], coll, subsurf=2)
    hair.parent = ob
    return ob, cl, hair


POSE2 = {
    'stand':  dict(arm=((.120, .012, .630), (.118, .040, .468)), leg=((.055, .004, .262), (.053, .008, .038))),
    'haul':   dict(lean=math.radians(32), curl=.95, arm=((.100, .075, .600), (.090, .170, .566)),
              leg=((.088, .150, .262), (.080, .070, .034)), leg2=((.074, -.060, .238), (.068, -.185, .030))),
    'namaste':dict(arm=((.112, .080, .640), (.020, .128, .722)), leg=((.055, .004, .262), (.053, .008, .038))),
    'walk':   dict(arm=((.118, .062, .630), (.116, .128, .487)), leg=((.055, .088, .262), (.053, .140, .038))),
    'carry':  dict(arm=((.124, .022, .862), (.058, .018, .962)), leg=((.055, .030, .262), (.053, .042, .038))),
    'climb':  dict(lean=math.radians(16), arm=((.105, .092, .892), (.062, .152, .982)), leg=((.078, .072, .250), (.072, .112, .034))),
}


# ───────────────────────── the horse ─────────────────────────
def horse(name, mats, coll, L=2.35, Hh=1.58):
    """a lofted horse: barrel, neck, head, four legs, mane and tail. Replaces the v3 'dark column'."""
    b = []
    # barrel, nose-to-tail along +y
    prof = [(-.50, .085, .105), (-.36, .150, .185), (-.18, .196, .238), (.02, .205, .250),
            (.22, .198, .243), (.40, .176, .214), (.54, .140, .168), (.64, .100, .120)]
    rings = [_ring((0, y * L, Hh * .62 + (.03 * Hh if abs(y) < .3 else 0)), rx * L, rz * L, 16) for y, rx, rz in prof]
    b.append(_loft(rings))
    # neck rising forward from the chest, then the head
    nk = [(0, .58 * L, .70 * Hh, .115 * L), (0, .66 * L, .82 * Hh, .100 * L), (0, .72 * L, .95 * Hh, .086 * L),
          (0, .76 * L, 1.04 * Hh, .072 * L)]
    b.append(_tube([(x, y, z) for x, y, z, _ in nk], [r for *_, r in nk], 12))
    hd = [_ring((0, .775 * L, 1.055 * Hh), .070 * L, .058 * L, 12), _ring((0, .845 * L, 1.045 * Hh), .060 * L, .050 * L, 12),
          _ring((0, .915 * L, 1.005 * Hh), .046 * L, .040 * L, 12), _ring((0, .960 * L, .975 * Hh), .034 * L, .032 * L, 12)]
    b.append(_loft(hd))
    for sgn in (1, -1):
        for fy, kz, hy in ((.42, .34, .40), (-.30, .33, -.26)):      # fore and hind
            top = (sgn * .115 * L, fy * L, .60 * Hh)
            knee = (sgn * .105 * L, hy * L, kz * Hh)
            hoof = (sgn * .100 * L, (fy * .55 + hy * .45) * L, .022 * Hh)
            b.append(_tube([top, knee, hoof, (hoof[0], hoof[1] + .02 * L, 0)],
                           [.072 * L, .046 * L, .030 * L, .034 * L], 10))
    ob = _join(name, b, mats['horse2'], coll, subsurf=2)
    mn = _tube([(0, .60 * L, .84 * Hh), (0, .70 * L, .99 * Hh), (0, .765 * L, 1.07 * Hh)], [.045 * L, .040 * L, .026 * L], 8)
    tl = _tube([(0, -.50 * L, .70 * Hh), (0, -.60 * L, .46 * Hh), (0, -.63 * L, .22 * Hh)], [.040 * L, .048 * L, .030 * L], 8)
    hair = _join(name + '_mane', [mn, tl], mats['hair2'], coll, subsurf=2)
    hair.parent = ob
    return ob, hair
