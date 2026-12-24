# ——— 7. boats (reference page 11): curved plank hull, scrolled ends, square cotton sail with seams, stone on deck ———
wood = mat_basic('boatwood', (.17, .09, .045), .75); rope = mat_basic('rope', (.36, .25, .13), .9)
N, L = wood.node_tree.nodes, wood.node_tree.links; b = N['Principled BSDF']; tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.5, 6, 6); ns = N.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value = 2.5; ns.inputs['Detail'].default_value = 5
rp = N.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].color = (.065, .032, .016, 1); rp.color_ramp.elements[1].color = (.30, .165, .08, 1); L.new(tc.outputs['Object'], mp.inputs[0]); L.new(mp.outputs[0], ns.inputs['Vector']); L.new(ns.outputs['Fac'], rp.inputs[0]); L.new(rp.outputs[0], b.inputs['Base Color'])
sailm = mat_basic('cotton', (.74, .63, .46), .9); N, L = sailm.node_tree.nodes, sailm.node_tree.links; b = N['Principled BSDF']; tc = N.new('ShaderNodeTexCoord'); ns = N.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value = .9; ns.inputs['Detail'].default_value = 6
rp = N.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position = .3; rp.color_ramp.elements[0].color = (.42, .31, .19, 1); rp.color_ramp.elements[1].position = .62; rp.color_ramp.elements[1].color = (.80, .70, .53, 1); L.new(tc.outputs['Object'], ns.inputs['Vector']); L.new(ns.outputs['Fac'], rp.inputs[0]); L.new(rp.outputs[0], b.inputs['Base Color'])
def boat_parts():
    Lh, BB = 18.0, 4.8; nl = 48; W = []; Sg = []
    def sec(t):
        a = abs(t); return BB / 2 * max(.015, (1 - a ** 2.6)) ** .7, 1.9 + 2.6 * a ** 2.6, .0 + 2.3 * a ** 3.6     # half beam, gunwale z, keel z
    planks = 8; rings = []
    for i in range(nl + 1):                       # clinker hull: each plank overlaps the next as a small step
        t = -1 + 2 * i / nl; w, zg, zk = sec(t); half = []
        for p in range(planks):
            for u, o in ((p / planks, .07), ((p + 1) / planks, .0)):
                a = u * pi / 2; half.append((w * math.sin(a) ** .8 + o * min(1, w), zk + (zg - zk) * (1 - math.cos(a)) ** .85))
        rings.append([(t * Lh / 2, -y, z) for y, z in reversed(half)] + [(t * Lh / 2, y, z) for y, z in half])
    m = len(rings[0]); V = [p for r in rings for p in r]; F_ = [(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(nl) for j in range(m - 1)]; W.append((V, F_))
    for s in (-1, 1): W.append(tube([(t * Lh / 2, s * (sec(t)[0] + .06), sec(t)[1]) for t in [-1 + 2 * i / 40 for i in range(41)]], .11, 8))
    dk = [(t * Lh / 2, sec(t)[0] * .97) for t in [-.86 + 1.72 * i / 24 for i in range(25)]]; W.append(([(x, -y, 1.25) for x, y in dk] + [(x, y, 1.25) for x, y in dk], [(i, i + 1, i + 26, i + 25) for i in range(24)]))
    for i in range(9): t = -.8 + .2 * i; w, zg, _ = sec(t); W.append(boxv(t * 9 - .09, -w, zg - .3, t * 9 + .09, w, zg - .16))
    for s in (-1, 1):                              # stem and stern posts ending in a scroll
        pts = [(s * 9 * q, 0, sec(q)[2] + .0) for q in (.55, .7, .82, .92, 1.0)] + [(s * 9.35, 0, 3.4), (s * 9.5, 0, 4.7), (s * 9.42, 0, 5.4)]
        for i in range(18): a = i / 17 * 3.1 * pi; q = .5 * (1 - i / 21); pts.append((s * (8.95 + q * math.cos(a)), 0, 5.45 + q * math.sin(a)))
        W.append(tube(pts, [.1, .13, .16, .2, .23, .23, .21, .19] + [.17 - .006 * i for i in range(18)], 10))
    W.append(tube([(1.2, 0, 1.1), (1.2, 0, 12.6)], [.17, .1], 10)); tilt = .10
    W.append(tube([(1.45, -4.3, 11.3 - 4.3 * tilt), (1.45, 4.3, 11.3 + 4.3 * tilt)], .1, 8)); W.append(tube([(1.45, -3.8, 3.7), (1.45, 3.8, 3.7)], .08, 8))
    W += [boxv(-8.8, 1.0, -.7, -8.0, 1.12, 1.2), tube([(-8.4, 1.06, 1.0), (-7.4, .9, 4.4)], .07, 6)]
    Rp = []
    for x in (8.8, -8.8): Rp.append(tube([(1.2, 0, 12.4), (x, 0, 4.4)], .035, 5))
    for s in (-1, 1): Rp += [tube([(1.2, 0, 11.9), (x, s * sec(x / 9)[0], sec(x / 9)[1])], .035, 5) for x in (.1, -1.6)]; Rp.append(tube([(1.45, s * 4.2, 11.3 + s * 4.2 * tilt), (-6.5, s * 1.4, 2.9)], .03, 5))
    SV, SF = [], []; q = 30
    for i in range(q + 1):
        for j in range(q + 1):
            u, v = j / q * 2 - 1, i / q; y = u * (3.7 + .35 * v); z0, z1 = 3.75, 11.2 + y * tilt; bel = 1.5 * math.sin(pi * (.08 + .84 * v)) * (1 - u * u) ** .6 + .05 * math.sin(u * 23 + v * 3) * (1 - v * .4)
            SV.append((1.55 + bel, y, z0 + (z1 - z0) * v))
    SF = [(i * (q + 1) + j, i * (q + 1) + j + 1, (i + 1) * (q + 1) + j + 1, (i + 1) * (q + 1) + j) for i in range(q) for j in range(q)]
    seams = [tube([tuple(Vector(SV[i * (q + 1) + j]) + Vector((.012, 0, 0))) for i in range(q + 1)], .022, 5) for j in (6, 12, 18, 24)]
    St = []
    for x, y, sx, sy, h, a in ((-1.4, -.55, .75, .5, .95, .1), (-1.2, .75, .8, .5, .8, -.08), (-3.2, 0, .85, .75, 1.15, .05), (-5.0, -.3, .7, .65, .85, .2), (3.6, .2, .85, .8, 1.1, -.12), (5.3, -.1, .65, .6, .8, .1), (-2.3, .1, .6, .5, 1.9, -.2)):
        P = boxv(-sx, -sy, 0, sx, sy, h); c, s_ = math.cos(a), math.sin(a); St.append(([(px * c - py * s_ + x, px * s_ + py * c + y, pz + 1.26) for px, py, pz in P[0]], P[1]))
    return W, Rp, (SV, SF), seams, St
bw, br, bs, bsm, bst = boat_parts()
def mk(n, P, m, bev=0):
    V, Fc = merge(P); me = D.meshes.new('boat_' + n); me.from_pydata([tuple(v) for v in V], [], [tuple(f) for f in Fc]); me.validate(); me.materials.append(m); me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(35)); return me
BM = [mk('wood', bw, wood), mk('rope', br, rope), mk('sail', [bs], sailm), mk('seam', bsm, rope), mk('stone', bst, MT['lite'])]
spots = [(o.name.split('_')[0], o.location.copy(), o.rotation_euler.z) for o in O if o.name.startswith('boat') and o.name.endswith('_hull')]
def tree(o): return [o] + [q for c in o.children for q in tree(c)]
for nm, loc, rz in spots:
    for o in tree(O[nm + '_hull']): D.objects.remove(o)
    root = O.new(nm + '_hull', BM[0]); CX.objects.link(root); root.location = (loc.x, loc.y, -.95); root.rotation_euler = (R.uniform(-.02, .02), 0, rz)
    for me in BM[1:]: o = O.new(nm + '_' + me.name, me); CX.objects.link(o); o.parent = root
    bv = root.modifiers.new('s', 'SOLIDIFY'); bv.thickness = .03

# ——— 8. the lamp (reference page 12): a spouted clay bowl, oil, wick, and a real flame shape ———
def mat_flame():
    m = D.materials.new('flame'); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; N.clear(); out = N.new('ShaderNodeOutputMaterial'); tc = N.new('ShaderNodeTexCoord'); sp = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'], sp.inputs[0])
    r = N.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].color = (.05, .10, .55, 1); e[1].color = (1, .30, .03, 1)
    for p, c in ((.12, (.9, .30, .06, 1)), (.3, (1, .74, .32, 1)), (.62, (1, .62, .18, 1))): q = e.new(p); q.color = c
    L.new(sp.outputs['Z'], r.inputs[0]); em = N.new('ShaderNodeEmission'); em.inputs['Strength'].default_value = 2.6; L.new(r.outputs[0], em.inputs[0]); tr = N.new('ShaderNodeBsdfTransparent'); lw = N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .35
    mx = N.new('ShaderNodeMixShader'); L.new(lw.outputs['Facing'], mx.inputs[0]); L.new(em.outputs[0], mx.inputs[1]); L.new(tr.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], out.inputs[0]); return m
clay = mat_basic('terracotta', (.36, .11, .045), .8); oil = mat_basic('oil', (.20, .085, .02), .22); wick = mat_basic('wick', (.5, .4, .25), .9)
sp_ = lambda th, z: 1 + .34 * max(0, math.cos(th)) ** 14 * min(1, z / .2)
bowl = lathe([(.0, 0), (.26, 0), (.28, .03), (.42, .14), (.53, .27), (.56, .36), (.53, .375), (.49, .34), (.38, .2), (.2, .1), (0, .08)], 96, sp_)
oils = lathe([(0, .285), (.2, .285), (.44, .286)], 96, lambda th, z: 1 + .25 * max(0, math.cos(th)) ** 14)
fl = [(0, 0), (.03, .012), (.052, .045), (.062, .09), (.06, .14), (.048, .21), (.032, .28), (.017, .345), (.006, .4), (0, .43)]
for nm, P, m in (('diyahero_bowl', bowl, clay), ('diyahero_oil', oils, oil), ('diyahero_wick', tube([(-.1, 0, .3), (.3, .02, .315), (.6, 0, .35), (.67, 0, .42)], .026, 8), wick), ('diyahero_flame', off(lathe(fl, 32), .67, 0, .4), mat_flame())):
    me = D.meshes.new(nm); me.from_pydata([tuple(v) for v in P[0]], [], [tuple(f) for f in P[1]]); me.materials.append(m); me.shade_smooth(); o = O.new(nm, me); CX.objects.link(o)
O['diyahero_flame'].visible_shadow = False

# ——— 9. the wheel (reference page 5): vine-carved rim, 8 leaf-shaped broad spokes with ringed medallions, 8 beaded thin spokes, turned hub ———
def lathey(prof, seg=128, rib=None): P = lathe(prof, seg, rib); return [(x, z, -y) for x, y, z in P[0]], P[1]
def ringt(cx, cz, y, r, t, seg=48): return tube([(cx + r * math.cos(2 * pi * i / seg), y, cz + r * math.sin(2 * pi * i / seg)) for i in range(seg + 1)], t, 6)
def wheel6():
    R0 = 1.66; P = []
    P.append(lathey([(1.30, -.24), (1.76, -.24), (1.76, .20), (1.72, .24), (1.64, .24), (1.64, .19), (1.39, .19), (1.39, .24), (1.32, .24), (1.30, .20), (1.30, -.24)], 160))
    for r, t in ((1.685, .02), (1.35, .018)):
        c = int(2 * pi * r / .058); P += [ell((r * math.cos(2 * pi * i / c), .245, r * math.sin(2 * pi * i / c)), (.024, .022, .024), 6, 5) for i in range(c)]
    v = vine(1.0, .25); n = 20; r0 = 1.39                                 # the scroll band bent round the rim
    for k in range(n):
        P.append(([((r0 + z) * math.cos(2 * pi * (k + x) / n), .19 + y * 1.0, (r0 + z) * math.sin(2 * pi * (k + x) / n)) for x, y, z in v[0]], [tuple(reversed(f)) for f in v[1]]))
    LF = [(.30, .075), (.45, .085), (.62, .115), (.78, .175), (.90, .215), (1.0, .215), (1.1, .165), (1.2, .105), (1.33, .13)]
    for i in range(16):
        a = 2 * pi * i / 16; ca, sa = math.cos(a), math.sin(a); rot = lambda Q: ([(x * ca - z * sa, y, x * sa + z * ca) for x, y, z in Q[0]], Q[1])
        if i % 2 == 0:
            poly = [(x, w) for x, w in LF] + [(x, -w) for x, w in reversed(LF)]; m = len(poly)
            P.append(rot(loft([[(x, -.15, z) for x, z in poly], [(x, .13, z) for x, z in poly], [(.95 + (x - .95) * .985, .15, z * .9) for x, z in poly]])))
            for s in (-1, 1):
                P.append(rot(tube([(x, .15, s * (w - .022)) for x, w in LF], .013, 6)))
                for x, w in ((.42, .03), (.52, .035), (.62, .045), (1.2, .035), (1.27, .04)): P.append(rot(ell((x, .15, s * w), (.04, .018, .018), 7, 5, Matrix.Rotation(-.5 * s, 3, 'Y'))))
            P.append(rot(tube([(.36, .15, 0), (.74, .15, 0)], .01, 6))); P.append(rot(lathe_at(.95)))
            for r, t in ((.165, .016), (.128, .010)): P.append(rot(ringt(.95, 0, .19, r, t)))
            P += [rot(ell((.95 + .147 * math.cos(2 * pi * j / 22), .19, .147 * math.sin(2 * pi * j / 22)), (.013,) * 3, 6, 5)) for j in range(22)]
            ro = rosette(.115, 10); P.append(rot(([(x + .95, y + .185, z) for x, y, z in ro[0]], ro[1])))
        else:
            P.append(rot(tube([(.3, 0, 0), (1.33, 0, 0)], .022, 8))); P += [rot(ell((.40 + j * .062, 0, 0), (.031, .042, .042), 9, 6)) for j in range(15)]
    P.append(lathey([(0, -.24), (.36, -.24), (.36, .16), (.40, .18), (.40, .24), (.36, .27), (.33, .27), (.33, .33), (.35, .36), (.33, .40), (.26, .43), (.25, .46), (.17, .47), (.17, .62), (.2, .64), (.2, .70), (.16, .73), (.10, .74), (.09, .77), (0, .78)], 96))
    P += [ell((.385 * math.cos(2 * pi * j / 40), .21, .385 * math.sin(2 * pi * j / 40)), (.024,) * 3, 6, 5) for j in range(40)]
    for j in range(16): a = 2 * pi * j / 16; P.append(ell((.295 * math.cos(a), .41, .295 * math.sin(a)), (.055, .03, .028), 8, 6, Matrix.Rotation(-a, 3, 'Y')))
    P.append(boxv(-.03, .53, -.25, .03, .59, .25)); return P
def lathe_at(x): Q = lathey([(0, .1), (.19, .1), (.19, .185), (.17, .19), (0, .185)], 48); return [(a + x, b, c) for a, b, c in Q[0]], Q[1]
W6 = mod('wheel6', wheel6(), 'lite')
for o in O:
    if o.name.startswith('wheel_'):
        o.data = W6
        for m in list(o.modifiers): o.modifiers.remove(m)
print('wheel', len(W6.vertices))
