# All sets of the Konark film. Executed inside film.py. Every group has a window; windows open and close only when their things are outside the lens.
EMPTY = lambda name, loc=(0, 0, 0): (lambda o: (CW.objects.link(o), setattr(o, 'location', loc), o)[2])(O.new(name, None))
def kid(o, p): o.parent = p; return o
def ell_(c, r, k=1.6): V, F = lathe([(0, -r)] + [(r * math.cos(t), r * math.sin(t)) for t in (-.8, 0, .8)] + [(0, r * k)], 6); return [(x + c[0], y + c[1], z + c[2]) for x, y, z in V], F
RODM = D.meshes.new('rodm'); V, F_ = cyl((0, 0, 0), (0, 0, 1), 1, 7); RODM.from_pydata([tuple(v) for v in V], [], F_)
def rod(name, m, r): o = O.new(name, RODM.copy()); o.data.materials.append(m); CW.objects.link(o); o['r'] = r; return o
def span(o, a, b): a, b = Vector(a), Vector(b); d = b - a; o.matrix_world = Matrix.Translation(a) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4() @ Matrix.Diagonal((o['r'], o['r'], max(.001, d.length), 1))
def lamp(p, e, col=(1, .5, .16), r=.12): l = D.lights.new('gl7', 'POINT'); l.energy = e; l.color = col; l.shadow_soft_size = r; o = O.new('gl7', l); CW.objects.link(o); o.location = p; o['e'] = e; return o
def fire(name, c0, c1, c2, k, scale, st=(1, 1, 1)):      # glowing matter with darker and hotter patches
    m = mat_emit(name, c1, k); N, L = m.node_tree.nodes, m.node_tree.links; tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.name = 'mv'; mp.inputs['Scale'].default_value = st; L.new(tc.outputs['Object'], mp.inputs[0]); nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = scale; nz.inputs['Detail'].default_value = 5; nz.inputs['Distortion'].default_value = .7; L.new(mp.outputs[0], nz.inputs['Vector']); r = N.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position = .32; e[0].color = (*c0, 1); e[1].position = .72; e[1].color = (*c2, 1); q = e.new(.5); q.color = (*c1, 1); L.new(nz.outputs['Fac'], r.inputs[0]); L.new(r.outputs[0], N['Emission'].inputs['Color']); return m
flm = mat_emit('flame_f', (1, .46, .12), 14); flm.cycles.emission_sampling = 'NONE'; gold = mat_basic('gold_f', (1.0, .58, .16), .28, 1.0); b_ = gold.node_tree.nodes['Principled BSDF']; b_.inputs['Emission Color'].default_value = (1, .48, .10, 1); b_.inputs['Emission Strength'].default_value = .55; line = mat_emit('line_f', (1, .27, .025), 5); clay_ = mt['clay']
FLV = lathe([(1e-3, 0), (.022, .02), (.030, .055), (.018, .10), (1e-3, .15)], 8); FLAME = D.meshes.new('flame_m'); FLAME.from_pydata([tuple(v) for v in FLV[0]], [], FLV[1]); FLAME.materials.append(flm)
BWV = lathe([(1e-3, 0), (.045, 0), (.085, .035), (.095, .055), (.075, .045), (1e-3, .025)], 14); BOWL = D.meshes.new('bowl_m'); BOWL.from_pydata([tuple(v) for v in BWV[0]], [], BWV[1]); BOWL.materials.append(clay_)
FLK = []                       # flames that flicker
def diya(x, y, z, s=1., parent=None, tag='diya'):
    a = inst(BOWL, tag, (x, y, z), 0, s); f = inst(FLAME, tag + 'fl', (x, y, z + .04 * s), 0, s); FLK.append((f, s, R.uniform(0, 9), globals()['CURG']))
    if parent: a.parent = f.parent = parent
    return a, f
@upd(None)
def _(t):
    for f, s, p, g in FLK:
        if GR[g]['on']: k = PT(t) * 9 + p * 5; f.scale = (s, s, s * (1 + .16 * math.sin(k) + .10 * math.sin(k * 2.3))); f.rotation_euler.x = .10 * math.sin(k * .7)
FLG = []
def flagw(x, y, z, h, tag, col=(.62, .07, .02), s=1.):
    m = mt.get('flagc%d' % (col[1] * 1000)) or mat_basic('flagc%d' % (col[1] * 1000), col, .85); p = add(tag, cyl((0, 0, 0), (0, 0, h), .05, 6), bam, (x, y, z)); n = 16; o = add(tag, ([(0, 0, 0)] * (2 * n + 2), [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)]), m, (x, y, z + h), R.uniform(2.3, 2.8), True); FLG.append((o, n, s, R.uniform(0, 6), globals()['CURG'])); return p, o
@upd(None)
def _(t):
    for o, n, s, p, g in FLG:
        if not GR[g]['on']: continue
        c = []
        for i in range(n + 1): u = i / n; w = 1.0 * (1 - u); yy = .30 * u * math.sin(u * 7 - PT(t) * 7 + p); dz = -.30 * u + .08 * u * math.sin(u * 5 - PT(t) * 5 + p); c += [u * 2.6 * s, yy * s, (-.08 - w + dz) * s if u < 1 else (-.5 + dz) * s, u * 2.6 * s, yy * s, (-.08 + dz - .42 * u) * s]
        o.data.vertices.foreach_set('co', c); o.data.update()
for o in [o for o in O if o.name.startswith('Y_flag')]: O.remove(o)
BIRD = [(o, o.location.copy(), o.rotation_euler.z, R.uniform(5, 8), R.uniform(0, 6)) for o in O if o.name.startswith('bird7')]
@upd(None)
def _(t):
    p = PT(t); out = 58.2 < t < 65.6 or 69.5 < t < 74.4
    for o, l, a, v, q in BIRD: o.location = (l.x - math.sin(a) * v * p * .6, l.y + math.cos(a) * v * p * .6, l.z + 1.5 * math.sin(p * .8 + q)); o.scale.z = 1.2 * math.sin(p * 13 + q) + .3; o.hide_render = out
CLK['pb'] = lambda t: PT(t) * .794 / .912; CLK['pc'] = lambda t: PT(t) * .794 / .588; CLK['ps'] = lambda t: PT(t) * .794 / .776
ROOT = []
def team(root, n, lead, half=1.0, gap=1.2, lod=1, c=('', 'pb', 'pc'), z=0, up=0):
    """two rope lines of pullers in three different ways of pulling, some turned round and walking backwards"""
    for s_ in (-1, 1):
        for i in range(n): a = R.choice((0, 0, 1, 1, 2)); act = ('pulla', 'pullb', 'pullc')[a]; o = man(act, lead + i * gap + R.uniform(-.12, .12), s_ * (half + (.30 if i % 2 else -.30)) + R.uniform(-.06, .06), z, 180 if a == 2 else 0, 'team', None, lod, None, c[a], root); o.rotation_euler.z += R.uniform(-.09, .09)
def sledge(root, size=1.5, stone=True):
    P = [cyl((-1.7 * size, s_ * .62 * size, .32), (1.9 * size, s_ * .62 * size, .32), .12, 8) for s_ in (-1, 1)] + [cyl((q * size, -.8 * size, .46), (q * size, .8 * size, .46), .08, 8) for q in (-1.3, -.4, .5, 1.3)]; kid(add('sl', P, wood), root); kid(add('sl', [cyl((q, -1.0 * size, .10), (q, 1.0 * size, .10), .095, 10) for q in [-2 * size + .8 * i for i in range(int(4.6 * size / .8))]], wood), root)
    if stone: o = kid(mesh_obj('sl', *boxv(-1.25 * size, -.62 * size, .55, 1.25 * size, .62 * size, .55 + .85 * size), S0, CW), root); bevel(o, .05); kid(add('sl', [boxv(q * size - .05, -.65 * size, .5, q * size + .05, .65 * size, .60 + .88 * size) for q in (-.7, .7)], rope), root)
def haul(x, y, face, n, t0, size=1.6, lod=1, z=.25):
    """a stone on rollers with its rope team, really moving: position is (x, y) at time t0"""
    r = EMPTY('haul'); r.rotation_euler.z = math.radians(face); sledge(r, size); lead = 4.2; team(r, n, lead, 1.0, 1.2, lod); hv = lead + n * 1.2
    for s_ in (-1, 1): kid(add('rp', [cyl((1.6 * size, s_ * .5 * size, .5), (lead - .6, s_ * 1.0, 1.02), .035, 6), cyl((lead - .6, s_ * 1.0, 1.02), (hv, s_ * 1.0, 1.10), .035, 6)], rope), r)
    for s_ in (-.55, .55): man('push', -1.25 * size - .85, s_ * size * .8, 0, 0, 'team', None, lod, None, 'ps', r)
    ROOT.append((r, x, y, z, math.radians(face), .794, t0, globals()['CURG'])); return r
@upd(None)
def _(t):
    for r, x, y, z, a, v, t0, g in ROOT:
        if GR[g]['on']: u = PT(t) - t0; r.location = (x + math.cos(a) * v * u, y + math.sin(a) * v * u, z)
BOATS = []
def boat(x, y, rz, s=1, sail=True, crew=2, stone=True, v=0, t0=0, lod=1, z=0):
    root = EMPTY('boat'); root.rotation_euler.z = rz; root.scale = (s,) * 3; h = kid(inst(BT['hull'], 'bt', (0, 0, 0)), root); q = h.modifiers.new('s', 'SOLIDIFY'); q.thickness = .03
    for k, me in BT.items():
        if k == 'hull' or (k in ('boat_sail', 'boat_seam') and not sail) or (k == 'boat_stone' and not stone): continue
        kid(inst(me, 'bt', (0, 0, 0)), root)
    for i in range(crew): man(('stand', 'point', 'hoist', 'stand', 'point', 'stand')[i], (-4.6, 3.8, -3.3, 2.7, 4.8, -2.2)[i], R.uniform(-.5, .5), 1.65, 180 if i == 2 else R.uniform(-25, 25), 'crew', 1.0, lod, None, '', root)
    BOATS.append((root, x, y, rz, s, v, t0, R.uniform(0, 6), globals()['CURG'])); return root
@upd(None)
def _(t):
    p = PT(t)
    for r, x, y, rz, s, v, t0, q, g in BOATS:
        if GR[g]['on']: u = p - t0; r.location = (x + math.cos(rz) * v * u, y + math.sin(rz) * v * u, SEA - .62 * s + .07 * math.sin(p * 1.3 + q)); r.rotation_euler = (.028 * math.sin(p * 1.1 + q), .018 * math.sin(p * .9 + q * 2), rz)

# ——— the yard: only what stands clear of the camera's road ———
Y = [o for o in O if o.name.startswith('Y_')]; YK = []
for o in Y:
    p = o.matrix_world.translation; bad = (-64 < p.x < 82 and -46 < p.y < -16) or (30 < p.x < 92 and -84 < p.y < 24) or (-26 < p.x < 46 and -66 < p.y < 24) or (o.name.startswith('Y_loose') and R.random() < .4)
    if bad: O.remove(o)
    else: YK.append(o)
GR['yard'] = dict(win=[(13.3, 58.6), (66.0, 74.4)], objs=YK, on=None)

# ——— hero: the finished temple in the morning, devotees walking in, flags, moored boats ———
def path_(t): return 45 + 4 * t + 17 * t ** 3, -4 - 60 * t
PP = [Vector((*path_(i / 60), .25)) for i in range(60, -1, -1)] + [Vector(p) for p in ((41.8, -.6, .25), (32.2, 0, 4.0), (30.6, 0, 5.35), (24, 0, 5.5))]; PL = [0]
for a, b in zip(PP, PP[1:]): PL.append(PL[-1] + (b - a).length)
def along(s):
    if s < 0: d = PP[1] - PP[0]; d = Vector((.62, -.78, 0)); return PP[0] + d * -s, math.degrees(math.atan2(-d.y, -d.x)), Vector((d.y, -d.x, 0))
    s = cl(s, 0, PL[-1] - .01); i = max(j for j, l in enumerate(PL) if l <= s); i = min(i, len(PP) - 2); u = (s - PL[i]) / (PL[i + 1] - PL[i]); d = PP[i + 1] - PP[i]; return PP[i].lerp(PP[i + 1], u), math.degrees(math.atan2(d.y, d.x)), Vector((-d.y, d.x, 0)).normalized()
with grp('hero', (-1, 2.95), (78.0, 87)):
    PIL = []; PFL = []
    for i in range(84):
        act = R.choice(('walk', 'walk', 'wwalk', 'wwalk', 'walk', 'boywalk')); o = man(act, 0, 0, 0, 0, 'pil', None, 1 if i < 40 else 2); PIL.append((o, 6 + (PL[-1] - 6) * (i + R.random()) / 84, R.gauss(0, 1.1), speed(act)))
    for t_ in (.1, .27, .44, .61, .78):
        for s_, c in ((-1, (.62, .07, .02)), (1, (.75, .42, .03))): PFL.append((flagw(path_(t_)[0] + s_ * 3.6, path_(t_)[1], .2, 5.0, 'pf', c), t_))
@upd('hero')
def _(t):
    for o, s0, w, v in PIL: p, a, n = along(s0 + v * PT(t) - (118 * ei(.7, 2.7, t, 1.8) if t < 9 else 0)); w_ = w * (1 if p.z < .3 else .75); o.location = p + n * w_; o.rotation_euler.z = math.radians(a + 90)
@upd('hero')
def _(t):
    for (a, b), k in PFL: v = 1 - ss(1.1 + .5 * k, 1.5 + .5 * k, t) if t < 9 else 1; a.scale = (1, 1, max(.001, v)); b.scale = (max(.001, v),) * 3; b.location.z = .2 + 5 * v
with grp('moor', (-1, 2.95), (78.0, 87)): MO = [boat(33, 61, .2, 1, True, 3), boat(17, 74, .1, 1, True, 2), boat(-8, 58.5, .1, 1, False, 3), boat(-32, 92, .15, 1.05, True, 2)]
@upd('moor')
def _(t):
    if t < 9:
        for r in MO: r.location.x += 150 * ei(.7, 2.8, t, 1.8)
with grp('top', (-1, 1.0), (81.7, 87)): FT = flagw(DX, 0, 65.9, 7, 'flagtop')
@upd('top')
def _(t):
    k = (1 - ss(.15, .75, t)) if t < 9 else ss(81.8, 82.3, t)
    for o in FT: o.scale = (max(.01, k),) * 3
    FT[1].location.z = 65.9 + 7 * k

# ——— the building site on the sand: master, boy, karigars ———
S = Vector((12, -33, .25))
with grp('craft', (-1, 14.6), (77.96, 87)):
    man('mnam', HX - 2.8, HY - 1.8, .25, 70, 'td', 1.0, 0); man('boypoint', HX - 3.8, HY - 1.7, .25, 75, 'td', 1.0, 0)
    MASTER = man('drawwalk', S.x - 5.0, S.y - 5.6, .27, 20, 'mas', 1.0, 0, 0); man('boystand', S.x - 6.3, S.y - 5.0, .27, 25, 'boy0', 1.0, 0, 1)
    for x, y, a, p in ((-8.6, 0, 0, 'stand'), (-9.6, 2.4, -10, 'point'), (-8.8, 5.0, -25, 'stand'), (-10.4, 6.6, -30, 'mnam'), (-9.9, -2.6, 12, 'stand'), (9.2, 3.0, 190, 'stand'), (10.4, 5.4, 205, 'point'), (9.6, 7.6, 215, 'stand'), (11.0, .4, 180, 'mnam'), (9.4, -2.4, 165, 'stand'), (12.2, 3.4, 190, 'stand'), (-11.8, 3.6, -8, 'stand')): man(p, S.x + x, S.y + y, then(S.x + x, S.y + y), a, 'crf', None, 0 if x < 0 and y < 3 else 1)

# ——— "why an ordinary temple?": a plain little shrine ———
plain_ = mat_basic('plain_f', (.60, .52, .42), .9); PLMIX = []
def sandy(m):                 # let a plain colour turn into beach sand
    N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']; mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; tc = N.new('ShaderNodeTexCoord'); nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 9; nz.inputs['Detail'].default_value = 9; r = N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = (.40, .25, .14, 1); r.color_ramp.elements[1].color = (.62, .43, .27, 1); r.color_ramp.elements[0].position = .3; r.color_ramp.elements[1].position = .7; L.new(tc.outputs['Object'], nz.inputs['Vector']); L.new(nz.outputs['Fac'], r.inputs[0]); mx.inputs[6].default_value = (.60, .52, .42, 1); L.new(r.outputs[0], mx.inputs[7]); L.new(mx.outputs[2], b.inputs['Base Color']); bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .5; bp.inputs['Distance'].default_value = .05; nf = N.new('ShaderNodeTexNoise'); nf.inputs['Scale'].default_value = 40; L.new(tc.outputs['Object'], nf.inputs['Vector']); L.new(nf.outputs['Fac'], bp.inputs['Height']); L.new(bp.outputs[0], b.inputs['Normal']); bp.inputs['Strength'].default_value = 0; PLMIX.append(mx); PLMIX.append(bp)
sandy(plain_)
SHO = []; NR2 = np.random.default_rng(77)
def cnoise(x, y): return .45 * np.sin(x * 1.9 + .7) * np.sin(y * 2.3 + .4) + .30 * np.sin(x * 4.3 - y * 1.7) + .25 * np.sin(y * 5.1 + x * 2.2 + 1.3)
def finer(me, size):          # cut every long face so a wall can be worn away anywhere, not only at its corners
    import bmesh
    b = bmesh.new(); b.from_mesh(me)
    for _ in range(5):
        e = [q for q in b.edges if q.calc_length() > size]
        if not e: break
        bmesh.ops.subdivide_edges(b, edges=e, cuts=1, use_grid_fill=True)
    b.to_mesh(me); b.free()
class SandHeap:               # the heap that a sand building leaves at its own foot: it grows, spreads and is gone
    def __init__(s, x, y, hw, hd, lumps, nx=110, ny=80):
        s.nx, s.ny = nx, ny; gx, gy = np.meshgrid(np.linspace(-hw, hw, nx), np.linspace(-hd, hd, ny)); s.x, s.y = gx.ravel(), gy.ravel(); s.l = lumps; s.n = cnoise(s.x * 1.3, s.y * 1.3); s.f = NR2.random(len(s.x)); s.o = add('heap', ([(a, b, -1) for a, b in zip(s.x, s.y)], [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(ny - 1) for i in range(nx - 1)]), T.data.materials[0], (x, y, S.z), 0, True); s.lim = np.clip(np.minimum((hw - abs(s.x)) / (hw * .3), (hd - abs(s.y)) / (hd * .3)), 0, 1)
    def roof(s, objs):       # how high the building stands over every point of the grid
        s.top = np.full(len(s.x), -9., 'f'); ox, oy = s.o.location.x, s.o.location.y; bpy.context.view_layer.update()
        for o in objs:
            iv = o.matrix_world.inverted()
            for i, (a, b) in enumerate(zip(s.x, s.y)):
                h_ = o.ray_cast(iv @ Vector((ox + a, oy + b, 40)), Vector((0, 0, -1)))
                if h_[0]: s.top[i] = max(s.top[i], (o.matrix_world @ h_[1]).z - S.z)
    def edge(s, top, lumps, dome, sl=0): d = np.max([np.exp(-(((s.x - cx) / rx) ** 2 + (s.y / ry) ** 2)) for cx, rx, ry, a in lumps], 0); return top + dome * d + .55 * cnoise(s.x, s.y) * min(1, dome) * (1 - .6 * min(1, sl)) - cone(s.x, s.y, lumps, sl)
    def set(s, h, wide, H_=None):
        z = sum(a * np.exp(-(((s.x - cx) / (rx * wide)) ** 2 + ((s.y) / (ry * wide)) ** 2) ** .8) for cx, rx, ry, a in s.l) * h; z = z * (1 + .16 * s.n) + .035 * s.f * min(1, h * 3) + .05 * np.sin(s.x * 3.1 + 1.2 * np.sin(s.y * 1.3)) * min(1, h * 2); z = z * s.lim - .09 - .12 * (1 - s.lim)
        if H_ is not None:   # the worn top: loose sand lying on what is left of the walls
            m = (s.top > H_).reshape(s.ny, s.nx); e = m.copy(); e[1:] &= m[:-1]; e[:-1] &= m[1:]; e[:, 1:] &= m[:, :-1]; e[:, :-1] &= m[:, 1:]; e = e.ravel(); z = np.where(e, np.maximum(z, H_ + .07 * s.f + .10 * s.n), z)
        co = np.stack([s.x, s.y, z], 1).astype('f'); s.o.data.vertices.foreach_set('co', co.ravel()); s.o.data.update(); s.o.hide_render = h <= .012 and H_ is None
def cone(x, y, lumps, s): return s * (np.sqrt(np.min([(x - cx) ** 2 + y ** 2 for cx, rx, ry, a in lumps], 0) + .35) - .6)
def wear(V, NZ_, top, lumps, dome, sl=0):          # everything above the falling edge is gone; the edge is soft, domed over each mass and grainy
    x, y, z = V.T; d = np.max([np.exp(-(((x - cx) / rx) ** 2 + (y / ry) ** 2)) for cx, rx, ry, a in lumps], 0); H_ = top + dome * d + .55 * cnoise(x, y) * min(1, dome) * (1 - .6 * min(1, sl)) + .10 * NZ_[:, 0] - cone(x, y, lumps, sl); q = V.copy(); over = z > H_; q[:, 2] = np.where(over, np.maximum(H_ - .35 - .3 * np.clip(z - H_, 0, 1), -.6), z)
    soft = np.clip(1 - (H_ - z) / 1.1, 0, 1) * (~over); k = soft * .10; q[:, 0] += (NZ_[:, 1] - .5) * k * 2; q[:, 1] += (NZ_[:, 2] - .5) * k * 2; r = 1 - .10 * np.clip((z - H_) / 3, 0, 1); q[:, 0] = np.where(over, q[:, 0] * r + 0, q[:, 0]); return q
with grp('shrine', (3.3, 7.4)):
    q = [(2.3, 0, .35), (2.05, .35, .7), (1.7, .7, 1.5), (1.72, 1.5, 2.2), (1.70, 2.2, 2.9), (1.95, 2.9, 3.15)] + [(1.75 - .2 * i, 3.15 + .38 * i, 3.50 + .38 * i) for i in range(6)]
    for i, (w, a, b) in enumerate(q):
        parts = [boxv(-w, -w, a, w, w, b)] if not 2 <= i <= 4 else [boxv(-w, -w, a, -.5, w, b), boxv(.5, -w, a, w, w, b), boxv(-.5, -w + .5, a, .5, w, b)]; o = add('shr', parts, plain_, tuple(S)); bevel(o, .03); fly(o, 3.62 + i * .035, .42, None, (-2 + i % 3, 3, -3)); SHO.append(o)
    V, F_ = lathe([(.35, 0), (.62, .14), (.66, .3), (.5, .45), (.2, .52), (.16, .62), (.26, .74), (.2, .9), (.02, 1.15)], 28); o = add('shr', (V, F_), plain_, (S.x, S.y, S.z + 5.4), 0, True); fly(o, 4.05, .4, None, (-1, 2, -5)); SHO.append(o)
    for o in SHO: finer(o.data, .34)
    SHV = []
    for o in SHO: c_ = np.empty(len(o.data.vertices) * 3, 'f'); o.data.vertices.foreach_get('co', c_); c_ = c_.reshape(-1, 3); SHV.append((o, c_, NR2.random((len(c_), 3)).astype('f')))
    SHL = [(0, 2.6, 2.6, 1.0)]; SHEAP = SandHeap(S.x, S.y, 5.6, 5.0, [(0, 2.3, 2.2, 1.0)], 120, 108); SHEAP.roof(SHO)
@upd('shrine')
def _(t):
    top = 6.9 - 7.9 * ei(5.02, 5.92, t, 1.45); SHEAP.set(1.55 * ss(5.1, 5.75, t) * (1 - ss(5.85, 7.1, t)), 1 + .35 * ss(5.3, 7.0, t), SHEAP.edge(top, SHL, .8, 1.5 * ss(5.05, 5.6, t)) if 5.0 < t < 5.98 else None); [setattr(q.inputs[0], 'default_value', ss(4.85, 5.2, t)) for q in PLMIX]
    for o, c_, z_ in SHV:
        if t < 5.0: q = c_
        else: b0 = np.array((0, 0, o.location.z - S.z if o is SHO[-1] else 0), 'f'); q = wear(c_ + b0, z_, top, SHL, .8, 1.5 * ss(5.05, 5.6, t)) - b0
        o.data.vertices.foreach_set('co', q.astype('f').ravel()); o.data.update()
        if t > 5.98: o.hide_render = True
for t_ in (3.75, 3.95): dust(t_, S.x, S.y - 2.4, .3, 3.2, 1.2, .45)

# ——— the Sun God's chariot: seven horses of light, wheels, and the sun itself for its passenger ———
SD = Vector((math.sin(math.radians(58)), math.cos(math.radians(58)), 0)); HB, HDR = D.meshes['horse_body'], D.meshes['horse_dress']
def goldobj(me, name, loc, root, s=1., rz=0.):
    o = inst(me, name, loc, rz, s)
    for sl in o.material_slots: sl.link = 'OBJECT'; sl.material = gold
    return kid(o, root)
with grp('chariot', (5.0, 8.42)):
    CH = EMPTY('chariot'); GH = []
    for ph in range(2):
        r = []
        for src in (HB, HDR): m = src.copy(); co = np.empty(len(m.vertices) * 3, 'f'); src.vertices.foreach_get('co', co); r.append((m, co.reshape(-1, 3)))
        GH.append(r)
    GHO = []
    for i, (x, y) in enumerate(((9.6, 0), (8.9, -1.75), (8.9, 1.75), (6.0, -.9), (6.0, .9), (5.3, -2.65), (5.3, 2.65))):
        e = kid(EMPTY('gh', (x, y, 0)), CH); e.rotation_euler.z = pi; GHO.append((e, i)); [goldobj(m, 'ghm', (0, 0, 0), e) for m, _ in GH[i % 2]]; rr = kid(add('rein', cyl((x - .3, y, 2.0), (1.6, y * .25, 2.3), .022, 5), gold), CH)
    kid(add('chb', [boxv(-3.0, -1.5, .95, 2.4, 1.5, 1.25), boxv(-2.8, -1.35, 1.25, 2.2, 1.35, 1.5), boxv(-3.1, -1.6, 1.5, 2.5, 1.6, 1.66), boxv(1.9, -1.5, 1.66, 2.3, 1.5, 2.6), boxv(-1.9, -1.0, 1.66, -.1, 1.0, 2.0), boxv(-1.7, -.8, 2.0, -.3, .8, 2.2)] + [boxv(x - .06, s_ * 1.5 - .06, 1.66, x + .06, s_ * 1.5 + .06, 2.4) for x in (-2.8, -1.9, -1.0, -.1, .8) for s_ in (-1, 1)] + [boxv(-3.0, s_ * 1.5 - .07, 2.4, 2.2, s_ * 1.5 + .07, 2.52) for s_ in (-1, 1)] + [cyl((2.2, 0, 1.2), (9.0, 0, 1.3), .09, 8)], gold), CH)
    CHW = [goldobj(D.meshes[O['wheel_S09'].data.name], 'chw', (x, s_ * 1.72, 1.15), CH, .66, pi if s_ < 0 else 0) for x in (-1.9, 1.3) for s_ in (-1, 1)]
    sdm = mat_emit('godsun', (1, .55, .16), 11); V, F_ = lathe([(1e-3, 0), (1.35, 0), (1.5, .08), (1.35, .16), (1e-3, .2)], 48); V = [(z, x, y) for x, y, z in V]; kid(add('gsun', (V, F_), sdm, (-1.1, 0, 3.9), 0, True), CH); P = []
    for i in range(28): a = 2 * pi * i / 28; l = 2.35 if i % 2 else 2.0; c, s_ = math.cos(a), math.sin(a); P.append(([(-1.05, c * 1.55 - s_ * .13, 3.9 + s_ * 1.55 + c * .13), (-1.05, c * 1.55 + s_ * .13, 3.9 + s_ * 1.55 - c * .13), (-1.05, c * l, 3.9 + s_ * l), (-.93, c * 1.7, 3.9 + s_ * 1.7)], [(0, 1, 3), (1, 2, 3), (2, 0, 3), (0, 2, 1)]))
    kid(add('grays', P, gold), CH); CHL = kid(lamp((3.0, 0, 4.0), 2600, (1, .62, .26), .8), CH); TRAIL = Bits('trail_f', 700, line)
@upd('chariot')
def _(t):
    u = cl((t - 5.25) / 2.3); d = 270 * (1 - u) ** 2.1 + 9 * (1 - u) - (14 * ei(7.5, 8.1, t, 1.3)); z = .25 + 19 * (1 - u) ** 1.7 + 2.6 * math.sin(pi * u) - 7.6 * ei(7.5, 8.05, t, 1.35) - 4.4 * ss(7.84, 8.38, t); p = Vector((S.x, S.y, 0)) + SD * (d + 10); CH.location = (p.x, p.y, z); a = math.atan2(-SD.y, -SD.x); pit = -.10 * (1 - u) + .62 * ss(7.4, 7.9, t); CH.rotation_euler = (0, pit, a); k = .02 + .98 * ss(5.0, 6.2, t); CH.scale = (k * 1.8,) * 3; CHL.data.energy = 2600 * (1 + 2 * ss(7.3, 7.6, t)) * (1 - ss(7.66, 7.95, t))
    for w in CHW: w.rotation_euler.y = -t * 11 * (1 if w.location.y < 0 else -1)
    for i, r in enumerate(GH):
        w0 = t * 2 * pi * 2.2 + i * 1.1
        for m, c in r:
            q = c.copy()
            for x0, z0, sel, sg in ((-.78, 1.30, c[:, 0] < -.05, 1), (.68, 1.40, c[:, 0] >= -.05, -1)):
                for side in (-1, 1): k_ = sel & ((c[:, 1] * side) > 0); w = np.clip((z0 - .12 - c[k_, 2]) / .5, 0, 1); kn = np.clip((.72 - c[k_, 2]) / .3, 0, 1); an = w * (.62 * math.sin(w0 + (0 if sg > 0 else 2.6) + side * .35)) + kn * (.45 * max(0, math.sin(w0 + 1.2 + (0 if sg > 0 else 2.6)))) * sg; dx, dz = c[k_, 0] - x0, c[k_, 2] - z0; q[k_, 0] = x0 + dx * np.cos(an) - dz * np.sin(an); q[k_, 2] = z0 + dx * np.sin(an) + dz * np.cos(an)
            m.vertices.foreach_set('co', q.ravel()); m.update()
    for e, i in GHO: w0 = t * 2 * pi * 2.2 + (i % 2) * 1.1 + i * .3; e.location.z = .22 + .20 * math.sin(w0); e.rotation_euler.y = .10 * math.sin(w0 + .9)
    TRAIL.run(t)
for i in range(36):
    t_ = 5.7 + i * .05; u = cl((t_ - 5.25) / 2.3); d = 270 * (1 - u) ** 2.1 + 9 * (1 - u); p = S + SD * (d + 9); TRAIL.burst(t_, p.x, p.y, .5 + 19 * (1 - u) ** 1.7 + 2.2 * math.sin(pi * u), 26, 2.2, .06, .6, .8, -.9, 1.3, 1.5)
SAND.burst(7.62, S.x + 2, S.y + 1, .3, 2600, 4.2, .015, .9, .78, .25, 1.9); [SAND.burst(5.04 + i * .05, S.x + 1.5 * math.sin(i * 2.4), S.y - .5 + 1.3 * math.cos(i * 2.4), max(.5, 5.9 - 7.4 * (i / 17) ** 1.45), 230, .7, .015, 0, .7, .25, .42, dr=(0, 0, -1.2)) for i in range(17)]; [dust(5.2 + i * .14, S.x - 2 + 1.4 * i, S.y - 2.0, .4, 3.4, 1.3, .5) for i in range(3)]; [dust(7.5 + i * .06, S.x + dx, S.y + dy, .3, 4.6, 1.5, .6) for i, (dx, dy) in enumerate(((0, 0), (-3, -1), (3.4, 1), (1, -2)))]; SHK.append((7.62, .10))

# ——— the chariot-temple drawn in light on the sand; the drawing stands up; the stone fills it ———
MS_ = .168; MX = lambda x: (x + 4) * MS_
def prof(kind, axis):
    r = []
    for i in np.nonzero(is_[kind] & (SZ > 3.0))[0]: r.append((Z0[i], Z1[i], abs(C[i][1]) + (HM[i].to_3x3() @ Vector(TO[i].dimensions)).y * 0, i))
    out = {}
    for z0_, z1_, _, i in r:
        b = np.array([HM[i] @ Vector(c) for c in TO[i].bound_box]); out.setdefault(round((z0_ + z1_) / 2 / 1.5), []).append(np.abs(b[:, 1]).max())
    r = sorted((k * 1.5, max(v)) for k, v in out.items()); m = max(w for z, w in r if z > 6); return [(z, m if z < 8 else w) for z, w in r]
PT_, PH_ = prof('t', DX), prof('h', JX)
def hwid(P, z): 
    zs, ws = zip(*P); return float(np.interp(z, zs, ws))
LN = []; ci = lambda x, z, r, a0=0, a1=2 * pi, n=26: [(x + r * math.cos(a0 + (a1 - a0) * i / n), z + r * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]
LN += [[(-40, 0), (32, 0)], [(32, 0), (32, 4)], [(32, 4), (-40, 4)], [(-40, 4), (-40, 0)]]
for i in range(12): x = -35.6 + i * 5.72 + .56; LN += [ci(x, 2.05, 1.7)] + [[(x + .3 * math.cos(a), 2.05 + .3 * math.sin(a)), (x + 1.6 * math.cos(a), 2.05 + 1.6 * math.sin(a))] for a in [k * pi / 4 for k in range(8)]]
zt = [z for z, w in PT_ if 5 < z < 57]; zh = [z for z, w in PH_ if 5 < z < 36]
LN += [[(DX - hwid(PT_, z), z) for z in zt], [(DX + hwid(PT_, z), z) for z in reversed(zt)], [(DX + 6.6 * math.cos(a), 59.6 + 2.0 * math.sin(a)) for a in [2 * pi * k / 30 for k in range(31)]], [(DX - 1, 61.8), (DX - 1.6, 63.6), (DX, 66.6), (DX + 1.6, 63.6), (DX + 1, 61.8)], [(DX - hwid(PT_, 16), 16), (DX + hwid(PT_, 16), 16)], [(DX - hwid(PT_, 36), 36), (DX + hwid(PT_, 36), 36)], [(JX - hwid(PH_, z), z) for z in zh], [(JX + hwid(PH_, z), z) for z in reversed(zh)], [(JX - hwid(PH_, 16.6), 16.6), (JX + hwid(PH_, 16.6), 16.6)], [(JX - hwid(PH_, 24), 24), (JX + hwid(PH_, 24), 24)], [(JX - 1.4, 4), (JX - 1.4, 10.2), (JX, 12.4), (JX + 1.4, 10.2), (JX + 1.4, 4)]]
for x in (35.2, 39.6, 44.0): LN += [[(x, 0), (x + .3, 2.2), (x + .1, 3.4), (x + 2.2, 3.6), (x + 3.2, 5.6), (x + 4.3, 5.2), (x + 3.6, 4.3), (x + 3.2, 2.4), (x + 3.6, 0)]]
YB = S.y - 3.25
with grp('draw', (7.6, 11.7)):
    HIN = EMPTY('hinge', (S.x, YB, .30)); DL = []; tot = sum(math.dist(a, b) for l in LN for a, b in zip(l, l[1:])); run = 0
    for l in sorted(LN, key=lambda l: min(p[0] for p in l) * .9 + min(p[1] for p in l) * .6):
        P, ac, st = [], 0, run
        for a, b in zip(l, l[1:]):
            m_ = max(1, int(math.dist(a, b) / 9))
            for q in range(m_):
                A = (lerp(a[0], b[0], q / m_), lerp(a[1], b[1], q / m_)); B = (lerp(a[0], b[0], (q + 1) / m_), lerp(a[1], b[1], (q + 1) / m_)); P.append(cyl((MX(A[0]), A[1] * MS_, 0), (MX(B[0]), B[1] * MS_, 0), .030, 5)); run += math.dist(A, B); ac += math.dist(A, B)
                if ac > 9: DL.append((kid(add('ln', P, line), HIN), st / tot)); P, ac, st = [], 0, run
        if P: DL.append((kid(add('ln', P, line), HIN), st / tot))
@upd('draw')
def _(t):
    k = cl((t - 7.75) / 1.75); th = ss(9.55, 10.5, t); HIN.rotation_euler.x = th * pi / 2; HIN.location.y = YB - .06 - .25 * th; HIN.scale = (1, 1, 1); s = 1 - ss(11.0, 11.5, t); line.node_tree.nodes['Emission'].inputs[1].default_value = 2.6 * s + .02; HIN.location.z = .30 - .4 * ss(11.2, 11.6, t)
    for o, a in DL: o.hide_render = a > k or s < .03
def slim(me, k):
    o = O.new('slim', me); CW.objects.link(o); m = o.modifiers.new('d', 'DECIMATE'); m.ratio = k; r = D.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); O.remove(o); return r
def merged(name, idx, M, mat):
    V, L_, S_, n0, cache = [], [], [], 0, {}
    for i in idx:
        me = TO[i].data
        if me.name not in cache: nm = me.name; me = slim(me, max(.12, 2600 / len(me.polygons))) if len(me.polygons) > 2600 else slim(me, .45) if len(me.polygons) > 500 else me; co = np.empty(len(me.vertices) * 3, 'f'); me.vertices.foreach_get('co', co); li = np.empty(len(me.loops), 'i'); me.loops.foreach_get('vertex_index', li); pt = np.empty(len(me.polygons), 'i'); me.polygons.foreach_get('loop_total', pt); cache[nm] = (co.reshape(-1, 3), li, pt)
        co, li, pt = cache[TO[i].data.name]; H = np.array(M @ HM[i]); V.append(co @ H[:3, :3].T + H[:3, 3]); L_.append(li + n0); S_.append(pt); n0 += len(co)
    V, L_, S_ = np.concatenate(V).astype('f'), np.concatenate(L_), np.concatenate(S_); me = D.meshes.new(name); me.vertices.add(len(V)); me.vertices.foreach_set('co', V.ravel()); me.loops.add(len(L_)); me.loops.foreach_set('vertex_index', L_); me.polygons.add(len(S_)); me.polygons.foreach_set('loop_start', np.concatenate([[0], np.cumsum(S_)[:-1]]).astype('i')); me.update(calc_edges=True); me.materials.append(mat); o = O.new(name, me); CW.objects.link(o); return o, V
WHK = lambda i: True
with grp('model', (9.6, 15.0)):
    idx = [i for i in range(n) if (is_['t'][i] or is_['h'][i] or is_['k'][i]) and SZ[i] > 2.6 or (is_['p'][i] and SZ[i] > 2.6) or is_['w'][i] and C[i][1] < 0 or (is_['H'][i] and 'nose' not in TO[i].name)]
    npo = [len(TO[i].data.polygons) for i in idx]; keep = [i for i, k in zip(idx, npo) if k < 1500 or is_['w'][i] and WHK(i) or TO[i].name.startswith('horse_') and TO[i].name[6:].isdigit()]; MODEL, MV = merged('model', keep, Matrix.Scale(MS_, 4) @ Matrix.Translation((4, 0, 0)), S0); MODEL.location = (S.x, S.y, S.z); MODEL.color = (1, 1, 0, 1); NZ = NR.random((len(MV), 3)).astype('f'); print('model polys', len(MODEL.data.polygons))
MLP = [(-2.45, 2.3, 2.3, 1.0), (3.1, 2.2, 2.2, .75)]
with grp('model', (9.6, 15.0)): MODEL.location.z = S.z; HEAPM = SandHeap(S.x, S.y, 11, 6.5, [(-2.45, 2.7, 2.2, 1.0), (3.1, 2.5, 2.1, .7)], 200, 118); HEAPM.roof([MODEL])
SMIX = [mt[k].node_tree.nodes['sandmix'] for k in ('khondalite',)]
for q in SMIX: [setattr([i_ for i_ in l2.to_node.inputs if i_.type == 'RGBA'][1], 'default_value', (.40, .235, .130, 1)) for l in q.outputs[0].links for l2 in l.to_node.outputs[0].links]
@upd('model')
def _(t):
    MODEL.location.z = S.z - 11.6 * (1 - eo(9.9, 11.05, t, 2.4)); [setattr(q.outputs[0], 'default_value', ss(11.9, 12.75, t)) for q in SMIX]
    top = 12.4 - 13.6 * ei(12.22, 13.78, t, 1.5); HEAPM.set(2.5 * ss(12.5, 13.45, t) * (1 - ss(13.55, 14.9, t)), 1 + .5 * ss(12.8, 14.8, t), HEAPM.edge(top, MLP, 1.5, 1.55 * ss(12.35, 13.2, t)) if 12.2 < t < 13.86 else None); q = MV if t < 12.2 else wear(MV, NZ, top, MLP, 1.5, 1.55 * ss(12.35, 13.2, t))
    MODEL.location.z = MODEL.location.z if t < 12.3 else S.z - 3.4 * ei(13.22, 13.84, t, 1.6)
    if t > 13.86: MODEL.hide_render = True
    MODEL.data.vertices.foreach_set('co', q.astype('f').ravel()); MODEL.data.update()
for i in range(30): t_ = 12.24 + i * .05; z = 12.2 - 13.0 * ((t_ - 12.22) / 1.56) ** 1.5; xx = (-2.5, 3.1)[i % 2]; SAND.burst(t_, S.x + xx + 1.3 * math.sin(i * 2.4), S.y - .7 + 1.4 * math.cos(i * 1.7), max(.5, (z if i % 2 == 0 else min(z, 6.0)) - .9), 190, .7, .016, 0, .75, .25, .55, dr=(0, 0, -1.4))
[dust(12.5 + i * .16, S.x + (-3, 3, 0, -5, 5, 1)[i], S.y - 2.4, .4 + (2.2 - i * .3), 3.8, 1.6, .55, (.60, .45, .29)) for i in range(6)]; [dust(10.0 + i * .12, S.x + (-5, 0, 5)[i], YB, .2, 3.0, 1.2, .45) for i in range(3)]

# ——— stone from far away, down the river ———
with grp('river', (6.9, 21.8)):
    for i, (x, y, s_) in enumerate(((-20, 92, 1.0), (-44, 82, 1.0), (-84, 97, 1.0), (-150, 104, 1.0), (-205, 60, 1.0), (-48, 58, 1.0), (-62, 71, 1.05), (-98, 64, 1.05), (-128, 84, 1.05), (-172, 74, 1.1), (-236, 80, 1.1), (-310, 90, 1.15))): boat(x, y, R.uniform(-.05, .05), s_, True, 3 if i < 5 else 1, True, 4.6, 17.0, 1 if i < 3 else 2)
    for i in range(18): x, y = R.uniform(-46, 30), R.uniform(30, 40); walker(R.choice(('carry', 'walk')), x, y, R.choice((-90, -80, -110, 180)), 16, 'land', 1)
    for i in range(12): x, y = R.uniform(-46, 40), R.uniform(38, 42); man(R.choice(('point', 'stand')), x, y, then(x, y), 90 + R.uniform(-30, 30), 'land')
V, F_ = [], []; nw = 14
for j in range(nw + 1):
    for i in range(nw + 1): u, v = i / nw, j / nw; V.append(((u - .5) * 5.6, (v - .5) * 7.4, .55 * math.sin(pi * u) * (.6 + .4 * math.sin(pi * v)) + .02 * math.sin(v * 40)))
F_ = [(j * (nw + 1) + i, j * (nw + 1) + i + 1, (j + 1) * (nw + 1) + i + 1, (j + 1) * (nw + 1) + i) for j in range(nw) for i in range(nw)]
wsm = D.materials.new('wsail'); wsm.use_nodes = True; N_, L_ = wsm.node_tree.nodes, wsm.node_tree.links; B_ = N_['Principled BSDF']; B_.inputs['Roughness'].default_value = .95      # hand-sewn sailcloth: panels, seams, folds, a madder border
def nd(ty, **k):
    n = N_.new('ShaderNode' + ty)
    for a_, v in k.items(): setattr(n, a_, v)
    return n
def mth(op, a_, b_=None, c_=None):
    n = nd('Math', operation=op)
    for i, v in enumerate((a_, b_, c_)):
        if v is None: continue
        if isinstance(v, (int, float)): n.inputs[i].default_value = v
        else: L_.new(v, n.inputs[i])
    return n.outputs[0]
tc_ = nd('TexCoord'); sx = nd('SeparateXYZ'); L_.new(tc_.outputs['Object'], sx.inputs[0]); X_, Y_ = sx.outputs[0], sx.outputs[1]
mp_ = nd('Mapping'); mp_.inputs['Scale'].default_value = (1.5, .32, 1); L_.new(tc_.outputs['Object'], mp_.inputs[0]); fo = nd('TexNoise'); fo.inputs['Scale'].default_value = 1.3; fo.inputs['Detail'].default_value = 4; fo.inputs['Distortion'].default_value = .5; L_.new(mp_.outputs[0], fo.inputs['Vector'])
st_ = nd('TexNoise'); st_.inputs['Scale'].default_value = 2.2; st_.inputs['Detail'].default_value = 6; L_.new(tc_.outputs['Object'], st_.inputs['Vector'])
sd = mth('ABSOLUTE', mth('SUBTRACT', mth('FRACT', mth('ADD', mth('MULTIPLY', X_, 1.45), 10)), .5)); seam = mth('SUBTRACT', 1, mth('SMOOTH_MIN', mth('MULTIPLY', sd, 26), 1, .1)); rd = mth('ABSOLUTE', mth('SUBTRACT', mth('FRACT', mth('ADD', mth('MULTIPLY', Y_, .55), 10.2)), .5)); reef = mth('SUBTRACT', 1, mth('SMOOTH_MIN', mth('MULTIPLY', rd, 34), 1, .1))
band = mth('MAXIMUM', mth('LESS_THAN', mth('ABSOLUTE', mth('SUBTRACT', mth('ABSOLUTE', X_), 1.45)), .23), mth('LESS_THAN', mth('ABSOLUTE', mth('SUBTRACT', mth('ABSOLUTE', X_), 1.10)), .045))
def mixc(f, a_, b_):
    n = nd('Mix', data_type='RGBA'); L_.new(f, n.inputs[0]) if not isinstance(f, float) else None
    for i, v in ((6, a_), (7, b_)): (L_.new(v, n.inputs[i]) if hasattr(v, 'links') else setattr(n.inputs[i], 'default_value', (*v, 1)))
    return n.outputs[2]
cl_ = mixc(st_.outputs['Fac'], (.25, .17, .095), (.40, .30, .185)); cl_ = mixc(band, cl_, (.115, .012, .008)); fs = nd('MapRange'); fs.inputs[1].default_value = .36; fs.inputs[2].default_value = .62; fs.inputs[3].default_value = .55; L_.new(fo.outputs['Fac'], fs.inputs[0])
mu = nd('Mix', data_type='RGBA', blend_type='MULTIPLY'); mu.inputs[0].default_value = 1; L_.new(cl_, mu.inputs[6]); L_.new(fs.outputs[0], mu.inputs[7]); cl_ = mixc(mth('MULTIPLY', mth('MAXIMUM', seam, reef), .65), mu.outputs[2], (.14, .09, .05)); L_.new(cl_, B_.inputs['Base Color'])
bp_ = nd('Bump'); bp_.inputs['Strength'].default_value = .9; bp_.inputs['Distance'].default_value = .25; L_.new(mth('SUBTRACT', fo.outputs['Fac'], mth('MULTIPLY', seam, .12)), bp_.inputs['Height']); L_.new(bp_.outputs[0], B_.inputs['Normal'])
with grp('wipe', (990, 991)): WS = kid(add('wsail', (V, F_), wsm, smooth=True), CAM); WS2 = kid(add('wmast', [cyl((-2.85, -3.9, 0), (-2.85, 3.9, 0), .07, 8)] + [cyl((-2.8, q, .05), (2.8, q, .06), .03, 6) for q in (-3.6, 3.6)], wood), CAM)
@upd('wipe')
def _(t):
    for o in (WS, WS2): o.location = (5.9 - 11.8 * (t - 18.28) / .68, 0, -2.5)

# ——— the landing: three boats run up the beach side-on, so the sail is a thin edge and the stone they carry is the picture ———
LRZ = math.radians(-37); LD = Vector((math.cos(LRZ), math.sin(LRZ), 0)); SAILC = wsm.copy(); SAILC.name = 'sailc'; N_, L_ = SAILC.node_tree.nodes, SAILC.node_tree.links; tc_ = [q for q in N_ if q.type == 'TEX_COORD'][0]; dst = [l.to_socket for l in tc_.outputs['Object'].links]; sp_ = N_.new('ShaderNodeSeparateXYZ'); cb_ = N_.new('ShaderNodeCombineXYZ'); L_.new(tc_.outputs['Object'], sp_.inputs[0]); ma_ = N_.new('ShaderNodeMath'); ma_.operation = 'MULTIPLY'; ma_.inputs[1].default_value = .52; mb_ = N_.new('ShaderNodeMath'); mb_.operation = 'MULTIPLY'; mb_.inputs[1].default_value = .45; L_.new(sp_.outputs[1], ma_.inputs[0]); L_.new(sp_.outputs[2], mb_.inputs[0]); L_.new(ma_.outputs[0], cb_.inputs[0]); L_.new(mb_.outputs[0], cb_.inputs[1])
for q in dst: L_.new(cb_.outputs[0], q)
SAILM = BT['boat_sail'].copy(); SAILM.materials.clear(); SAILM.materials.append(SAILC); HERO = []
for r_ in BOATS:              # the river convoy takes the same handwoven cloth; the harbour of the finished temple keeps its own
    if r_[6] == 17.0: [setattr(k_, 'data', SAILM) for k_ in r_[0].children if k_.type == 'MESH' and k_.data == BT['boat_sail']]
PALE = D.materials.new('pale'); PALE.use_nodes = True; N_, L_ = PALE.node_tree.nodes, PALE.node_tree.links; b_ = N_['Principled BSDF']; b_.inputs['Roughness'].default_value = .95; tc_ = N_.new('ShaderNodeTexCoord'); n1 = N_.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = 2.2; n1.inputs['Detail'].default_value = 10; n1.inputs['Roughness'].default_value = .68; r1 = N_.new('ShaderNodeValToRGB'); r1.color_ramp.elements[0].position = .32; r1.color_ramp.elements[1].position = .70; r1.color_ramp.elements[0].color = (.27, .175, .105, 1); r1.color_ramp.elements[1].color = (.60, .435, .285, 1); n2 = N_.new('ShaderNodeTexVoronoi'); n2.inputs['Scale'].default_value = 5.5; n3 = N_.new('ShaderNodeBump'); n3.inputs['Strength'].default_value = .8; n3.inputs['Distance'].default_value = .09
for x_, y_ in ((tc_.outputs['Object'], n1.inputs['Vector']), (tc_.outputs['Object'], n2.inputs['Vector']), (n1.outputs['Fac'], r1.inputs[0]), (r1.outputs[0], b_.inputs['Base Color']), (n2.outputs['Distance'], n3.inputs['Height']), (n3.outputs[0], b_.inputs['Normal'])): L_.new(x_, y_)
def cargo(root):              # rough-hewn blocks from the quarry, two and three courses high, no two alike
    rr = random.Random(9); P = []
    for x0, cols, lv in ((-5.5, 4, 3), (3.1, 3, 2)):
        for k in range(lv):
            for i in range(cols - k):
                for s_ in (-1, 1):
                    w, d, h = .60 + rr.uniform(-.14, .02), .52 + rr.uniform(-.08, .02), .45 + rr.uniform(-.06, .0); x = x0 + (i + k * .5) * 1.22 + rr.uniform(-.05, .05); an = rr.uniform(-.09, .09); V, F = boxv(-w, -d, 0, w, d, 2 * h); V = [(v[0] * rr.uniform(.86, 1.03), v[1] * rr.uniform(.86, 1.03), v[2] * rr.uniform(.90, 1.02)) for v in V]; P.append(([(x + v[0] * math.cos(an) - v[1] * math.sin(an), s_ * .56 + v[0] * math.sin(an) + v[1] * math.cos(an), 1.26 + k * .87 + v[2]) for v in V], F))
    bevel(kid(add('cargo', P, PALE), root), .08)
_RS = R.getstate(); R.seed(41)      # own dice: every later person and stone stays where it was
with grp('landing', (6.9, 21.8)):
    for (x, y), T_, lag in (((17.2, 57.4), 17.55, 0), ((24.0, 75.5), 19.6, 2), ((38.5, 90.5), 21.5, 4)):
        r = EMPTY('hero'); r.rotation_euler.z = LRZ
        for k, me in (('hull', BT['hull']), ('r', BT['boat_rope']), ('s', SAILM), ('m', BT['boat_seam'])): h = kid(inst(me, 'bt', (0, 0, 0)), r); (lambda q: setattr(q, 'thickness', .03))(h.modifiers.new('s', 'SOLIDIFY')) if k == 'hull' else None
        cargo(r); L0 = 0 if lag == 0 else 1
        for act, px, py, pz, fa in (('hoist', .1, -.9, 1.74, 0), ('stand', 1.9, .5, 1.25, -60), ('point', 7.0, 0, 3.2, -20), ('stand', -7.1, .2, 3.2, 10), ('stand', 2.1, -.9, 1.25, -95)): man(act, px, py, pz, fa, 'crew', 1.0, L0, None, '', r)
        HERO.append((r, x, y, T_, lag))
    LF = -108
    for i in range(16): f = i / 15; walker('carry' if i % 4 else 'walk', 22.5 - 14 * f + (1.0 if i % 2 else -1.0) + R.uniform(-.4, .4), 48.5 - 42 * f, LF + R.uniform(-4, 4), 17.6, 'unl', 0 if i in (4, 5, 8, 9) else 1)
    for i in range(5): walker('walk', 13 + i * 2.1, 44 - i * 6.5, 180 + LF + R.uniform(-5, 5), 17.6, 'unl', 1)
    for x, y, a, p in ((14.6, 45.5, 60, 'point'), (12.8, 44.6, 50, 'stand'), (20.6, 48.2, 115, 'hoist'), (27.0, 46.5, 140, 'stand'), (10.6, 43.0, 45, 'boypoint')): man(p, x, y, then(x, y), a, 'unl', None, 1)
    haul(18.6, 38.5, LF, 5, 17.6, 1.25, 1); haul(11.4, 17.0, LF, 5, 17.6, 1.35, 1)
R.setstate(_RS)
@upd('landing')
def _(t):
    for r, x, y, T_, lag in HERO:
        d = 2.9 * max(0, T_ - t) ** 1.22; k = ss(T_ - .5, T_ + .1, t); p = PT(t); b = 1 - .8 * k; r.location = (x - LD.x * d, y - LD.y * d, SEA - .62 + .28 * k + .07 * math.sin(p * 1.3 + x) * b); r.rotation_euler = (.03 * math.sin(p * 1.1 + x) * b, -.035 * k + .02 * math.sin(p * .9 + y) * b, LRZ)
SHK.append((17.5, .03))

# ——— a heavy chariot on sand ———
CF = math.radians(-60); CP0 = Vector((13, -.4, .25)); fdist = lambda t: 2.6 * (ss(17.6, 19.7, t) - 1) + .10 * math.sin(max(0, t - 19.6) * 6.5) * ss(19.6, 19.9, t); fsink = lambda t: -1.02 * (ei(19.0, 21.3, t, 1.25))
CLK['ct'] = lambda t: (fdist(t) + 5) / .794 + .55 * max(0, t - 19.6); CLK['ctb'] = lambda t: CLK['ct'](t) * .794 / .912; CLK['ctc'] = lambda t: CLK['ct'](t) * .794 / .588
with grp('cart', (15.4, 21.86)):
    CR = EMPTY('cart'); CT_ = EMPTY('cartteam'); wdat = O['wheel_S09'].data; CW4 = [kid(inst(wdat, 'cw4', (x, s_ * 1.95, 1.18), pi if s_ < 0 else 0, .67), CR) for x in (-2.0, 2.0) for s_ in (-1, 1)]
    kid(add('axle', [cyl((x, -2.2, 1.18), (x, 2.2, 1.18), .16, 10) for x in (-2.0, 2.0)], wood), CR); o = kid(add('cbody', [boxv(-3.3, -1.55, 1.45, 3.3, 1.55, 1.75), boxv(-3.0, -1.35, 1.75, 3.0, 1.35, 2.0), boxv(-3.2, -1.5, 2.0, 3.2, 1.5, 2.2), boxv(-2.7, -1.2, 2.2, 2.7, 1.2, 3.1), boxv(-2.4, -1.05, 3.1, 2.4, 1.05, 3.35), boxv(-1.6, -.95, 3.35, 1.6, .95, 4.1), boxv(-1.8, -1.1, 4.1, 1.8, 1.1, 4.3)], S0), CR); bevel(o, .05); kid(add('crop', [boxv(q - .05, -1.62, 1.4, q + .05, 1.62, 1.46) for q in (-1.2, 1.2)] + [cyl((3.2, s_ * 1.1, 1.6), (5.6, s_ * 1.0, 1.15), .045, 6) for s_ in (-1, 1)], rope), CR)
    team(CT_, 8, 6.2, 1.0, 1.15, 0, ('ct', 'ctb', 'ctc')); kid(add('crope', [cyl((5.6, s_ * 1.0, 1.15), (15.6, s_ * 1.0, 1.08), .042, 6) for s_ in (-1, 1)], rope), CT_)
    for x, s_ in ((-3.9, -.7), (-3.9, .7), (-3.8, 0)): man('push', x, s_, 0, 0, 'team', None, 1, None, 'ct', CT_)
    V, F_ = [], []; nn = 72; pf_ = [(.80, -1.9), (.98, -.35), (1.12, .28), (1.3, .34), (1.6, .18), (2.1, .06), (2.7, -.03)]
    for i in range(nn):
        a = 2 * pi * i / nn
        for k, (r, z) in enumerate(pf_): w = 1 + .10 * math.sin(a * 5 + k) + .05 * math.sin(a * 13); V.append((3.75 * r * w * math.cos(a), 2.35 * r * w * math.sin(a), z * w))
    for i in range(nn): F_ += [(i * 7 + k, ((i + 1) % nn) * 7 + k, ((i + 1) % nn) * 7 + k + 1, i * 7 + k + 1) for k in range(6)]
    MND = add('mound', (V, F_), T.data.materials[0], smooth=True); MND.location = CP0; MND.rotation_euler.z = CF
    man('point', 20.8, -6.0, .25, 150, 'cx', None, 1); man('stand', 22, -4.6, .25, 160, 'cx', None, 1); man('boystand', 21.4, -3.4, .25, 165, 'cx', 1.0, 1)
@upd('cart')
def _(t):
    d, z = fdist(t), fsink(t); f = Vector((math.cos(CF), math.sin(CF), 0)); CR.location = CP0 + f * d + Vector((0, 0, z)); CR.rotation_euler = (.07 * ss(19.4, 21, t), .10 * ss(19.2, 21, t), CF); CT_.location = CP0 + f * d; CT_.rotation_euler.z = CF; MND.scale = (1, 1, max(.02, ss(19.1, 21.2, t))); [setattr(w.rotation_euler, 'y', -d / 1.18 * (1 if w.location.y < 0 else -1)) for w in CW4]
for i in range(9): t_ = 19.15 + i * .25; [SAND.burst(t_, CP0.x + math.cos(CF) * q - math.sin(CF) * -2.2, CP0.y + math.sin(CF) * q + math.cos(CF) * -2.2, .4, 90, 2.4, .035, 1.3, .7, .25, .5) for q in (-2, 2)]
[dust(19.2 + i * .3, CP0.x - 1.8, CP0.y - 2.2, .3, 2.4, 1.2, .5) for i in range(6)]; SHK += [(19.25, .03), (20.0, .035), (20.7, .04)]

# ——— the foundation: a pit in the sand filled course by course ———
vg = T.vertex_groups.new(name='dig'); vg.add([v.index for v in T.data.vertices if -52 < v.co.x < 50 and abs(v.co.y) < 33], 1, 'ADD'); DIG = T.modifiers.new('dig', 'MASK'); DIG.vertex_group = 'dig'; DIG.invert_vertex_group = True; DIG.show_render = DIG.show_viewport = False
PSM = T.data.materials[0].copy(); PSM.name = 'pitsand7'
for q in PSM.node_tree.nodes:
    if q.type == 'MAP_RANGE' and q.inputs['From Min'].default_value < -.5: q.inputs['From Min'].default_value = -90; q.inputs['From Max'].default_value = -80
with grp('pit', (21.78, 24.75)):
    V = []; rows = [(-6, .24), (-1.5, .30), (0, .75), (1.6, .4), (5, -2.6), (5.9, -2.75), (11, -6), (30, -6)]; K_, Q = 60, []
    for (g0, z0), (g1, z1) in zip(rows, rows[1:-1]): Q += [(g0 + (g1 - g0) * q / 5, z0 + (z1 - z0) * q / 5) for q in range(5)]
    Q.append(rows[-2]); nn = 4 * K_
    for g, z in Q:
        a, b = 50 - g + 1, 33 - g; c = [(-a, -b), (a, -b), (a, b), (-a, b)]
        for s_ in range(4):
            for k in range(K_): u = k / K_; x = c[s_][0] * (1 - u) + c[(s_ + 1) % 4][0] * u; y = c[s_][1] * (1 - u) + c[(s_ + 1) % 4][1] * u; f = min(1, max(0, g + 1) / 2) * min(1, abs(z + 6) / 2); w_ = f * (.55 * math.sin(x * .55 + y * .7) * math.sin(x * .21 - y * .3) + .3 * math.sin(x * 1.3 + g * 1.7 + y * 1.1)); V.append((-1 + x * (1 + w_ * .012), y * (1 + w_ * .02), z + w_ * .55))
    add('pit7', (V, [(r * nn + i, r * nn + (i + 1) % nn, r * nn + nn + (i + 1) % nn, r * nn + nn + i) for r in range(len(Q) - 1) for i in range(nn)]), PSM, smooth=True); P7 = CW.objects[-1]; PF = add('pitf', boxv(-50, -32, -.6, 48, 32, 0), PSM, (0, 0, -6))
    for lay in range(11):
        z = -6 + lay * .55
        for st in range(12):
            for sr in range(6):
                P = []
                for i in range(3):
                    for j in range(5 if sr < 5 else 1):
                        x = -42 + (st * 3 + i) * 2.1 + (.9 if lay % 2 else 0); y = -19.5 + (sr * 5 + j) * 1.5; g = R.uniform(-.05, .05); P.append(boxv(x + .03 + 41 - st * 6.3, y + .03 + 16 - sr * 7.5, 0, x + 2.05 + g + 41 - st * 6.3, y + 1.46 + 16 - sr * 7.5, .52 + g * .6))
                o = add('fl', P, S0, (-41 + st * 6.3, -16 + sr * 7.5, z)); fly(o, 22.0 + lay * .125 + st * .035 + R.uniform(0, .16), .5, None, (R.uniform(-3, 1), -7, 6))
with grp('pitp', (21.78, 25.75)):
    for i in range(34): x, y = R.uniform(-48, 40), -34.2 + R.uniform(-.9, .6); walker(R.choice(('carry', 'carry', 'walk')), x, y, R.choice((0, 0, 180)), 22.6, 'pt', 1, .55)
    for i in range(20): man(R.choice(('point', 'stand', 'hoist')), R.uniform(-48, 48), 34.6 + R.uniform(-.8, .8), .55, -90 + R.uniform(-40, 40), 'pt', None, 2)
    for i in range(30): block(R.uniform(-46, 44), -36.6 - R.uniform(0, 1.6), .3, R.uniform(0, 3), 'ptb', R.uniform(.6, 1))
@upd('pit')
def _(t): PF.location.z = -6 + 6.23 * ss(23.1, 24.40, t); P7.location.z = -1.3 * ss(24.3, 24.72, t)
@upd(None)
def _(t): v = on('pit', t); DIG.show_render = DIG.show_viewport = v; kb = T.data.shape_keys.key_blocks['today']; kb.value = (1 - ss(79.55, 81.3, t)) if t >= SEAM else 0
[dust(22.1 + i * .22, R.uniform(-40, 10), -21, -4 + i * .6, 6, 1.3, .4) for i in range(8)]; SHK += [(22.2 + i * .25, .035) for i in range(12)]; [dust(23.9 + i * .17, -42 + i * 9, -19, 1, 6, 1.3, .45) for i in range(4)]; [dust(24.62 + i * .012, -40 + i * 5.2, -21.5 - i % 2, .6, 7.5, 1.35, 1.0, (.62, .50, .37), 1.4) for i in range(15)]

# ——— twenty-four wheels ———
WH = sorted([i for i in range(n) if is_['w'][i] and C[i][1] < 0], key=lambda i: C[i][0]); RAW = []; camx = lambda t: cam_at(t)[0].x
WPL = []
with grp('wheels', (23.2, 29.2)):
    for k, i in enumerate(WH):
        x = C[i][0]; tw = 25.35 + (x + 34) / 62 * 1.15; o = add('raw', cyl((0, .15, 0), (0, -.52, 0), 1.80, 40), S0, (x, C[i][1], C[i][2])); bevel(o, .06); RAW.append((o, tw, C[i][1])); CHIP.burst(tw + .06, x, C[i][1] - .5, 2.1, 210, 3.2, .06, .9, .9, .25, .9, dr=(1.2, -1.6, 0)); dust(tw + .04, x, C[i][1] - .7, 1.2, 2.3, .9, .55, (.60, .47, .36)); EV.append((tw, 'wheel', x))
with grp('wheelp', (24.9, 29.2)):
    for k, i in enumerate(WH):
        x = C[i][0]; man('chiselup', x + 1.45, -PHW - 2.2, .25, 103, 'wc', None, 0 if k % 2 else 1); man('chisel', x - 2.5, -PHW - 1.9, .25, 80, 'wc', None, 1)
    for i in range(22): walker(R.choice(('carry', 'walk')), R.uniform(-34, 28), -R.uniform(12.5, 16.5), R.choice((0, 180)), 26.5, 'dkp', 1, PH)
    for i in range(12): block(R.uniform(-34, 28), -R.uniform(9, 12), PH, R.uniform(0, 3), 'dkb')
@upd('wheels')
def _(t):
    for o, tw, y in RAW: o.location.z = 2.05 - 4.3 * (1 - ss(23.9 + (o.location.x + 40) / 160, 24.5 + (o.location.x + 40) / 160, t)); o.location.y = y + .72 * ss(tw - .05, tw + .30, t); o.hide_render = t > tw + .31

# ——— seven stone horses ———
HSH = []; SLAB = []
with grp('raws', (23.2, 31.15)):
    order = [2, 1, 0, 3, 4, 5, 6]
    for q, h in enumerate(order):
        i = TIX['horse_%d' % h]; c = C[i]; th = 28.12 + q * .10; o = add('rawh', [boxv(-1.62, -.72, 0, 1.62, .72, 3.35)], S0, (c[0], c[1], .72)); bevel(o, .07); HSH.append((o, th)); hx = c[0] + .35; hy = c[1] - .74
        CHIP.burst(th + .01, hx, hy, 1.55, 170, 3.6, .055, .8, .8, .25, .12, dr=(0, -2.0, .4)); CHIP.burst(th + .42, c[0], c[1] - 1.1, .5, 220, 2.6, .07, .9, .8, .25, .7); dust(th + .03, hx, hy - .3, 1.3, 1.6, .8, .5, (.60, .47, .36)); dust(th + .40, c[0], c[1] - 1.2, .4, 3.0, 1.2, .5, (.60, .47, .36)); EV.append((th, 'horse', c[0])); SHK.append((th + .4, .02))
        _RS = R.getstate(); R.seed(100 + q)
        def shell(P0, U_, W_, N__, L_, H2, nu, nv):      # one face of the block as fitted, cracked plates
            g = [[(L_ * (i / nu + (R.uniform(-.26, .26) / nu if 0 < i < nu else 0)), H2 * (j / nv + (R.uniform(-.24, .24) / nv if 0 < j < nv else 0))) for i in range(nu + 1)] for j in range(nv + 1)]
            for j in range(nv):
                for i in range(nu):
                    q4 = [P0 + U_ * g[jj][ii][0] + W_ * g[jj][ii][1] for jj, ii in ((j, i), (j, i + 1), (j + 1, i + 1), (j + 1, i))]; p0 = sum(q4, Vector()) / 4; V_ = [tuple(v - p0) for v in q4] + [tuple((v - p0) * .9 - N__ * .20) for v in q4]; b_ = add('slab', (V_, [(0, 1, 2, 3), (7, 6, 5, 4), (4, 5, 1, 0), (5, 6, 2, 1), (6, 7, 3, 2), (7, 4, 0, 3)]), S0, tuple(p0))
                    SLAB.append((b_, p0, th + .01 + .035 * abs(p0.x - hx) + .035 * abs(p0.z - 1.55) + (.04 if N__.y > 0 else 0) + R.uniform(0, .03), N__ * R.uniform(.35, .95) + Vector((R.uniform(-.25, .25), 0, 0)), (R.uniform(-1.6, 1.6), R.uniform(-1.2, 1.2), R.uniform(-.6, .6)), th))
        A_, B_2, Z_ = c[0] - 1.62, c[1] - .72, .72; X1, Y1, UZ = Vector((1, 0, 0)), Vector((0, 1, 0)), Vector((0, 0, 1))
        shell(Vector((A_, B_2, Z_)), X1, UZ, -Y1, 3.24, 3.35, 4, 4); shell(Vector((A_ + 3.24, B_2 + 1.44, Z_)), -X1, UZ, Y1, 3.24, 3.35, 3, 3); shell(Vector((A_, B_2 + 1.44, Z_)), -Y1, UZ, -X1, 1.44, 3.35, 2, 4); shell(Vector((A_ + 3.24, B_2, Z_)), Y1, UZ, X1, 1.44, 3.35, 2, 4); shell(Vector((A_, B_2, Z_ + 3.35)), X1, Y1, UZ, 3.24, 1.44, 3, 1)
        R.setstate(_RS)
with grp('rawp', (24.9, 31.15)):
    for x, y, a, p in ((38.9, -13.4, 120, 'chiselup'), (43.6, -8.0, 175, 'chiselup'), (43.6, 5.2, 160, 'point'), (43.8, 10.4, 185, 'chiselup'), (39.2, 9.0, 185, 'stand'), (45.6, 0.4, 180, 'stand'), (46.6, 1.6, 185, 'boypoint'), (41.6, 15.2, 220, 'stand')): man(p, x, y, .25, a, 'hc', None, 1)
    for q, h in enumerate(order): c = C[TIX['horse_%d' % h]]; CLK['hh%d' % q] = (lambda th: lambda t: 1.5 * (min((t - th) / .95 + .5, .60 + .02 * ss(th, th + .6, t)) % 1 if t > th - .5 else ((t - th) / .95 + .5) % 1))(28.12 + q * .10); man('hammer', c[0] + .35, c[1] - .72 - 1.12, .25, 90, 'hm', 1.0, 0 if q < 3 else 1, 0, 'hh%d' % q)
@upd('raws')
def _(t):
    for o, th in HSH: v = ss(24.0, 24.7, t); o.scale = (1, 1, max(.001, v)); o.hide_render = v <= .002 or t >= th
    for o, p0, t0, v, w, th in SLAB:
        o.hide_render = t < th
        if t < th: continue
        a = max(0, t - t0); fl = .33; disc = v.z ** 2 + 2 * 12.8 * max(0, p0.z - fl); tg = (v.z + math.sqrt(disc)) / 12.8; f = min(a, tg); o.location = (p0.x + v.x * f, p0.y + v.y * f, max(fl - .12 * ss(tg, tg + .25, a), p0.z + v.z * f - 6.4 * f * f)); o.rotation_euler = (w[0] * f, w[1] * f, w[2] * f); k = 1 - .62 * ss(tg - .02, tg + .12, a) - .22 * ss(tg + .2, tg + .9, a); o.scale = (k,) * 3

# ——— the wheel that tells the time ———
bead = mat_emit('bead_f', (1, .50, .12), 2.6); bd0 = mat_basic('bead0', (.42, .27, .17), .7)
with grp('dial', (29.0, 38.75)):
    man('point', HX + 1.95, HY - 1.35, .25, 158, 'dl', 1.0, 0, 0); man('boypoint', HX + 1.35, HY - 2.5, .25, 125, 'dl', 1.0, 0, 1); man('chisel', HX - 3.3, HY - 1.6, .25, 60, 'dl', 1.0, 0, 0); man('mnam', HX + 3.4, HY - 2.3, .25, 160, 'dl', 1.0, 1, 0)
with grp('pin', (29.0, 38.75), (76.9, 79.7)):
    add('pin', cyl((HX, HY - .3, 2.05), (HX, HY - 1.02, 2.05), .075, 14), S0, smooth=True); BD = []
    for i in range(33): a = math.radians(203 + i * 134 / 32); o = add('bd', ell_((0, 0, 0), .034, 1.0), bead, (HX + 1.60 * math.cos(a), HY - .30, 2.05 + 1.60 * math.sin(a)), 0, True); BD.append((o, a % (2 * pi)))
    HM_ = D.materials.new('shadowhand'); HM_.use_nodes = True; hn, hl = HM_.node_tree.nodes, HM_.node_tree.links; hp_ = hn['Principled BSDF']; hp_.inputs['Base Color'].default_value = (.012, .007, .004, 1); hp_.inputs['Roughness'].default_value = 1; hp_.inputs['Specular IOR Level'].default_value = 0; hp_.inputs['Alpha'].default_value = .92      # the axle's shadow, read as the hand of the clock
    HAND = add('hand', ([(.10, 0, -.07), (1.50, 0, -.11), (1.68, 0, 0), (1.50, 0, .11), (.10, 0, .07)], [(0, 1, 2, 3, 4)]), HM_, (HX, HY - .43, 2.05)); HAND.visible_shadow = False
@upd('pin')
def _(t):
    el, az = math.radians(L_NOW[0]), math.radians(L_NOW[1]); sx, sy, sz = math.sin(az) * math.cos(el), math.cos(az) * math.cos(el), math.sin(el); a = math.atan2(-sz, -sx) % (2 * pi)
    HAND.rotation_euler = (0, -a, 0); HAND.hide_render = not (sy < 0 and sz > .02 and (t > 32.75 or t < 5) and GR['pin']['on'])
    for o, b in BD: v = t > 32.95 and (t < 40 or t > 77.05) and b <= a + .02 and sy < 0; o.data.materials[0] = bead if v else bd0; o.scale = (1.15,) * 3 if v else (1,) * 3

# ——— the empty seat ———
with grp('seat', (25.35, 41.9)):
    V, F_ = lathe([(2.6, 0), (2.6, .28), (2.2, .4), (1.7, .62), (1.55, .9), (1.9, 1.12), (2.35, 1.3), (2.4, 1.48), (2.1, 1.58), (1e-3, 1.6)], 72); o = add('seat', (V, F_), mt['khondalite_lite'], (DX, 0, PH), 0, True); o.data.set_sharp_from_angle(angle=.7); P = []
    for k, (r0, z0_, nn_, L_, ti) in enumerate(((1.6, .95, 22, 1.05, .55), (2.0, .35, 26, 1.0, .25))):
        for i in range(nn_):
            a = 2 * pi * (i + .5 * k) / nn_; W_ = []
            for u in np.linspace(0, 1, 6):
                w = .27 * math.sin(pi * (.18 + .82 * u)) ** .8 * (1 if u < 1 else .05); r = r0 + L_ * u * math.cos(ti); z = z0_ + L_ * u * math.sin(ti) + .22 * u ** 3
                for q in (-1, 0, 1): ta = a + q * w / r; W_.append((r * math.cos(ta), r * math.sin(ta), z + (.05 if q == 0 else 0)))
            P.append((W_, [(3 * j + q, 3 * j + q + 1, 3 * j + q + 4, 3 * j + q + 3) for j in range(5) for q in range(2)]))
    o = add('petal', P, mt['khondalite_lite'], (DX, 0, PH), 0, True); o.modifiers.new('s', 'SOLIDIFY').thickness = .05
    for x, y, a in ((-6, -9, 160), (-4.5, -10.5, 155), (-8, 9.5, 205), (-3, 11, 200), (1, -12.5, 160)): man(R.choice(('mnam', 'stand', 'namaste')), x, y, PH, a, 'st', None, 1)

# ——— growing scaffold, cranes on the rising edge ———
SCF = []
def scaffold(cx, P, z0, z1, tz, off0, sides=(0, 1), out=1.3, lv=4.4, step=4.2, men=1):
    k_ = int((z1 - z0) / lv)
    for L_ in range(k_):
        za = z0 + L_ * lv; wa, wb = hwid(P, max(5, za)) + out, hwid(P, min(z1, za + lv)) + out; wa = max(wa, wb); n_ = max(3, round(2 * wa / step)); Pb, Pw = [], []
        def f(k, t, d, h): u = wa + (wb - wa) * h / lv; t = t * u / wa; return [(t, -(u + d), h), (u + d, t, h), (-t, u + d, h), (-u - d, -t, h)][k]
        for k in sides:
            for d in (0, 1.3):
                for i in range(n_ + 1): t = -wa + 2 * wa * i / n_ + R.uniform(-.1, .1); Pb.append(cyl(f(k, t, d, 0), f(k, t, d, lv + R.uniform(.1, .7)), .07, 6))
                Pb.append(cyl(f(k, -wa - 1.2, d, lv), f(k, wa + 1.2, d, lv), .055, 6))
            V = [f(k, -wa, .12, lv + .06), f(k, wa, .12, lv + .06), f(k, wa, 1.2, lv + .06), f(k, -wa, 1.2, lv + .06)]; Pw.append((V + [(a, b, c + .07) for a, b, c in V], [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])); [Pb.append(cyl(f(k, -wa + 2 * wa * i / n_, 1.35, 0), f(k, -wa + 2 * wa * (i + 1) / n_, 1.35, lv), .045, 5)) for i in range(0, n_, 2)]
        r = EMPTY('scr', (cx, 0, za)); kid(add('sc', Pb, bam), r); kid(add('sc', Pw, wood), r)
        for q in range(men * (2 if L_ < 6 else 1)): k = R.choice(sides); p = f(k, R.uniform(-wa + 1, wa - 1), .66, lv + .13); man(R.choice(('chiselup', 'chiselup', 'hoist', 'point')), *p, {0: 90, 1: 180, 2: -90, 3: 0}[k] + R.uniform(-20, 20), 'scm', None, 1 if L_ < 4 else 2, None, '', r)
        SCF.append((r, tz(za) + .1, off0 + .7 * (1 - L_ / k_), globals()['CURG']))
@upd(None)
def _(t):
    for r, a, b, g in SCF:
        if not GR[g]['on']: continue
        k = ss(a, a + .35, t) * (1 - ss(b, b + .3, t)); r.scale = (1, 1, max(.001, k))
        for c in r.children: c.hide_render = k < .02
CRN = []
def crane(cx, P, ang, zf, t0, t1, H=7.5, n_=4):
    """sheerlegs riding the rising edge, a stone always on the rope"""
    r = EMPTY('crn'); tip = (3.2, 0, H); kid(add('cr', [cyl((0, s_ * 2.1, 0), (tip[0] + .15, -s_ * .12, H + .4), .13, 8) for s_ in (-1, 1)] + [cyl((.9, -1.55, 2.3), (.9, 1.55, 2.3), .08, 6), cyl((-6.5, 0, 0), tip, .05, 6)], wood), r); st = kid(mesh_obj('crs', *boxv(tip[0] - .95, -.62, -.55, tip[0] + .95, .62, .1), S0, CW), r); bevel(st, .04); rp = rod('crr', rope, .04); kid(add('cr', [cyl(tip, (-3.0, .5, 1.15), .04, 6), cyl((-3.0, .5, 1.15), (-3.0 - 1.2 * n_, .5, 1.05), .04, 6)], rope), r)
    for i in range(n_): man('hoist', -3.4 - 1.2 * i, .5 + (.35 if i % 2 else -.35), 0, 0, 'crm', None, 1, None, '', r)
    CRN.append((r, st, rp, cx, P, ang, zf, t0, t1, H, globals()['CURG']))
@upd(None)
def _(t):
    for r, st, rp, cx, P, ang, zf, t0, t1, H, g in CRN:
        if not GR[g]['on']: continue
        z = zf(t); hw = max(4, hwid(P, max(5, z)) - 2.2); r.location = (cx + math.cos(ang) * hw, math.sin(ang) * hw, z); r.rotation_euler.z = ang; k = ss(t0, t0 + .3, t) * (1 - ss(t1, t1 + .3, t)); r.scale = (max(.001, k),) * 3; vis = k > .02
        for c in r.children: c.hide_render = not vis
        u = (t * .55 + ang) % 1; dz = -9 + (H + 7.4) * ss(0, .85, u); st.location.z = dz; rp.hide_render = not vis; M_ = Matrix.Translation(r.location) @ Matrix.Rotation(ang, 4, 'Z') @ Matrix.Scale(max(.001, k), 4); span(rp, M_ @ Vector((3.2, 0, H)), M_ @ Vector((3.2, 0, dz + .1)))

# ——— the great spire ———
zT = lambda t: 4 + 59 * cl((t - 41.6) / 2.75); tT = lambda z: 41.6 + (z - 4) / 59 * 2.75
with grp('tower', (39.0, 46.3)):
    scaffold(DX, PT_, 4, 57, tT, 44.0); crane(DX, PT_, -pi / 2, zT, 41.5, 43.9); crane(DX, PT_, 0, zT, 41.5, 43.9, 7.0, 3); crane(DX, PT_, -pi / 4 - .5, zT, 41.6, 43.6, 6.5, 3)
with grp('towerg', (40.95, 46.6)):
    haul(6, -31, 180, 7, 42, 1.8); haul(30, -48, 165, 6, 42, 1.6); haul(-34, -36, 0, 5, 42, 1.5)
    for i in range(26): walker(R.choice(('carry', 'carry', 'walk')), R.uniform(-4, 30), R.uniform(-15, 14), 180 + R.uniform(-15, 15), 42.5, 'tg', 1, PH)
    for i in range(24): walker('carry', 47 - i * 2.6 + R.uniform(-.5, .5), -24 - i * .15 + R.uniform(-.4, .4), 180, 42.5, 'tg', 1)
    stack(-2, -9, PH, .1, 5, 3, 'tgk'); stack(6, 8, PH, .4, 4, 3, 'tgk')
for i in range(15): SHK.append((41.65 + i * .18, .03)); dust(41.6 + i * .18, DX + R.uniform(-9, 9), -hwid(PT_, zT(41.6 + i * .18)) - .8, zT(41.6 + i * .18), 5.5, 1.2, .34)

# ——— from the sea: the Black Pagoda ———
with grp('sailor', (44.6, 50.7)): boat(111, 86, 4.75, 1.0, False, 6, False, 0, 0, 0); boat(74, 104, 4.4, 1.0, True, 3, True, 0, 0, 1); boat(60, 78, 4.2, 1.0, True, 2, True, 0, 0, 2)

# ——— blue hour: devotees with lamps and nowhere to go in ———
def withlamp(o, z=1.08, y=-.40): f = inst(FLAME, 'wlf', (0, y, z), 0, 2.2); b = inst(BOWL, 'wlb', (0, y, z - .03), 0, .9); f.parent = b.parent = o; FLK.append((f, 2.2, R.uniform(0, 9), globals()['CURG'])); return o
with grp('stream', (46.65, 58.35)):
    for i in range(64):
        a, r = R.uniform(-1.15, 1.15), 0; row = i // 11; r = 11.5 + row * 1.7 + R.uniform(-.3, .3); x, y = 36.5 + r * math.cos(a), -1.0 + r * math.sin(a) * 1.15
        if abs(y + 1) < 1.2 and x < 49: y += 2.6
        man(R.choice(('lamp', 'lamp', 'boylamp', 'mnam', 'namaste', 'lamp')), x, y, then(x, y), 180 + math.degrees(a) * .7 + R.uniform(-12, 12), 'str', None, 1)
    for i in range(110): u = R.random() ** .85; x = 62 + 50 * u; y = -1 + 15 * u ** 1.4 + R.gauss(0, 1.5 + 1.2 * (1 - u)); withlamp(walker(R.choice(('walk', 'wwalk', 'wwalk')), x, y, 180 + 14 * u, 51.5, 'str', 1 if x < 92 else 2))
    STL = [lamp((x, y, 1.7), e) for x, y, e in ((46, -8, 170), (47, 6, 200), (49, 1, 200), (52, -5, 170), (53, 5, 200), (60, -2, 150), (66, 1, 120), (74, 1, 100), (84, 4, 90), (98, 8, 90))]
@upd('stream')
def _(t): k = 1 - ss(53.5, 55, t); [setattr(l.data, 'energy', l['e'] * k * (1 + .06 * math.sin(t * 17 + i))) for i, l in enumerate(STL)]

# ——— the great hall ———
zH = lambda t: 4 + 34 * cl((t - 52.95) / 3.05); tH = lambda z: 52.95 + (z - 4) / 34 * 3.05
with grp('hallb', (52.0, 58.05)): scaffold(JX, PH_, 4, 30, tH, 55.55, (0, 1), 1.4, 4.2, 6.4); crane(JX, PH_, -.35, zH, 53.1, 55.6, 7.0, 3); crane(JX, PH_, -pi / 2 + .3, zH, 53.1, 55.6, 7.5, 4); haul(58, -30, 165, 6, 54.5, 1.6)
for i in range(13): SHK.append((53.1 + i * .22, .028)); dust(53.0 + i * .23, JX + R.uniform(2, 14), -hwid(PH_, zH(53 + i * .23)) - 1, zH(53 + i * .23), 5, 1.2, .34)

# ——— inside: who holds this roof? iron. ———
with grp('inside', (56.9, 65.63)):
    for a in (-1, 1):
        for b in (-1, 1): o = add('pil', [boxv(-1, -1, 4, 1, 1, 13.9), boxv(-1.15, -1.15, 4, 1.15, 1.15, 4.7), boxv(-1.12, -1.12, 8.6, 1.12, 1.12, 9.0), boxv(-1.3, -1.3, 13.9, 1.3, 1.3, 14.4), boxv(-1.6, -1.6, 14.4, 1.6, 1.6, 14.98)], S0, (JX + a * 5, b * 5, 0)); bevel(o, .05)
    for r_, z0, z1 in ((9.35, 12.9, 13.7), (8.9, 13.7, 14.5), (8.4, 14.5, 15.3), (7.8, 15.3, 16.25)): bevel(add('corb', [boxv(-9.65, -9.65, z0, 9.65, -r_, z1), boxv(-9.65, r_, z0, 9.65, 9.65, z1), boxv(-9.65, -9.65, z0, -r_, 9.65, z1), boxv(r_, -9.65, z0, 9.65, 9.65, z1)], S0, (JX, 0, 0)), .04)
    PRP = [add('prop', [cyl((0, 0, 0), (.05, 0, 5.6), .10, 8), cyl((.05, 0, 5.55), (0, 0, 11.13), .10, 8)], bam, (x, y, 5.02)) for x, y in ((11.2, -1.8), (16.6, 1.5), (12.8, 2.6), (15.4, -3.2))]
    for x, y, a, p in ((11.9, -2.4, 40, 'hoist'), (17.4, 1.9, 200, 'hoist'), (9.6, 1.6, -30, 'point'), (17.6, 4.8, 215, 'stand'), (8.0, -1.0, 10, 'stand'), (18.6, -6.0, 130, 'point')): man(p, x, y, 5.02, a, 'in', None, 0)
    BX, BY, BZ = 13.5, 0.0, 5.92; [add('anv', boxv(-.7, -.55, 0, .7, .55, .62), S0, (BX + q, BY, 5.28)) for q in (-3.4, 0, 3.4)]; [add('anv', boxv(-.9, -.75, 0, .9, .75, .3), S0, (BX + q, BY, 5.0)) for q in (-3.4, 0, 3.4)]
    HT0, HTD = 61.08, .36; hot2 = fire('hot_f', (.40, .035, .003), (1.0, .20, .015), (1.0, .50, .09), 1, 3.2); BAR = []
    for i in range(13):
        x = -5.33 + i * .82; h = abs(i - 6); o = add('bp', [boxv(0, -.19, 0, .80, .19, .27)], iron, (BX + x, BY, BZ)); q = add('bph', [boxv(0, -.195, -.005, .80, .195, .275)], hot2, (BX + x, BY, BZ)); BAR.append((o, q, x, HT0 + HTD * (h if h < 6 else 6) - .12, R.uniform(-.8, .8), 1 if i >= 6 else -1))
    for k, (t_, sd) in enumerate(((-.95, 1), (.25, -1), (1.45, 1))): CLK['h%d' % k] = (lambda k: lambda t: ((t - (HT0 + k * HTD)) / (3 * HTD) + .5) * 1.5)(k); man('hammer', BX + t_, BY + sd * 1.22, 5.02, -90 * sd, 'smith', 1.0, 0, 0, 'h%d' % k)
    man('push', BX - 6.6, BY, 5.02, 0, 'smith', 1.0, 1); man('boystand', BX + 3.0, BY + 2.6, 5.02, 235, 'smith', 1.0, 1)
    add('forge', [boxv(-1.6, -1.1, -.2, 1.6, -.8, .75), boxv(-1.6, .8, -.2, 1.6, 1.1, .75), boxv(-1.6, -1.1, -.2, -1.3, 1.1, .75), boxv(1.3, -1.1, -.2, 1.6, 1.1, .75)], mud, (9.6, 3.4, 5.1), .3); cv = [((R.uniform(-1.2, 1.2), R.uniform(-.75, .75), R.uniform(.45, .72)), R.uniform(.10, .19)) for _ in range(90)]; add('coalf', [boxv(a - s_, b - s_, c - s_, a + s_, b + s_, c + s_) for (a, b, c), s_ in cv], fire('ember_f', (.012, .004, .002), (.55, .085, .008), (1.0, .36, .05), .42, 3.4), (9.6, 3.4, 5.1), .3)
    FG = lamp((9.8, 3.2, 6.7), 420, (1, .42, .12), .5); BGL = lamp((BX, BY, 6.8), 150, (1, .40, .10), .3); HTL = lamp((BX + .3, BY - .3, 6.6), 0, (1, .7, .3), .1); TOPL = lamp((JX + 3, -2, 10.5), 120, (1, .72, .45), 1.2); lamp((20, -4, 9), 90, (.8, .85, 1), 1.5)
    BEAMS = []
    for k, (y, tb) in enumerate(((-5, 63.55), (5, 63.75))): BEAMS.append((add('bmL', [boxv(-6.5, -.32, 0, 6.5, .32, .55)] + [boxv(-6.5 + i * .82, -.34, -.02, -6.44 + i * .82, .34, .57) for i in range(16)], iron, (JX, y, 0)), 15.0, tb, 1.05)); BEAMS[-1][0]['h'] = (JX, 1.78 * y, 5.02)
    for i in range(5): BEAMS.append((add('bmX', [boxv(-.36, -6.3, 0, .36, 6.3, .5)] + [boxv(-.38, -6.3 + j * .82, -.02, .38, -6.24 + j * .82, .52) for j in range(16)], iron, (JX + (-4, 4, -2, 2, 0)[i], 0, 0)), 15.56, 64.0 + i * .22, .85 if i < 4 else .72)); BEAMS[-1][0]['h'] = (JX - 9.0 + .85 * (i % 2), 0, 5.02 + .52 * (i // 2))      # stacked by the wall from the first frame of the scene
    for o, *_r in BEAMS: o['f'] = tuple(o.location)
    RPS = [(rod('brp', rope, .035), b, s_) for b in BEAMS for s_ in (-4.4, 4.4)]
    for s_ in (-1, 1):
        for i in range(4): man('hoist', JX + s_ * (1.6 + i * 1.1), -7.6 * s_, 5.02, 90 * s_, 'hst', None, 1)
@upd('inside')
def _(t):
    cr = .10 * ss(58.9, 59.05, t) - .04 * ss(59.6, 59.7, t); [setattr(o, 'scale', (1 + 3.5 * cr, 1, 1 - .06 * cr)) for o in PRP]; pr = 63.3 < t; [(setattr(o, 'hide_render', t > 65.02), setattr(o, 'rotation_euler', ((-1 if o.location.y > 0 else 1) * 1.45 * ss(64.38 + .07 * j, 64.98 + .04 * j, t) ** 1.7, 0, 0))) for j, o in enumerate(PRP)]
    for o, q, x, tj, sc_, sd in BAR: u = eo(tj - .30, tj, t, 2); o.location = (BX + x + sd * 1.1 * (1 - u), BY + sc_ * (1 - u), BZ); o.rotation_euler.z = sc_ * .9 * (1 - u); a = abs(t - tj - .12); ht = 1 if x > -2.1 and x < 2.0 and t > 60.9 or (0 <= t - tj < .5) else 0; q.location, q.rotation_euler = o.location, o.rotation_euler; q.hide_render = not ht; o.hide_render = not q.hide_render
    h = (t - HT0) % HTD; k_ = math.exp(-h * 14) if HT0 <= t < 63.3 else 0; HTL.data.energy = 330 * k_; hot2.node_tree.nodes['Emission'].inputs[1].default_value = .24 + .20 * k_; BGL.data.energy = 150 * (1 - .5 * ss(63.2, 63.7, t)); FG.data.energy = 420 * (1 + .12 * math.sin(t * 13) + .08 * math.sin(t * 29))
    TOPL.data.energy = 120 + 620 * ss(63.2, 63.8, t)
    for o, zf, tb, du in BEAMS:
        u = cl((t - tb) / du); v = u * u * (3 - 2 * u); h_, f_ = o['h'], o['f']; w_ = ss(.12, .82, v); z = lerp(h_[2], zf, v); o.location.x, o.location.y = lerp(h_[0], f_[0], w_), lerp(h_[1], f_[1], w_); o.location.z = z + (.0 if u >= 1 else .02 * math.sin(t * 11)); o.rotation_euler.x = 0; o.rotation_euler.y = .03 * math.sin(t * 5) * (1 - v) if u > 0 else 0
    for r, (o, zf, tb, du), s_ in RPS: p = o.location; q = Vector((p.x + s_, p.y, p.z + .5)) if zf < 15.3 else Vector((p.x, p.y + s_, p.z + .5)); r.hide_render = t < tb - .25 or t > tb + du + .1; span(r, q, (q.x, q.y, 16.25))
for i in range(6): SHK.append((HT0 + HTD * i, .010))
k_ = 0
while HT0 + k_ * HTD < 63.3: t_ = HT0 + k_ * HTD; SPK.burst(t_, BX + (-.95, .25, 1.45)[k_ % 3] * .5, BY, 6.25, 130, 5.5, .012, .8, .55, 5.02, .06); EV.append((t_, 'hammer', 0)); k_ += 1
for t_, k in ((58.92, .05), (59.62, .04), (60.3, .03)): SHK.append((t_, k)); EV.append((t_, 'creak', 0))
for o, zf, tb, du in BEAMS: SHK.append((tb + du, .03)); EV.append((tb + du, 'beam', 0)); dust(tb + du, o.location.x, o.location.y * .8, 15.4, 2.2, .9, .4)
for i in range(26): t_ = 58.6 + i * .09; SAND.burst(t_, JX + R.uniform(-5, 5), R.uniform(-4, 4), 16.0, 60, .5, .022, .1, 1.6, 5.02, .35, 9.8)
[dust(58.95 + i * .3, JX + R.uniform(-4, 3), R.uniform(-3, 3), 13.6, 2.6, 1.6, .30, (.7, .58, .44), -1.6) for i in range(6)]

# ——— the crown stone on its ropes ———
A1, A2 = [(DX + 9.2 * math.cos(a), 9.2 * math.sin(a), 62.75) for a in (-.35, -3.45)]; APX = Vector((DX, 0, 73.4))
def kpos(t):
    if t < 67.95: k = ss(67.0, 67.95, t); return Vector((lerp(1.0, 0, k), lerp(-12.6, 0, k), lerp(-15.2, 2.3, ss(65.4, 67.15, t)))), 0
    y = pw(t, (68.0, 0), (68.35, 0), (68.62, -.42), (69.3, -.42), (70.7, -.42), (72.35, 0)); z = pw(t, (67.95, 2.3), (68.38, .42), (68.62, 1.15), (69.2, .62), (72.35, .55), (72.36, .55)); z = .55 * (1 - ei(72.36, 72.56, t)) if t > 72.36 else z
    return Vector((.05 * math.sin(t * 2.1) * (t < 72.3), y, z)), pw(t, (68.2, 0), (68.42, .085), (68.7, -.05), (69.3, .02), (72.3, 0))
CWM = {}
def rigging():
    z = 61.4; P, Q = [], []; r0, r1 = 7.6, 10.4
    for i in range(24):
        a = 2 * pi * i / 24; c, s_ = math.cos(a), math.sin(a); P += [cyl((DX + r1 * c, r1 * s_, z + 1.1), (DX + (r1 - .6) * c, (r1 - .6) * s_, 42), .08, 6), cyl((DX + r0 * c, r0 * s_, z), (DX + r1 * c, r1 * s_, z - .06), .06, 6)]; a2 = 2 * pi * (i + 1) / 24; P += [cyl((DX + r1 * c, r1 * s_, z + h), (DX + r1 * math.cos(a2), r1 * math.sin(a2), z + h), .045, 5) for h in ((1.05, .55, -4, -8, -12) if not (1 <= i <= 1) else (-4, -8, -12))]; a2 = 2 * pi * (i + .97) / 24; Q.append(([(DX + r * math.cos(b), r * math.sin(b), z + h) for h in (0, .08) for r, b in ((r0, a), (r1, a), (r1, a2), (r0, a2))], [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]))
    add('cw', P, bam); add('cw', Q, wood)
with grp('rig', (65.6, 74.43)):
    rigging(); SF = lambda x, y: surf(x, y); add('tri', [cyl((DX + 4.9 * math.cos(a), 4.9 * math.sin(a), SF(DX + 4.9 * math.cos(a), 4.9 * math.sin(a)) - .15), (DX - .12 * math.cos(a), -.12 * math.sin(a), 73.8), .14, 8) for a in (.873, 2.97)] + [cyl((DX, 2.5, 73.3), (DX + .2, -13.2, 74.2), .12, 8)], wood); KR = [rod('kr', rope, .05)] + [rod('kr', rope, .032) for _ in range(4)] + [rod('kr', rope, .045) for _ in range(2)]
with grp('crew', (65.6, 70.6)):
    for a0 in (-.35, -3.45): [man('hoist', DX + 9.2 * math.cos(a0 + d), 9.2 * math.sin(a0 + d), 61.5, math.degrees(a0 + d) + 180, 'kc', None, 1) for d in (-.02, .13, -.17, .28)]
    for a in (2.35, 3.5, 4.0, 4.35, 5.0, 5.35, 5.7): man(R.choice(('point', 'stand', 'mnam')), DX + 9 * math.cos(a), 9 * math.sin(a), 61.5, math.degrees(a) + 180, 'kc', None, 1)
@upd('rig')
def _(t):
    d, tl = kpos(t); c = Vector((DX, 0, 63.35)); KAL.hide_render = False; KAL.matrix_world = Matrix.Translation(d) @ Matrix.Translation(c) @ Matrix.Rotation(tl, 4, 'X') @ Matrix.Rotation((t - 65) * .25 * (1 - ss(67, 69, t)), 4, 'Z') @ Matrix.Translation(-c) @ HM[KI]; k = ss(67.0, 67.95, t); ap = Vector((DX + .2 * (1 - k), -12.6 * (1 - k), 73.6)); top = c + d + Vector((0, 0, 3.4)); off = t > 72.75
    span(KR[0], ap, top); [span(KR[1 + i], top, c + d + Vector((1.1 * math.cos(i * pi / 2 + .4), 1.1 * math.sin(i * pi / 2 + .4), 1.5))) for i in range(4)]; [span(KR[5 + i], ap, (A1, A2)[i]) for i in range(2)]; [setattr(r, 'hide_render', off) for r in KR]
for t_, k in ((68.38, .07), (72.56, .13)): SHK.append((t_, k)); dust(t_, DX, -1.6, 63.2, 2.2, 1.4, .5, (.6, .5, .42)); CHIP.burst(t_, DX, -1.0, 63.6, 90, 1.8, .03, .7, .9, 62.0, .8); EV.append((t_, 'crown', k))

# ——— Dharmapada ———
LP = Vector((DX + 1.75, -2.25)); BP0, BP1 = Vector((DX - 1.9, -5.0)), Vector((DX - .12, -2.58)); BE = Vector((DX + 9.4, 3.2))
CLK['bw'] = lambda t: 1.55 * (t - 68.9); CLK['bp'] = lambda t: (kpos(t)[0].y + .42) / .55 + .15 * (t - 70.5); CLK['br'] = lambda t: 1.75 * (t - 72.8)
with grp('boy', (65.6, 74.43)):
    BY_ = dict(s=man('boystand', 0, 0, 0, 60, 'boy', 1.0, 0, 0), w=man('boywalk', 0, 0, 0, 54, 'boy', 1.0, 0, 0, 'bw'), p=man('boypush', 0, 0, 0, 90, 'boy', 1.0, 0, 0, 'bp'), r=man('boyrun', 0, 0, 0, 28, 'boy', 1.0, 0, 0, 'br')); zl = SF(LP.x, LP.y); DB, DF = diya(LP.x, LP.y, zl - .02, 1.5); DLP = lamp((LP.x, LP.y - .05, zl + .30), 55, (1, .52, .17), .05)
@upd('boy')
def _(t):
    k = 's' if t < 68.95 else 'w' if t < 70.55 else 'p' if t < 72.8 else 'r'
    for q, o in BY_.items(): o.hide_render = q != k
    o = BY_[k]
    if k == 's': p = BP0
    elif k == 'w': p = BP0.lerp(BP1, cl((t - 68.95) / 1.6)); o.rotation_euler.z = math.radians(math.degrees(math.atan2(BP1.y - BP0.y, BP1.x - BP0.x)) + 90)
    elif k == 'p': p = BP1 + Vector((0, kpos(t)[0].y + .42))
    else:
        u = cl((t - 72.8) / 1.62); a, b = BP1 + Vector((0, .42)), Vector((DX + 2.4, -2.0)); p = a.lerp(b, u / .28) if u < .28 else b.lerp(BE, (u - .28) / .72); d = (b - a) if u < .22 else (BE - b); h0, h1 = math.atan2((b - a).y, (b - a).x), math.atan2((BE - b).y, (BE - b).x); o.rotation_euler.z = lerp(h0, h1, ss(.18, .36, u)) + pi / 2
    r = (Vector((p.x - DX, p.y))).length; z = SF(p.x, p.y) - .03 if r < 7.3 else 61.5; o.location = (p.x, p.y, z)
    if k == 'r' and t > 73.12: f = o.rotation_euler.z - pi / 2; q = Vector((p.x + .28 * math.cos(f) + .2 * math.sin(f), p.y + .28 * math.sin(f) - .2 * math.cos(f), z + .98 + .04 * math.sin(t * 19)))
    else: q = Vector((LP.x, LP.y, zl - .02))
    DB.location = q; DF.location = q + Vector((0, 0, .06)); DLP.location = q + Vector((0, -.05, .32)); DLP.data.energy = 55 * (1 + .10 * math.sin(t * 15) + .06 * math.sin(t * 33))
with grp('camp', (66.5, 74.43)):
    P = []
    for i in range(420): x, y = R.uniform(-75, 90), R.uniform(23, 41) if R.random() < .7 else -R.uniform(26, 90); P.append(ell_((x, y, then(x, y) + 1.0), .13))
    add('lmp', P, flm)

# ——— the lamp meets the sea; twelve hundred answer ———
WC = Vector((-9, 65)); TS = 74.98; RV = 21.0
with grp('sea12', (74.38, 76.955)):
    DB2, DF2 = diya(0, 0, 0, 2.2); L2 = lamp((0, 0, 0), 260, (1, .55, .2), .1); nr = 160; RG = []
    glt = mat_emit('ringl', (1, .58, .20), 2.2)
    gsm = D.materials.new('ringglow'); gsm.use_nodes = True; gN, gL = gsm.node_tree.nodes, gsm.node_tree.links; gN.clear(); gA = gN.new('ShaderNodeAttribute'); gA.attribute_name = 'g'; gE = gN.new('ShaderNodeEmission'); gE.inputs[0].default_value = (1, .42, .10, 1); gE.name = 'E'; gT = gN.new('ShaderNodeBsdfTransparent'); gM = gN.new('ShaderNodeMixShader'); gO = gN.new('ShaderNodeOutputMaterial'); gL.new(gA.outputs['Fac'], gM.inputs[0]); gL.new(gT.outputs[0], gM.inputs[1]); gL.new(gE.outputs[0], gM.inputs[2]); gL.new(gM.outputs[0], gO.inputs[0]); gsm.cycles.emission_sampling = 'NONE'      # light lying on the water, not a wall of it
    for i in range(5): V = [(0, 0, 0)] * (nr * 5); RG.append((add('ring', (V, [(k * 5 + j, ((k + 1) % nr) * 5 + j, ((k + 1) % nr) * 5 + j + 1, k * 5 + j + 1) for k in range(nr) for j in range(4)]), gsm), add('ringl', ([(0, 0, 0)] * (nr * 2), [(k * 2, ((k + 1) % nr) * 2, ((k + 1) % nr) * 2 + 1, k * 2 + 1) for k in range(nr)]), glt), i))
    for a_, b_, i_ in RG: at_ = a_.data.attributes.new('g', 'FLOAT', 'POINT'); at_.data.foreach_set('value', [(0, .16, .62, .16, 0)[j] * (1 - .16 * i_) for k in range(nr) for j in range(5)]); a_.visible_shadow = b_.visible_shadow = False
    ART = []; cnt = 0
    for row in range(17):
        for col in range(72):
            x = -66 + col * 1.62 + (.8 if row % 2 else 0) + R.uniform(-.25, .25); y = 41.4 - row * 1.25 + R.uniform(-.2, .2) + 2.0 * math.sin(x / 13)
            if math.hypot(x + 28, y - 23) < 6.5 and y < 27: continue
            if inland(x, y) < 1.5 or cnt >= 1200: continue
            dn = min(math.hypot(x - a, y - b) for a, b in ((-20, 45), (-27, 28), (-30, 19))); f = 90 + math.degrees(math.atan2(-(WC.x - x), WC.y - y)) + R.uniform(-9, 9); z = then(x, y); man(R.choice(('mnam',) * 9 + ('namaste',)), x, y, z, f, 'art', None, 1 if dn < 9 else 2); a = math.radians(f); fx, fy = x + .55 * math.cos(a), y + .55 * math.sin(a); d = math.hypot(fx - WC.x, fy - WC.y); q = inst(FLAME, 'af', (fx, fy, then(fx, fy) + .06), 0, 1.7); inst(BOWL, 'ab', (fx, fy, then(fx, fy)), 0, 1.3); ART.append((q, TS + .12 + d / 27 + R.uniform(0, .12))); cnt += 1
    print('artisans', cnt); AL = [(lamp((x, y, 1.1), 70), TS + .15 + math.hypot(x - WC.x, y - WC.y) / 27) for x, y in ((-48, 36), (-34, 32), (-24, 37), (-14, 33), (-4, 37), (8, 33), (20, 37), (-32, 25), (-18, 27), (-2, 27))]
@upd('sea12')
def _(t):
    z = SEA + .1 + 9.5 * (1 - ei(74.30, TS, t, 1.7)) if t < TS else SEA + .10 + .05 * math.sin((t - TS) * 9); DB2.location = (WC.x, WC.y, z); DF2.location = (WC.x, WC.y, z + .09); L2.location = (WC.x, WC.y, z + .7); L2.data.energy = 260 * (1 + 2.5 * math.exp(-abs(t - TS) * 6))
    for a, b, i in RG:
        r = RV * (t - TS) - i * 2.1; vis = r > .3; a.hide_render = b.hide_render = not vis
        if not vis: continue
        w = .16 + .016 * r; h = .01; c = []; l = []
        for k in range(nr):
            q = 2 * pi * k / nr; cs, sn = math.cos(q), math.sin(q); cut = inland(WC.x + r * cs, WC.y + r * sn) < 2
            for d, hh in ((-w * 3, 0), (-w * 1.4, .35), (0, 1), (w * 1.4, .35), (w * 3, 0)): c += [WC.x + (r + d) * cs, WC.y + (r + d) * sn, SEA + .09 + hh * h if cut else -9]
            for d in (-.022, .022): l += [WC.x + (r + d * (1 + r * .03)) * cs, WC.y + (r + d * (1 + r * .03)) * sn, SEA + .11 + h if cut else -9]
        a.data.vertices.foreach_set('co', c); a.data.update(); b.data.vertices.foreach_set('co', l); b.data.update()
    glt.node_tree.nodes['Emission'].inputs[1].default_value = 3.2 * math.exp(-max(0, t - TS) * .4); gsm.node_tree.nodes['E'].inputs[1].default_value = 1.5 * math.exp(-max(0, t - TS) * .4)
    for q, tl in ART: k = ss(tl, tl + .12, t); q.hide_render = k < .02
    for l, tl in AL: l.data.energy = 70 * ss(tl, tl + .2, t)
SAND2 = Bits('drops_f', 260, mt['water7']); SAND2.burst(TS, WC.x, WC.y, SEA + .15, 240, 4.2, .045, 2.2, .8, SEA, .08); UP.append(('sea12', lambda t: SAND2.run(t)))
fl2 = fire('bigflame', (.55, .05, .004), (1.0, .22, .02), (1.0, .58, .14), 1.35, 1.5, (1.6, 1.6, .5))
# the flame over the lens at 76.95 is painted by flame_wipe.py on clean frames; the 3D one read as cloth
with grp('flamewipe', (990, 991)      ): FW = kid(add('fw', lathe([(1e-3, -1), (.55, -.8), (.8, -.35), (.7, .25), (.35, .85), (1e-3, 1.4)], 20), fl2, smooth=True), CAM)
@upd('flamewipe')
def _(t): u = (t - 76.74) / .42; FW.location = (-1.25 + 2.5 * u, -.25, -.62); FW.rotation_euler = (0, 0, .15 * math.sin(t * 30)); FW.scale = (.95, .95, .95); fl2.node_tree.nodes['mv'].inputs['Location'].default_value = (0, 0, -t * 6)

# ——— two more things that cross the lens: the sand the wheel throws up, and the last iron beam ———
sw_ = fire('sandsheet', (.50, .235, .105), (.70, .36, .175), (.88, .49, .26), 1.0, 5.5, (1, 1, .55)); iw_ = fire('ironsheet', (.010, .007, .005), (.030, .019, .012), (.060, .036, .021), 1.0, 2.2, (.35, 3, 1))
with grp('sandwipe', (21.44, 22.16)):
    NR = random.Random(5); pr_ = []
    for i in range(23): a_ = pi * i / 22; pr_.append((max(1e-3, math.sin(a_) * (1.02 + .10 * math.sin(i * 2.3))), -math.cos(a_) * 1.25))
    SWP = kid(add('sw', lathe(pr_, 40), sw_, smooth=True), CAM)
    for v_ in SWP.data.vertices: v_.co *= 1 + .07 * math.sin(v_.co.x * 9 + v_.co.z * 5) + .05 * math.sin(v_.co.y * 13 - v_.co.z * 11)
@upd('sandwipe')
def _(t): u = (t - 21.44) / .72; SWP.location = (.12 * math.sin(t * 7), -2.05 + 4.1 * u, -.75 - .45); SWP.scale = (1, .95, .62); sw_.node_tree.nodes['mv'].inputs['Location'].default_value = (0, -t * 3, 0)
with grp('ironwipe', (65.34, 65.90)): IWP = kid(add('iw', [boxv(-1.4, -.78, -.2, 1.4, .78, .0)] + [boxv(-1.4 + i * .7, -.80, -.2, -1.36 + i * .7, .80, .02) for i in range(5)], iw_), CAM)
@upd('ironwipe')
def _(t): u = (t - 65.34) / .56; IWP.location = (0, 1.55 - 3.1 * u, -.62); IWP.rotation_euler = (.10, 0, -.13)

# ——— today: the sea has gone, the spire has fallen, the wheel still keeps the hour ———
with grp('today', (76.9, 80.7)):
    for i in range(64): x, y = DX + cl(R.gauss(0, 6), -9.2, 9.2), cl(R.gauss(0, 6), -9.2, 9.2); block(x, y, 11.32, R.uniform(0, 3), 'rub', R.uniform(.7, 1.3)); fly(O[-1] if 0 else CW.objects[-1], 60, .5, 79.45 + R.uniform(0, .3), (0, 0, 9))
    V, F_ = [], []
    for m in TF: pass
    for i in range(1700):
        m = R.choice(TF); x, y = R.uniform(-60, 60), -R.uniform(19.6, 74); s_ = R.uniform(.35, .7); a = R.uniform(0, 6); c, q = math.cos(a) * s_, math.sin(a) * s_; o0 = len(V); V += [(x + v.co.x * c - v.co.y * q, y + v.co.x * q + v.co.y * c, v.co.z * s_) for v in m.vertices]; F_ += [tuple(k + o0 for k in p.vertices) for p in m.polygons]
    GRS = mesh_obj('grs', V, F_, mt['grass7'], CW); GRS.location.z = .22
@upd('today')
def _(t): k = 1 - ss(79.6, 80.6, t); GRS.scale = (1, 1, max(.001, k)); GRS.hide_render = k < .01
SHK += [(80.0 + i * .24, .022) for i in range(8)]
CTAWIN = (83.2, 86.0)
