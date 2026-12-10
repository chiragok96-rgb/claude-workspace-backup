# The three raths on Bada Danda: wheels, the wooden body, the striped cloth canopy, the crown; ropes and the devotees pulling.
import bpy, math
from geo import *
from people import _limb, _ball
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

RATHS = [  # name, x, wheels per side, height, canopy colours (main, accent)
    ('taladhwaja', 300, 7, 13.2, (.62, .05, .03), (.06, .30, .10)),     # Balabhadra: red and green, 14 wheels, black horses
    ('darpadalana', 262, 6, 12.9, (.62, .05, .03), (.05, .04, .04)),    # Subhadra: red and black, 12 wheels, red horses
    ('nandighosa', 222, 8, 13.7, (.66, .05, .03), (.92, .62, .06)),     # Jagannath: red and yellow, 16 wheels, white horses
]

def stripe_mat(name, a, b):
    """canopy cloth: the main colour, with narrow accent bands down the four corners (as on the real raths)"""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; L = nt.links; bs = N['Principled BSDF']
    tc = N.new('ShaderNodeTexCoord'); sep = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'], sep.inputs[0])
    at = N.new('ShaderNodeMath'); at.operation = 'ARCTAN2'; L.new(sep.outputs['Y'], at.inputs[0]); L.new(sep.outputs['X'], at.inputs[1])
    mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = 2 / math.pi; L.new(at.outputs[0], mu.inputs[0])
    ad = N.new('ShaderNodeMath'); ad.operation = 'ADD'; ad.inputs[1].default_value = .5; L.new(mu.outputs[0], ad.inputs[0])
    fr = N.new('ShaderNodeMath'); fr.operation = 'FRACT'; L.new(ad.outputs[0], fr.inputs[0])
    d = N.new('ShaderNodeMath'); d.operation = 'SUBTRACT'; d.inputs[1].default_value = .5; L.new(fr.outputs[0], d.inputs[0])
    ab = N.new('ShaderNodeMath'); ab.operation = 'ABSOLUTE'; L.new(d.outputs[0], ab.inputs[0])
    gt = N.new('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = .36; L.new(ab.outputs[0], gt.inputs[0])   # near a corner → accent
    mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs['A'].default_value = (*a, 1); mx.inputs['B'].default_value = (*b, 1); L.new(gt.outputs[0], mx.inputs['Factor'])
    L.new(mx.outputs['Result'], bs.inputs['Base Color']); bs.inputs['Roughness'].default_value = .72
    try: bs.inputs['Sheen Weight'].default_value = .6
    except Exception: pass
    return m

def wheel(R=1.1, w=.32, spokes=16):
    parts = []; n = 48
    rim = []
    for side in (-1, 1):
        for rr in (R, R * .86):
            rim.append([(rr * math.cos(2 * math.pi * i / n), side * w / 2, rr * math.sin(2 * math.pi * i / n)) for i in range(n)])
    V = [p for r in rim for p in r]; Fc = []
    def band(a, b): return [(a * n + i, a * n + (i + 1) % n, b * n + (i + 1) % n, b * n + i) for i in range(n)]
    Fc = band(0, 2) + band(2, 3) + band(3, 1) + band(1, 0); parts.append((V, Fc))
    for k in range(spokes):
        a = 2 * math.pi * k / spokes; ca, sa = math.cos(a), math.sin(a); V, Fc = [], []
        for r in (.18, R * .87):
            for dy, dz in ((-.05, -.04), (.05, -.04), (.05, .04), (-.05, .04)): V.append((r * ca - dz * sa, dy, r * sa + dz * ca))
        Fc = [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]; parts.append((V, Fc))
    hub = lathe([(.0, -.3), (.22, -.28), (.26, 0), (.22, .28), (0, .3)], 16); parts.append(([(x, z, y) for x, y, z in hub[0]], hub[1]))
    return merge(parts)

def horse(R_=1.0):
    """a carved wooden chariot horse, rearing forward (+x): body, neck, head, mane, four legs, tail"""
    P = []
    from people import _limb, _ball
    body = lathe([(0, -.95), (.32, -.8), (.42, -.3), (.4, .35), (.3, .8), (0, .95)], 14); P.append(([(z, y, x * .9 + 1.55) for x, y, z in body[0]], body[1]))
    P.append(_limb((.75, 0, 1.75), (1.15, 0, 2.45), .26, .17, 12))                       # neck
    P.append(_limb((1.12, 0, 2.5), (1.62, 0, 2.28), .16, .09, 12))                        # head
    P.append(_limb((1.25, .07, 2.62), (1.32, .09, 2.78), .04, .01, 6)); P.append(_limb((1.25, -.07, 2.62), (1.32, -.09, 2.78), .04, .01, 6))   # ears
    for sy in (-1, 1):
        P.append(_limb((.65, sy * .2, 1.35), (1.05, sy * .2, 1.0), .11, .07)); P.append(_limb((1.05, sy * .2, 1.0), (1.2, sy * .2, .62), .07, .05))   # forelegs raised
        P.append(_limb((-.7, sy * .2, 1.3), (-.95, sy * .22, .55), .13, .07)); P.append(_limb((-.95, sy * .22, .55), (-.85, sy * .22, .05), .07, .05))  # hind legs planted
    P.append(_limb((-.92, 0, 1.75), (-1.35, 0, 1.0), .09, .04))                           # tail
    V, Fc = merge(P); return [(x * R_, y * R_, z * R_) for x, y, z in V], Fc

def rath(M, C, name, x0, nw, H, ca, cb, t0, horse_col=(.9, .88, .84)):
    """a Rath Yatra chariot (after Nandighosa: ~13.7 m tall, 16 wheels of 7 ft): heavy wheels under a square wooden platform,
    a painted level of pillars and side-deity panels, and over it the great canopy: red and yellow cloth in vertical panels,
    flaring wide over the deck and rising in a temple-like curve to the gilt kalasha, the chakra and the flag; four rearing
    wooden horses, a charioteer and a ladder in front"""
    out = []; R = 1.07; L_ = 9.6; Wd = 9.6
    par = bpy.data.objects.new(name, None); C.objects.link(par); par.location = (x0, 0, 0)
    def add(nm, V, Fc, mat, t, smooth=False):
        ob = mesh_obj(f'{name}_{nm}', V, Fc, mat, C, smooth); ob.parent = par; out.append((ob, t)); return ob
    if f'horsewood_{name}' not in M: M[f'horsewood_{name}'] = mat_basic(f'horsewood_{name}', horse_col, .55)
    if 'panelpaint' not in M:
        M['panelpaint'] = [mat_basic(f'panel{i}', c, .6) for i, c in enumerate(((.42, .2, .08), (.85, .55, .1), (.55, .08, .05), (.32, .16, .07), (.8, .45, .1)))]
    wv, wf = wheel(R, .38, 16)
    for side in (-1, 1):
        for k in range(4):
            x = -L_ / 2 + 1.25 + k * (L_ - 2.5) / 3
            for yy in (Wd / 2 - .1, Wd / 2 - 1.5):
                add(f'wheel{side}{k}{yy:.0f}', [(a + x, b + side * yy, c + R) for a, b, c in wv], wf, M['wood'], t0 + .05 * k, True)
    zb = 2 * R + .05
    add('chassis', *boxv(-L_ / 2, -Wd / 2 + .55, zb, L_ / 2, Wd / 2 - .55, zb + .65), M['wood'], t0 + .45)
    add('deck', *boxv(-L_ / 2 - .25, -Wd / 2 - .25, zb + .65, L_ / 2 + .25, Wd / 2 + .25, zb + .95), M['rathpaint'], t0 + .55)
    add('deck_trim', *boxv(-L_ / 2 - .3, -Wd / 2 - .3, zb + .95, L_ / 2 + .3, Wd / 2 + .3, zb + 1.07), M['kalasha'], t0 + .6)
    zd = zb + 1.07; hp = 2.3
    # the painted level: carved pillars all round, and between them coloured panels of the side deities
    n = 6
    for side in range(4):
        for k in range(n + 1):
            u = -L_ / 2 + .25 + k * (L_ - .5) / n
            x, y = [(u, -Wd / 2 + .25), (u, Wd / 2 - .25), (-L_ / 2 + .25, u), (L_ / 2 - .25, u)][side]
            # Owner 2026-12-10: a pillar stood at y=0 on the FRONT face, dead in front of the Lord,
            # so no camera anywhere could see Him. A rath's front is open for darshan - the panels
            # were already skipped at side 3, k 2-3; the centre pillar goes too.
            if side == 3 and k == 3: continue
            pv_, pf_ = lathe([(.2, 0), (.24, .15), (.15, .3), (.17, hp * .5), (.13, hp * .8), (.2, hp - .15), (.24, hp)], 12); add(f'pil{side}{k}', [(a_ + x, b_ + y, c_ + zd) for a_, b_, c_ in pv_], pf_, M['wood'], t0 + .75, True)
            if k < n and not (side == 3 and k in (2, 3)):
                v = u + (L_ - .5) / n / 2; pw = .55
                x, y = [(v, -Wd / 2 + .22), (v, Wd / 2 - .22), (-L_ / 2 + .22, v), (L_ / 2 - .22, v)][side]
                ax = side < 2
                bx = boxv(x - pw, y - .06, zd + .5, x + pw, y + .06, zd + 1.9) if ax else boxv(x - .06, y - pw, zd + .5, x + .06, y + pw, zd + 1.9)
                add(f'panel{side}{k}', *bx, M['panelpaint'][(side * 3 + k) % 5], t0 + .8)
    add('sanctum', *boxv(-2.2, -2.2, zd, 2.2, 2.2, zd + hp - .2), M['rathpaint'], t0 + .9)
    add('cornice', *merge([boxv(-L_ / 2 - .35, -Wd / 2 - .35, zd + hp, L_ / 2 + .35, Wd / 2 + .35, zd + hp + .25), boxv(-L_ / 2 - .2, -Wd / 2 - .2, zd + hp + .25, L_ / 2 + .2, Wd / 2 + .2, zd + hp + .4)]), M['kalasha'], t0 + 1.0)
    zc = zd + hp + .4
    # The canopy, third attempt. It was an onion dome (2026-12-05: "cartoonish"), then a straight
    # tapered cone - and the cone, 8.4 m tall off a 4.05 m base, reads as a PARTY HAT, which is
    # what it was doing at 1:13 in v8. Neither is the Nandighosa. Her canopy is a BROAD, nearly
    # straight-sided drum of cloth, almost as wide as the deck, carrying most of its width right
    # up before it rounds over in a short shoulder to the kalasha - wide and heavy, not pointed.
    # So: a wider base (4.6 against a 4.8 m deck half-width), a shorter rise, and a profile that
    # holds above 78% of its radius for the first two thirds of the height.
    Hc = 8.6; Rm = 4.5; prof = [(4.15, -.3), (4.35, 0.0)]
    # 7.2 m over a 4.6 m base came out wider than it was tall and read as a dome again - back
    # toward the onion. 8.6 m holds the broad base but gives the cloth a real rise and a defined
    # crown under the kalasha, which is the Nandighosa's actual silhouette.
    KN = [(0, 1.0), (.20, .960), (.40, .900), (.55, .832), (.68, .748),
          (.78, .658), (.86, .548), (.92, .420), (.97, .255), (1, .11)]
    for k in range(1, 25):
        u = k / 24; j = max(i for i in range(len(KN) - 1) if KN[i][0] <= u); (u0, r0), (u1, r1) = KN[j], KN[j + 1]
        r = Rm * (r0 + (r1 - r0) * ((u - u0) / (u1 - u0)) ** 1.0); prof.append((r, u * Hc))
    cv, cf = lathe(prof, 32)
    add('canopy', [(a, b, c + zc) for a, b, c in cv], cf, M['stripe_' + name], t0 + 1.3)
    for hb in (.0, .45, .78):
        k_ = min(range(len(prof)), key=lambda i: abs(prof[i][1] - hb * Hc)); r = prof[k_][0] + .05; bv, bf = lathe([(r, 0), (r, .14)], 32)
        add(f'band{hb}', [(a, b, c + zc + hb * Hc) for a, b, c in bv], bf, M['kalasha'], t0 + 1.4)
    kv, kf = lathe([(.45, 0), (.85, .4), (.75, .9), (.35, 1.2), (.5, 1.35), (.1, 1.7)], 32); add('kalasha', [(a, b, c + zc + Hc) for a, b, c in kv], kf, M['kalasha'], t0 + 1.7, True)
    fv, ff = boxv(-.05, -.05, zc + Hc + 1.6, .05, .05, zc + Hc + 4.6); add('flagpole', fv, ff, M['wood'], t0 + 1.8)
    # the front hood: a pointed arch standing out over the deity, red with a gold rim
    hood = []
    for k in range(25):
        u = k / 24; yy = (u - .5) * 4.2; zz = 3.6 * (1 - abs(2 * u - 1) ** 1.6)
        hood.append([(Rm * .9, yy, zc - .6 + zz), (Rm * .9 + 1.0, yy * 1.05, zc - .6 + zz * 1.02)])
    V = [p for pr in hood for p in pr]; Fc = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(24)]
    rim = merge([_limb(hood[i][1], hood[i + 1][1], .09, .09, 6) for i in range(24)])
    hv_ = merge([(V, Fc)] + [(boxv(Rm * .9, -2.1, zc - .7, Rm * .9 + 1.0, 2.1, zc - .55))])
    ob = add('hood', *hv_, M['stripe_' + name], t0 + 1.35); sd = ob.modifiers.new('s', 'SOLIDIFY'); sd.thickness = .12
    add('hood_rim', *rim, M['kalasha'], t0 + 1.36, True)
    # garlands: red and yellow festoons sagging from the canopy rim, with tassels
    if 'festoonY' not in M: M['festoonY'] = mat_basic('festoonY', (.95, .7, .08), .6); M['festoonR'] = mat_basic('festoonR', (.75, .05, .04), .6)
    for side in range(4):
        for k in range(5):
            pts = []
            for j in range(9):
                u = -1 + 2 * (k + j / 8) / 5; sag = .55 * math.sin(math.pi * j / 8)
                q = (u * (L_ / 2 + .1), Wd / 2 + .15, zc - .05 - sag)
                pts.append([(q[0], q[1], q[2]), (-q[0], -q[1], q[2]), (q[1], -q[0], q[2]), (-q[1], q[0], q[2])][side])
            add(f'fest{side}{k}', *merge([_limb(pts[j], pts[j + 1], .08, .08, 6) for j in range(8)]), M['festoonY' if k % 2 else 'festoonR'], t0 + 1.45, True)
            add(f'tassel{side}{k}', *_ball((pts[0][0], pts[0][1], pts[0][2] - .3), .14), M['festoonR' if k % 2 else 'festoonY'], t0 + 1.45, True)
    # railing round the deck, and a wide stair rising to the front
    rail = []
    for side in range(4):
        for k in range(15):
            u = -1 + 2 * k / 14; q = (u * (L_ / 2 + .1), Wd / 2 + .1)
            if side == 3 and abs(u) < .3: continue
            x, y = [(q[0], q[1]), (q[0], -q[1]), (q[1], q[0]), (-q[1], q[0])][side]
            rail.append(_limb((x, y, zd), (x, y, zd + .8), .06, .06, 6))
    rail.append(boxv(-L_ / 2 - .2, -Wd / 2 - .2, zd + .8, L_ / 2 + .2, -Wd / 2, zd + .92)); rail.append(boxv(-L_ / 2 - .2, Wd / 2, zd + .8, L_ / 2 + .2, Wd / 2 + .2, zd + .92))
    rail.append(boxv(-L_ / 2 - .2, -Wd / 2, zd + .8, -L_ / 2, Wd / 2, zd + .92))
    add('railing', *merge(rail), M['rathpaint'], t0 + .95)
    # ———————— Sri Jagannath, Balabhadra and Subhadra on the deck, under the hood ————————
    # Owner 2026-12-09: "the Jagannath Lord what have u created?? don't kill me man". Owner
    # 2026-12-10, reversing the removal: "where is the deity? Where is Lord Jagannath? We cannot
    # see anything." So They are back - but NOT the v8 geometry he rejected, which was a sphere
    # face with two sphere eyes and a tube for a mouth. That read as a toy because it was sculpted
    # as a little person. The daru murti is not a person: it is a carved wooden column with a flat
    # PAINTED front, and the features are flat paint, so they are built flat here.
    #
    # Checked against sources rather than memory (2026-12-10), because getting this wrong is the
    # one thing in this film that can do real harm:
    #   - the eyes are THREE CONCENTRIC CIRCLES - red outer, white middle, black centre
    #   - Jagannath's eyes are ROUND; Balabhadra's and Subhadra's are OVAL
    #   - stump arms, no hands, at about eye level (Balabhadra's just below); NO legs on any of Them
    #   - Subhadra has no arms - only a trunk and a head
    #   - on the chariot They wear the Tahia, a tall inverted-heart floral headgear, not a crown
    #   - Jagannath dark, Balabhadra white, Subhadra yellow
    # Everything below the chest is cloth and garlands; only the face and the arms are bare.
    # Real daru heights: Jagannath about 1.5 m, Balabhadra taller, Subhadra shorter. The first pass
    # made Him 2.0 m with a 1.28 m Tahia - 2.95 m of murti inside a 2.3 m chamber, so the Tahia came
    # up THROUGH the cornice. These fit under it with the Tahia whole.
    PROP = {'nandighosa':  dict(col=(.042, .038, .046), H=1.58, hw=.46, round_=True,  arms=1.00),
            'taladhwaja':  dict(col=(.90, .88, .84),    H=1.72, hw=.44, round_=False, arms=1.10),
            'darpadalana': dict(col=(.88, .66, .14),    H=1.30, hw=.42, round_=False, arms=None)}[name]
    if 'deity_cloth' not in M:
        M['deity_cloth'] = mat_basic('deity_cloth', (.46, .06, .05), .62)
        M['eye_red']   = mat_basic('eye_red',   (.33, .035, .028), .46)
        M['eye_white'] = mat_basic('eye_white', (.96, .95, .91), .40)
        M['eye_black'] = mat_basic('eye_black', (.015, .015, .018), .40)
        M['tahia']     = mat_basic('tahia',     (.94, .93, .87), .78)
    if f'daru_{name}' not in M: M[f'daru_{name}'] = mat_basic(f'daru_{name}', PROP['col'], .44)
    H, hw = PROP['H'], PROP['hw']
    fx = L_ / 2 - 1.15          # the flat painted front stands this far back from the deck lip
    z0 = zd + .10               # the simhasana top
    FLAT = .17                  # the front is a plane; the back stays rounded (the daru is D-shaped in plan)

    def _daru(prof, mat, nm, t):
        """lathe the column, then clamp the +x side flat so the front is a painted plane"""
        V, Fc = lathe(prof, 28)
        V = [(fx - FLAT + min(a, FLAT), b, c + z0) for a, b, c in V]
        return add(nm, V, Fc, mat, t, True)

    # the cloth-wrapped trunk, and over it the bare painted head - one continuous log, no neck
    _daru([(hw * .66, .00), (hw * .78, H * .08), (hw * .84, H * .20), (hw * .90, H * .34),
           (hw * .94, H * .46)], M['deity_cloth'], 'deity_trunk', t0 + 1.90)
    # Owner 2026-12-10: "the lower half of the face is not properly created". It was not created at
    # all. The cloth trunk ended at H*.56 and the head began at H*.54, so the mouth at H*.565 sat
    # ON that seam - half of it painted onto red cloth, and no face below it. The face now runs
    # down to H*.44 and the trunk stops at H*.46, so there is a chin under the mouth.
    # Mitra (1984) and the Ashmolean's description of the Puri daru: a SQUARE FLAT HEAD with a
    # straight headline, merging into the chest - no neck, no ears. The profile is straight-sided.
    _daru([(hw * .94, H * .44), (hw * .99, H * .50), (hw * 1.02, H * .60), (hw * 1.02, H * .86),
           (hw * .99, H * .94), (hw * .80, H * .985), (hw * .40, H), (.0, H * 1.004)],
          M[f'daru_{name}'], 'deity_head', t0 + 1.92)

    def _paint(nm, cy, cz, r, mat, t, squash=1.0, proud=.004):
        """a flat painted disc on the front plane: a stub tube along +x, squashed in z if oval"""
        V, Fc = _limb((fx + proud, cy, cz), (fx + proud + .012, cy, cz), r, r, 26)
        V = [(a, b, cz + (c - cz) * squash) for a, b, c in V]
        return add(nm, V, Fc, mat, t, False)

    ez = z0 + H * .775                                   # the eyes sit high on the face
    sq = 1.0 if PROP['round_'] else .66                   # round for Jagannath, oval for the other two
    for sy in (-1, 1):
        for k, (rr_, mt) in enumerate(((.150, M['eye_red']), (.140, M['eye_white']), (.068, M['eye_black']))):
            _paint(f'deity_eye{sy}_{k}', sy * .205, ez, rr_, mt, t0 + 1.94, sq, .004 + k * .003)
    _paint('deity_tilaka', .0, ez + H * .100, .034, M['eye_white'], t0 + 1.94, 1.9, .006)
    # The lower half of the face. Mitra, Vol. II p.203, on the Puri image: "a big, heavily hooked
    # snout. Crescent-shaped mouth." Both were missing. The nose is face-coloured and proud of the
    # plane (it is carved, not painted); the mouth is a red crescent, cut by lapping a face-
    # coloured disc over the top of a red one, so the red that survives is a smile opening down.
    _paint('deity_nose', .0, ez - H * .085, .072, M[f'daru_{name}'], t0 + 1.94, 1.85, .018)
    _paint('deity_mouth', .0, z0 + H * .560, .200, M['eye_red'], t0 + 1.94, .34, .006)
    _paint('deity_mouth_cut', .0, z0 + H * .582, .195, M[f'daru_{name}'], t0 + 1.94, .34, .009)

    if PROP['arms'] is not None:                          # stump arms, no hands; Subhadra has none
        for sy in (-1, 1):
            az = z0 + PROP['arms']
            V, Fc = _limb((fx - .20, sy * hw * .70, az), (fx + .08, sy * (hw + .19), az + .02), .125, .092, 12)
            add(f'deity_arm{sy}', V, Fc, M[f'daru_{name}'], t0 + 1.96, True)

    # the Tahia: a tall inverted-heart of flowers, flat across the face - the silhouette that says
    # at a glance that this is the Lord on His chariot
    tv, tf = lathe([(.09, .0), (.28, .20), (.47, .46), (.55, .72), (.52, .95), (.39, 1.12), (.21, 1.23), (.0, 1.28)], 24)
    tz = z0 + H * 1.00
    th = max(.34, min(.62, (zd + hp - .14) - tz)) / 1.28      # the Tahia stops short of the cornice
    add('deity_tahia', [(fx - FLAT + a * .30, b, c * th + tz) for a, b, c in tv], tf, M['tahia'], t0 + 1.98, True)

    # heavy garlands over the chest
    gl = []
    for st in range(3):
        rg, gz = hw * .92 + st * .07, z0 + H * .40 - st * .11
        gl.append(merge([_limb((fx - FLAT + rg * math.cos(a0) * .55, rg * math.sin(a0) * 1.12, gz - .20 * math.cos(a0) ** 2),
                               (fx - FLAT + rg * math.cos(a0 + .34) * .55, rg * math.sin(a0 + .34) * 1.12, gz - .20 * math.cos(a0 + .34) ** 2),
                               .062, .062, 6) for a0 in [i * .34 - 1.60 for i in range(10)]]))
    add('deity_garland', *merge(gl), M['festoonY'], t0 + 2.00, True)

    # Owner's dark face under a closed hood renders as a hole, so the hood carries a motivated warm
    # fill - the butter lamps that really do burn on the chariot deck.
    _ld = bpy.data.lights.new(f'deitykey_{name}', 'AREA'); _ld.shape = 'DISK'; _ld.size = 3.2
    _ld.energy = 120   # 260 lit the daru to grey; He is black, and should read black; _ld.color = (1.0, .95, .88)
    _lo = bpy.data.objects.new(f'{name}_deitykey', _ld); C.objects.link(_lo)
    _lo.visible_camera = False      # it lights Him; it must never render as a bright slab in shot
    _lo.location = (fx + 3.4, 0, z0 + H * .82); _lo.rotation_euler = (0, 1.44, 0); _lo.parent = par
    out.append((_lo, t0 + 1.90))
    return par, out, L_

def ropes(M, C, name, x_front, length, ys=(-3.6, -1.2, 1.2, 3.6)):
    out = []
    for i, y in enumerate(ys):
        pts = []
        for k in range(40):
            u = k / 39; x = x_front + u * length; z = .9 * (1 - u) ** 2 + .9 + .12 * math.sin(u * 9)
            pts.append((x, y + .6 * math.sin(u * 3 + i), z * (1 - u * .1)))
        rings = []
        for x, y_, z in pts: rings.append([(x, y_ + .07 * math.cos(2 * math.pi * j / 8), z + .07 * math.sin(2 * math.pi * j / 8)) for j in range(8)])
        V, Fc = loft(rings); ob = mesh_obj(f'{name}_rope{i}', V, Fc, M['rope'], C, True); out.append(ob)
    return out
