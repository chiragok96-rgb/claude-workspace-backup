# Konark storyboard v7: one build state, one sun path, one camera journey. shot_v7.py <pct> <samples> <id...|all>
import bpy, math, sys, os, ast, random
from mathutils import Vector, Matrix
HERE = '/home/user/konark/'; sys.path.insert(0, HERE); from geo import *
PCT, SAMP, IDS = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3:]
bpy.ops.wm.open_mainfile(filepath=HERE + 'konark_v7.blend'); D = bpy.data; O = D.objects; sc = bpy.context.scene; R = random.Random(5); pi = math.pi
CW = D.collections['w7']; JX, PH, DX, PHW, SEA = 14.0, 4.0, -20.5, 18.0, sc['seaz']; mt = D.materials
S0, wood, bam, rope, thatch, mud, iron, coal, hotm = [mt[n] for n in ('khondalite', 'timber', 'bamboo', 'coir', 'thatch', 'mudwall', 'ironbar', 'coal', 'hotiron')]
tree = ast.parse(open(HERE + 'world7.py').read()); exec(compile(ast.Module([n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name not in ('kill', 'palm', 'tuft', 'grid')], []), 'kit', 'exec'))
FIG = {m.name[4:]: m for m in D.meshes if m.name.startswith('fig_') and '.' not in m.name}; BL = []
for m in D.meshes:
    if m.name.startswith('blk_src') and m.users: xs, ys, zs = zip(*[v.co for v in m.vertices]); BL.append((m, max(xs), max(ys), max(zs)))
src = {('hull' if n == 'boat_wood' else n): D.meshes[n] for n in ('boat_wood', 'boat_rope', 'boat_sail', 'boat_seam', 'boat_stone')}; TF = [m for m in D.meshes if m.name.startswith('tuft')]
sc.view_settings.look = 'AgX - Medium High Contrast'; sc.render.resolution_percentage = PCT; sc.cycles.samples = SAMP; N_ = sc.world.node_tree.nodes; SKY, BG, CLOUD, CUT = N_['Sky Texture'], N_['Background'], N_['cloudcol'], N_['cloudcut']; SUN, MOON, CAM = O['sun'], O['moon'], O['cam']
TEMPLE = [o for o in O if 'z0' in o]; T = O['terrain']; HERO = O['wheel_S09'].location.copy(); HX, HY = HERO.x, HERO.y
G = lambda *p: [o for o in O if o.name.startswith(p)]
def sun(el, az, energy=None, cloud=None, bgk=.12):
    SKY.sun_elevation = math.radians(el); SKY.sun_rotation = math.radians(az); a, e = math.radians(az), math.radians(max(el, .4)); d = Vector((math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e))); SUN.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler()
    w = max(0, 1 - el / 30); SUN.data.color = (1, 1 - .25 * w, 1 - .55 * w); SUN.data.energy = energy if energy is not None else 1.4 + 3.6 * min(1, max(el, 0) / 25); BG.inputs['Strength'].default_value = bgk; MOON.data.energy = 0
    k = min(1, max(0, el) / 20); CLOUD.outputs[0].default_value = (*(cloud or (7.5 + 1.0 * k, 4.6 + 3.7 * k, 3.0 + 4.8 * k)), 1)
def night(d, strength, glow=.05):
    SKY.sun_elevation = math.radians(-3.2); SKY.sun_rotation = math.radians(80); BG.inputs['Strength'].default_value = glow; SUN.data.energy = 0; MOON.rotation_euler = (-Vector(d).normalized()).to_track_quat('-Z', 'Y').to_euler(); MOON.data.energy = strength * 6; CLOUD.outputs[0].default_value = (.55, .62, .85, 1)
def moon_at(c, d, el, r, dist=900):
    v = Vector((d[0], d[1], 0)).normalized() * math.cos(math.radians(el)) + Vector((0, 0, math.sin(math.radians(el)))); m = mt.get('moon7') or mat_emit('moon7', (.88, .92, 1), 7); V, F = lathe([(0, -r)] + [(r * math.cos(t), r * math.sin(t)) for t in [-pi / 2 + pi * i / 20 for i in range(1, 20)]] + [(0, r)], 40); o = add('moon7', (V, F), m, tuple(Vector(c) + v * dist), 0, True); o.visible_shadow = False
def camera(p, a, lens): CAM.location = p; CAM.data.lens = lens; CAM.rotation_euler = (Vector(a) - Vector(p)).to_track_quat('-Z', 'Y').to_euler()
def temple(plinth=True, wheels=True, horses=True, deula=0, hall=0):
    """deula / hall: None = finished, else the height reached so far"""
    for o in TEMPLE:
        n = o.name; v = plinth if n.startswith(('plinth', 'stair', 'kerb', 'niche')) else wheels if n.startswith('wheel') else horses if n.startswith('horse') else (deula is None or o['z1'] <= deula + .06) if n.startswith('v_') else (hall is None or o['z1'] <= hall + .06) if n.startswith('jaga') else True
        o.hide_render = not v
def world(yard=True, land=True, boats=True, today=0):
    for o in G('Y_', 'P_yard'): o.hide_render = not yard
    for o in G('P_land', 'land'): o.hide_render = not land
    for o in G('B_', 'P_B_'): o.hide_render = not boats
    T.data.shape_keys.key_blocks['today'].value = today
    for o in G('sea', 'far_sea', 'bird7'): o.hide_render = bool(today)
    for o in G('found_', 'torch', 'spark', 'diyahero', 'boat'): o.hide_render = True
def clear(x0, y0, x1, y1, pre=('Y_', 'P_yard', 'P_land', 'land', 'grass7', 'palm7')):
    for o in O:
        if o.name.startswith(pre) and x0 < o.matrix_world.translation.x < x1 and y0 < o.matrix_world.translation.y < y1: o.hide_render = True
def half(pre, h):       # half width of the last finished course
    b = max((o for o in TEMPLE if o.name.startswith(pre) and '_o' not in o.name and o['z1'] <= h + .06), key=lambda o: o['z1']); c = [b.matrix_world @ Vector(q) for q in b.bound_box]; return max(abs(q.y) for q in c), b['z1']
def laying(cx, hw, z, frac, rows=2, start=0, men=8, tag='lay'):
    """the course being laid right now: a stepped, unfinished ring of loose blocks with its masons on top"""
    P = 8 * hw; r = hw - .75
    def at_(s):
        s %= P; k = int(s // (2 * hw)); t = s % (2 * hw) - hw; return [(cx + t, -r, 0), (cx + r, t, pi / 2), (cx - t, r, 0), (cx - r, -t, pi / 2)][k]
    for q in range(rows):
        s = start * P + q * 1.0
        while s < start * P + P * (frac - .13 * q): x, y, a = at_(s); block(x, y, z + q * .54, a + R.uniform(-.02, .02), tag); s += 2.12
    for i in range(men): x, y, a = at_(start * P + P * frac * (i + .5) / men); k = (r - 1.7) / r; man(R.choice(('chisel', 'push', 'stand', 'carry', 'point')), cx + (x - cx) * k, y * k, z, math.degrees(math.atan2(y, x - cx)) + R.uniform(-30, 30), tag)
def scaffold(cx, hw, z0, z1, tag='scaf', sides=(0, 1, 2, 3), men=14, out=1.2, lv=3.4, hw0=None, step=3.1):
    P, Q = [], []; w = hw + out; n = max(3, round(2 * w / step)); w0 = (hw0 or hw) + out; levels = [z0 + lv * i for i in range(1, int((z1 - z0) / lv) + 1)]
    wz = lambda z: w0 + (w - w0) * max(0, min(1.1, (z - z0) / (z1 - z0)))
    def f(k, t, d, z): u = wz(z); t = t * u / w; return [(cx + t, -(u + d), z), (cx + u + d, t, z), (cx - t, u + d, z), (cx - u - d, -t, z)][k]
    for k in sides:
        for d in (0, 1.3):
            for i in range(n + 1): t = -w + 2 * w * i / n + R.uniform(-.1, .1); P.append(cyl(f(k, t, d, z0), f(k, t + R.uniform(-.15, .15), d, z1 + R.uniform(.4, 1.6)), .075, 6))
            for z in levels: P.append(cyl(f(k, -w - 1.6, d, z), f(k, w + 1.6, d, z + R.uniform(-.06, .06)), .055, 6))
        for z in levels: V = [f(k, -w, .12, z + .06), f(k, w, .12, z + .06), f(k, w, 1.2, z + .06), f(k, -w, 1.2, z + .06)]; Q.append((V + [(a, b, c + .07) for a, b, c in V], [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]))
        for i in range(0, n, 2): P.append(cyl(f(k, -w + 2 * w * i / n, 1.35, z0), f(k, -w + 2 * w * min(n, i + 2) / n, 1.35, min(z1, z0 + 2 * lv)), .05, 6))
    add(tag, P, bam); add(tag, Q, wood)
    for i in range(men): k = R.choice(sides); p = f(k, R.uniform(-w + 1, w - 1), .66, R.choice(levels[-4:]) + .13); man(R.choice(('chiselup', 'chiselup', 'carry', 'stand')), *p, math.degrees(math.atan2(-p[1], cx - p[0])) if abs(p[1]) > .1 else 0, tag)
def sheer(x, y, z, face, drop, tag='sheer', H=8.0, n=5, stone=True):
    """timber sheerlegs with a stone on the rope and its hauling team; the load is over the edge in direction face"""
    f = math.radians(face); M_ = Matrix.Translation((x, y, z)) @ Matrix.Rotation(f, 4, 'Z'); tip = (3.2, 0, H); P = [cyl((0, s * 2.1, 0), (tip[0] + .15, -s * .12, H + .4), .13, 8) for s in (-1, 1)] + [cyl((.9, -1.55, 2.3), (.9, 1.55, 2.3), .08, 6), cyl((-6.5, 0, 0), tip, .05, 6)]; add(tag, P, wood).matrix_world = M_
    add(tag, [cyl(tip, (tip[0], 0, drop + .9), .04, 6), cyl(tip, (-3.0, .5, 1.15), .04, 6), cyl((-3.0, .5, 1.15), (-3.0 - 1.2 * n, .5, 1.05), .04, 6), cyl((tip[0], 0, drop + .9), (tip[0] - .8, .5, drop + .1), .03, 5), cyl((tip[0], 0, drop + .9), (tip[0] + .8, -.5, drop + .1), .03, 5), cyl((tip[0], 0, drop + .9), (tip[0] - .8, -.5, drop + .1), .03, 5), cyl((tip[0], 0, drop + .9), (tip[0] + .8, .5, drop + .1), .03, 5)], rope).matrix_world = M_
    if stone: o = mesh_obj(tag, *boxv(tip[0] - .95, -.62, drop - .55, tip[0] + .95, .62, drop + .1), S0, CW); bevel(o, .04); o.matrix_world = M_
    for i in range(n): p = M_ @ Vector((-3.4 - 1.2 * i, .5 + (.35 if i % 2 else -.35), 0)); man('pull', p.x, p.y, p.z, face, tag)
def groove(pts, w, tag='draw', closed=False):
    V, F = [], []; P = [Vector(p) for p in pts] + ([Vector(pts[0])] if closed else []); Q = []
    for a, b in zip(P, P[1:]): n = max(1, int((b - a).length / .4)); Q += [a.lerp(b, i / n) for i in range(n)]
    Q.append(P[-1]); hump = []
    for i, p in enumerate(Q):
        t = (Q[min(i + 1, len(Q) - 1)] - Q[max(i - 1, 0)]); t = t.normalized() if t.length else Vector((1, 0)); s = Vector((-t.y, t.x))
        for d, h in ((-w * 1.5, -.02), (-w * .95, .06), (-w * .7, .035), (0, .025), (w * .7, .035), (w * .95, .06), (w * 1.5, -.02)): q = p + s * d; V.append((q.x, q.y, then(q.x, q.y) + h + .01))
    F = [(i * 7 + j, i * 7 + j + 1, i * 7 + j + 8, i * 7 + j + 7) for i in range(len(Q) - 1) for j in range(6)]; o = add(tag, (V, F), T.data.materials[0], smooth=False); w_ = mt.get('wet7') or mat_basic('wet7', (.085, .050, .028), .8); o.data.materials.append(w_)
    for p in o.data.polygons: p.material_index = 1 if p.index % 6 in (2, 3) else 0
def smoke(x, y, z, h, w):
    m = mt.get('smoke7')
    if not m:
        m = D.materials.new('smoke7'); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']; b.inputs['Base Color'].default_value = (.62, .60, .58, 1); b.inputs['Roughness'].default_value = 1; tc = N.new('ShaderNodeTexCoord'); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 3.2; n.inputs['Detail'].default_value = 7; n.inputs['Distortion'].default_value = .8; L.new(tc.outputs['Generated'], n.inputs['Vector'])
        at = N.new('ShaderNodeAttribute'); at.attribute_name = 'a'; r = N.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value = .42; r.inputs['From Max'].default_value = .72; L.new(n.outputs['Fac'], r.inputs['Value']); u = N.new('ShaderNodeMath'); u.operation = 'MULTIPLY'; L.new(r.outputs[0], u.inputs[0]); L.new(at.outputs['Fac'], u.inputs[1]); L.new(u.outputs[0], b.inputs['Alpha'])
    r = Vector((CAM.location.y - y, x - CAM.location.x, 0)).normalized(); V, F, A = [], [], []
    for i in range(17):
        t = i / 16; c = Vector((x, y, z + h * t)) + r * (1.8 * t * t * h * .16); ww = w * (.18 + .9 * t)
        for j in range(9): s = j / 4 - 1; V.append(c + r * s * ww); A.append(max(0, 1 - s * s) * (1 - t) ** .8 * min(1, t * 6) * .55)
    F = [(i * 9 + j, i * 9 + j + 1, i * 9 + j + 10, i * 9 + j + 9) for i in range(16) for j in range(8)]; o = add('smoke', (V, F), m, smooth=True); a = o.data.attributes.new('a', 'FLOAT', 'POINT'); a.data.foreach_set('value', A); o.visible_shadow = False
def glow(p, e, col=(1, .5, .16), r=.15): l = D.lights.new('gl7', 'POINT'); l.energy = e; l.color = col; l.shadow_soft_size = r; o = O.new('gl7', l); CW.objects.link(o); o.location = p
PM = [m for m in D.meshes if m.name.startswith('palm') and m.users]
def plant7(x, y, tag): inst(R.choice(PM), tag, (x, y, then(x, y) - .1), R.uniform(0, 6.3), R.uniform(.85, 1.25))
def pitsand():
    m = mt.get('pitsand7')
    if not m:
        m = T.data.materials[0].copy(); m.name = 'pitsand7'
        for n in m.node_tree.nodes:
            if n.type == 'MAP_RANGE' and n.inputs['From Min'].default_value < -.5: n.inputs['From Min'].default_value = -90; n.inputs['From Max'].default_value = -80
    return m
def dig():
    vg = T.vertex_groups.get('dig') or T.vertex_groups.new(name='dig'); vg.add([v.index for v in T.data.vertices if -52 < v.co.x < 50 and abs(v.co.y) < 33], 1, 'ADD'); m = T.modifiers.new('dig', 'MASK'); m.vertex_group = 'dig'; m.invert_vertex_group = True
    V = []; rows = [(-6, .24), (-1.5, .30), (0, .75), (1.6, .4), (5, -2.6), (5.9, -2.75), (11, -6), (30, -6)]
    K, Q = 60, []
    for (g0, z0), (g1, z1) in zip(rows, rows[1:-1]):
        for q in range(5): Q.append((g0 + (g1 - g0) * q / 5, z0 + (z1 - z0) * q / 5))
    Q.append(rows[-2]); n = 4 * K
    for g, z in Q:
        a, b = 50 - g + 1, 33 - g; c = [(-a, -b), (a, -b), (a, b), (-a, b)]
        for s in range(4):
            for k in range(K):
                u = k / K; x = c[s][0] * (1 - u) + c[(s + 1) % 4][0] * u; y = c[s][1] * (1 - u) + c[(s + 1) % 4][1] * u; f = min(1, max(0, g + 1) / 2) * min(1, abs(z + 6) / 2)
                w_ = f * (.55 * math.sin(x * .55 + y * .7) * math.sin(x * .21 - y * .3) + .3 * math.sin(x * 1.3 + g * 1.7 + y * 1.1)); V.append((-1 + x * (1 + w_ * .012), y * (1 + w_ * .02), z + w_ * .55))
    add('pit7', (V, [(r * n + i, r * n + (i + 1) % n, r * n + n + (i + 1) % n, r * n + n + i) for r in range(len(Q) - 1) for i in range(n)]), pitsand(), smooth=True)
    add('pitf', boxv(-45, -28, -6.6, 43, 28, -6.0), pitsand())
S = {}
def shot(i): return lambda f: S.__setitem__(i, f)
def path_(t): return 45 + 4 * t + 17 * t ** 3, -4 - 60 * t
def pilgrims(n=70):
    for i in range(n): t = R.random() ** .9; x, y = path_(t); x += R.gauss(0, 1.5); y += R.gauss(0, 1.0); man(R.choice(('namaste', 'namaste', 'lamp', 'stand', 'namaste', 'boystand')), x, y, .25, math.degrees(math.atan2(max(8, path_(max(0, t - .12))[1] - y), path_(max(0, t - .12))[0] - x)) + R.uniform(-15, 15), 'pil')
    for i, z in enumerate((.9, 1.7, 2.6, 3.4)):
        for s in (-1.6, .2, 1.7): man(R.choice(('namaste', 'lamp', 'stand')), 40.6 - i * 2.2, s, z - .25, 180, 'pil')
    for i in range(12): man(R.choice(('namaste', 'stand', 'lamp')), R.uniform(-34, 30), -R.uniform(16.4, 17.2), PH, R.uniform(-120, -60), 'deck')

def hook():      # first and last image: the finished chariot, morning, the sea right beside it
    temple(True, True, True, None, None); world(False, False, True); clear(30, -80, 76, -8, ('grass7', 'palm7')); pilgrims(); flag(DX, 0, 66.0, 7, 'flagtop'); sun(24, 118); [flag(path_(t)[0] + s * 3.6, path_(t)[1], .2, 5.0, 'pf', c) for t in (.1, .27, .44, .61, .78) for s, c in ((-1, (.62, .07, .02)), (1, (.75, .42, .03)))]; [plant7(x, y, 'fp') for x, y in ((22, -50), (17, -45), (27, -57), (12, -54), (84, 6), (90, 14), (79, 16), (95, 2))]; camera((94, -80, 27), (9, 0, 17.5), 21.5)
@shot('01')
def _(): hook()
@shot('02')      # line 1a: an empty shore, dawn over the sea
def _():
    temple(False, False, False); world(False, False, True); clear(-30, -30, 60, 40, ('palm7',)); sun(4.0, 74, cloud=(9, 4.2, 2.0)); sc.view_settings.exposure = -.35
    [man(p, 97 + x, y, then(97 + x, y), a, 'a', 1.0) for p, x, y, a in (('point', 4.0, -1.2, 16), ('boystand', 4.8, -2.6, 12), ('stand', 2.6, 2.2, 24), ('stand', 1.2, 3.6, 10), ('namaste', 1.6, -4.0, 18))]; boat(158, 22, 1.9, 'b', 1, True, 2); boat(196, 50, 2.3, 'b', 1, True, 2); camera((88.5, -5.2, 3.3), (138, 10, 5.0), 27)
@shot('03')      # lines 1b-3: the master draws the chariot-temple in the sand
def _():
    temple(False, False, False); world(False, False, True); clear(-14, -70, 50, 30); X0, Y0 = 18, -36; q = lambda x, y: (X0 + x, Y0 + y); L_ = lambda p, w=.17, c=False: groove([q(*a) for a in p], w * 1.25, closed=c)
    circ = lambda cx, cy, r, n=40: [(cx + r * math.cos(2 * pi * i / n), cy + r * math.sin(2 * pi * i / n)) for i in range(n)]
    L_([(-9, 0), (8.5, 0), (8.5, 1.6), (-9, 1.6)], .17, True)
    for i in range(6):
        cx = -7.4 + i * 2.8; L_(circ(cx, .4, 1.15), .15, True)
        for k in range(8): a = k * pi / 4; L_([(cx + .22 * math.cos(a), .4 + .22 * math.sin(a)), (cx + 1.05 * math.cos(a), .4 + 1.05 * math.sin(a))], .07)
    tw = [(-8.2, 1.6), (-8.2, 5.2), (-8.0, 8.5), (-7.4, 11.4), (-6.5, 13.4), (-5.9, 14.0), (-3.3, 14.0), (-2.7, 13.4), (-1.8, 11.4), (-1.2, 8.5), (-1.0, 5.2), (-1.0, 1.6)]; L_(tw); L_([(-6.9, 14.0), (-7.1, 14.7), (-6.4, 15.3), (-2.8, 15.3), (-2.1, 14.7), (-2.3, 14.0)]); L_([(-4.6, 15.3), (-4.6, 16.9)]); L_([(-8.0, 5.2), (-1.0, 5.2)], .10); L_([(-7.6, 9.6), (-1.5, 9.6)], .10)
    L_([(-.2, 1.6), (-.2, 5.0), (-.8, 5.0), (.4, 6.4), (.9, 6.4), (1.7, 7.7), (2.2, 7.7), (2.9, 8.9), (5.1, 8.9), (5.8, 7.7), (6.3, 7.7), (7.1, 6.4), (7.6, 6.4), (8.8, 5.0), (8.2, 5.0), (8.2, 1.6)]); L_([(2.9, 8.9), (3.1, 9.8), (4.9, 9.8), (5.1, 8.9)]); L_([(-.2, 5.0), (8.2, 5.0)], .10); L_([(.9, 6.4), (7.1, 6.4)], .10); L_([(2.2, 7.7), (5.8, 7.7)], .10); L_([(3.2, 1.6), (3.2, 3.9), (4.0, 4.7), (4.8, 3.9), (4.8, 1.6)], .12)
    for k in range(3): dx, dy = 9.6 + k * 1.5, .1 * k; L_([(dx, -.4), (dx + .2, 1.2), (dx + .1, 1.7), (dx + 1.1, 1.9), (dx + 1.5, 2.9), (dx + 2.0, 2.7), (dx + 1.7, 2.1), (dx + 1.6, 1.2), (dx + 1.8, -.4)], .10)
    man('draw', X0 + 4.6, Y0 - 3.2, .27, 100, 'a', 1.0); man('boystand', X0 + 6.3, Y0 - 3.6, .27, 120, 'a', 1.0); L_([(1.0, -2.0), (4.3, -2.3)], .12); man('point', X0 - 1.5, Y0 - 4.6, .27, 75, 'a', 1.0)
    for x, y, a, p in ((-10.6, 4, 0, 'stand'), (-11.4, 6.4, -10, 'point'), (-10.4, 9.0, -20, 'stand'), (10.6, 8.0, 190, 'stand'), (11.8, 10.2, 200, 'point'), (0.6, 13.6, 250, 'stand'), (2.4, 14.6, 260, 'stand')): man(p, X0 + x, Y0 + y, then(X0 + x, Y0 + y), a, 'a', 1.0)
    sun(13, 88); camera((X0 + 3.4, Y0 - 17.5, 13.5), (X0 + 2.2, Y0 + 5.0, .2), 20)
@shot('04')      # line 4: the stone comes down the river by boat
def _():
    temple(False, False, False); world(True, True, True); clear(-52, -24, 52, 23, ('Y_', 'P_yard')); boat(37, 71, pi + .28, 'b', 1, True, 3); boat(18, 78, pi + .1, 'b', 1, True, 3); sun(20, 100); camera((59, 73, 5.6), (-4, 55, 3.4), 24)
@shot('05')      # line 4b: hauled off the shore, rollers and ropes
def _():
    temple(False, False, False); world(True, True, True); clear(-10, -60, 45, 23); haul(15, 19, .25, -90, 8, 'h', 2.0); haul(1, 26, .25, -90, 6, 'h', 1.6); man('point', 20.8, 5, .25, 250, 'h'); boat(10, 57, .1, 'b', 1, True, 2); sun(26, 108); clutter(12, 3, 9, 200); camera((21.5, -1.5, 3.6), (12.4, 14.0, 1.9), 23)
@shot('06')      # line 5: the weight goes into the sand
def _():
    temple(False, False, False); world(True, True, True); clear(-24, -34, 45, 23); haul(13, 0, -.85, -60, 5, 'h', 2.7, up=.24, lead=6.6)
    V, F = [], []; n = 72; prof = [(.80, -1.9), (.98, -.35), (1.12, .28), (1.3, .34), (1.6, .18), (2.1, .06), (2.7, -.03)]
    for i in range(n):
        a = 2 * pi * i / n
        for k, (r, z) in enumerate(prof): w = 1 + .10 * math.sin(a * 5 + k) + .05 * math.sin(a * 13); x, y = 4.4 * r * w * math.cos(a), 2.5 * r * w * math.sin(a); c, s = math.cos(-pi / 3), math.sin(-pi / 3); V.append((13.2 + x * c - y * s, -.4 + x * s + y * c, .25 + z * w))
    for i in range(n):
        for k in range(6): F.append((i * 7 + k, ((i + 1) % n) * 7 + k, ((i + 1) % n) * 7 + k + 1, i * 7 + k + 1))
    add('mound', (V, F), T.data.materials[0], smooth=True)
    for x, y, a in ((7.2, 3.2, -30), (8.4, 5.0, -50), (18.6, 3.2, 215), (20.0, .6, 190)): man('push', x, y, .25, a, 'h')
    man('point', 21.5, -5.5, .25, 150, 'h'); man('stand', 23, -4.0, .25, 160, 'h'); sun(31, 114); clutter(8, -8, 6, 90); camera((2.6, -9.6, 4.6), (15.2, -3.4, .9), 22)
@shot('07')      # line 6a: the foundation
def _():
    temple(False, False, False); world(True, True, True); clear(-60, -40, 58, 40); dig()
    for i in range(4): o = O['found_%d' % i]; o.hide_render = False; [setattr(sl, 'link', 'OBJECT') or setattr(sl, 'material', S0) for sl in o.material_slots]
    z = -13.5 + 3 * 2.25 + 2.2
    for j in range(13):
        for i in range(37):
            x, y = -41 + i * 2.12, -19.5 + j * 1.5
            if x < 23 + 7 * math.sin(j * .7) + R.uniform(-3, 3): block(x, y, z, R.uniform(-.03, .03), 'f')
            if x < -2 + 7 * math.sin(j * .9 + 1): block(x + .7, y, z + .55, R.uniform(-.03, .03), 'f')
    haul(31, 3, z + .5, 180, 5, 'h', 1.7); haul(33, -11, z + .5, 180, 5, 'h', 1.5)
    for i in range(60): x, y = R.uniform(-36, 34), R.uniform(-19, 19); man(R.choice(('carry', 'push', 'chisel', 'carry', 'stand')), x, y, z + (1.05 if x < -8 else .5 if x < 14 else 0), R.uniform(0, 360), 'p')
    for i in range(18): man(R.choice(('carry', 'stand', 'point')), R.uniform(-48, 48), R.choice((-34.5, 34.5)) + R.uniform(-.8, .8), .55, R.uniform(0, 360), 'p')
    for x, y, a in ((30, -29, 90), (4, -29, 90), (-18, 29, -90), (14, 29, -90)): f = -1 if y < 0 else 1; add('lad', [cyl((x + s * .4, y, .9), (x + s * .4, y - f * 6.6, z), .07, 6) for s in (-1, 1)] + [cyl((x - .4, y - f * 6.6 * t, .9 + (z - .9) * t), (x + .4, y - f * 6.6 * t, .9 + (z - .9) * t), .045, 5) for t in [i / 13 for i in range(1, 13)]], bam)
    for i in range(46): x = R.uniform(-30, 48); q = R.random(); y = -33.5 + 9.5 * q; block(x, y, .35 - 6.2 * max(0, q - .12), R.uniform(0, 3), 'sl', R.uniform(.35, .8))
    for i in range(16): x = R.uniform(-10, 46); man(R.choice(('carry', 'stand', 'point', 'carry')), x, -34.2 + R.uniform(-.7, .5), .5, R.uniform(60, 180), 'sl')
    sun(36, 122); camera((51, -41, 13.5), (8, -3, -3.6), 22)
@shot('08')      # lines 6b-7a: the platform rises, the wheels are carved
def _():
    temple(True, True, False); world(True, True, True); clear(-60, -29, 80, -16); W = sorted(G('wheel_S'), key=lambda o: -o.location.x)
    for i, o in enumerate(W):
        if i in (1, 3, 4, 6, 7, 9, 10): o.hide_render = True; V, F = cyl((0, .15, 0), (0, -.42, 0), 1.72, 48); w = add('raw', (V, F), S0, tuple(o.location)); bevel(w, .06)
        x = o.location.x
        for s in ((-1, 1) if i < 8 else (1,)): man('chiselup', x + s * .95, -PHW - 2.1, .25, 90 - s * 8, 'c')
        man('chisel', x + 1.9, -PHW - 1.95, .25, 105, 'c')
    laying(-3, 14.5, PH, .8, 2, .02, 14); 
    for i in range(14): man(R.choice(('carry', 'stand', 'push')), R.uniform(-30, 30), -R.uniform(13.6, 16.5), PH, R.uniform(-160, -20), 'c')
    haul(26, -26.5, .25, 180, 6, 'h', 1.6); sheer(22, -15.2, PH, -90, 1.4, H=6.5, n=5); sun(40, 130); clutter(31, -22.5, 9, 420); [man('chisel', x, y, .25, a, 'c') for x, y, a in ((33.5, -23.5, 100), (30.2, -25.0, 60))]; block(33.4, -22.3, .2, .2, 'c', 1); block(30.8, -24, .2, 1, 'c', 1); camera((39.5, -28.2, 3.3), (10, -16.6, 3.6), 23)
@shot('09')      # line 7b: seven horses
def _():
    temple(True, True, True); world(True, True, True); clear(24, -34, 66, 23); laying(-3, 14.5, PH, .9, 2, .0, 14)
    for x, y, a, p in ((40.0, -13.4, 120, 'chiselup'), (42.4, -8.6, 160, 'chiselup'), (42.0, -5.0, 200, 'chiselup'), (38.4, -14.2, 95, 'stand'), (43.4, 5.2, 175, 'chiselup'), (42.6, 9.0, 190, 'chiselup'), (44.6, -11.6, 150, 'chisel'), (46.2, -1.5, 180, 'point'), (47.0, .2, 185, 'boystand')): man(p, x, y, .25, a, 'c')
    sun(42, 126); clutter(43, -11, 8, 380); camera((49.0, -17.6, 2.5), (36.6, -5.4, 2.8), 25)
@shot('10')      # lines 8-9: the wheel tells the hour
def _():
    temple(True, True, True); world(True, True, True); clear(HX - 14, -34, HX + 14, -17); man('point', HX + 1.75, HY - 2.3, .25, 150, 'c', 1.0); man('boystand', HX + .75, HY - 3.0, .25, 105, 'c', 1.0); man('chisel', HX - 3.0, HY - 1.7, .25, 80, 'c', 1.0); clutter(HX - .5, HY - 3.4, 4, 160)
    laying(-3, 14.5, PH, .9, 1, 0, 6); sun(44, 140); camera((HX + 1.2, HY - 10.4, 1.9), (HX - .1, HY, 2.6), 27)
@shot('11')      # lines 10-11: the tower, stone on stone
def _():
    h = 36.5; temple(True, True, True, h, 0); world(True, True, True); hw, z = half(('v_gandi', 'v_bhumi', 'v_bada'), h); laying(DX, hw, z, .62, 3, .88, 12); scaffold(DX, hw + .5, PH, z + 1.5, men=26, sides=(0, 1), hw0=13.6, step=5.2, lv=4.4); sheer(DX + 1.5, -hw + 2.2, z, -90, -4.5, H=7.5, n=5); sheer(DX + hw - 2.2, 2.5, z, 0, -9, H=7.0, n=4, tag='sheer2')
    clear(-6, -60, 44, -22); haul(8, -34, .25, 180, 7, 'h', 1.9); haul(24, -46, .25, 165, 6, 'h', 1.6); stack(-2, -9, PH, .1, 6, 4, 'dk'); stack(4, 6, PH, .4, 5, 3, 'dk')
    for i in range(26): man(R.choice(('carry', 'push', 'stand', 'chisel', 'carry')), R.uniform(-6, 30), R.uniform(-15, 14), PH, R.uniform(120, 240), 'dk')
    for i in range(16): man('carry', 47 - i * 2.3 + R.uniform(-.5, .5), -24 - i * .15, .25, 180, 'q')
    sun(50, 150); clutter(16, -44, 16, 260); camera((37, -66, 9), (-11, -2, 20.0), 23)
@shot('12')      # line 12: from the sea, the Black Pagoda
def _():
    temple(True, True, True, None, 0); world(True, False, True); clear(20, 60, 140, 140, ('B_', 'P_B_')); boat(111, 86, 4.75, 'b', 1.0, False, 6, False); sun(6.5, 226, 1.4, (9.5, 3.6, 1.3)); sc.view_settings.exposure = -.75; camera((134, 112, 5.2), (0, 2, 21), 33)
@shot('13')      # lines 13-14: walls and roof of the hall, course on course
def _():
    h = 19.7; temple(True, True, True, None, h); world(True, True, True); hw, z = half('jagaR', h); laying(JX, hw - .8, z, .68, 2, .9, 16); scaffold(JX, 17.2, PH, z + 1.2, men=26, sides=(0, 1), lv=3.6, step=6.2); sheer(JX + 11.5, -4, z, 0, -6, H=7.5, n=5); sheer(JX - 3, -10.5, z, -90, -7, H=7.5, n=5, tag='sheer2')
    clear(38, -70, 74, -14); haul(50, -36, .25, 165, 6, 'h', 1.8); clutter(54, -40, 12, 260)
    for i in range(18): man(R.choice(('carry', 'carry', 'stand', 'point')), R.uniform(42, 66), R.uniform(-42, -8), .25, R.uniform(130, 200), 'q')
    sun(24, 108); camera((70, -60, 8), (9.5, -2, 16.0), 23)
@shot('15')      # line 16a: iron pieces hammered into one
def _():
    temple(True, True, True, None, 19.7); world(True, True, True); clear(40, -58, 82, -8); x, y = 58, -30; scaffold(JX, 17.2, PH, 20.5, men=16, sides=(0, 1), lv=3.6, step=6.2)
    add('forge', [boxv(-1.6, -1.1, -.2, 1.6, -.8, .75), boxv(-1.6, .8, -.2, 1.6, 1.1, .75), boxv(-1.6, -1.1, -.2, -1.3, 1.1, .75), boxv(1.3, -1.1, -.2, 1.6, 1.1, .75)], mud, (x - 4.2, y + 3.6, .25), .4); cv = [((R.uniform(-1.2, 1.2), R.uniform(-.75, .75), R.uniform(.45, .72)), R.uniform(.10, .19)) for _ in range(90)]; add('coal', [boxv(a - s, b - s, c - s, a + s, b + s, c + s) for (a, b, c), s in cv], coal, (x - 4.2, y + 3.6, .25), .4); glow((x - 4.2, y + 3.6, 1.7), 260)
    for q in (-3.6, 0, 3.6): block(x + q * .9, y + q * .43, .22, .45, 'anv', .95)
    M_ = Matrix.Translation((x, y, .92)) @ Matrix.Rotation(.45, 4, 'Z'); o = add('bar', [boxv(-5.3 + i * .82, -.17, -.0, -5.3 + (i + 1) * .82 - .02, .17, .26) for i in range(13)], iron); o.matrix_world = M_; o = add('barhot', [boxv(-.9, -.18, -.005, 1.5, .18, .275)], hotm); o.matrix_world = M_; glow((x, y, 1.6), 120)
    for t, s, p in ((-1.0, 1, 'hammer'), (.35, -1, 'hammer'), (1.7, 1, 'hammer'), (-2.6, -1, 'stand'), (3.6, -1, 'point')): p_ = M_ @ Vector((t, s * 1.45, -.67)); man(p, p_.x, p_.y, .25, math.degrees(.45) - 90 * s, 'f', 1.0)
    P = []
    for i in range(170): d = Vector((R.gauss(0, 1), R.gauss(0, 1), abs(R.gauss(.5, .7)))).normalized(); p_ = Vector((x + .3, y + .1, 1.25)) + d * R.uniform(.1, 1.3); P.append(cyl(p_, p_ + d * R.uniform(.03, .11), .006, 4))
    add('spk', P, hotm); clutter(x, y - 3, 7, 200)
    add('beamdone', [boxv(-5.35, -.2 + i * .62, 0, 5.35, .2 + i * .62, .36) for i in range(3)], iron, (x - 9.5, y - 3.2, .26), .5); man('carry', x - 7, y - 1, .25, 160, 'f'); man('push', x - 6.3, y + 4.6, .25, -30, 'f'); man('stand', x - 8.6, y + 6, .25, -20, 'f'); smoke(x - 4.2, y + 3.6, .9, 13, 3.2)
    sun(46, 152); camera((x + 6.6, y - 9.4, 3.1), (x - 2.6, y + 2.6, 3.7), 24)
@shot('16')      # line 16b: the beams across the open hall
def _():
    h = 17.5; temple(True, True, True, None, h); world(True, True, True)
    for o in TEMPLE:
        if o.name.startswith('jagaR') and o.name.endswith('_c'): o.hide_render = True
        if o.name.startswith('jagaR'): o.hide_render = True
    zt = 16.2; [setattr(add('pil', [boxv(-1, -1, PH, 1, 1, 14.6), boxv(-1.3, -1.3, 14.6, 1.3, 1.3, 15.1), boxv(-1.6, -1.6, 15.1, 1.6, 1.6, 15.6)], S0, (JX + a * 5, b * 5, 0)), 'name', 'pil') for a in (-1, 1) for b in (-1, 1)]
    for s in (-1, 1): add('bm', boxv(-6.4, -.3, 0, 6.4, .3, .5), iron, (JX, s * 5, 15.6))
    for i in range(5): add('bm', boxv(-.2, -5.6, 0, .2, 5.6, .42), iron, (JX - 5 + i * 2.0, 0, 16.1))
    add('bm', boxv(-.2, -5.6, 0, .2, 5.6, .42), hotm if 0 else iron, (JX + 5.6, .8, 16.12), .10)
    for s in (-1, 1): add('rp', [cyl((JX + 5.6, s * 4 + .8, 16.4), (JX + 15.2, s * 4.6, 17.3), .04, 6)], rope); [man('pull', JX + 10.9 + 1.15 * i, s * 4.6 + (.35 if i % 2 else -.35), zt, 180, 'b') for i in range(4)]
    for s in (-1, 1): man('push', JX + 7.2, s * 4.2 + .8, zt - .3 if 0 else 16.1, 180, 'b') if 0 else None
    add('pl', [boxv(-10.4, -1.0, 0, 10.4, 1.0, .12)], wood, (JX, 0, 16.54)); [man(p, JX + x, y, 16.66, a, 'b') for x, y, a, p in ((-4, .3, 0, 'stand'), (-1.5, -.3, 20, 'point'), (3.2, .2, 0, 'carry'))]
    add('pv', [boxv(JX - 13.8, -13.8, zt - .2, JX + 13.8, -9.2, zt + .06), boxv(JX - 13.8, 9.2, zt - .2, JX + 13.8, 13.8, zt + .06), boxv(JX - 13.8, -9.2, zt - .2, JX - 9.2, 9.2, zt + .06), boxv(JX + 9.2, -9.2, zt - .2, JX + 13.8, 9.2, zt + .06)], S0)
    laying(JX, 14.6, zt + .06, .86, 2, .30, 16); 
    for i in range(12): a = R.uniform(0, 360); man(R.choice(('stand', 'carry', 'chisel')), JX - 11.5 + R.uniform(-1, 1), R.uniform(-11, 11), zt, a, 'b')
    scaffold(JX, 16.6, PH, 17.4, men=10, lv=3.2); sun(52, 160); camera((44, -31, 38), (12.2, .6, 14.5), 26)
@shot('14')      # line 14/17: the Jagamohana, finished, full daylight
def _():
    temple(True, True, True, None, None); world(False, False, True); clear(30, -80, 90, 20, ('grass7', 'palm7')); pilgrims(64); [setattr(o, 'hide_render', True) for o in G('v_kalasha')]; [flag(path_(t)[0] + s * 3.6, path_(t)[1], .2, 5.0, 'pf', c) for t in (.1, .27, .44, .61) for s, c in ((-1, (.62, .07, .02)), (1, (.75, .42, .03)))]; sun(40, 146); camera((80, -60, 9.5), (14.5, -1.0, 16.5), 23)
def surf(x, y):         # height of the crown's stone surface at a point
    zs = [60]
    for n in ('v_khapuri', 'v_amalaka'):
        o = O[n]; i = o.matrix_world.inverted(); a = i @ Vector((x, y, 80)); d = i @ Vector((x, y, 40)) - a; h = o.ray_cast(a, d.normalized())
        if h[0]: zs.append((o.matrix_world @ h[1]).z)
    return max(zs)
def crownwork(men=True):
    z = 61.4; P, Q = [], []; r0, r1 = 7.6, 10.4
    for i in range(24):
        a = 2 * pi * i / 24; c, s = math.cos(a), math.sin(a); P += [cyl((DX + r1 * c, r1 * s, z + 1.1), (DX + (r1 - .6) * c, (r1 - .6) * s, 42), .08, 6), cyl((DX + r0 * c, r0 * s, z), (DX + r1 * c, r1 * s, z - .06), .06, 6)]
        for h in (1.05, .55, -4, -8, -12): a2 = 2 * pi * (i + 1) / 24; P.append(cyl((DX + r1 * c, r1 * s, z + h), (DX + r1 * math.cos(a2), r1 * math.sin(a2), z + h), .045, 5))
        a2 = 2 * pi * (i + .97) / 24; Q.append(([(DX + r * math.cos(b), r * math.sin(b), z + h) for h in (0, .08) for r, b in ((r0, a), (r1, a), (r1, a2), (r0, a2))], [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]))
    add('cw', P, bam); add('cw', Q, wood)
    if men:
        for i in range(12): a = R.uniform(0, 6.28); man(R.choice(('stand', 'point', 'stand', 'carry')), DX + 9 * math.cos(a), 9 * math.sin(a), z + .09, math.degrees(a) + 180, 'cw')
@shot('17')      # line 17: the crowning stone on the ropes
def _():
    temple(True, True, True, None, None); world(True, True, True); crownwork(); up = 1.7
    for o in G('v_kalasha'): o.location.z += up
    top = 67.3 + up; apex = (DX, 0, 73.2); add('tri', [cyl((DX + 4.9 * math.cos(a), 4.9 * math.sin(a), surf(DX + 4.9 * math.cos(a), 4.9 * math.sin(a)) - .15), (DX - .12 * math.cos(a), -.12 * math.sin(a), 73.6), .14, 8) for a in (.5, .5 + 2.094, .5 + 4.189)], wood)
    A = (DX + 9.2 * math.cos(-.9), 9.2 * math.sin(-.9), 62.7); B = (DX + 9.4 * math.cos(-2.3), 9.4 * math.sin(-2.3), 62.7); add('tr', [cyl(apex, (DX, 0, top - .2), .05, 6), cyl(apex, A, .045, 6), cyl(apex, B, .045, 6)] + [cyl((DX, 0, top - .1), (DX + 1.1 * math.cos(a), 1.1 * math.sin(a), 64.9 + up), .035, 5) for a in (0, 1.57, 3.14, 4.71)], rope)
    for a0 in (-.9, -2.3): [man('pull', DX + 9.2 * math.cos(a0 + d), 9.2 * math.sin(a0 + d), 61.5, math.degrees(a0 + d) + 180, 'cw') for d in (-.02, .13, -.17, .28)]
    sun(5, 256, 3.2, (9, 4.2, 2.0)); sc.view_settings.exposure = .3; camera((DX + 10.5, -28, 69.5), (DX + .4, 3, 65.0), 25)
def camp(n=260):
    for i in range(n):
        x, y = R.uniform(-60, 80), R.uniform(23, 41); z = then(x, y); o = add('lmp', ell_((x, y, z + 1.0), .11), mt['torch'] if 'torch' in mt else hotm)
def ell_(c, r): V, F = lathe([(0, -r)] + [(r * math.cos(t), r * math.sin(t)) for t in (-.8, 0, .8)] + [(0, r * 1.6)], 6); return [(x + c[0], y + c[1], z + c[2]) for x, y, z in V], F
@shot('18')      # line 18a: Dharmapada alone on the crown, the lamps of the 1,200 below
def _():
    temple(True, True, True, None, None); world(True, False, True); crownwork(False); camp(); man('boypush', DX - .1, -2.05, surf(DX - .1, -2.05) - .04, 90, 'boy', 1.0); [(setattr(O['diyahero_' + n], 'hide_render', False), setattr(O['diyahero_' + n], 'location', (DX - .95, -2.0, surf(DX - .95, -2.0) - .05)), setattr(O['diyahero_' + n], 'scale', (.45, .45, .45)), setattr(O['diyahero_' + n], 'rotation_euler', (0, 0, -2.0))) for n in ('bowl', 'oil', 'wick', 'flame')]; glow((DX - 1.2, -2.5, surf(DX - .95, -2.0) + .75), 55); print('SURF', surf(DX - .95, -2.0), surf(DX - .1, -2.05))
    c = (DX - 6.2, -6.6, 65.4); night((-.7, .1, .62), 1.0, .11); sc.view_settings.exposure = .75; camera(c, (DX + .2, -.7, 64.9), 23); moon_at(c, (5.3, 5.9), 19, 24)
@shot('19')      # line 18b: the leap, a small figure over the sea at first light
def _():
    temple(True, True, True, None, None); world(True, False, True); crownwork(False); man('boyleap', DX + 2.2, 13.9, 60.6, 84, 'boy', 1.0); sun(.6, 66, .35, (8.5, 3.4, 1.7)); sc.view_settings.exposure = -.45; camera((DX - 22, 2.5, 60.2), (DX + 7, 14.0, 57.4), 30)
@shot('20')      # line 18c: rings on the water; the artisans he saved stand with their lamps
def _():
    temple(True, True, True, None, None); world(False, False, False); clear(-60, 22, 30, 60, ('grass7', 'palm7')); cx, cy = -9, 65
    gold = mt.get('ringg') or mat_emit('ringg', (1, .55, .18), 1.5)
    for i, r in enumerate((1.4, 3.2, 5.4, 8.0, 11.0)):
        V, F = [], []; n = 120; w = .34 - .035 * i
        for k in range(n):
            a = 2 * pi * k / n
            for d, h in ((-w * 3, 0), (-w * 1.4, .035), (0, .09 - .01 * i), (w * 1.4, .035), (w * 3, 0)): V.append((cx + (r + d) * math.cos(a), cy + (r + d) * math.sin(a), SEA + .10 + h))
        for k in range(n):
            for j in range(4): F.append((k * 5 + j, ((k + 1) % n) * 5 + j, ((k + 1) % n) * 5 + j + 1, k * 5 + j + 1))
        add('ring', (V, F), mt['water7'], smooth=True)
    for i in range(70):
        a, r = R.uniform(0, 6.28), R.uniform(4, 26); x, y = cx + r * math.cos(a) * 1.5, cy + r * math.sin(a) * .8
        if inland(x, y) < -6: V, F = lathe([(0, 0), (.16, 0), (.30, .10), (.33, .15), (.25, .12), (0, .08)], 14); add('fl', ([(p + x, q + y, z + SEA + .16) for p, q, z in V], F), mt['clay'] if 'clay' in mt else wood); add('fl', ell_((x, y, SEA + .42), .075), mt['torch'] if 'torch' in mt else hotm)
    for i in range(110): x = R.uniform(-46, 24); y = 37.5 + R.uniform(-4.5, 1.6) - .10 * abs(x + 10) * 0; man(R.choice(('lamp', 'namaste', 'lamp', 'stand')), x, y, then(x, y), 90 + math.degrees(math.atan2(-(cx - x), cy - y)) + R.uniform(-8, 8), 'v')
    sun(2.2, 58, 1.7, (9, 4.0, 2.0)); sc.view_settings.exposure = .0; camera((-29, 20.5, 7.6), (-8.5, 60, .8), 24)
@shot('21')      # line 19: today. the sea has gone, the tower has fallen, the wheel still keeps the hour
def _():
    temple(True, True, True, 11.5, None); world(False, False, False, 1); clear(-60, -45, 60, -17, ('palm7',))
    for i in range(60): block(DX + max(-9.5, min(9.5, R.gauss(0, 6))), max(-9.5, min(9.5, R.gauss(0, 6))), 11.32, R.uniform(0, 3), 'rub', R.uniform(.7, 1.3))
    for i in range(1500): x, y = R.uniform(-60, 34), -R.uniform(19.6, 48); inst(R.choice(TF), 'gr', (x, y, .22), R.uniform(0, 6), R.uniform(.35, .7))
    man('namaste', HX - 2.8, HY - 1.8, .25, 70, 't', 1.0); man('boystand', HX - 3.8, HY - 1.7, .25, 75, 't', 1.0); [man(R.choice(('stand', 'namaste', 'point')), HX - R.uniform(8, 38), HY - R.uniform(1.6, 6), .25, R.uniform(0, 120), 't') for _ in range(12)]
    sun(34, 128); camera((HX + 4.4, HY - 7.6, 1.9), (HX - 9.5, HY + .6, 5.6), 21)
@shot('22')      # line 20: you have built Konark — the same image as the first
def _(): hook()
OUT = HERE + 'out_v7/'; os.makedirs(OUT, exist_ok=True); KEEP = {o.name for o in O}; HID = {o.name: o.hide_render for o in O}; LOC = {o.name: o.location.copy() for o in O if o.name.startswith('v_kal')}
for i in (sorted(S) if IDS == ['all'] else IDS):
    for o in [o for o in O if o.name not in KEEP]: O.remove(o)
    for o in O: o.hide_render = HID[o.name]
    for n, l in LOC.items(): O[n].location = l
    if 'dig' in T.modifiers: T.modifiers.remove(T.modifiers['dig'])
    R.seed(int(i) if i != '22' else 1); sc.view_settings.exposure = -.12; S[i](); sc.render.filepath = OUT + 'sb_%s.jpg' % i; bpy.ops.render.render(write_still=True); print('RENDERED', i, flush=True)
