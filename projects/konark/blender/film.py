# Konark, the film. One take, one clock: setup() runs at import, state(t) places every stone, person, light and the camera for time t.
# No keyframes, no handlers, no saved state: any frame can be rendered alone, on any machine, and comes out the same.
import bpy, math, sys, os, ast, random, json
import numpy as np
from mathutils import Vector, Matrix
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, HERE); from geo import *
bpy.ops.wm.open_mainfile(filepath=HERE + 'film_base.blend'); D = bpy.data; O = D.objects; sc = bpy.context.scene; sc.cycles.transparent_max_bounces = 64; R = random.Random(5); NR = np.random.default_rng(5); pi = math.pi
FPS, DUR, NF = 24, 86.0, 2064
CW = D.collections['w7']; JX, PH, DX, PHW, SEA = 14.0, 4.0, -20.5, 18.0, sc['seaz']; mt = D.materials
S0, wood, bam, rope, thatch, mud, iron, coal, hotm = [mt[n] for n in ('khondalite', 'timber', 'bamboo', 'coir', 'thatch', 'mudwall', 'ironbar', 'coal', 'hotiron')]; torch = mt['torch']
tree = ast.parse(open(HERE + 'world7.py').read()); SKIP = ('kill', 'palm', 'tuft', 'grid', 'man', 'haul', 'boat', 'plant', 'newcol', 'hut')
exec(compile(ast.Module([n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name not in SKIP], []), 'kit', 'exec'))
BL = []
for m in D.meshes:
    if m.name.startswith('blk_src'): xs, ys, zs = zip(*[v.co for v in m.vertices]); BL.append((m, max(xs), max(ys), max(zs)))
if not BL:
    for i in range(7): w, d, h = R.uniform(.7, 1.15), R.uniform(.5, .75), R.uniform(.42, .60); o = mesh_obj('blk_src%d' % i, *boxv(-w, -d, 0, w, d, h), S0, CW); bevel(o, .035, 2); me = D.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); BL.append((me, w, d, h)); O.remove(o)
BT = {('hull' if n == 'boat_wood' else n): D.meshes[n] for n in ('boat_wood', 'boat_rope', 'boat_sail', 'boat_seam', 'boat_stone')}; TF = [m for m in D.meshes if m.name.startswith('tuft')]
CAM, SUN, MOON, T = O['cam'], O['sun'], O['moon'], O['terrain']; N_ = sc.world.node_tree.nodes; SKY, BG, CLOUD = N_['Sky Texture'], N_['Background'], N_['cloudcol']
HX, HY = O['wheel_S09'].location.x, O['wheel_S09'].location.y
for o in [o for o in O if o.name.startswith('diyahero') or o.name.startswith('grass7') and 28 < o.location.x < 110 and -105 < o.location.y < -4]: O.remove(o)

# ——— small maths ———
cl = lambda v, a=0., b=1.: max(a, min(b, v))
def ss(a, b, t): u = cl((t - a) / (b - a)); return u * u * (3 - 2 * u)
def eo(a, b, t, p=3): return 1 - (1 - cl((t - a) / (b - a))) ** p
def ei(a, b, t, p=2): return cl((t - a) / (b - a)) ** p
def pw(t, *k):            # smooth piecewise value: (t, v), ...
    if t <= k[0][0]: return k[0][1]
    for (a, x), (b, y) in zip(k, k[1:]):
        if t <= b: return x + (y - x) * ss(a, b, t)
    return k[-1][1]
def lerp(a, b, u): return a + (b - a) * u
SEAM = 76.95              # from here the clock runs towards zero again, so the last frame is the first frame
PT = lambda t: t if t < SEAM else t - DUR

# ——— groups with a time window ———
GR = {}
class grp:
    def __init__(s, name, *win): s.n, s.w = name, win
    def __enter__(s): s.b = {o.as_pointer() for o in O}; s.p = globals().get('CURG'); globals()['CURG'] = s.n; GR.setdefault(s.n, dict(win=s.w, objs=[], on=None))
    def __exit__(s, *a): GR[s.n]['objs'] += [o for o in O if o.as_pointer() not in s.b]; globals()['CURG'] = s.p
UP = []                   # (group or None, function(t))
EV = []                   # sound events: (time, kind, x, y, z, strength)
def upd(g): return lambda f: UP.append((g, f)) or f
def on(g, t): return any(a <= t < b for a, b in GR[g]['win'])

# ——— people ———
PK = np.load(HERE + 'film_people.npz'); PACK = {}; MS = {}; WALK = []; CLK = {'': PT}
SP = dict(walk=1.10, carry=.95, pulla=1.35, pullb=1.55, pullc=1.0, push=1.32, wwalk=.76, boywalk=.90, boyrun=1.28, boypush=.99, drawwalk=.34)
def pk(k):
    if k not in PACK: PACK[k] = PK[k]
    return PACK[k]
def speed(a): return SP[a] / float(pk(a + '_meta')[1])
def pmesh(act, lod, ph, clk):
    while 'A_%s_%d' % (act, lod) not in D.meshes: lod += 1
    k = (act, lod, ph, clk)
    if k not in MS:
        src = D.meshes['A_%s_%d' % (act, lod)]; me = src.copy(); co = np.empty(len(me.vertices) * 3, 'f'); src.vertices.foreach_get('co', co); K, Tm, _ = pk(act + '_meta'); MS[k] = dict(me=me, co=co, d=pk('%s_d%d' % (act, lod)), m=pk('%s_m%d' % (act, lod)), K=int(K), T=float(Tm), g=set(), loop=act != 'boyleap', last=None)
    MS[k]['g'].add(globals().get('CURG')); return MS[k]['me']
def man(act, x, y, z, face, tag='P', s=None, lod=1, ph=None, clk='', parent=None):
    """face = direction in the plan, degrees, 0 = +x"""
    ph = R.randrange(4) if ph is None else ph; o = O.new('P_' + tag, pmesh(act, lod, ph, clk)); CW.objects.link(o); o.location = (x, y, z); o.rotation_euler = (0, 0, math.radians(face + 90)); k = s or R.uniform(.94, 1.05); o.scale = (k,) * 3
    if parent: o.parent = parent
    return o
def walker(act, x, y, face, t0, tag='P', lod=1, z=None, s=None, clk='', rate=1.):
    o = man(act, x, y, 0, face, tag, s, lod, None, clk); f = math.radians(face); v = speed(act) * o.scale[0] * (-1 if act == 'pullc' else 1); WALK.append((o, x, y, math.cos(f) * v, math.sin(f) * v, t0, z, clk, globals()['CURG'])); return o
def people(t):
    for (act, lod, ph, clk), q in MS.items():
        if not any(g is None or GR[g]['on'] for g in q['g']): continue
        s = CLK[clk](t) / q['T'] + ph * .27; s = s % 1 if q['loop'] else cl(CLK[clk](t) / q['T'], 0, .999)
        if q['last'] == s: continue
        q['last'] = s; a = s * q['K']; i = int(a) % q['K']; j = (i + 1) % q['K'] if q['loop'] else min(i + 1, q['K'] - 1); f = a - int(a); d = (q['d'][i] * (1 - f) + q['d'][j] * f) * (q['m'] / 32767)
        q['me'].vertices.foreach_set('co', (q['co'] + d.astype('f').ravel())); q['me'].update()
    for o, x, y, vx, vy, t0, z, clk, g in WALK:
        if GR[g]['on']: u = CLK[clk](t) - t0; px, py = x + vx * u, y + vy * u; o.location = (px, py, then(px, py) if z is None else z)

# ——— the temple: every stone knows its place and the moment it lands ———
TO = [o for o in O if 'z0' in o]; bpy.context.view_layer.update(); HM = [o.matrix_world.copy() for o in TO]; n = len(TO); C = np.zeros((n, 3)); Z0 = np.array([o['z0'] for o in TO]); Z1 = np.array([o['z1'] for o in TO]); SZ = np.zeros(n)
for i, o in enumerate(TO): b = np.array([HM[i] @ Vector(c) for c in o.bound_box]); C[i] = (b.min(0) + b.max(0)) / 2; SZ[i] = (b.max(0) - b.min(0)).max()
def cls_(o): m = o.name; return 'k' if m.startswith('v_kal') else 't' if m.startswith('v_') else 'h' if m.startswith('jaga') else 'w' if m.startswith('wheel') else 'H' if m.startswith('horse') else 'p'
CL = np.array([cls_(o) for o in TO]); AX = np.where((CL == 't') | (CL == 'k'), DX, np.where(CL == 'h', JX, -4.0)); ANG = np.arctan2(C[:, 1], C[:, 0] - AX) / (2 * pi) % 1; RND = NR.random(n); SM = np.where(SZ < 1.6, 1., 0.)
is_ = {k: CL == k for k in 'kthwHp'}; KEY = np.zeros(n); KEY[is_['t']] = ((Z0 - 4) / 59 + .045 * ANG + .02 * SM)[is_['t']]; KEY[is_['h']] = ((Z0 - 4) / 34 + .07 * ANG + .03 * SM)[is_['h']]; KEY[is_['p']] = (Z0 / 4 * .75 + .25 * (C[:, 0] + 40) / 85 + .05 * SM)[is_['p']]; KEY = np.clip(KEY, 0, 1.06)
B1T = .22 + (1 - np.clip((Z0 + 3 * ANG) / 66, 0, 1)) * 2.55; B1T[is_['H']] = 2.55 + .2 * RND[is_['H']]
RUIN = is_['t'] & (Z1 > 11.6)
def U(t):
    u = np.zeros(n); L = lambda tl, d: np.clip((t - (tl - d)) / d, 0, 1)
    if t < 3.75: q = 1 - np.clip((t - B1T) / .75, 0, 1); return q
    u[is_['p']] = L(23.65 + KEY * 1.45, .55)[is_['p']]
    if t >= 25.2: u[is_['w']] = 1
    if t >= 28.0: u[is_['H']] = 1
    if t >= 79.0: a = L(79.55 + KEY * 1.95, .85); u[is_['t']] = np.where(RUIN, a, 1)[is_['t']]; u[is_['k']] = L(np.full(n, 81.75), .8)[is_['k']]
    elif t >= SEAM: u[is_['t']] = np.where(RUIN, 0, 1)[is_['t']]
    else: u[is_['t']] = L(41.6 + KEY * 2.75, .8)[is_['t']]; u[is_['k']] = 1. if t >= 65.6 else 0
    u[is_['h']] = L(52.95 + KEY * 3.0, .8)[is_['h']]
    if t < 23: u[:] = 0
    return u
LASTU = np.full(n, -9.)
def temple(t):
    u = U(t); ch = np.nonzero((u != LASTU) | ((u > 0) & (u < 1)))[0]
    for i in ch:
        o, v = TO[i], float(u[i])
        if v <= .001: o.hide_render = True; continue
        o.hide_render = False
        if v >= 1: o.matrix_world = HM[i]; continue
        q = 1 - v
        if SZ[i] > 9 and CL[i] == 'p': o.matrix_world = Matrix.Translation((0, 0, -4.6 * q * q)) @ HM[i]; continue
        q = q * q * (1.6 - .6 * q); c = C[i]; a = (ANG[i] if abs(c[0] - AX[i]) + abs(c[1]) > .5 else RND[i]) * 2 * pi; r0 = (8 + 6 * RND[i]) * (1 if CL[i] in 'th' else .45); b = a + .75 * q
        rr = math.hypot(c[0] - AX[i], c[1]); x = AX[i] + math.cos(b) * (rr + r0 * q); y = math.sin(b) * (rr + r0 * q); z = c[2] - (c[2] - .6) * q ** 1.25 + 2.4 * math.sin(pi * min(1, v)) * (.3 + q); s = min(1, v / .22)
        o.matrix_world = Matrix.Translation((x, y, z)) @ Matrix.Rotation(q * (1.2 * RND[i] - .5), 4, 'Z') @ Matrix.Rotation(q * .5 * (RND[i] - .5), 4, 'X') @ Matrix.Scale(s, 4) @ Matrix.Translation(-Vector(c)) @ HM[i]
    LASTU[:] = u
KI = int(np.nonzero(is_['k'])[0][0]); KAL = TO[KI]
def surf(x, y):
    zs = [60.]
    for nme in SURFO:
        o, i = nme; a = i @ Vector((x, y, 80)); d = i @ Vector((x, y, 40)) - a; h = o.ray_cast(a, d.normalized())
        if h[0]: zs.append((o.matrix_world_home @ h[1]).z if hasattr(o, 'matrix_world_home') else (HM[TIX[o.name]] @ h[1]).z)
    return max(zs)
TIX = {o.name: i for i, o in enumerate(TO)}; SURFO = [(O[m], HM[TIX[m]].inverted()) for m in ('v_khapuri', 'v_amalaka') if m in TIX]

# ——— free pieces that fly into place: (object, landing time, seconds, leave time) ———
FLY = []
def fly(o, tl, d=.6, off=None, out=(-6, 4, 5)): FLY.append((o, o.location.copy(), o.rotation_euler.copy(), o.scale.copy(), tl, d, off, out, globals()['CURG'], R.random()))
def flying(t):
    for o, l, r, s, tl, d, off, out, g, q_ in FLY:
        if not GR[g]['on']: continue
        v = cl((t - tl + d) / d)
        if off is not None and t > off: v = 1 - cl((t - off) / .5)
        o.hide_render = v <= 0
        if v <= 0: continue
        q = (1 - v) ** 2; o.location = (l.x + out[0] * q, l.y + out[1] * q, l.z + out[2] * q + 1.2 * math.sin(pi * v) * (1 - v)); o.rotation_euler = (r.x, r.y, r.z + q * (q_ * 3 - 1.5)); k = min(1, v / .25); o.scale = s * k

# ——— loose bits: chips and sparks (one mesh each), soft dust cards ———
class Bits:
    def __init__(s, name, N, m, stretch=0): s.N = N; s.st = stretch; s.B = []; V = [(0, 0, -60)] * (4 * N); s.o = mesh_obj(name, V, [f for i in range(N) for f in ((4 * i, 4 * i + 1, 4 * i + 2), (4 * i, 4 * i + 2, 4 * i + 3), (4 * i, 4 * i + 3, 4 * i + 1), (4 * i + 1, 4 * i + 3, 4 * i + 2))], m, CW); s.t4 = np.array([(1, 1, 1), (-1, -1, 1), (-1, 1, -1), (1, -1, -1)], 'f')
    def burst(s, t, x, y, z, n, v=3., size=.05, up=1.2, life=1.0, ground=.25, spread=.3, g=9.8, dr=None):
        r = np.random.default_rng(int(t * 1000 + x * 7 + y * 13) % 2 ** 31); d = r.normal(size=(n, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; d[:, 2] = abs(d[:, 2]) * up; vel = d * v * r.uniform(.3, 1, (n, 1))
        if dr: vel += np.array(dr)
        s.B.append((t, life, np.array((x, y, z)) + r.normal(size=(n, 3)) * spread, vel, size * r.uniform(.4, 1.5, n), ground, g, r.uniform(0, 1, n), r.uniform(-9, 9, (n, 2))))
    def run(s, t):
        P = np.zeros((s.N, 4, 3), 'f'); P[:] = (0, 0, -60); k = 0
        for t0, life, p, v, sz, gr, g, dl, w in s.B:
            a = t - t0 - dl * .10
            if t - t0 < 0 or t - t0 > life + .1: continue
            a = np.clip(a, 0, None); q = p + v * a[:, None]; q[:, 2] -= g / 2 * a * a; q[:, 2] = np.maximum(q[:, 2], gr + sz * .5); m = min(len(q), s.N - k); f = np.clip((life - (t - t0)) / (.35 * life), 0, 1); h = sz * f
            if s.st: vv = v.copy(); vv[:, 2] -= g * a; e = vv * s.st; P[k:k + m] = q[:m, None] + np.stack([e * 0, e, e * 0 + h[:, None] * .5, -h[:, None] * [[1, -1, .3]] * .5], 1)[:m]
            else: c1, s1 = np.cos(w[:, 0] * a), np.sin(w[:, 0] * a); b = np.stack([s.t4[None, :, 0] * c1[:, None] - s.t4[None, :, 2] * s1[:, None], np.repeat(s.t4[None, :, 1], len(q), 0), s.t4[None, :, 0] * s1[:, None] + s.t4[None, :, 2] * c1[:, None]], 2); P[k:k + m] = (q[:, None] + b * h[:, None, None] * .6)[:m]
            k += m
            if k >= s.N: break
        s.o.data.vertices.foreach_set('co', P.ravel()); s.o.data.update(); s.o.hide_render = k == 0
CHIP = Bits('chips_f', 5200, S0); SPK = Bits('sparks_f', 900, hotm, .022); SAND = Bits('sandbits_f', 4200, T.data.materials[0])
def cardmat():
    m = D.materials.new('dustcard'); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']; b.inputs['Roughness'].default_value = 1; oi = N.new('ShaderNodeObjectInfo'); L.new(oi.outputs['Color'], b.inputs['Base Color']); tc = N.new('ShaderNodeTexCoord'); ad = N.new('ShaderNodeVectorMath'); ad.operation = 'ADD'; L.new(tc.outputs['Object'], ad.inputs[0])
    cx = N.new('ShaderNodeCombineXYZ'); L.new(oi.outputs['Object Index'], cx.inputs[2]); L.new(cx.outputs[0], ad.inputs[1]); nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.7; nz.inputs['Detail'].default_value = 6; nz.inputs['Distortion'].default_value = .5; L.new(ad.outputs[0], nz.inputs['Vector']); ln = N.new('ShaderNodeVectorMath'); ln.operation = 'LENGTH'; L.new(tc.outputs['Object'], ln.inputs[0])
    r1 = N.new('ShaderNodeMapRange'); r1.interpolation_type = 'SMOOTHSTEP'; r1.inputs['From Min'].default_value = 1; r1.inputs['From Max'].default_value = .05; L.new(ln.outputs['Value'], r1.inputs['Value']); r2 = N.new('ShaderNodeMapRange'); r2.inputs['From Min'].default_value = .36; r2.inputs['From Max'].default_value = .72; L.new(nz.outputs['Fac'], r2.inputs['Value'])
    a = N.new('ShaderNodeMath'); a.operation = 'MULTIPLY'; L.new(r1.outputs[0], a.inputs[0]); L.new(r2.outputs[0], a.inputs[1]); c = N.new('ShaderNodeMath'); c.operation = 'MULTIPLY'; L.new(a.outputs[0], c.inputs[0]); L.new(oi.outputs['Alpha'], c.inputs[1]); L.new(c.outputs[0], b.inputs['Alpha']); return m
DM = cardmat(); DV = [(math.cos(2 * pi * i / 24), math.sin(2 * pi * i / 24), 0) for i in range(24)]; CARD = []; DUST = []; me = D.meshes.new('card'); me.from_pydata(DV, [], [tuple(range(24))]); me.materials.append(DM)
for i in range(26): o = O.new('card', me); CW.objects.link(o); o.pass_index = i * 3; o.visible_shadow = False; CARD.append(o)
def dust(t, x, y, z, size, life=1.4, a=.6, col=(.56, .42, .28), rise=.8, dx=0): DUST.append((t, x, y, z, size, life, a, col, rise, dx, len(DUST) % 7))
def cards(t):
    act = [d for d in DUST if d[0] <= t < d[0] + d[5]][-26:]; q = CAM.rotation_euler
    for o, d in zip(CARD, act + [None] * 26):
        if d is None: o.hide_render = True; continue
        u = (t - d[0]) / d[5]; o.hide_render = False; k = d[4] * (.25 + .75 * eo(0, 1, u)); o.location = (d[1] + d[9] * u, d[2], d[3] + d[8] * u + k * .3); o.rotation_euler = q; o.scale = (k, k * .8, k); o.pass_index = d[10] * 5; o.color = (*d[7], d[6] * min(1, u * 9) * (1 - u) ** 1.3)

# ——— light ———
#      time   el    az   sun   cloud colour        sky  moon expo  disc
LK = [(0.0, 17, 152, 1.15, (8.6, 5.6, 3.7), .115, 0, .02, 0), (1.2, 14, 134, 1.12, (8.6, 5.3, 3.4), .12, 0, .03, 0), (2.2, 10.5, 106, 1.05, (8.6, 4.9, 2.9), .13, 0, .16, 0), (2.9, 4.5, 74, .8, (8.5, 4.2, 2.2), .14, 0, .45, 1), (3.6, 1.0, 60, .55, (8.5, 3.6, 1.9), .12, 0, .15, 1), (5.0, 2.0, 58, .7, (9, 3.8, 1.9), .12, 0, -.1, 1), (6.2, 4.2, 58, .9, (9, 4.2, 2.1), .12, 0, -.6, 1), (7.4, 7.5, 59, 1.0, (9, 4.6, 2.4), .12, 0, -.5, 1), (8.3, 14, 76, 1.1, (8.6, 5.4, 3.4), .12, 0, -.15, 0), (11.4, 20, 104, 1.05, (8, 6, 4.6), .12, 0, -.12, 0), (15.5, 22, 138, 1.05, (8, 6.4, 5.2), .12, 0, -.1, 0), (18.6, 22, 156, 1.08, (8.2, 6.1, 4.6), .12, 0, -.1, 0), (21.77, 19, 172, 1.12, (8.5, 5.7, 3.9), .115, 0, -.10, 0), (21.79, 19.13, 208.7, 1.124, (8.5, 5.7, 3.9), .115, 0, -.09, 0),
      (22.4, 20, 186, 1.15, (8.5, 5.7, 3.9), .115, 0, -.02, 0), (25.3, 18, 168, 1.15, (8.5, 5.7, 3.9), .115, 0, -.02, 0), (28.0, 17, 146, 1.15, (8.5, 5.6, 3.8), .115, 0, -.02, 0), (30.5, 23, 120, 1.05, (8.2, 6.2, 4.8), .12, 0, -.08, 0), (32.6, 33, 112, 1.0, (8, 6.8, 5.8), .12, 0, -.15, 0), (35.0, 46, 170, 1.0, (8, 7.2, 6.2), .12, 0, -.2, 0), (37.2, 24, 246, 1.05, (8.4, 5.6, 3.8), .12, 0, -.12, 0), (38.7, 7.5, 272, .95, (9.2, 4.2, 1.9), .12, 0, -.15, 1), (40.7, 3.2, 277, .8, (9.4, 3.7, 1.5), .12, 0, -.05, 1), (40.98, -2.3, 279, 0, (3.6, 2.0, 1.8), .19, 1.0, .95, 0), (41.12, -2.3, 82, 0, (3.6, 2.0, 1.8), .19, 1.0, .95, 0), (41.4, 4, 90, .8, (9, 4.2, 2.1), .12, 0, .1, 0), (42.2, 18, 108, 1.1, (8.6, 5.4, 3.4), .12, 0, -.1, 0), (43.4, 19, 118, 1.15, (8.5, 5.7, 3.9), .115, 0, -.02, 0), (45.2, 22, 136, 1.1, (8.4, 5.8, 4.2), .115, 0, -.06, 0), (46.1, 17, 196, 1.05, (8.8, 5.2, 3.0), .12, 0, -.2, 0), (46.9, 8, 222, 1.0, (9.5, 4.0, 1.6), .12, 0, -.45, 1), (48.6, 4.6, 226, .8, (9.5, 3.6, 1.3), .12, 0, -.55, 1),
      (50.0, .2, 230, .3, (7.5, 2.9, 1.7), .12, .5, .1, 1), (50.9, -2.6, 232, .0, (.9, .62, .8), .17, 1.2, 1.0, 0), (52.3, -2.6, 80, .0, (.9, .65, .8), .18, 1.2, 1.0, 0), (53.4, .6, 88, .5, (8, 3.6, 2.0), .13, .3, .2, 0), (55.0, 13, 118, 1.05, (8.6, 5.2, 3.2), .12, 0, -.1, 0), (57.4, 18, 138, 1.15, (8.5, 5.6, 3.8), .115, 0, .0, 0), (58.3, 28, 154, 1.1, (8, 6.2, 5.0), .12, 0, .5, 0), (59.2, 28, 156, 1.1, (8, 6.2, 5.0), .12, 0, 1.55, 0), (65.55, 29, 160, 1.1, (8, 6.2, 5.0), .12, 0, 1.55, 0), (65.75, 9, 250, 1.0, (9, 4.6, 2.3), .12, 0, -.1, 0), (68.2, 4.2, 256, .85, (9, 4.0, 1.9), .12, 0, .0, 0), (69.6, -2.4, 260, .0, (2.6, 1.8, 2.3), .10, 2.6, .55, 0), (70.4, -3.2, 80, .0, (.55, .62, .85), .11, 6, .75, 0), (72.7, -3.2, 62, .0, (.6, .62, .8), .11, 6, .75, 0),
      (73.5, 1.2, 57, .5, (8.5, 3.6, 1.8), .12, 1.5, .5, 1), (74.0, 2.2, 56, .9, (9, 3.9, 1.9), .12, 0, .6, 1), (74.42, 2.6, 56, 1.3, (9.5, 4.4, 2.2), .16, 0, 6.2, 1), (74.75, 2.0, 57, .8, (9, 3.9, 2.0), .12, 0, .15, 1), (76.6, 3.0, 58, 1.0, (9, 4.0, 2.0), .12, 0, .05, 1), (76.94, 3.2, 58, 1.0, (9, 4.0, 2.0), .12, 0, .1, 1), (76.96, 24, 142, 1.12, (8.6, 5.7, 3.8), .115, 0, .12, 0), (77.4, 24, 142, 1.12, (8.6, 5.7, 3.8), .115, 0, -.04, 0), (79.4, 21, 146, 1.12, (8.6, 5.6, 3.8), .115, 0, -.02, 0), (82.2, 17.6, 149, 1.15, (8.6, 5.6, 3.7), .115, 0, .02, 0), (86.0, 17, 152, 1.15, (8.6, 5.6, 3.7), .115, 0, .02, 0)]
def flat(k): return np.array([k[1], k[2], k[3], *k[4], k[5], k[6], k[7], k[8]], float)
dm = mat_emit('sundisc', (1, .62, .22), 26); V, F_ = lathe([(1e-3, -1)] + [(math.cos(t), math.sin(t)) for t in [-pi / 2 + pi * i / 20 for i in range(1, 20)]] + [(1e-3, 1)], 40); DISC = mesh_obj('disc_f', V, F_, dm, CW, True)
mm_ = mat_emit('moon7', (.88, .92, 1), 7); MDISC = mesh_obj('mdisc_f', V, F_, mm_, CW, True)
for o in (DISC, MDISC): o.visible_shadow = o.visible_diffuse = o.visible_glossy = o.visible_transmission = False
MD = Vector((-.7, .1, .62)).normalized(); MOON.rotation_euler = (-MD).to_track_quat('-Z', 'Y').to_euler(); L_NOW = [0] * 10
def light(t):
    for a, b in zip(LK, LK[1:]):
        if a[0] <= t <= b[0]: u = (t - a[0]) / (b[0] - a[0]); u = u * u * (3 - 2 * u) if b[0] - a[0] < .6 else u; v = flat(a) * (1 - u) + flat(b) * u; break
    else: v = flat(LK[-1])
    el, az, se, r, g, b, bg, mo, ex, dc = v; L_NOW[:] = list(v); SKY.sun_elevation = math.radians(el); SKY.sun_rotation = math.radians(az); a, e = math.radians(az), math.radians(max(el, .4)); d = Vector((math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e))); SUN.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler()
    w = max(0, 1 - max(el, 0) / 30); SUN.data.color = (1, 1 - .25 * w, 1 - .55 * w); SUN.data.energy = (1.4 + 3.6 * min(1, max(el, 0) / 25)) * se * ss(-1.2, .8, el); BG.inputs['Strength'].default_value = bg; MOON.data.energy = mo; CLOUD.outputs[0].default_value = (r, g, b, 1); sc.view_settings.exposure = ex
    e = math.radians(el); d = Vector((math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e))); DISC.hide_render = dc <= .01 or el < -1.4; DISC.location = CAM.location + d * 1700; DISC.scale = (36 * (.4 + .6 * dc),) * 3; dm.node_tree.nodes['Emission'].inputs[1].default_value = 10 + 14 * ss(0, 8, el)
    MDISC.hide_render = not 69.8 < t < 73.6; v = Vector((5.3, 5.9, 0)).normalized() * math.cos(math.radians(19)) + Vector((0, 0, math.sin(math.radians(19)))); MDISC.location = CAM.location + v * 1650; MDISC.scale = (42,) * 3; MDISC.location.z -= 760 * ss(72.6, 73.08, t)
CLV = [n for n in N_ if n.type == 'TEX_NOISE'][0]; mpc = N_.new('ShaderNodeMapping'); LK_ = sc.world.node_tree.links; s_ = CLV.inputs['Vector'].links[0].from_socket; LK_.new(s_, mpc.inputs[0]); LK_.new(mpc.outputs[0], CLV.inputs['Vector'])
WM = [n for n in mt['water7'].node_tree.nodes if n.type == 'MAPPING']
def drift(t):         # cloud time runs fast while hours pass
    p = PT(t); return p * .012 + .5 * ss(33, 37.5, t) + .45 * ss(40.6, 46, t) + .35 * ss(50, 57, t) + .2 * ss(65.7, 70, t) if t < SEAM else p * .012
def water(t):
    p = PT(t); mpc.inputs['Location'].default_value = (drift(t), drift(t) * .4, 0)
    for i, m in enumerate(WM): m.inputs['Location'].default_value = (p * (.05, .11, .3, .10)[i], p * (.10, .2, .42, .16)[i], p * (.05, .12, .5, .12)[i])

# ——— camera: one path. A break in the list is only allowed where something physical fills the lens. ———
S = Vector((12, -34, .25))
CK = [[(0, 94, -80, 27, 9, 0, 17.5, 21.5), (1.0, 80, -90, 25, 8, -1, 17, 21.5), (2.2, 28, -95, 18, 9, -8, 12, 22), (3.2, -10, -72, 8, 13, -28, 6, 23), (3.95, -15, -53, 4.0, 13, -34, 4.0, 24), (5.1, -13, -49.6, 2.6, 13, -33.5, 5.0, 24), (6.3, -12, -49.0, 2.0, 13, -33.2, 6.6, 23), (7.5, -11, -50, 3.6, 12, -34, 4.4, 23), (8.4, 1, -59, 8.4, 12, -34.5, 3.0, 24), (9.7, 7.5, -62, 9.2, 12, -34, 4.0, 24), (11.4, 16, -60, 6.0, 12, -34, 5.0, 24), (12.6, 17.5, -56.5, 4.6, 12, -34, 3.9, 24), (13.8, 18, -48, 6.4, 13, -28, 1.4, 24), (14.7, 21, -14, 9.6, 13, 34, 1.5, 23), (15.55, 6.5, 24, 9.4, 11, 56, 2.4, 23), (16.3, -.6, 34.0, 7.9, 13.2, 57, 2.6, 22), (17.2, 1.0, 34.2, 6.9, 17.6, 57, 2.6, 21.5), (18.1, -.5, 12, 7.6, 14, 31, 1.2, 22), (18.95, .2, -13.6, 5.2, 14.8, -3.6, 1.9, 20.5),
       (19.9, 1.8, -13.6, 3.6, 14.4, -3.4, 1.5, 20), (20.8, 4.6, -8.4, 1.9, 12.8, -2.0, .8, 21), (21.5, 8.4, -4.7, .75, 12.0, -2.2, .1, 22), (21.8, 10.0, -3.6, .33, 11.2, -2.9, -.35, 22)],
      [(21.8, -49.5, -39.0, .75, -48.7, -38.3, 0, 22), (22.35, -51, -41, 6.0, -28, -18, -4, 22), (23.3, -51, -41.5, 13.5, -8, -3, -3.4, 22), (24.2, -38, -56, 12.5, -6, -4, .6, 22), (25.0, 6, -58, 8.5, 0, -14, 2.0, 22), (25.7, 31, -33, 3.9, 9, -17, 2.9, 24), (27.2, 36.5, -27, 2.3, 16, -17.8, 3.0, 26), (28.1, 43.8, -20.0, 1.9, 38.3, -6.0, 2.3, 21), (28.6, 44.6, -21.8, 4.0, 38.2, -5.0, 2.1, 21.5), (29.3, 48.2, -26.2, 13.6, 37.0, -.6, -.8, 25), (29.9, 48.4, -27.6, 15.4, 36.4, -.4, -1.2, 26), (30.55, 41.5, -31.0, 8.6, 27.5, -12.5, 1.6, 24), (31.2, 28, -32.5, 2.4, 17, -18.5, 2.5, 25), (32.2, HX + 1.9, HY - 11.2, 2.0, HX + .3, HY, 2.45, 26), (35.2, HX + 1.0, HY - 9.4, 1.9, HX + .3, HY, 2.45, 26), (37.3, HX + .6, HY - 8.6, 2.0, HX + .3, HY, 2.5, 26),
       (38.3, 30, -26, 5.2, -4, -8, 5.4, 25), (39.3, 3.5, -4.6, 5.8, -20, 0, 7.0, 24), (40.75, -2.0, -1.4, 5.5, -20.5, 0, 7.4, 25), (42.1, 44, -38, 10, -19, 0, 17, 23), (43.4, 66, -44, 22, -18, 0, 28, 23), (44.7, 92, -4, 34, -17, 0, 31, 24), (45.7, 117, 58, 25, -14, 0, 28, 27), (46.7, 131, 101, 8.5, -6, 1, 23, 31), (47.6, 134, 112, 5.2, 0, 2, 21, 33), (48.9, 133.5, 111, 5.1, 0, 2, 20, 33), (49.7, 121, 82, 6.5, 8, 1, 16, 30), (50.3, 84, 42, 8.5, 32, 0, 7, 26), (50.85, 50, 14, 7.4, 40, -7, 4, 23), (51.35, 35.5, 3.5, 6.5, 57, -2, 2.0, 22), (52.4, 34.0, -.6, 6.3, 58, .6, 2.3, 22), (52.95, 47, -10, 6.8, 57, 12, 3.4, 22), (53.5, 63, -23, 7.6, 32, 4, 8, 22), (54.1, 76, -40, 8.4, 14, -1, 14, 22), (54.8, 81, -52, 9, 13, -1, 16, 23), (56.4, 80, -58, 9.5, 14, -1, 16.5, 23), (57.3, 72, -30, 8.8, 15, 0, 13, 23), (57.95, 55, -5, 7.8, 20, 0, 7.6, 22), (58.45, 38, -.2, 7.4, 14, 0, 7.4, 21), (58.95, 25.5, -.6, 6.9, 10, .2, 9.2, 19), (59.7, 22.4, -2.4, 6.7, 11, 1.0, 10.6, 17), (60.6, 22.0, -2.6, 6.6, 11, 1.0, 10.8, 17), (61.15, 19.6, -3.4, 7.3, 13.4, .1, 6.35, 23), (63.1, 18.4, -3.4, 7.0, 13.4, .1, 6.45, 23), (64.0, 22.4, -2.7, 7.0, 12.2, .5, 12.0, 17), (65.15, 21.6, -2.5, 8.2, 12.4, .3, 13.8, 17), (65.62, 14.25, 0, 15.22, 14.0, 0, 16.6, 20)],
      [(65.62, DX + 1.4, -14.9, 47.6, DX + 1.0, -12.6, 49.0, 24), (66.3, DX + 7, -25, 55, DX + .8, -11, 58, 24), (67.3, DX + 11, -28.5, 67.5, DX + .5, -4, 66, 25), (68.7, DX + 9.5, -25, 69, DX + .2, 0, 65.4, 25), (69.9, DX + 2, -16, 67.6, DX, -.4, 65.0, 24), (71.2, DX - 6.2, -7.2, 65.6, DX + .2, -.7, 64.8, 23), (72.7, DX - 6.0, -6.2, 65.3, DX + .5, -.4, 64.6, 23), (73.4, DX - 1.6, -5.6, 65.6, DX + 6, -.4, 63.6, 22), (74.42, DX + 4.4, -.5, 64.5, DX + 11, 4.1, 63.0, 23)],
      [(74.42, -14.6, 58.2, 2.6, -9, 65, 2.2, 24), (75.05, -16.0, 55.5, 3.0, -9, 65, .2, 24), (75.8, -25, 34, 6.6, -8.8, 61, .4, 24), (76.5, -30, 20, 9.4, -8.4, 57, 1.4, 23), (76.95, -30.4, 17.6, 10.0, -8.2, 55, 2.0, 23)],
      [(76.95, HX + .7, HY - 5.4, 2.05, HX, HY, 2.15, 24), (77.95, HX + 1.3, HY - 6.9, 2.0, HX + .1, HY, 2.35, 24), (78.75, HX + 11, HY - 21, 7.0, 4, -6, 8, 21), (79.6, 58, -80, 20, 4, 4, 11, 21), (81.0, 78, -101, 31, 8, 0, 15.8, 21.5), (82.4, 82.5, -97, 30.2, 8.6, 0, 16.8, 21.5), (86.0, 94, -80, 27, 9, 0, 17.5, 21.5)]]
def hermite(K, t):
    n = len(K); i = max(0, min(n - 2, sum(1 for k in K if k[0] <= t) - 1)); T_ = [k[0] for k in K]; P = [np.array(k[1:], float) for k in K]
    def m(j):
        if j == 0 or j == n - 1: return (P[1] - P[0]) / (T_[1] - T_[0]) * (0 if K[0][0] == 0 else 1) if j == 0 else (P[-1] - P[-2]) / (T_[-1] - T_[-2]) * (0 if K[-1][0] == 86 else 1)
        a, b = (P[j] - P[j - 1]) / (T_[j] - T_[j - 1]), (P[j + 1] - P[j]) / (T_[j + 1] - T_[j]); h0, h1 = T_[j] - T_[j - 1], T_[j + 1] - T_[j]; w1, w2 = 2 * h1 + h0, h1 + 2 * h0
        with np.errstate(divide='ignore', invalid='ignore'): h = (w1 + w2) / (w1 / a + w2 / b)      # Fritsch-Carlson: never overshoots
        cat = (a * h1 + b * h0) / (h0 + h1); return np.where(a * b > 0, np.sign(a) * np.minimum(np.abs(cat), 3 * np.minimum(np.abs(a), np.abs(b))), 0)
    h = T_[i + 1] - T_[i]; u = cl((t - T_[i]) / h); a, b = P[i], P[i + 1]; return (2 * u ** 3 - 3 * u * u + 1) * a + (u ** 3 - 2 * u * u + u) * h * m(i) + (3 * u * u - 2 * u ** 3) * b + (u ** 3 - u * u) * h * m(i + 1)
def cam_at(t, seg=None):
    K = seg or [s for s in CK if s[0][0] <= t][-1]; v = hermite(K, min(t, K[-1][0])); p, a = Vector(v[:3]), Vector(v[3:6]); sh = SHAKE(t); return p + Vector(sh[:3]), (a - p).to_track_quat('-Z', 'Y').to_euler(), v[6], K
SHK = []                  # (time, strength): a stone lands, the ground answers
def SHAKE(t):
    s = np.zeros(3)
    for t0, k in SHK:
        u = t - t0
        if 0 <= u < .6: e = k * math.exp(-u * 8); s += e * np.array([math.sin(u * 61), math.sin(u * 47 + 1), math.sin(u * 73 + 2)])
    return s
def camera(t, blur=True):
    CAM.animation_data_clear(); CAM.data.animation_data_clear(); p, e, l, K = cam_at(t)
    if blur:
        f = 100; pe = None
        for d in (-1, 0, 1):
            td = t + d / FPS; td = max(td, K[0][0]) if d < 0 else min(td, K[-1][0]); q, r, _, _ = cam_at(td, K); r = r.copy() if pe is None else (r.make_compatible(pe) or r); pe = r; CAM.location = q; CAM.rotation_euler = r; CAM.keyframe_insert('location', frame=f + d); CAM.keyframe_insert('rotation_euler', frame=f + d)
    CAM.location = p; CAM.data.lens = l
    if not blur: CAM.rotation_euler = e

exec(compile(open(HERE + 'film_sets.py').read(), 'film_sets.py', 'exec'))

def state(t, blur=True):
    for g, q in GR.items():
        v = on(g, t)
        if v != q['on']:
            q['on'] = v
            for o in q['objs']: o.hide_render = not v
    temple(t); flying(t); people(t); camera(t, blur); light(t); water(t)
    for g, f in UP:
        if g is None or GR[g]['on']: f(t)
    for b in (CHIP, SPK, SAND): b.run(t)
    cards(t)
sc.frame_set(100); sc.render.engine = 'CYCLES'; sc.render.use_motion_blur = True; sc.render.motion_blur_shutter = .30; sc.cycles.use_denoising = True; sc.render.resolution_x, sc.render.resolution_y = 1080, 1920; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.render.image_settings.color_mode = 'RGB'
for o in O:
    if o.type == 'MESH': o.cycles.use_motion_blur = False
