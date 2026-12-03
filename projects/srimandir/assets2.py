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
    prof = [(.455, .098, .074), (.500, .094, .070), (.545, .087, .063), (.590, .084, .059),
            (.635, .090, .063), (.675, .098, .069), (.715, .106, .075), (.755, .112, .078),
            (.790, .113, .076), (.815, .108, .070), (.838, .086, .058), (.858, .055, .048)]
    if kind == 'sari':
        prof = [(z, rx * (1.05 if z < .62 else .93), ry * (1.03 if z < .62 else .94)) for z, rx, ry in prof]
    rings = []
    for z, rx, ry in prof:
        yb = bend * (z - .47) ** 2 * 2.2
        rings.append(_ring((0, yb, s(z)), rx * h, ry * h, 16))
    return rings, H


def human(name, mats, coll, h=1.70, kind='dhoti', pose='stand', seed=0, cloth_mat=None):
    """one continuous lofted body + separately lofted limbs, all subdivided. No tube joins."""
    rnd = random.Random(seed)
    rings, H = torso_rings(h, kind)
    # neck + head continue the same loft, so there is no join at the collar.
    # Head spans .873->1.0 (≈0.22 m tall) and is only .046h half-wide (≈0.15 m across) — a head, not a ball.
    rings += [_ring((0, .002, h * .872), h * .040, h * .039, 16),   # neck
              _ring((0, .004, h * .888), h * .039, h * .038, 16),
              _ring((0, .006, h * .903), h * .044, h * .046, 16),   # jaw
              _ring((0, .006, h * .922), h * .047, h * .055, 16),   # cheek / skull widest
              _ring((0, .004, h * .945), h * .046, h * .057, 16),
              _ring((0, .002, h * .968), h * .041, h * .051, 16),   # crown curving in
              _ring((0, 0, h * .986), h * .030, h * .036, 16),
              _ring((0, 0, h * .998), h * .012, h * .014, 16)]
    body = _loft(rings)
    P = POSE2.get(pose, POSE2['stand'])
    parts = [body]
    for sgn in (1, -1):
        sh = (sgn * h * .100, 0, h * .806)
        el, wr = P['arm']
        el = (sgn * el[0] * h, el[1] * h, el[2] * h); wr = (sgn * wr[0] * h, wr[1] * h, wr[2] * h)
        parts.append(_tube([sh, el, wr, (wr[0] + sgn * .01, wr[1] + .035 * h, wr[2] - .035 * h)],
                           [h * .040, h * .031, h * .024, h * .023], 10))
        hp = (sgn * h * .050, 0, h * .466)
        kn, an = P['leg']
        kn = (sgn * kn[0] * h, kn[1] * h, kn[2] * h); an = (sgn * an[0] * h, an[1] * h, an[2] * h)
        parts.append(_tube([hp, kn, an, (an[0], an[1] + .055 * h, an[2] - .025 * h)],
                           [h * .058, h * .042, h * .028, h * .024], 10))
    skin = mats['skin2']
    ob = _join(name, parts, skin, coll, subsurf=2)
    # cloth: dhoti as a draped truncated cone, sari adds a shoulder drape — separate object so it takes a cloth shader
    cm = cloth_mat or mats['cloth2']
    ph = rnd.uniform(0, 6.28)
    if kind == 'sari':   # ankle-length, pleats deepening toward the hem, plus a drape over the left shoulder
        cr = [_ring((0, 0, h * .045), h * .140, h * .122, 28, 9, .085, ph),
              _ring((0, 0, h * .20), h * .136, h * .118, 28, 9, .070, ph),
              _ring((0, 0, h * .38), h * .138, h * .118, 28, 9, .052, ph),
              _ring((0, 0, h * .50), h * .146, h * .122, 28, 9, .034, ph),
              _ring((0, 0, h * .585), h * .140, h * .118, 28, 6, .018, ph)]
    else:                # dhoti: knotted at the waist, hanging to mid-calf, pleats falling open at the hem
        cr = [_ring((0, .006, h * .165), h * .150, h * .130, 28, 8, .105, ph),
              _ring((0, .004, h * .255), h * .142, h * .123, 28, 8, .080, ph),
              _ring((0, .002, h * .360), h * .136, h * .118, 28, 8, .055, ph),
              _ring((0, 0, h * .455), h * .134, h * .116, 28, 8, .034, ph),
              _ring((0, 0, h * .540), h * .128, h * .112, 28, 5, .016, ph)]
    cparts = [_loft(cr, cap_lo=False, cap_hi=False)]
    if kind == 'sari':   # the drape: a thin band from the left hip up across the chest and over the shoulder
        dr = [(-h * .120, h * .030, h * .560), (-h * .055, h * .080, h * .680), (h * .060, h * .066, h * .780),
              (h * .110, -h * .010, h * .820), (h * .070, -h * .085, h * .760)]
        rr2 = [h * .036, h * .040, h * .042, h * .038, h * .030]
        cparts.append(_tube(dr, rr2, 8))
    cl = _join(name + '_cloth', cparts, cm, coll, subsurf=2)
    sol = cl.modifiers.new('sol', 'SOLIDIFY'); sol.thickness = .006
    cl.parent = ob
    # hair: a shaped cap, plus a bun for sari / topknot for dhoti
    # hair sits just proud of the skull and starts behind the hairline, so it reads as hair and not a headband
    hr = [_ring((0, -.010, h * .918), h * .050, h * .058, 14), _ring((0, -.006, h * .940), h * .050, h * .061, 14),
          _ring((0, -.004, h * .962), h * .046, h * .056, 14), _ring((0, -.002, h * .982), h * .034, h * .040, 14),
          _ring((0, 0, h * .999), h * .013, h * .015, 14)]
    hv, hf = _loft(hr, cap_lo=False)
    bz = h * (.930 if kind == 'sari' else .996); by = -h * (.070 if kind == 'sari' else .012)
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
