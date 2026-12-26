# v7 world: sea beside the temple (then) / far away (today), sky with clouds, people at work, stone yard, scaffold, ramps, boats. konark_v7a.blend -> konark_v7.blend
import bpy, math, sys, random, bmesh
from mathutils import Vector, Matrix, Euler
sys.path.insert(0, '/home/user/konark')
from geo import *
HERE = '/home/user/konark/'
bpy.ops.wm.open_mainfile(filepath=HERE + 'konark_v7a.blend')
D = bpy.data; O = D.objects; sc = bpy.context.scene; R = random.Random(11); pi = math.pi
def newcol(n): c = D.collections.new(n); sc.collection.children.link(c); return c
CW = newcol('w7'); JX, PH, DX, PHW = 14.0, 4.0, -20.5, 18.0
def kill(pre):
    for o in [o for o in O if o.name.startswith(pre)]: D.objects.remove(o)
kill(('palm_', 'terrain', 'river', 'heavy', 'pit_', 'figs_', '_p', 'red_', 'plain', 'lightbeam', 'ship', 'beam', 'spark', 'torch', 'sea', 'far_sea', 'foot_', 'crowd', 'artisan'))
S0 = D.materials['khondalite']; wood = mat_basic('timber', (.22, .125, .065), .85); bam = mat_basic('bamboo', (.42, .30, .13), .6); rope = mat_basic('coir', (.30, .20, .10), .95); thatch = mat_basic('thatch', (.30, .215, .11), .95); mud = mat_basic('mudwall', (.42, .25, .14), .95); iron = mat_basic('ironbar', (.07, .066, .065), .55, .7); coal = mat_emit('coal', (1, .10, .008), 1.7); hotm = mat_emit('hotiron', (1, .15, .012), 1.9)
for m, sc_ in ((thatch, 40), (wood, 7), (mud, 3)):
    N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']; tc = N.new('ShaderNodeTexCoord'); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = sc_; n.inputs['Detail'].default_value = 5; L.new(tc.outputs['Object'], n.inputs['Vector']); r = N.new('ShaderNodeMapRange'); r.inputs['To Min'].default_value = .55; r.inputs['To Max'].default_value = 1.35; L.new(n.outputs['Fac'], r.inputs['Value']); h = N.new('ShaderNodeHueSaturation'); h.inputs['Color'].default_value = b.inputs['Base Color'].default_value; L.new(r.outputs[0], h.inputs['Value']); L.new(h.outputs[0], b.inputs['Base Color']); bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .5; bp.inputs['Distance'].default_value = .03; L.new(n.outputs['Fac'], bp.inputs['Height']); L.new(bp.outputs[0], b.inputs['Normal'])
def add(name, P, m, loc=(0, 0, 0), rz=0, smooth=False):
    V, F = merge(P) if isinstance(P, list) else P; o = mesh_obj(name, V, F, m, CW, smooth); o.location = loc; o.rotation_euler.z = rz; return o
def inst(src, name, loc, rz=0, s=1, rx=0, ry=0):
    o = O.new(name, src if isinstance(src, bpy.types.Mesh) else src.data); CW.objects.link(o); o.location = loc; o.rotation_euler = (rx, ry, rz); o.scale = s if isinstance(s, (tuple, list)) else (s,) * 3; return o
def cyl(a, b, r, n=8):
    a, b = Vector(a), Vector(b); t = (b - a).normalized(); x = t.orthogonal().normalized(); y = t.cross(x)
    return [p + (x * math.cos(2 * pi * i / n) + y * math.sin(2 * pi * i / n)) * r for p in (a, b) for i in range(n)], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(reversed(range(n))), tuple(range(n, 2 * n))]

# ——— ground: the river mouth laps the north foot of the temple and the open sea lies east; 'today' it has all gone away ———
def sm(a, b, v): v = max(0, min(1, (v - a) / (b - a))); return v * v * (3 - 2 * v)
SEA = -1.15
def inland(x, y):          # metres inland from the old shore (negative = water)
    n = 46 + 5 * math.sin(x / 41 + .5) + 2.2 * math.sin(x / 13) + max(0, -x - 80) * .10 - y
    e = 122 + 8 * math.sin(y / 47) + 3 * math.sin(y / 17) + max(0, -y - 40) * .25 - x
    k = 14; h = max(0, min(1, .5 + .5 * (e - n) / k)); return e * (1 - h) + n * h - k * h * (1 - h)
def dune(x, y): r = math.hypot(x, y); return sm(75, 210, r) * (1.3 + 1.2 * math.sin(x * .017 + y * .011) + .7 * math.sin(x * .041 - y * .033) + .35 * math.sin(y * .09 + x * .02)) + 2.4 * sm(250, 900, r) * (1 + .6 * math.sin(x * .006 + 1.3) * math.cos(y * .005))
def far_bank(x, y): return sm(-1000, -1400, x) * sm(135, 175, y)            # the other bank of the Chandrabhaga, upstream
def then(x, y):
    d = inland(x, y); land = .25 + dune(x, y) * sm(8, 60, d) + .10 * math.sin(x * .5 + 2 * math.sin(y * .23)) * sm(6, 20, d) * sm(48, 75, math.hypot(x, y))
    h = land if d > 9 else .25 - 1.42 * (1 - max(0, d) / 9) ** 1.4 if d > 0 else -1.17 + max(-9, d * .055)
    return max(h, h + (3.2 + dune(x, y) - h) * far_bank(x, y))
def today(x, y): return .25 + dune(x, y) * .6 + .12 * math.sin(x * .3 + y * .21) - sm(900, 1500, x) * 9
def grid(f):
    Sz, n = 5200.0, 420; V = []
    for j in range(n + 1):
        for i in range(n + 1):
            u, v = i / n * 2 - 1, j / n * 2 - 1; x = math.copysign(abs(u) ** 2.2, u) * Sz / 2; y = math.copysign(abs(v) ** 2.2, v) * Sz / 2; V.append((x, y, f(x, y)))
    return V, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n)]
V, F = grid(then); T = mesh_obj('terrain', V, F, D.materials['sand'] if 'sand' in D.materials else [m for m in D.materials if 'sand' in m.name][0], CW, True)
T.shape_key_add(name='then'); k = T.shape_key_add(name='today'); V2, _ = grid(today); k.data.foreach_set('co', [c for v in V2 for c in v])
m = T.data.materials[0]; N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']
x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; p, q = [i for i in x.inputs if i.type == 'RGBA']; L.new(b.inputs['Base Color'].links[0].from_socket, p); q.default_value = (.80, .84, .82, 1); L.new([o for o in x.outputs if o.type == 'RGBA'][0], b.inputs['Base Color'])
g = N.new('ShaderNodeNewGeometry'); s = N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'], s.inputs[0])   # wet sand near the water line
for out_, a, c_ in (('Base Color', .36, 1), ):
    r = N.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value = SEA + .25; r.inputs['From Max'].default_value = -.25; r.inputs['To Min'].default_value = a; r.inputs['To Max'].default_value = c_; L.new(s.outputs[2], r.inputs['Value']); x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; p, q = [i for i in x.inputs if i.type == 'RGBA']; L.new(b.inputs['Base Color'].links[0].from_socket, p); cc = N.new('ShaderNodeCombineColor'); [L.new(r.outputs[0], cc.inputs[i]) for i in range(3)]; L.new(cc.outputs[0], q); L.new([o for o in x.outputs if o.type == 'RGBA'][0], b.inputs['Base Color'])
r = N.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value = SEA + .1; r.inputs['From Max'].default_value = -.55; r.inputs['To Min'].default_value = .18; r.inputs['To Max'].default_value = .93; L.new(s.outputs[2], r.inputs['Value']); L.new(r.outputs[0], b.inputs['Roughness'])
# sea
wm = D.materials.new('water7'); wm.use_nodes = True; N, L = wm.node_tree.nodes, wm.node_tree.links; b = N['Principled BSDF']; b.inputs['Roughness'].default_value = .07; b.inputs['IOR'].default_value = 1.333
g = N.new('ShaderNodeNewGeometry'); hs = None; bump = None
at = N.new('ShaderNodeAttribute'); at.attribute_name = 'shal'; cr = N.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements; e[0].color = (.010, .050, .065, 1); e[1].color = (.13, .20, .16, 1); q = e.new(.45); q.color = (.020, .105, .115, 1); L.new(at.outputs['Fac'], cr.inputs[0])
for scl, st, dist in ((.11, .5, 1.0), (.42, .5, .35), (1.7, .45, .09)):
    mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (scl, scl * .55, scl); mp.inputs['Rotation'].default_value = (0, 0, .5 + scl); L.new(g.outputs['Position'], mp.inputs[0]); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1; n.inputs['Detail'].default_value = 4; L.new(mp.outputs[0], n.inputs['Vector']); bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = st; bp.inputs['Distance'].default_value = dist; L.new(n.outputs['Fac'], bp.inputs['Height'])
    if bump: L.new(bump.outputs[0], bp.inputs['Normal'])
    bump = bp
L.new(bump.outputs[0], b.inputs['Normal'])
mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.55, .30, .5); L.new(g.outputs['Position'], mp.inputs[0]); fn = N.new('ShaderNodeTexNoise'); fn.inputs['Detail'].default_value = 8; fn.inputs['Scale'].default_value = 1; fn.inputs['Distortion'].default_value = 1.2; L.new(mp.outputs[0], fn.inputs['Vector'])
fa = N.new('ShaderNodeAttribute'); fa.attribute_name = 'foam7'; ad = N.new('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; ad.inputs[1].default_value = .55; L.new(fa.outputs['Fac'], ad.inputs[0]); L.new(fn.outputs['Fac'], ad.inputs[2]); fr = N.new('ShaderNodeMapRange'); fr.inputs['From Min'].default_value = .72; fr.inputs['From Max'].default_value = .86; L.new(ad.outputs[0], fr.inputs['Value'])
x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; p, q = [i for i in x.inputs if i.type == 'RGBA']; L.new(fr.outputs[0], x.inputs[0]); L.new(cr.outputs[0], p); q.default_value = (.82, .85, .83, 1); L.new([o for o in x.outputs if o.type == 'RGBA'][0], b.inputs['Base Color']); rr = N.new('ShaderNodeMapRange'); rr.inputs['To Min'].default_value = .07; rr.inputs['To Max'].default_value = .8; L.new(fr.outputs[0], rr.inputs['Value']); L.new(rr.outputs[0], b.inputs['Roughness'])
def swell(x, y): return .13 * math.sin(x * .16 + 1.4 * math.sin(y * .05)) + .10 * math.sin(y * .21 + x * .07) + .06 * math.sin(x * .43 - y * .31)
Sz, n = 1100.0, 420; V = []; sh = []; fo = []
for j in range(n + 1):
    for i in range(n + 1):
        u, v = i / n * 2 - 1, j / n * 2 - 1; x_ = 60 + math.copysign(abs(u) ** 1.5, u) * Sz; y_ = 70 + math.copysign(abs(v) ** 1.5, v) * Sz; d = -inland(x_, y_); V.append((x_, y_, SEA + swell(x_, y_) * min(1, max(0, d - 2) / 30)))
        sh.append(max(0, min(1, 1 - d / 55))); f_ = max(0, 1 - abs(d - .8) / 3.2) + .55 * max(0, 1 - abs(d - 11 - 2 * math.sin(x_ * .06 + y_ * .05)) / 1.8) + .35 * max(0, 1 - abs(d - 22 - 3 * math.sin(x_ * .045)) / 1.6); fo.append(min(1, f_))
sea = mesh_obj('sea', V, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n) if inland(*V[j * (n + 1) + i][:2]) < 14], wm, CW, True)
for nm, dat in (('shal', sh), ('foam7', fo)): a = sea.data.attributes.new(nm, 'FLOAT', 'POINT'); a.data.foreach_set('value', dat)
mesh_obj('far_sea', [(a, b, SEA - .35) for a, b in ((-40000, -40000), (40000, -40000), (40000, 40000), (-40000, 40000), (-62, -45), (62, -45), (62, 42), (-62, 42))], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], wm, CW)

# ——— sky: the measured sun sky plus drifting cloud ———
W = sc.world.node_tree; N, L = W.nodes, W.links; sky = N['Sky Texture']; bg = N['Background']; src = bg.inputs['Color'].links[0].from_socket if bg.inputs['Color'].links else sky.outputs[0]
g = N.new('ShaderNodeTexCoord'); s = N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Generated'], s.inputs[0]); dn = N.new('ShaderNodeMath'); dn.operation = 'ADD'; dn.inputs[1].default_value = .16; L.new(s.outputs[2], dn.inputs[0]); c = N.new('ShaderNodeCombineXYZ')
for i in range(2): d = N.new('ShaderNodeMath'); d.operation = 'DIVIDE'; L.new(s.outputs[i], d.inputs[0]); L.new(dn.outputs[0], d.inputs[1]); L.new(d.outputs[0], c.inputs[i])
n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.15; n.inputs['Detail'].default_value = 9; n.inputs['Roughness'].default_value = .56; n.inputs['Distortion'].default_value = .25; L.new(c.outputs[0], n.inputs['Vector'])
r = N.new('ShaderNodeMapRange'); r.name = 'cloudcut'; r.inputs['From Min'].default_value = .46; r.inputs['From Max'].default_value = .66; L.new(n.outputs['Fac'], r.inputs['Value']); hz = N.new('ShaderNodeMapRange'); hz.inputs['From Min'].default_value = .015; hz.inputs['From Max'].default_value = .16; L.new(s.outputs[2], hz.inputs['Value']); mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; L.new(r.outputs[0], mu.inputs[0]); L.new(hz.outputs[0], mu.inputs[1]); m9 = N.new('ShaderNodeMath'); m9.operation = 'MULTIPLY'; m9.inputs[1].default_value = .88; L.new(mu.outputs[0], m9.inputs[0])
cl = N.new('ShaderNodeRGB'); cl.name = 'cloudcol'; cl.outputs[0].default_value = (8, 7.7, 7.2, 1); sd = N.new('ShaderNodeMix'); sd.data_type = 'RGBA'; sd.blend_type = 'MULTIPLY'; sd.inputs[0].default_value = 1; p, q = [i for i in sd.inputs if i.type == 'RGBA']; L.new(cl.outputs[0], p); cr = N.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements; e[0].position = .5; e[0].color = (1, 1, 1, 1); e[1].position = .8; e[1].color = (.62, .64, .70, 1); L.new(n.outputs['Fac'], cr.inputs[0]); L.new(cr.outputs[0], q)
x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; p, q = [i for i in x.inputs if i.type == 'RGBA']; L.new(m9.outputs[0], x.inputs[0]); L.new(src, p); L.new([o for o in sd.outputs if o.type == 'RGBA'][0], q); L.new([o for o in x.outputs if o.type == 'RGBA'][0], bg.inputs['Color'])

# ——— palms: curved trunk, real drooping fronds with leaflets ———
leaf = mat_basic('leaf7', (.055, .115, .022), .55); trunk = mat_basic('palmtrunk', (.20, .14, .09), .95)
def palm(k):
    Q = random.Random(k); H = Q.uniform(9, 13); bx = Q.uniform(-1.8, 1.8); by = Q.uniform(-1.2, 1.2); P = []; c = [Vector((bx * (i / 10) ** 2, by * (i / 10) ** 2, H * i / 10)) for i in range(11)]
    for i in range(10): P.append(cyl(c[i], c[i + 1] + Vector((0, 0, .02)), .21 - .009 * i + .04 * (i == 0), 8))
    V, F = merge(P); nt = len(F); top = c[-1]
    for f in range(20):
        a = 2 * pi * f / 20 * 1.0 + Q.uniform(-.2, .2); el = Q.uniform(-.35, 1.1); Lh = Q.uniform(3.3, 4.6); d = Vector((math.cos(a), math.sin(a), 0)); sd_ = Vector((-d.y, d.x, 0)); prev = None; ns = 16
        for i in range(ns + 1):
            t = i / ns; ang = el - 1.9 * t ** 1.35; prev = top.copy() if prev is None else prev + (d * math.cos(ang) + Vector((0, 0, math.sin(ang)))) * Lh / ns
            if i:
                w = 1.05 * math.sin(pi * min(1, t * .92 + .08)) ** .7 + .05
                for s_ in (-1, 1): o = len(V); V += [prev, prev + d * .13, prev + sd_ * s_ * w * .86 + d * (.25 + .3 * t) + Vector((0, 0, -.35 * w))]; F.append((o, o + 1, o + 2))
    me = D.meshes.new('palm%d' % k); me.from_pydata([tuple(v) for v in V], [], [tuple(f) for f in F]); me.materials.append(trunk); me.materials.append(leaf)
    for p in me.polygons: p.material_index = int(p.index >= nt)
    return me
PM = [palm(i) for i in range(5)]; spots = []
def plant(x, y, tag='palm7'): 
    z = then(x, y)
    if z > .1: o = inst(R.choice(PM), tag, (x, y, z - .1), R.uniform(0, 6.3), R.uniform(.85, 1.25)); spots.append((x, y))
for cx, cy, sp, n in ((-105, 12, 24, 26), (-150, -40, 36, 26), (-95, -78, 22, 16), (-30, -150, 40, 18), (60, -150, 34, 14), (-330, 210, 45, 34), (-135, 30, 26, 14), (-300, 60, 80, 34), (102, -92, 13, 8), (-60, 34, 6, 5)):
    for i in range(n): plant(cx + R.gauss(0, sp * .6), cy + R.gauss(0, sp * .6))
def tuft():
    V, F = [], []
    for i in range(46):
        a = R.uniform(0, 6.3); l = R.uniform(.3, .8); x_, y_ = R.gauss(0, .22), R.gauss(0, .22); t = Vector((math.cos(a), math.sin(a), 0)); o = len(V); V += [(x_ - t.y * .02, y_ + t.x * .02, 0), (x_ + t.y * .02, y_ - t.x * .02, 0), (x_ + t.x * l * .5, y_ + t.y * l * .5, l)]; F.append((o, o + 1, o + 2))
    me = D.meshes.new('tuft'); me.from_pydata(V, [], F); me.materials.append(mat_basic('grass7', (.16, .19, .05), .8)); return me
TF = [tuft() for i in range(3)]; n = 0
while n < 1500:
    r_ = R.uniform(58, 230); a = R.uniform(0, 6.3); x_, y_ = r_ * math.cos(a), r_ * math.sin(a)
    if inland(x_, y_) > 14 and math.sin(x_ * .07) * math.sin(y_ * .06 + 1) > -.1 + R.uniform(-.5, .5) and not (38 < x_ < 118 and abs(y_) < 26): inst(R.choice(TF), 'grass7', (x_, y_, then(x_, y_) - .03), R.uniform(0, 6), R.uniform(.7, 1.6)); n += 1

# ——— people ———
FIG = {}
import glob, os
for f in sorted(glob.glob(HERE + 'people7/*.blend')):
    n = os.path.basename(f)[:-6]
    with D.libraries.load(f) as (a, b): b.objects = [q for q in a.objects if q.startswith('fig_')]
    o = b.objects[0]; FIG[n] = o.data; o.data.use_fake_user = True; D.objects.remove(o)
def man(pose, x, y, z, face, tag, s=None):   # face = compass angle in the plan (degrees, 0 = +x); figures are modelled facing -y
    return inst(FIG[pose], 'P_' + tag, (x, y, z), math.radians(face + 90), s or R.uniform(.93, 1.05))

# ——— blocks, tools of the yard ———
BL = []
for i in range(7):
    w, d, h = R.uniform(.7, 1.15), R.uniform(.5, .75), R.uniform(.42, .60); o = mesh_obj('blk_src%d' % i, *boxv(-w, -d, 0, w, d, h), S0, CW); bevel(o, .035, 2)
    dg = bpy.context.evaluated_depsgraph_get(); me = D.meshes.new_from_object(o.evaluated_get(dg)); BL.append((me, w, d, h)); D.objects.remove(o)
def block(x, y, z, rz, tag, s=1): me, w, d, h = R.choice(BL); inst(me, tag, (x, y, z), rz, s); return h * s
def stack(x, y, z, rz, nx, nz, tag):
    c, s = math.cos(rz), math.sin(rz)
    for k in range(nz):
        for i in range(nx - k):
            t = (i - (nx - k - 1) / 2) * 2.1; block(x + t * c, y + t * s, z + k * .56, rz + R.uniform(-.06, .06) + (pi / 2 if R.random() < .12 else 0), tag)
def hut(x, y, rz, tag, s=1):
    z = then(x, y); a, b_, h, r_ = 3.0, 2.1, 2.0, 4.2; V = []; F = []
    walls = [boxv(-a, -b_, -.4, a, -b_ + .2, h), boxv(-a, b_ - .2, -.4, a, b_, h), boxv(-a, -b_, -.4, -a + .2, b_, h), boxv(a - .2, -b_, -.4, a, b_, h)]; add(tag, walls, mud, (x, y, z), rz).scale = (s,) * 3
    nn = 28; rr = [];
    for q, zz in ((1.42, 1.62), (1.44, 1.78), (1.15, 2.5), (.72, 3.4), (.30, 4.0), (.10, 4.15)): rr.append([((a * q) * math.copysign(abs(math.cos(t)) ** .55, math.cos(t)) , (b_ * q * 1.12) * math.copysign(abs(math.sin(t)) ** .7, math.sin(t)), zz) for t in [2 * pi * i / nn for i in range(nn)]])
    V, F = loft(rr); add(tag, (V, F), thatch, (x, y, z), rz, True).scale = (s,) * 3
    add(tag, [boxv(-.5, -b_ - .02, -.2, .5, -b_ + .02, 1.6)], mat_basic('door7', (.03, .02, .015), .9) if 'door7' not in D.materials else D.materials['door7'], (x, y, z), rz).scale = (s,) * 3

def flag(x, y, z, h, tag, col=(.62, .07, .02)):
    m = D.materials.get('flag%d' % (col[1] * 1000)) or mat_basic('flag%d' % (col[1] * 1000), col, .85); add(tag, cyl((0, 0, 0), (0, 0, h), .05, 6), bam, (x, y, z)); V = []; F = []; n = 14
    for i in range(n + 1): t = i / n; w = .95 * (1 - t); yy = .28 * math.sin(t * 7) * t; V += [(t * 2.6, yy, h - .1 - w * .9 + .9 * .0 - t * .35), (t * 2.6, yy + .02, h - .1 - t * .5)]
    F = [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)]; add(tag, (V, F), m, (x, y, z), R.uniform(2.3, 2.9), True)
# the yard south of the temple (the camera's side) and huts beyond
YARD = 'Y_'
for x_, y_, r_, nx, nz in ((-30, -38, .1, 6, 4), (-12, -42, -.05, 7, 5), (8, -40, .15, 5, 3), (26, -46, .5, 6, 4), (44, -36, 1.2, 4, 3), (-44, -30, 1.3, 6, 4), (52, -52, .2, 7, 4), (70, -30, .9, 5, 3), (74, 24, .2, 6, 3), (56, 32, 0, 5, 3), (20, 32, .05, 6, 3), (-20, 33, .02, 5, 3)): stack(x_, y_, .2, r_, nx, nz, YARD + 'stk')
for i in range(150):
    x_, y_ = R.uniform(-55, 100), R.choice((-1, -1, -1, 1)) * R.uniform(26, 62)
    if inland(x_, y_) > 8: block(x_, y_, then(x_, y_) - .08, R.uniform(0, 3), YARD + 'loose', R.uniform(.35, .95))
for x_, y_, r_ in ((-66, -46, .3), (-78, -32, 1.1), (-74, -62, -.4), (-90, -50, .8), (84, -64, 2.2), (96, -54, 1.6), (92, -74, 2.8), (108, -40, 1.9), (-62, -76, .1), (-46, -92, -.2), (-100, -20, 1.4), (78, -86, 2.5), (-58, 26, 3.0), (-72, 18, 2.6)): hut(x_, y_, r_, YARD + 'hut', R.uniform(.9, 1.2))
for i in range(34):           # chisellers at work on blocks
    x_, y_ = R.uniform(-40, 70), -R.uniform(29, 58); a = R.uniform(0, 360); h = block(x_ + 1.15 * math.cos(math.radians(a)), y_ + 1.15 * math.sin(math.radians(a)), .2, math.radians(a) + 1.57, YARD + 'work', .8); man('chisel', x_, y_, then(x_, y_), a, 'yard', None)
for i in range(16): x_ = R.uniform(-50, 66); man('carry', x_, -R.uniform(24, 34), .25, R.choice((0, 180, 90)) + R.uniform(-20, 20), 'yard')
for x_, y_, a in ((-22, -31, 60), (14, -33, 110), (40, -44, 150), (62, -40, 170)): man('stand', x_, y_, .25, a, 'yard'); man('point', x_ + 1.6, y_ + .5, .25, a + 20, 'yard')
for x_, y_ in ((-48, -40), (36, -58), (88, -22), (-52, 24)): flag(x_, y_, then(x_, y_), 7, YARD + 'flag')

# a hauled stone on a sledge over rollers, with its rope team; local +x is the pulling direction
def haul(x, y, z, face, n, tag, size=1.9, up=0, gap=1.25, lead=4.2):
    f = math.radians(face); M_ = Matrix.Translation((x, y, z)) @ Matrix.Rotation(f, 4, 'Z') @ Matrix.Rotation(-up, 4, 'Y'); w = lambda a, b, c: M_ @ Vector((a, b, c)); o0 = []
    P = [cyl((-1.7 * size, s_ * .62 * size, .32), (1.9 * size, s_ * .62 * size, .32), .12, 8) for s_ in (-1, 1)] + [cyl((q * size, -.8 * size, .46), (q * size, .8 * size, .46), .08, 8) for q in (-1.3, -.4, .5, 1.3)]; o = add(tag, P, wood); o.matrix_world = M_
    o = add(tag, [cyl((q, -1.0 * size, .10), (q, 1.0 * size, .10), .095, 10) for q in [-2 * size + .8 * i for i in range(int(4.6 * size / .8))]], wood); o.matrix_world = M_
    o = mesh_obj(tag, *boxv(-1.25 * size, -.62 * size, .55, 1.25 * size, .62 * size, .55 + .85 * size), S0, CW); bevel(o, .05); o.matrix_world = M_
    o = add(tag, [boxv(q * size - .05, -.65 * size, .5, q * size + .05, .65 * size, .60 + .88 * size) for q in (-.7, .7)], rope); o.matrix_world = M_
    hv = lead + n * gap
    for s_ in (-1, 1):
        o = add(tag, [cyl((1.6 * size, s_ * .5 * size, .5), (lead - .6, s_ * 1.0, 1.02), .035, 6), cyl((lead - .6, s_ * 1.0, 1.02), (hv, s_ * 1.0, 1.10), .035, 6)], rope); o.matrix_world = M_
        for i in range(n): p = w(lead + i * gap + R.uniform(-.1, .1), s_ * (1.0 + .32 * (1 if i % 2 else -1)), 0); man('pull', p.x, p.y, p.z, face + 180 + R.uniform(-5, 5), tag)   # leaning back, walking backwards with the rope
    for s_ in (-.55, .55): p = w(-1.25 * size - .85, s_ * size * .8, 0); man('push', p.x, p.y, p.z, face, tag)

def clutter(cx, cy, r, n, tag='chips'):       # stone chips, offcuts and dust of a working yard
    V, F = [], []
    for i in range(n):
        x, y = R.gauss(cx, r * .5), R.gauss(cy, r * .5); s = R.uniform(.03, .16) * R.choice((1, 1, 1.7)); z = then(x, y) - .02; o = len(V); a = R.uniform(0, 6)
        for k in range(4): V.append((x + s * math.cos(a + k * 1.57) * R.uniform(.6, 1.3), y + s * math.sin(a + k * 1.57) * R.uniform(.6, 1.3), z))
        V += [(p[0] * .85 + x * .15, p[1] * .85 + y * .15, z + s * R.uniform(.5, 1.1)) for p in V[o:o + 4]]; F += [(o, o + 1, o + 5, o + 4), (o + 1, o + 2, o + 6, o + 5), (o + 2, o + 3, o + 7, o + 6), (o + 3, o, o + 4, o + 7), (o + 4, o + 5, o + 6, o + 7)]
    add(tag, (V, F), S0)
    for i in range(max(2, n // 60)): x, y = R.gauss(cx, r * .5), R.gauss(cy, r * .5); block(x, y, then(x, y) - .06, R.uniform(0, 3), tag, R.uniform(.35, .8))

# ——— boats loaded with stone, moored on the river side ———
BT = {n: [q for q in O if q.name.startswith('boat0_') and n in q.name.split('_', 1)[1]] for n in ('hull', 'rope', 'sail', 'seam', 'stone')}
src = {q.name.split('_', 1)[1]: q.data for q in O if q.name.startswith('boat0_')}; kill('boat')
def boat(x, y, rz, tag, s=1, sail=True, crew=2, stone=True):
    root = inst(src['hull'], tag, (x, y, SEA - .62 * s), rz, s, R.uniform(-.03, .03)); q = root.modifiers.new('s', 'SOLIDIFY'); q.thickness = .03
    for k, me in src.items():
        if k == 'hull' or (k in ('boat_sail', 'boat_seam') and not sail) or (k == 'boat_stone' and not stone): continue
        o = O.new(tag, me); CW.objects.link(o); o.parent = root
    c, s_ = math.cos(rz), math.sin(rz)
    for i in range(crew):
        t = (-4.6, 3.8, -3.3, 2.7, 4.8, -2.2)[i]; yy = R.uniform(-.5, .5); man(('stand', 'point', 'pull', 'stand', 'point', 'push')[i], x + (t * c - yy * s_) * s, y + (t * s_ + yy * c) * s, SEA + (.63 + .40) * s, math.degrees(rz) + (180 if i == 2 else R.uniform(-25, 25)), tag, 1.0)
    return root
for x_, y_, r_, sl in ((6, 57, .12, False), (-24, 59, -.1, False), (34, 60, .2, True), (-2, 84, .3, True), (52, 92, -.4, True), (-46, 100, .2, True), (92, 74, .5, True), (150, 40, 1.2, True), (24, 140, .1, True), (128, 128, .8, True), (170, -20, 1.5, True)): boat(x_, y_, r_, 'B_', 1, sl, 3 if y_ < 100 else 2)
for i in range(3):            # gangplanks from the moored boats
    x_ = (6, -24, 34)[i]; add('B_', [boxv(-.7, 0, -.06, .7, 15.5, .06)], wood, (x_ - 1, 41.5, .30)).rotation_euler = (-.0, 0, 0)
    for j in range(4): man('carry', x_ - 1 + R.uniform(-.2, .2), 43 + j * 3.3, .36, -90 + R.uniform(-8, 8), 'land')
haul(14, 37.5, .25, -90, 0, 'land', 1.2)
for i in range(16): man(R.choice(('carry', 'stand', 'carry', 'point')), R.uniform(-40, 60), R.uniform(24, 38), .25, R.uniform(-150, -30), 'land')

# ——— birds ———
bv = [(0, 0, 0), (.35, .1, .18), (.9, -.05, .02), (.35, -.16, .16), (-.35, .1, .18), (-.9, -.05, .02), (-.35, -.16, .16), (0, .3, 0), (0, -.42, 0)]; bme = D.meshes.new('bird'); bme.from_pydata(bv, [], [(0, 7, 1), (0, 1, 3), (1, 2, 3), (0, 3, 8), (0, 4, 7), (0, 6, 4), (4, 6, 5), (0, 8, 6)]); bme.materials.append(mat_basic('bird', (.35, .34, .33), .8))
for i in range(34): inst(bme, 'bird7', (R.uniform(-60, 60), R.uniform(20, 110), R.uniform(38, 78)), R.uniform(-.6, .9), R.uniform(.8, 1.5), R.uniform(-.4, .4), R.uniform(-.4, .4))

# ——— the hall walls become a real shell, so the beams can be laid across an open hall ———
IN = 9.2
for o in [o for o in O if o.name.startswith(('jagaW_body', 'jagaW_bar'))]:
    for md in list(o.modifiers): o.modifiers.remove(md)
    bm = bmesh.new(); bm.from_mesh(o.data); caps = [f for f in bm.faces if len(f.verts) > 8]; zs = [f.calc_center_median().z for f in caps]; rings = [[v.co.copy() for v in f.verts] for f in caps]
    bmesh.ops.delete(bm, geom=caps, context='FACES_ONLY')
    for r_, z_ in zip(rings, zs):
        o_ = [bm.verts.new(p) for p in r_]; q_ = []
        for p in r_: d = Vector((p.x - JX, p.y)); k_ = IN / max(abs(d.x), abs(d.y)); q_.append(bm.verts.new((JX + d.x * k_, d.y * k_, z_)))
        for i in range(len(r_)):
            j = (i + 1) % len(r_)
            try: bm.faces.new((o_[i], o_[j], q_[j], q_[i]))
            except ValueError: pass
    z0, z1 = min(zs), max(zs); c_ = [(-IN, -IN), (IN, -IN), (IN, IN), (-IN, IN)]
    for i in range(4): a, b_ = c_[i], c_[(i + 1) % 4]; bm.faces.new([bm.verts.new((JX + p[0], p[1], z)) for p, z in ((a, z0), (b_, z0), (b_, z1), (a, z1))])
    bm.normal_update(); bm.to_mesh(o.data); bm.free()
pm = [D.materials['khondalite']]       # a fuller crowning stone: lotus seat, ribbed pot, bud
kill('v_kalasha'); rib = lambda th, z: 1 - .022 * (1 - abs(math.sin(16 * th)) ** .6) * (1 if .75 < z < 2.3 else 0)
pr = [(1.0, 0), (1.45, .05), (1.55, .22), (1.2, .38), (.72, .50), (.66, .66), (1.0, .82), (1.42, 1.15), (1.55, 1.5), (1.42, 1.85), (1.0, 2.15), (.62, 2.3), (.52, 2.42), (.86, 2.54), (.88, 2.64), (.46, 2.74), (.40, 2.86), (.52, 3.0), (.46, 3.25), (.24, 3.55), (.05, 3.9), (.01, 4.0)]
pr = [tuple(.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t * t + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t ** 3) for k in (0, 1)) for a, b, c, d in zip([pr[0]] + pr, pr, pr[1:], pr[2:] + [pr[-1]]) for t in [q / 6 for q in range(6)]] + [pr[-1]]
V, F = lathe([(max(.005, a), b) for a, b in pr], 320, rib); o = mesh_obj('v_kalasha', V, F, pm[0], D.collections['temple'], True); o.location = (DX, 0, 63.35); o.data.transform(Matrix.Scale(.82, 4)); bpy.context.view_layer.update()
for o in O:                      # each piece of the temple: its height range, used by the build state
    if o.type == 'MESH' and o.users_collection and o.users_collection[0].name == 'temple': zz = [(o.matrix_world @ Vector(c)).z for c in o.bound_box]; o['z0'], o['z1'] = min(zz), max(zz)
for m_ in D.materials: m_.use_fake_user = True
for m_ in list(D.meshes):
    if m_.name.startswith(('boat_', 'tuft', 'fig_')): m_.use_fake_user = True
sc['seaz'] = SEA; bpy.context.view_layer.update(); bpy.ops.wm.save_as_mainfile(filepath=HERE + 'konark_v7.blend', compress=True); print('WORLD objects', len(O), 'people', len([o for o in O if o.name.startswith('P_')]))
