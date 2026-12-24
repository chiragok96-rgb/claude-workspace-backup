# v6: carved detail studied from the owner's reference pack (projects/konark/reference). Opens v5, adds geometry, saves v6.
# Every ornament is a linked duplicate of a small module (x = along the wall, y = outward, z = up). No human figures.
import bpy, math, sys, os, random
from mathutils import Vector, Matrix
sys.path.insert(0, '/home/user/konark')
from geo import *
import temple as TP
HERE = '/home/user/konark/'
bpy.ops.wm.open_mainfile(filepath=HERE + 'konark_v5.blend')
D = bpy.data; O = D.objects; CT = D.collections['temple']; CX = D.collections['extras']
MT = {k: D.materials[v] for k, v in dict(stone='khondalite', dark='khondalite_dark', carve='carved', lite='khondalite_lite', frieze='frieze').items()}
pi = math.pi; R = random.Random(6)
PX0, PX1, PHW, PH, DX, JX, JW = -40.0, 32.0, 18.0, 4.0, -20.5, 14.0, 14.4
NX, NHW, NPH = 62.0, 10.5, 4.2

# ——— materials: no wave stripes; a warmer khondalite, cavities darkened by a cheap AO so relief reads ———
for k, m in MT.items():
    N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']
    for n in list(N):
        if n.type in ('TEX_WAVE', 'TEX_BRICK', 'TEX_VORONOI'): N.remove(n)
    nm = [n for n in N if n.type == 'NORMAL_MAP'][0]; L.new(nm.outputs[0], b.inputs['Normal'])
    for n in list(N):
        if n.type == 'BUMP': N.remove(n)
    if k in ('carve', 'frieze'):   # bypass the pattern-darkening multiply (last colour mix)
        last = b.inputs['Base Color'].links[0].from_node; L.new(last.inputs['A'].links[0].from_socket if last.inputs['A'].links else [i for i in last.inputs if i.type == 'RGBA' and i.links][0].links[0].from_socket, b.inputs['Base Color'])
    src = b.inputs['Base Color'].links[0].from_socket
    w = N.new('ShaderNodeMix'); w.data_type = 'RGBA'; w.blend_type = 'MULTIPLY'; w.inputs[0].default_value = 1
    ca, cb = [i for i in w.inputs if i.type == 'RGBA']; L.new(src, ca); cb.default_value = (1.04, .76, .58, 1)
    ao = N.new('ShaderNodeAmbientOcclusion'); ao.samples = 4; ao.inputs['Distance'].default_value = .35
    rm = N.new('ShaderNodeMapRange'); rm.inputs['From Min'].default_value = .25; rm.inputs['From Max'].default_value = .95; rm.inputs['To Min'].default_value = .3; rm.inputs['To Max'].default_value = 1.05
    L.new(ao.outputs['AO'], rm.inputs['Value']); cc = N.new('ShaderNodeCombineColor'); [L.new(rm.outputs[0], cc.inputs[i]) for i in range(3)]
    w2 = N.new('ShaderNodeMix'); w2.data_type = 'RGBA'; w2.blend_type = 'MULTIPLY'; w2.inputs[0].default_value = 1
    a2, b2 = [i for i in w2.inputs if i.type == 'RGBA']; L.new([o for o in w.outputs if o.type == 'RGBA'][0], a2); L.new(cc.outputs[0], b2)
    L.new([o for o in w2.outputs if o.type == 'RGBA'][0], b.inputs['Base Color'])

# ——— module kit ———
def ell(c, r, seg=10, rings=6, rot=None):
    P = lathe([(math.sin(pi * i / rings) + 1e-4, -math.cos(pi * i / rings)) for i in range(rings + 1)], seg); Q = []
    for x, y, z in P[0]:
        p = Vector((x * r[0], y * r[1], z * r[2]))
        if rot: p = rot @ p
        Q.append((p.x + c[0], p.y + c[1], p.z + c[2]))
    return Q, P[1]
def tube(pts, rad, seg=6):
    """round tube through 3D points; rad scalar or list"""
    rings = []; n = len(pts); pts = [Vector(p) for p in pts]
    for i, p in enumerate(pts):
        t = (pts[min(i + 1, n - 1)] - pts[max(i - 1, 0)]).normalized(); s = t.cross(Vector((0, 1, 0)));
        if s.length < .05: s = t.cross(Vector((1, 0, 0)))
        s.normalize(); u = s.cross(t); r = rad[i] if isinstance(rad, (list, tuple)) else rad
        rings.append([tuple(p + s * r * math.cos(2 * pi * j / seg) + u * r * math.sin(2 * pi * j / seg)) for j in range(seg)])
    return loft(rings)
def yface(P, y=0):   # lathe about z → about the outward axis y
    return [(x, z + y, -yy) for x, yy, z in P[0]], P[1]
def off(P, dx=0, dy=0, dz=0, s=1): return [(x * s + dx, y * s + dy, z * s + dz) for x, y, z in P[0]], P[1]
def sbox(x0, z0, x1, z1, d, y0=-.05): return boxv(x0, y0, z0, x1, d, z1)
def mod(name, parts, mat='lite', bev=0, smooth=True):
    V, F_ = merge(parts); me = D.meshes.new('m_' + name); me.from_pydata([tuple(v) for v in V], [], [tuple(f) for f in F_]); me.validate(); me.materials.append(MT[mat])
    import bmesh
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if bev:
        E = [e for e in bm.edges if len(e.link_faces) == 2 and e.calc_face_angle(0) > 1.2]; bmesh.ops.bevel(bm, geom=E, offset=bev, segments=1, affect='EDGES')
    bm.to_mesh(me); bm.free()
    if smooth: me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(38))
    return me
def rosette(r, petals=12, d=1.0):
    P = [yface(lathe([(r, 0), (r, .10 * r), (r * .92, .17 * r), (r * .84, .10 * r), (r * .82, .04 * r), (0, .04 * r)], 32))]
    for ring_, (rr, L_, n) in enumerate([(.56, .25, petals), (.31, .17, 8)]):
        for i in range(n):
            a = 2 * pi * (i + .5 * ring_) / n
            P.append(ell((r * rr * math.cos(a), r * (.08 + .1 * ring_), r * rr * math.sin(a)), (r * L_, r * .12, r * L_ * .5), 8, 6, Matrix.Rotation(-a, 3, 'Y')))
    P.append(ell((0, r * .2, 0), (r * .15, r * .16, r * .15), 12, 6)); return merge(P)
def vine(L_=1.0, h=.3):
    P = [sbox(0, 0, L_, h * .1, .035), sbox(0, h * .9, L_, h, .035)]; n = 25
    P.append(tube([(L_ * i / n, .02, h * .5 + h * .27 * math.sin(2 * pi * i / n)) for i in range(n + 1)], h * .05))
    for s, x in ((1, .25), (-1, .75)):      # a curling tendril in each bay, with leaves
        c = Vector((L_ * x, .02, h * (.5 - .06 * s))); pts = []; rr = []
        for i in range(19): a = s * (i / 18 * 3.4 * pi) ; q = h * .27 * (1 - i / 20); pts.append((c.x + q * math.cos(a), .025 + .02 * i / 18, c.z - s * 0 + q * math.sin(a))); rr.append(h * .05)
        P.append(tube(pts, rr)); P.append(ell((c.x, .04, c.z), (h * .07, .035, h * .07), 8, 5))
        for a in (.6, 2.1, 3.9, 5.4): P.append(ell((c.x + L_ * .17 * math.cos(a), .02, c.z + h * .3 * math.sin(a)), (h * .11, .03, h * .055), 7, 5, Matrix.Rotation(-a, 3, 'Y')))
    return merge(P)
def beads(L_=1.0, r=.035, n=10): return merge([ell((L_ * (i + .5) / n, r * .5, 0), (L_ / n * .46, r, r), 7, 5) for i in range(n)])
def cush(z, h, w, d):    # a rounded horizontal moulding band (rope cushion) of half-width w, projection d
    n = 7; sec = [(d * math.sin(pi * i / (n - 1)) ** .6, z + h * i / (n - 1)) for i in range(n)]; rings = []
    for x in (-w - d * .5, w + d * .5): rings.append([(x, -.05, z + h)] + [(x, -.05, z)] + [(x, y, zz) for y, zz in sec])
    return loft(rings)
def pilaster(w=.3, h=1.0, d=.2):
    """height h; banded base, fluted shaft, belt with rosette, banded capital (reference pages 3 and 6)"""
    P = [sbox(-w * 1.25, 0, w * 1.25, h * .035, d * 1.35)]
    for i, (q, f) in enumerate([(.035, 1.2), (.075, 1.3), (.115, 1.1)]): P.append(cush(h * q, h * .036, w * f, d * 1.25 - .02 * i))
    P.append(sbox(-w, h * .15, w, h * .82, d * .72))
    for i in range(4): x = w * (-.72 + .48 * i); P.append(tube([(x, d * .72, h * .17), (x, d * .72, h * .44)], w * .17)); P.append(tube([(x, d * .72, h * .58), (x, d * .72, h * .8)], w * .17))
    P += [cush(h * .45, h * .025, w * 1.1, d), cush(h * .555, h * .025, w * 1.1, d), off(rosette(min(w * .85, h * .05)), 0, d * .74, h * .515)]
    for i, (q, f) in enumerate([(.82, 1.05), (.858, 1.18), (.896, 1.3)]): P.append(cush(h * q, h * .036, w * f, d * (1.05 + .15 * i)))
    P.append(sbox(-w * 1.45, h * .935, w * 1.45, h, d * 1.6)); return merge(P)
def niche(w=1.0, h=2.2, d=.16):
    """half-width w: beaded frame, cusped arch, rosettes, and a stepped mini-roof with a small ribbed crown on top"""
    P = []; t = w * .16; H = h * .74
    for s in (-1, 1): P += [sbox(min(s * w, s * (w - t)), 0, max(s * w, s * (w - t)), H, d), off(([(z, y, x) for x, y, z in beads(H, w * .035, 22)[0]], beads(H, w * .035, 22)[1]), s * (w - t * .5), d, 0)]
    P += [sbox(-w * 1.1, 0, w * 1.1, h * .05, d * 1.3), sbox(-w, H, w, H + h * .04, d * 1.15)]
    a0 = w - t; zc = H - a0 * .95                      # cusped spandrel: face with an arch cut (built as strips)
    n = 28
    for i in range(n):
        x0, x1 = -a0 + 2 * a0 * i / n, -a0 + 2 * a0 * (i + 1) / n; u = abs((x0 + x1) / 2) / a0
        zt = zc + a0 * .8 * math.sqrt(max(0, 1 - u * u)) - a0 * .07 * abs(math.sin(5 * math.acos(min(1, u)))) ; P.append(sbox(x0, zt, x1, H, d * .55))
    P += [off(rosette(a0 * .36), 0, 0, h * .2), off(rosette(a0 * .3), 0, 0, zc + a0 * .12)]
    for s in (-1, 1): P.append(off(rosette(a0 * .13), s * a0 * .78, d * .55, H - a0 * .2))
    z = H + h * .04
    for i, f in enumerate((1.14, .92, .68, .44)): P.append(cush(z, h * .038, w * f, d * (1.5 - .2 * i))); z += h * .042
    P.append(off(lathe([(w * .1, 0), (w * .26, h * .012), (w * .3, h * .03), (w * .24, h * .05), (w * .07, h * .062), (w * .1, h * .075), (.004, h * .1)], 20, TP.rib_amalaka(10, .16)), 0, d * .5, z)); return merge(P)
def chaitya(w=1.0):
    """the horseshoe 'bho' medallion: beaded ring, lotus, side scrolls and a crest"""
    P = [off(rosette(w * .5), 0, .02, 0)]
    for r, t in ((.62, .07), (.78, .05)): P.append(tube([(w * r * math.sin(a), .06, w * r * math.cos(a)) for a in [(-2.5 + 5 * i / 40) for i in range(41)]], w * t, 8))
    for i in range(23): a = -2.4 + 4.8 * i / 22; P.append(ell((w * .7 * math.sin(a), .1, w * .7 * math.cos(a)), (w * .035,) * 3, 6, 5))
    for s in (-1, 1): P.append(tube([(s * w * (.86 + .22 * math.cos(q) * (1 - q / 14)), .06, w * (-.62 + .22 * math.sin(q) * (1 - q / 14))) for q in [i * .45 for i in range(22)]], w * .05))
    P.append(ell((0, .08, w * .95), (w * .12, .1, w * .2), 8, 6)); P.append(sbox(-w * 1.1, -w * .98, w * 1.1, -w * .84, .16)); return merge(P)
def minitower(h=3.0, w=.8):
    """a miniature spire standing in relief on the tower"""
    P = [sbox(-w * 1.1, 0, w * 1.1, h * .05, w * .75), sbox(-w, h * .05, w, h * .25, w * .6), sbox(-w * 1.1, h * .25, w * 1.1, h * .29, w * .75), sbox(-w * .4, h * .08, w * .4, h * .22, w * .7)]
    z = h * .29
    for i in range(11): u = i / 11; f = w * (1 - .5 * u ** 2.2); P.append(cush(z, h * .046, f, w * .6 * (1 - .45 * u ** 2))); P.append(sbox(-f * .3, z, f * .3, z + h * .046, w * .72 * (1 - .4 * u ** 2))); z += h * .046
    P.append(off(lathe([(w * .3, 0), (w * .3, h * .03), (w * .62, h * .05), (w * .7, h * .075), (w * .6, h * .1), (w * .25, h * .115), (w * .12, h * .13), (w * .2, h * .15), (.01, h * .19)], 24, TP.rib_amalaka(12, .14)), 0, w * .15, z)); return merge(P)
def elephant():     # 1 m tall, walking towards +x, in half relief
    q = lambda a: Matrix.Rotation(a, 3, 'Y')
    P = [ell((0, .16, .62), (.5, .26, .32), 16, 10), ell((.12, .16, .7), (.32, .24, .29), 14, 8), ell((.56, .18, .74), (.2, .19, .23), 14, 8), ell((.42, .36, .7), (.15, .05, .22), 12, 8, q(.25))]
    for x, dx in ((-.33, -.06), (-.16, .05), (.2, -.05), (.36, .07)): P.append(tube([(x, .2, .5), (x + dx * .4, .2, .25), (x + dx, .2, 0)], [.12, .095, .1], 10))
    P.append(tube([(.68, .2, .72), (.78, .2, .55), (.8, .2, .35), (.78, .2, .16), (.86, .2, .08)], [.1, .085, .07, .055, .04], 10)); P.append(tube([(.68, .32, .6), (.8, .34, .52), (.9, .33, .55)], [.035, .028, .01], 8)); P.append(tube([(-.48, .16, .72), (-.56, .16, .5), (-.55, .16, .3)], [.03, .025, .03], 6)); return merge(P)
K = {'pil': mod('pil', [pilaster()], bev=0), 'niche': mod('niche', [niche()]), 'vine': mod('vine', [vine()]), 'ros': mod('ros', [rosette(1.0)]), 'bead': mod('bead', [beads()]),
     'chai': mod('chai', [chaitya()]), 'tower': mod('tower', [minitower()], 'stone'), 'ele': mod('ele', [elephant()]),
     'dent': mod('dent', [merge([boxv(.07 + i * .2, -.05, 0, .17 + i * .2, .09, .16) for i in range(5)])], 'stone'),
     'bhumi': mod('bhumi', [lathe([(.5, 0), (.9, .06), (1.04, .2), (1.06, .32), (.96, .46), (.5, .55)], 48, TP.rib_amalaka(18, .16))]),
     'roll': mod('roll', [cush(0, 1, .5, .5)], 'stone')}
cnt = [0]
def put(name, k, x, y, z, n, sx=1, sy=1, sz=1, dy=0):
    """place a module with its +y along the unit outward normal n"""
    cnt[0] += 1; ob = O.new('%s_o%d' % (name, cnt[0]), K[k]); CT.objects.link(ob); ob.location = (x + n[0] * dy, y + n[1] * dy, z)
    ob.rotation_euler = (0, 0, math.atan2(n[1], n[0]) - pi / 2); ob.scale = (sx, sy, sz); return ob
def edges(poly, cx, cy, minl=.9):
    """outward faces of a CCW plan: (midpoint, normal, length); collinear neighbours are merged"""
    P = [Vector(p) for p in poly]; E = []; n = len(P)
    for i in range(n):
        a, b = P[i], P[(i + 1) % n]; d = (b - a)
        if d.length < 1e-4: continue
        u = d.normalized()
        if E and (E[-1][1] - a).length < 1e-4 and (E[-1][1] - E[-1][0]).normalized().dot(u) > .999: E[-1][1] = b
        else: E.append([a, b])
    if E[0][0] == E[-1][1] and (E[0][1] - E[0][0]).normalized().dot((E[-1][1] - E[-1][0]).normalized()) > .999: E[0][0] = E.pop()[0]
    out = []
    for a, b in E:
        l = (b - a).length
        if l >= minl:
            u = (b - a) / l; nrm = Vector((u.y, -u.x)); out.append(((a.x + b.x) / 2 + cx, (a.y + b.y) / 2 + cy, (nrm.x, nrm.y), l))
    return out
def run(name, k, e, z, unit, sy=1, sz=1, dy=0, inset=0, dz=0):
    """repeat a 1 m strip module along an edge"""
    x, y, n, l = e; l -= 2 * inset; c = max(1, round(l / unit)); s = l / c; u = (n[1], -n[0])
    for i in range(c): t = -l / 2 + i * s; put(name, k, x + u[0] * t, y + u[1] * t, z, n, s, sy, sz, dy)
def at(e, t): x, y, n, l = e; return x + n[1] * t, y - n[0] * t

def drop(prefix):
    for o in [o for o in O if o.name.startswith(prefix)]: D.objects.remove(o)
def remat(pre, a, b):
    for o in O:
        if o.name.startswith(pre) and o.type == 'MESH' and o.data.materials and o.data.materials[0] == MT[a]: o.data.materials[0] = MT[b]

# ——— 1. the platform: elephants, vines, and between each pair of wheels two ringed columns with three lotuses ———
drop('niche_'); drop('nfig_'); drop('nnfig_'); drop('nata_nniche_'); drop('nata_nnfig')
WXS = [PX0 + 4.4 + i * 5.72 for i in range(12)]
def rectE(x0, y0, x1, y1): return [((x0 + x1) / 2, y0, (0, -1), x1 - x0), (x1, (y0 + y1) / 2, (1, 0), y1 - y0), ((x0 + x1) / 2, y1, (0, 1), x1 - x0), (x0, (y0 + y1) / 2, (-1, 0), y1 - y0)]
def bay(pre, x, y, n, z0, H, hw):
    e = (x, y, n, 2 * hw)
    for s in (-1, 1): a, b = at(e, s * hw * .72); put(pre, 'pil', a, b, z0, n, hw * .85, 1.9, H)
    for f, r in ((.2, .3), (.5, .36), (.8, .3)): put(pre, 'ros', x, y, z0 + H * f, n, hw * r, .3, hw * r, .1)
    for f in (.33, .64): run(pre, 'vine', (x, y, n, hw * 1.0), z0 + H * f, .5, 2, .55, .08)
for pre, (x0, y0, x1, y1), H in (('plinth_', (PX0, -PHW, PX1, PHW), PH), ('nata_', (NX - NHW, -NHW, NX + NHW, NHW), NPH)):
    q = H / PH
    for i, e in enumerate(rectE(x0, y0, x1, y1)):
        c = round(e[3] / .52)
        for j in range(c):
            t = -e[3] / 2 + (j + .5) * e[3] / c; a, b = at(e, t)
            if e[2][0] == 1 and pre == 'plinth_' and abs(t) < 5.6: continue
            o = put(pre, 'ele', a, b, .28 * q, e[2], .33 * R.uniform(.92, 1.06), .4, .345 * R.uniform(.9, 1), .46)
        run(pre, 'vine', e, 3.18 * q, .9, 1.4, 1.0, .0); run(pre, 'bead', e, .8 * q, .9, 1.4, 1.2, .02); run(pre, 'bead', e, 3.12 * q, .9, 1.4, 1.2, .02); run(pre, 'dent', e, 3.52 * q, 1.0, 1.5, 1, .38)
        if pre == 'plinth_' and i in (0, 2):
            for j in range(13): bay('plinth_', WXS[0] - 2.86 + j * 5.72, e[1], e[2], .86, 2.24, .98)
        else:
            c = int(e[3] // 3.0)
            for j in range(c):
                t = (j - (c - 1) / 2) * 3.0; a, b = at(e, t)
                if e[2][0] != 0 and not (pre == 'plinth_' and i == 3) and abs(t) < (5.8 if pre == 'plinth_' else 4.0): continue
                bay(pre, a, b, e[2], .86 * q, 2.24 * q, 1.05)
# stair flanks: vine borders
for s in (-1, 1): run('stair', 'vine', (PX1 + 3.4, s * 5.4, (0, s), 6.2), .15, .9, 1.4, 1.6)

# ——— 2. horse pedestals: plain moulded stone, no stripes; nostrils and mouth ———
def moulded(cx, cy, hx, hy, prof): return merge([boxv(cx - hx * f, cy - hy * f, a, cx + hx * f, cy + hy * f, b) for a, b, f in prof])
hol = mat_basic('hollow', (.018, .014, .011), 1)
for i in range(7):
    b = O['horsebase_%d' % i]; bb = [Vector(c) for c in b.bound_box]; cx, cy = (bb[0].x + bb[6].x) / 2, (bb[0].y + bb[6].y) / 2
    V, Fc = moulded(cx, cy, 1.7, 1.15, [(0, .16, 1.06), (.16, .22, 1.0), (.22, .3, .96), (.3, .56, .9), (.56, .62, .96), (.62, .78, 1.02)]); me = D.meshes.new('hbase%d' % i); me.from_pydata(V, [], Fc); me.materials.append(MT['stone']); b.data = me
    for m in list(b.modifiers): b.modifiers.remove(m)
    bevel(b, .025)
    for e in rectE(cx - 1.53, cy - 1.035, cx + 1.53, cy + 1.035): run('horsebase', 'vine', e, .32, .62, 1.1, .72, 0, .06)
HB = {}
for i in range(7):
    h = O['horse_%d' % i]; me = h.data
    if me.name not in HB:
        P = []; dg = bpy.context.evaluated_depsgraph_get()
        def surf(x, z, s):
            ok, p, n, _ = h.ray_cast(Vector((x, s * .5, z)), Vector((0, -s, 0))); return (p, n) if ok else None
        for s in (-1, 1):
            r = surf(-1.345, 1.985, s)
            if r: a = r[1].to_track_quat('Y', 'Z').to_matrix(); P.append(ell(tuple(r[0] + r[1] * .003), (.026, .012, .016), 14, 8, a @ Matrix.Rotation(.5, 3, 'Y')))
            pts = [surf(-1.375 + .15 * q / 10, 1.918 + .016 * (q / 10) ** 2 - .006 * math.sin(q / 10 * pi), s) for q in range(11)]; pts = [r[0] for r in pts if r]
            if len(pts) > 3: P.append(tube(pts, [.0055] * (len(pts) - 1) + [.002], 6))
        V, Fc = merge(P); m2 = D.meshes.new('horse_nose'); m2.from_pydata([tuple(v) for v in V], [], Fc); m2.materials.append(hol); m2.shade_smooth(); HB[me.name] = m2
    d = O.new('horse_nose_%d' % i, HB[me.name]); CT.objects.link(d); d.location = h.location; d.rotation_euler = h.rotation_euler; d.scale = h.scale

# ——— 3. the jagamohana walls: two storeys of niches between banded columns, vine belts, stepped door frame ———
JB = PH + 2.0
for f, z, H in ((1.12, PH, .5), (1.1, PH + 1.05, .45)):
    for e in edges(TP.plan(JW * f, 1), JX, 0): run('jaga', 'bead', e, z + H * .5, .9, 1.8, 1.8, 0)
for f, z, s in ((1.08, PH + .5, 1.8), (1.06, PH + 1.5, 1.6)):
    for e in edges(TP.plan(JW * f, 1), JX, 0): run('jaga', 'vine', e, z + .03, .8, 1.6, s * .95)
for e in edges(TP.plan(JW, 1), JX, 0):
    raha = e[3] > 5.6 and min(abs(e[0] - JX), abs(e[1])) < .1
    x, y, n, l = e; hw = l / 2
    for za, zb in ((JB + .6, JB + 3.35), (JB + 3.7, JB + 8.75)):
        H = zb - za
        cols = [-1, 1] if l < 4 else [-1, 0, 1]
        if raha: cols = [-1, 1]
        for c in cols: t = c * (hw - .3); a, b = at(e, t); put('jaga', 'pil', a, b, za, n, .85, 1.7, H)
        if raha: continue
        bays = [(-hw / 2, hw / 2)] if len(cols) == 2 else [(-hw / 2, 0), (hw / 2, 0)]
        for t in ([0] if len(cols) == 2 else [-(hw - .3) / 2, (hw - .3) / 2]):
            a, b = at(e, t); w = ((hw - .62) if len(cols) == 2 else (hw - 1.25) / 2) * .86
            if H < 3: put('jaga', 'niche', a, b, za + .06, n, w, 1.6, (H - .1) / 2.42)
            else: put('jaga', 'niche', a, b, za + .06, n, w, 1.8, H * .64 / 2.42); run('jaga', 'vine', (a, b, n, w * 2.2), za + H * .69, .6, 1.6, 1.1); put('jaga', 'chai', a, b, za + H * .875, n, w * .62, 1.6, w * .62 if w * .62 < H * .11 else H * .11)
    for z, f in ((JB + 3.35, 1.03), (JB + 8.7, 1.05)):
        if raha and z < JB + 5: continue
        run('jaga', 'dent', (x + n[0] * JW * (f - 1), y + n[1] * JW * (f - 1), n, l), z - .16, 1.0, 1.6)
    run('jaga', 'vine', (x + n[0] * JW * .08, y + n[1] * JW * .08, n, l), JB + 9.2, .9, 1.4, 1.35)
# (the old frames sat inside the projecting central bay: bring them out to its face)
for a in range(4):
    n = [(1, 0), (0, 1), (-1, 0), (0, -1)][a]
    for q in ('doorframe', 'door'): o = O['jaga_%s%d' % (q, a)]; o.location.x += n[0] * 1.95; o.location.y += n[1] * 1.95
for a in range(4): O['jaga_door%d' % a].data.materials[0] = hol
hol.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value = 0
bpy.context.view_layer.update()
# doors: nested jambs, lintel, seven steps up from the platform deck
for a in range(4):
    n = [(1, 0), (0, 1), (-1, 0), (0, -1)][a]; o = O['jaga_doorframe%d' % a]; bb = [o.matrix_world @ Vector(c) for c in o.bound_box]
    r = max((v.x - JX) * n[0] + v.y * n[1] for v in bb); cx, cy = JX + n[0] * r, n[1] * r; e = (cx, cy, n, 4.0); P = []
    for j in range(3): w0 = 2.0 - j * .19; [P.append(boxv(min(s * w0, s * (w0 - .15)), -.3, JB + .3, max(s * w0, s * (w0 - .15)), .22 - j * .07, JB + 6.8 - j * .2)) for s in (-1, 1)]; P.append(boxv(-w0, -.3, JB + 6.62 - j * .2, w0, .22 - j * .07, JB + 6.8 - j * .2))
    P += [cush(JB + 6.8, .28, 2.25, .5), cush(JB + 7.1, .24, 1.9, .42), cush(JB + 7.36, .22, 1.5, .34)]
    for j in range(5): P.append(boxv(-1.9, -.2, PH, 1.9, .5 + (4 - j) * .42, PH + (j + 1) * .47))
    me = mod('door%d' % a, [merge(P)], 'lite', .02, False); K['door'] = me; put('jaga', 'door', cx, cy, 0, n); put('jaga', 'chai', cx, cy, JB + 8.35, n, 1.0, 1.8, .85, .1)
    for s in (-1, 1): p = at(e, s * 2.28); put('jaga', 'pil', p[0], p[1], JB + .3, n, .75, 1.2, 6.3, -.1)

# ——— 4. roof tiers: dentils in the shadow under every eave, a projecting stack of little roofs on each face, carved terraces ———
z = JB + 9.65; w = JW * 1.13; tiers = (6, 5, 4); z = [v for v in (O['jaga_pidha0_0'].matrix_world @ Vector(O['jaga_pidha0_0'].bound_box[0]),)][0].z
for t, n_ in enumerate(tiers):
    for k in range(n_):
        for e in edges(TP.plan(w, .45), JX, 0): run('jaga_R', 'bead', e, z + .62, 1.1, 2.2, 2.0, -.01)
        for e in edges(TP.plan(w * .93, .45), JX, 0): run('jaga_R', 'dent', e, z + .8, 1.2, 4, 1.7)
        for q in range(4):          # central roof-lets
            n = [(1, 0), (0, 1), (-1, 0), (0, -1)][q]; r = w * (1 + .17 * .45); hw = w * .17 * (1 - k / n_ * .5)
            put('jaga_R', 'roll', JX + n[0] * r, n[1] * r, z + .02, n, hw * 1.4, .9, .74, -.02)
        z += 1.1; w -= JW * .052
    if t < 2:
        for e in edges(TP.plan(w * .7, .45), JX, 0):
            c = max(1, round(e[3] / 1.9)); s = e[3] / c
            for j in range(c + 1): p = at(e, -e[3] / 2 + j * s); put('jaga_R', 'pil', p[0], p[1], z, e[2], .6, 1.5, 2.6)
            for j in range(c): p = at(e, -e[3] / 2 + (j + .5) * s); put('jaga_R', 'niche', p[0], p[1], z + .1, e[2], s * .3, 1.4, 2.4 / 2.42)
        z += 2.7; w *= .84

# ——— 5. crowns: smooth ribs, beaded belts ———
def crownmesh(ob, prof, seg, ribs, dep, mat):
    """re-lathe an existing crown part inside its own bounds: prof in units of max radius / height"""
    bb = [Vector(c) for c in ob.bound_box]; x0, x1 = min(v.x for v in bb), max(v.x for v in bb); y0, y1 = min(v.y for v in bb), max(v.y for v in bb); z0, z1 = min(v.z for v in bb), max(v.z for v in bb)
    r = (x1 - x0) / 2; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; rib = (lambda th, z: 1 - dep * (1 - abs(math.sin(ribs * th / 2)) ** .55)) if ribs else None
    V, Fc = lathe([(a * r, b * (z1 - z0)) for a, b in prof], seg, rib); me = D.meshes.new(ob.name + '_v6'); me.from_pydata([(x + cx, y + cy, z + z0) for x, y, z in V], [], Fc); me.materials.append(MT[mat]); me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(50)); ob.data = me
    for m in list(ob.modifiers): ob.modifiers.remove(m)
    return cx, cy, z0, z1, r
AM = [(.6, 0), (.78, .04)] + [(.72 + .28 * math.sin(pi * (.04 + .92 * i / 22)) ** .62, .05 + .8 * i / 22) for i in range(23)] + [(.7, .88), (.55, .93), (.5, 1)]
KH = [(.96, 0), (1, .08), (.98, .16), (.86, .2), (.88, .28), (.84, .4), (.7, .58), (.5, .74), (.3, .87), (.12, .97), (.02, 1)]
KA = [(.35, 0), (.62, .05), (.64, .09), (.4, .14), (.5, .18)] + [(.5 + .5 * math.sin(pi * i / 12) ** .8, .18 + .34 * i / 12) for i in range(13)] + [(.36, .56), (.34, .6), (.72, .65), (.74, .69), (.34, .73), (.4, .77), (.46, .81), (.3, .9), (.02, 1)]
BK = [(1, 0), (.97, .12), (.9, .16), (.86, .25), (.85, .7), (.9, .78), (.97, .84), (1, 1)]
GH = [(1, 0), (1, .1), (.95, .14), (.97, .22), (.93, .42), (.8, .64), (.62, .8), (.44, .92), (.38, 1)]
B = {}
for n, p, s, r, d, m in (('v_beki', BK, 128, 0, 0, 'stone'), ('v_amalaka', AM, 720, 60, .07, 'stone'), ('v_khapuri', KH, 288, 48, .02, 'stone'), ('v_kalasha', KA, 160, 20, .07, 'lite'),
                         ('jaga_ghanta', GH, 384, 40, .05, 'stone'), ('jaga_amalaka', AM, 480, 40, .09, 'stone'), ('jaga_kalasha', KA, 128, 16, .07, 'lite'), ('nata_nghanta', GH, 256, 32, .05, 'stone'), ('nata_namalaka', AM, 320, 32, .09, 'stone'), ('nata_nkalasha', KA, 96, 16, .07, 'lite')): B[n] = crownmesh(O[n], p, s, r, d, m)
for n, zf, rf, q in (('v_beki', .5, .86, 28), ('v_khapuri', .24, .9, 60)):     # rosettes on the neck, beads on the cap; children move with the crown
    cx, cy, z0, z1, r = B[n]; oz = O[n].location.z
    for i in range(q):
        a = 2 * pi * i / q; o = put(n + '_d', 'ros', cx + r * rf * math.cos(a), cy + r * rf * math.sin(a), z0 + (z1 - z0) * zf + oz, (math.cos(a), math.sin(a)), *((.42, .5, .42) if n == 'v_beki' else (.13, .5, .13)))

# ——— 6. the deula: niches on the bada, corner cushions, relief spires, a ladder of lotus medallions up each face ———
W0 = 13.2; HB_, HG = 15.0, 52.0; TP.H_BADA, TP.H_GANDI = HB_, HG
for e in edges(TP.plan(W0, 1), DX, 0):
    x, y, n, l = e; hw = l / 2
    for za, H in ((PH + 2.75, 4.6), (PH + 7.75, 5.2)):
        for s in (-1, 1): p = at(e, s * (hw - .28)); put('v', 'pil', p[0], p[1], za, n, .8, 1.8, H)
        cs = [0] if l < 4 else [-(hw - .6) / 2, (hw - .6) / 2]
        for t in cs: p = at(e, t); w = (hw - .6) * (.86 if len(cs) == 1 else .42); put('v', 'niche', p[0], p[1], za + .1, n, w, 2, H * .94 / 2.42)
        run('v', 'vine', e, za + H + .02, .9, 2.2, 1.2)
    for z_ in (PH + 14.0, PH + 14.55): run('v', 'bead', (x + n[0] * .45, y + n[1] * .45, n, l), z_, 1, 2, 2)
def ge(zr):
    w = TP.gandi_w(zr, W0); kk = 1 - .45 * (zr - HB_) / (HG - HB_); return w, edges(TP.plan(w, kk), DX, 0, .5)
def kind(e, w): m = min(abs(e[0] - DX), abs(e[1])) / w; return 'raha' if m < .05 else 'anu' if m < .42 else 'prati' if m < .62 else 'kona'
zr = HB_ + .3
while zr < HG - 1.2:                                # corner bhumi cushions, every 1.65 m
    w, E = ge(zr + .4); r = w * .23
    for sx in (-1, 1):
        for sy in (-1, 1):
            K_ = O.new('v_bhumi%d' % cnt[0], K['bhumi']); cnt[0] += 1; CT.objects.link(K_); q = r
            K_.location = (DX + sx * (w - r * .8), sy * (w - r * .8), PH + zr); K_.scale = (q, q, 1.7)
    zr += 1.65
for ze, H in ((HB_ + .2, 7.5), (HB_ + 8.6, 6.6), (HB_ + 16.0, 5.8), (HB_ + 22.6, 5.0), (HB_ + 28.4, 4.2)):     # relief spires on the inner ribs
    w0_, E0 = ge(ze); w1_, E1 = ge(ze + H)
    for e in E0:
        k = kind(e, w0_)
        if k in ('anu', 'prati'):
            f = .82 if k == 'anu' else .7; put('v', 'tower', e[0], e[1], PH + ze, e[2], e[3] / 2 * .82 / .8, 1.2, H * f / 3.0, -.28 - .25 * (w0_ - w1_))
zr = HB_
while zr < HG - .6:                                 # the corners are stacked rolls, course on course
    w, E = ge(zr + .275)
    for e in E:
        if kind(e, w) == 'kona': put('v', 'roll', e[0], e[1], PH + zr + .06, e[2], e[3] * .655, .3, .4)
    zr += .55
zr = HB_ + 2.6; i = 0
while zr < HG - 2.0:                                # medallions climbing the central rib
    w, E = ge(zr)
    for e in E:
        if kind(e, w) == 'raha':
            s = e[3] / 2 * (.9 if i == 0 else .8 if i % 2 else .55); put('v', 'chai', e[0], e[1], PH + zr, e[2], s, 2.4, s, -.06)
            for g in (-1, 1): p = at(e, g * (e[3] / 2 - .12)); put('v', 'ros', p[0], p[1], PH + zr + 1.3, e[2], .2, .5, .2)
    zr += 2.6; i += 1
zr = HB_
while zr < HG - .6:                                 # bead line on every other course of the ribs
    w, E = ge(zr + .275)
    for e in E:
        if kind(e, w) in ('raha',): run('v', 'bead', e, PH + zr + .5, 1.2, 1.6, 1.4)
    zr += 1.1
print('modules', cnt[0], flush=True)
exec(open(HERE + 'props_v6.py').read())
bpy.context.view_layer.update()
bpy.ops.wm.save_as_mainfile(filepath=HERE + 'konark_v6.blend')
