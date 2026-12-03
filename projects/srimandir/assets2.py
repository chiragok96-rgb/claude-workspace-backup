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
    prof = [(.455, .098, .058, .086), (.500, .094, .056, .076), (.545, .085, .052, .064),
            (.590, .084, .055, .061), (.635, .090, .062, .063), (.675, .098, .070, .065),
            (.715, .106, .078, .067), (.755, .112, .081, .068), (.790, .116, .074, .066),
            (.812, .104, .064, .058), (.832, .074, .050, .049), (.846, .046, .041, .041)]
    if kind == 'sari':
        prof = [(z, rx * (1.04 if z < .62 else .92), f * (1.03 if z < .62 else .98), b) for z, rx, f, b in prof]
    rings = []
    for z, rx, f, b in prof:
        yb = bend * (z - .47) ** 2 * 2.2
        bumps = ()
        if .70 <= z <= .80:      # pectoral / bust
            amt = (.012 if kind != 'sari' else .022) * h
            bumps = ((FRONT, amt, .85),)
        rings.append(_oval((0, yb, s(z)), rx * h, f * h, b * h, 24, bumps))
    return rings, H


def human(name, mats, coll, h=1.70, kind='dhoti', pose='stand', seed=0, cloth_mat=None):
    """one continuous lofted body + separately lofted limbs, all subdivided. No tube joins."""
    rnd = random.Random(seed)
    rings, H = torso_rings(h, kind)
    # neck, then a real head: brow, nose, chin. Built from HEAD, spanning .872 -> 1.0 of height.
    rings += [_oval((0, .003 * h, h * .856), h * .040, h * .038, h * .041, 24),
              _oval((0, .005 * h, h * .866), h * .038, h * .037, h * .039, 24),
              _oval((0, .006 * h, h * .874), h * .037, h * .037, h * .038, 24)]
    z0, z1 = .874, 1.0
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
    body = _loft(rings)
    P = POSE2.get(pose, POSE2['stand'])
    parts = [body]
    for sgn in (1, -1):
        sh = (sgn * h * .096, 0, h * .798)
        el, wr = P['arm']
        el = (sgn * el[0] * h, el[1] * h, el[2] * h); wr = (sgn * wr[0] * h, wr[1] * h, wr[2] * h)
        hnd = (wr[0] + sgn * .006 * h, wr[1] + .040 * h, wr[2] - .042 * h)
        parts.append(_tube([sh, el, wr, hnd], [h * .040, h * .031, h * .024, h * .021], 12))
        # a hand: a flattened palm, not a tube stub
        d = Vector(hnd) - Vector(wr); d = d.normalized() if d.length > 1e-6 else Vector((0, 0, -1))
        pr = [_oval((hnd[0], hnd[1], hnd[2]), h * .021, h * .024, h * .020, 12),
              _oval((hnd[0] + d.x * .030 * h, hnd[1] + d.y * .030 * h, hnd[2] + d.z * .030 * h), h * .024, h * .028, h * .022, 12),
              _oval((hnd[0] + d.x * .062 * h, hnd[1] + d.y * .062 * h, hnd[2] + d.z * .062 * h), h * .016, h * .020, h * .015, 12)]
        parts.append(_loft(pr))
        hp = (sgn * h * .050, 0, h * .466)
        kn, an = P['leg']
        kn = (sgn * kn[0] * h, kn[1] * h, kn[2] * h); an = (sgn * an[0] * h, an[1] * h, an[2] * h)
        parts.append(_tube([hp, kn, an], [h * .058, h * .042, h * .028], 12))
        # a foot: heel behind the ankle, toes forward, flat on the ground
        fz = h * .013
        parts.append(_loft([_oval((an[0], an[1] - .022 * h, an[2]), h * .026, h * .024, h * .026, 12),
                            _oval((an[0], an[1] - .018 * h, fz * 1.9), h * .029, h * .040, h * .030, 12),
                            _oval((an[0], an[1] + .030 * h, fz), h * .030, h * .052, h * .028, 12),
                            _oval((an[0], an[1] + .074 * h, fz * .7), h * .024, h * .020, h * .024, 12)]))
    skin = mats['skin2']
    ob = _join(name, parts, skin, coll, subsurf=2)
    # cloth: dhoti as a draped truncated cone, sari adds a shoulder drape — separate object so it takes a cloth shader
    cm = cloth_mat or mats['cloth2']
    ph = rnd.uniform(0, 6.28)
    if kind == 'sari':   # ankle-length, pleats deepening toward the hem, plus a drape over the left shoulder
        cr = [_ring((0, 0, h * .040), h * .124, h * .104, 28, 9, .090, ph),
              _ring((0, 0, h * .20), h * .118, h * .098, 28, 9, .072, ph),
              _ring((0, 0, h * .38), h * .114, h * .094, 28, 9, .050, ph),
              _ring((0, 0, h * .50), h * .110, h * .090, 28, 9, .030, ph),
              _ring((0, 0, h * .575), h * .100, h * .082, 28, 6, .014, ph)]
    else:                # dhoti: knotted at the waist, hanging to mid-calf, pleats falling open at the hem
        cr = [_ring((0, .004, h * .185), h * .124, h * .104, 28, 8, .110, ph),
              _ring((0, .003, h * .270), h * .118, h * .099, 28, 8, .082, ph),
              _ring((0, .002, h * .365), h * .112, h * .094, 28, 8, .054, ph),
              _ring((0, 0, h * .455), h * .107, h * .090, 28, 8, .030, ph),
              _ring((0, 0, h * .532), h * .100, h * .084, 28, 5, .013, ph)]
    cparts = [_loft(cr, cap_lo=False, cap_hi=False)]
    if kind == 'sari':   # the drape: a thin band from the left hip up across the chest and over the shoulder
        dr = [(-h * .120, h * .030, h * .560), (-h * .055, h * .080, h * .680), (h * .060, h * .066, h * .780),
              (h * .110, -h * .010, h * .820), (h * .070, -h * .085, h * .760)]
        rr2 = [h * .026, h * .030, h * .032, h * .028, h * .020]
        cparts.append(_tube(dr, rr2, 8))
    cl = _join(name + '_cloth', cparts, cm, coll, subsurf=2)
    sol = cl.modifiers.new('sol', 'SOLIDIFY'); sol.thickness = .006
    cl.parent = ob
    # hair: a shaped cap, plus a bun for sari / topknot for dhoti
    # hair sits just proud of the skull and starts behind the hairline, so it reads as hair and not a headband
    # hair caps the skull from the hairline back; the front radius stays small so the face is not buried
    hr = [_oval((0, -.004 * h, h * .948), h * .049, h * .030, h * .059, 20),
          _oval((0, -.003 * h, h * .963), h * .048, h * .036, h * .060, 20),
          _oval((0, -.002 * h, h * .978), h * .044, h * .040, h * .056, 20),
          _oval((0, -.001 * h, h * .991), h * .033, h * .032, h * .042, 20),
          _oval((0, 0, h * 1.002), h * .013, h * .013, h * .016, 20)]
    hv, hf = _loft(hr, cap_lo=False)
    # face: eyes, brows and a mouth. A blank face is the single thing that most makes a figure read as a dummy.
    fp = []
    ez = h * .952; ey = h * .038; ex = h * .020
    for sg in (1, -1):
        fp.append(_loft([_oval((sg * ex, ey - h * .004, ez - h * .008), h * .011, h * .007, h * .007, 10),
                         _oval((sg * ex, ey + h * .003, ez), h * .013, h * .009, h * .009, 10),
                         _oval((sg * ex, ey - h * .004, ez + h * .008), h * .011, h * .007, h * .007, 10)]))
        bz_ = h * .966
        fp.append(_loft([_oval((sg * (ex - h * .012), ey + h * .002, bz_), h * .005, h * .005, h * .005, 8),
                         _oval((sg * (ex + h * .004), ey + h * .005, bz_ + h * .002), h * .006, h * .006, h * .006, 8),
                         _oval((sg * (ex + h * .018), ey - h * .002, bz_ - h * .001), h * .004, h * .004, h * .004, 8)]))
    mz = h * .914
    fp.append(_loft([_oval((-h * .016, ey - h * .002, mz), h * .004, h * .004, h * .004, 8),
                     _oval((0, ey + h * .004, mz - h * .002), h * .007, h * .006, h * .006, 8),
                     _oval((h * .016, ey - h * .002, mz), h * .004, h * .004, h * .004, 8)]))
    face = _join(name + '_face', fp, mats['dark2'], coll, subsurf=1)
    face.parent = ob
    bz = h * (.952 if kind == 'sari' else .998); by = -h * (.062 if kind == 'sari' else .030)
    br = [_ring((0, by, bz - h * .024), h * .018, h * .018, 10), _ring((0, by, bz), h * .030, h * .029, 10),
          _ring((0, by, bz + h * .024), h * .016, h * .016, 10)]
    bv, bf = _loft(br)
    hair = _join(name + '_hair', [(hv, hf), (bv, bf)], mats['hair2'], coll, subsurf=2)
    hair.parent = ob
    return ob, cl, hair


POSE2 = {
    'stand':  dict(arm=((.120, .012, .630), (.118, .040, .468)), leg=((.055, .004, .262), (.053, .008, .038))),
    'haul':   dict(arm=((.124, -.110, .612), (.100, -.235, .545)), leg=((.068, .150, .250), (.064, .268, .038))),
    'namaste':dict(arm=((.112, .080, .640), (.020, .128, .722)), leg=((.055, .004, .262), (.053, .008, .038))),
    'walk':   dict(arm=((.118, .062, .630), (.116, .128, .487)), leg=((.055, .088, .262), (.053, .140, .038))),
    'carry':  dict(arm=((.124, .022, .862), (.058, .018, .962)), leg=((.055, .030, .262), (.053, .042, .038))),
    'climb':  dict(arm=((.105, .092, .892), (.062, .152, .982)), leg=((.078, .072, .250), (.072, .112, .034))),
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
