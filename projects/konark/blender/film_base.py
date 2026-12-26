# film base: konark_v7.blend -> film_base.blend (+ film_people.npz). Richer hall wall, varied warm stone, courses split into real blocks,
# true doorways, new people. Run once; film.py then builds the sets and drives every frame from the clock.
import bpy, math, sys, os, ast, random, bmesh, glob
import numpy as np
from mathutils import Vector, Matrix
HERE = '/home/user/konark/'; sys.path.insert(0, HERE); from geo import *; import temple as TP
bpy.ops.wm.open_mainfile(filepath=HERE + 'konark_v7.blend'); D = bpy.data; O = D.objects; sc = bpy.context.scene; pi = math.pi; R = random.Random(21); CT = D.collections['temple']; CX = D.collections['extras']; JX, PH, DX = 14.0, 4.0, -20.5
MT = {k: D.materials[v] for k, v in dict(stone='khondalite', dark='khondalite_dark', carve='carved', lite='khondalite_lite', frieze='frieze').items()}
for o in list(O):
    if o.name.startswith(('P_', 'B_', 'land', 'found_', 'torch', 'spark', 'boat', 'lotus_med')): O.remove(o)
loose = [o for o in O if o.name.startswith('Y_loose')]; R.shuffle(loose); [O.remove(o) for o in loose[:len(loose) * 45 // 100]]
for m in list(D.meshes):
    if m.name.startswith('fig_'): D.meshes.remove(m)

# ——— stone colour: lighter, warmer, every block its own shade ———
for k, m in MT.items():
    N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']
    for n in N:
        if n.type == 'MIX' and n.blend_type == 'MULTIPLY':
            for i in n.inputs:
                if i.type == 'RGBA' and not i.links:
                    c = i.default_value
                    if abs(c[0] - 1.12) < .01: i.default_value = (1.42, .86, .56, 1)
                    elif abs(c[0] - .92) < .01 and abs(c[1] - .47) < .01: i.default_value = (1.10, .66, .46, 1)
    src = b.inputs['Base Color'].links[0].from_socket; oi = N.new('ShaderNodeObjectInfo'); g = N.new('ShaderNodeNewGeometry')
    vo = N.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = .62; vo.feature = 'F1'; L.new(g.outputs['Position'], vo.inputs['Vector'])      # patches of ochre, rose and grey stone
    pal = N.new('ShaderNodeValToRGB'); e = pal.color_ramp.elements; pal.color_ramp.interpolation = 'LINEAR'; e[0].color = (.80, .74, .72, 1); e[1].color = (1.12, .98, .84, 1)
    for p, c in ((.25, (1.10, .92, .86)), (.5, (1.0, 1.0, .98)), (.75, (1.22, 1.08, .82))): q = e.new(p); q.color = (*c, 1)
    sx = N.new('ShaderNodeSeparateColor'); L.new(vo.outputs['Color'], sx.inputs[0]); av = N.new('ShaderNodeMath'); av.operation = 'ADD'; L.new(sx.outputs[0], av.inputs[0]); L.new(oi.outputs['Random'], av.inputs[1]); hf = N.new('ShaderNodeMath'); hf.operation = 'MULTIPLY'; hf.inputs[1].default_value = .5; L.new(av.outputs[0], hf.inputs[0]); L.new(hf.outputs[0], pal.inputs[0])
    x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = .85; p, q = [i for i in x.inputs if i.type == 'RGBA']; L.new(src, p); L.new(pal.outputs[0], q); out = [o for o in x.outputs if o.type == 'RGBA'][0]
    # the sand model: objects whose colour alpha flag is set turn from stone to sand with the value node 'sandmix'
    v = N.new('ShaderNodeValue'); v.name = 'sandmix'; v.outputs[0].default_value = 0; s = N.new('ShaderNodeSeparateColor'); L.new(oi.outputs['Color'], s.inputs[0]); mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; iv = N.new('ShaderNodeMath'); iv.operation = 'SUBTRACT'; iv.inputs[0].default_value = 1; L.new(s.outputs[2], iv.inputs[1]); L.new(iv.outputs[0], mu.inputs[0]); L.new(v.outputs[0], mu.inputs[1])
    y = N.new('ShaderNodeMix'); y.data_type = 'RGBA'; p, q = [i for i in y.inputs if i.type == 'RGBA']; L.new(mu.outputs[0], y.inputs[0]); L.new(out, p); q.default_value = (.52, .36, .20, 1); L.new([o for o in y.outputs if o.type == 'RGBA'][0], b.inputs['Base Color'])

# ——— the hall wall: piers become stacked mouldings, deep niches with scalloped arches, medallions ———
src = open(HERE + 'detail_v6.py').read(); exec(src[src.index('# ——— module kit'):src.index('def drop(')])
t7 = ast.parse(open(HERE + 'hall7.py').read()); exec(compile(ast.Module([n for n in t7.body if (isinstance(n, ast.FunctionDef) and n.name in ('plan7', 'kumbha')) or (isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') == 'SG')], []), 'h7', 'exec'))
HW = 16.0; ZW, WH = 5.0, 11.2; ZB = ZW + WH * .82
def pierstack():       # a pier cut into thin stacked courses, waisted in the middle (unit w 1, h 1)
    P = []; z = 0; hs = [.05, .02, .07, .02, .05, .02, .035, .02]
    for i, h in enumerate(hs): f = (1.0, .84)[i % 2]; P.append(sbox(-.5 * f, z, .5 * f, z + h, (1.0, .55)[i % 2])); z += h
    n = 13
    for i in range(n): h = (.80 - z) / n; f = 1.0 if i % 3 else 1.06; P.append(sbox(-.5 * f, z, .5 * f, z + h * .74, .62 + .30 * (i % 3 == 0))); P.append(sbox(-.42, z + h * .74, .42, z + h, .42)); z += h
    for i in range(6): h = .2 / 6; f = .90 + .05 * i; P.append(sbox(-.5 * f, z, .5 * f, z + h * .72, .55 + .13 * i)); P.append(sbox(-.40, z + h * .72, .40, z + h, .4)); z += h
    return P
def niche():           # a deep niche: jambs, a five-lobed arch, a small tiered roof over it
    P = [sbox(-.5, 0, -.36, .70, .9), sbox(.36, 0, .5, .70, .9), sbox(-.56, -.03, .56, .03, 1.15)]
    for i in range(9):
        a0, a1 = pi * i / 9, pi * (i + 1) / 9; r = .36 - .045 * abs(math.sin(2.5 * (a0 + a1))); x = [math.cos(a) * r for a in (a0, a1)]; zt = .70 + min(math.sin(a0), math.sin(a1)) * .17 + .02; P.append(sbox(min(x) - .004, zt, max(x) + .004, .90, .8))
    P += [sbox(-.5, .70, -.33, .90, .8), sbox(.33, .70, .5, .90, .8)]
    for i in range(4): f = 1.16 - .22 * i; P.append(sbox(-.5 * f, .90 + .05 * i, .5 * f, .90 + .05 * i + .036, 1.25 - .22 * i))
    P.append(sbox(-.36, .0, .36, .90, .06)); return P
K['pierstack'] = mod('pierstack', pierstack(), 'stone', .006, False); K['niche'] = mod('niche', niche(), 'lite', .006, False)
def onraha(e): return min(abs(e[0] - JX), abs(e[1])) < .3 and e[3] > 5
n0 = len(O)
for e in edges(plan7(HW - .30, 1), JX, 0, 1.2):
    if onraha(e): continue
    x, y, n, l = e; hw = l / 2; h = ZB - ZW; pw = .62 if l < 4.5 else .80; T_ = [s * (hw - pw / 2) for s in (-1, 1)] + ([0] if l > 4.5 else [])
    for t in T_: a, b = at(e, t); put('jagaW', 'pierstack', a, b, ZW, n, pw * 1.10, .62, h); put('jagaW', 'ros', a, b, ZW + h * .46, n, pw * .46, 1.6, pw * .46, .30)
    bays = [-(hw - pw / 2) / 2, (hw - pw / 2) / 2] if l > 4.5 else [0]; bw = hw - pw * 1.5 if l > 4.5 else l - 2 * pw
    for t in bays:
        a, b = at(e, t); f = h * .27
        for z0, hh in ((ZW + f, h * .335), (ZW + f + h * .385, h * .345)): put('jagaW', 'niche', a, b, z0, n, bw * .60, .62, hh * 1.02); put('jagaW', 'ros', a, b, z0 + hh * .42, n, bw * .17, 1.5, bw * .17, .08)
        for s in (-1, 1): c, d_ = at(e, t + s * bw * .52); put('jagaW', 'pierstack', c, d_, ZW, n, bw * .16, .50, h)
        put('jagaW', 'roll', a, b, ZW + h * .965, n, bw * 1.1, 1.3, h * .035)
print('wall pieces added', len(O) - n0)
kal = O['v_kalasha']; kal.data.name = 'kalasha'
bpy.context.view_layer.update()

# ——— real doorways: tunnels through the east and south walls ———
for o in [o for o in O if o.name.startswith('jagaW')]:
    if o.data.name.startswith(('m_dark7',)): O.remove(o); continue
def cut(o, boxes):
    c = mesh_obj('cutter', *merge(boxes)); md = o.modifiers.new('cut', 'BOOLEAN'); md.object = c; md.solver = 'EXACT'; md.operation = 'DIFFERENCE'; bpy.context.view_layer.update(); me = D.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data = me; O.remove(c)
TUN = [boxv(JX + 8, -1.32, ZW + .5, JX + 20, 1.32, ZW + 5.15), boxv(JX - 1.32, -20, ZW + .5, JX + 1.32, -8, ZW + 5.15)]
for i in range(6): cut(O['jagaW_body%02d' % i], TUN)
dk = [o for o in O if o.name.startswith('jagaW') and o.data.name.startswith('m_door7')]
for o in dk:
    p = o.matrix_world.translation
    if p.x > JX + 8 or p.y < -8: M_ = o.matrix_world.copy(); me = o.data.copy(); o.data = me; o.matrix_world = Matrix(); me.transform(M_); cut(o, TUN); print('door cut', o.name, len(o.data.polygons))

# ——— every course ring becomes blocks: eight sectors that can land one after another ———
RING = [o for o in O if 'z0' in o and (o.name.startswith(('v_pitha', 'v_bada', 'v_gandi', 'jagaW_pitha', 'jagaW_body', 'jagaW_bar')) or (o.name.startswith('jagaR') and o.name.endswith(('_c', '_t'))))]
dg = bpy.context.evaluated_depsgraph_get(); ns = 0
for o in RING:
    me = D.meshes.new_from_object(o.evaluated_get(dg)); me.transform(o.matrix_world); cx = DX if o.name.startswith('v_') else JX; col = o.users_collection[0]; sm_ = any(p.use_smooth for p in me.polygons)
    for k in range(8):
        bm = bmesh.new(); bm.from_mesh(me)
        for a, sg in ((k * pi / 4 + pi / 8 + .02, 1), ((k + 1) * pi / 4 + pi / 8 + .02, -1)):
            nn = Vector((-math.sin(a), math.cos(a), 0)) * sg; r = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(cx, 0, 0), plane_no=nn, clear_inner=True); ed = [g for g in r['geom_cut'] if isinstance(g, bmesh.types.BMEdge)]
            if ed: bmesh.ops.holes_fill(bm, edges=ed, sides=0)
        if len(bm.faces) < 2: bm.free(); continue
        m2 = D.meshes.new(o.name + '_s%d' % k); bm.to_mesh(m2); bm.free(); [m2.materials.append(m) for m in me.materials if m.name not in m2.materials]
        q = O.new(o.name + '_s%d' % k, m2); col.objects.link(q); ns += 1
    D.meshes.remove(me); O.remove(o)
print('blocks', ns); bpy.context.view_layer.update()
for o in O:
    if o.type == 'MESH' and o.users_collection and o.users_collection[0].name in ('temple',) and not o.name.startswith('cutter'):
        c = [o.matrix_world @ Vector(q) for q in o.bound_box]; o['z0'], o['z1'] = min(p.z for p in c), max(p.z for p in c); m = sum(c, Vector()) / 8; o['cx'], o['cy'] = m.x, m.y; o['sz'] = max((max(p[i] for p in c) - min(p[i] for p in c)) for i in range(3))

# ——— people: one mesh per action and level, shared cloth and skin ———
sys.argv = ['x', 'none']; tp = ast.parse(open(HERE + 'people8.py').read()); BD = {}
s8 = open(HERE + 'people8.py').read(); import re
for a in [os.path.basename(f)[:-6] for f in sorted(glob.glob(HERE + 'people8/*.blend'))]: BD[a] = re.search(r"'%s':.*?body='(\w+)'" % a, s8, re.S).group(1)
cache = {}; pack = {}; NEED0 = ('point', 'stand', 'drawwalk', 'boystand', 'boypoint', 'boypush', 'boyrun', 'boyleap', 'boylamp', 'boywalk', 'hammer', 'pulla', 'pullb', 'chiselup', 'chisel', 'namaste')
def base(n): return re.sub(r'\.\d+$', '', n)
for a, bd in BD.items():
    lods = (0, 1, 2) if a in NEED0 else (1, 2)
    with D.libraries.load(HERE + 'people8/%s.blend' % a) as (s, d): d.meshes = ['A_%s_%d' % (a, l) for l in lods]
    z = np.load(HERE + 'people8/%s.npz' % a)
    for l in lods:
        me = D.meshes['A_%s_%d' % (a, l)]; me.use_fake_user = True; pack['%s_d%d' % (a, l)] = z['d%d' % l]; pack['%s_m%d' % (a, l)] = z['m%d' % l]
        for i, m in enumerate(me.materials):
            k = (base(m.name), bd if ('Human' in m.name or 'body' in m.name.lower() or base(m.name) in ('kurta', 'dhoti', 'hairm') or 'short' in m.name or 'long' in m.name or 'eye' in m.name) else {'w': 'w', 'boy': 'boy'}.get(bd, 'm'))
            if k in cache: me.materials[i] = cache[k]
            else: cache[k] = m
    pack[a + '_meta'] = np.array([z['K'], z['T'], z['stride']], 'f')
np.savez_compressed(HERE + 'film_people.npz', **pack)
for m in list(D.materials):
    if m.users == 0 or (m.name not in [c.name for c in cache.values()] and m.name.split('.')[0] in {k[0] for k in cache} and m.users == 0): D.materials.remove(m)
for im in list(D.images):
    if im.users == 0: D.images.remove(im)
D.orphans_purge(do_recursive=True) if 0 else None
print('images', [(i.name, i.size[0]) for i in D.images][:60], 'mats', len(D.materials))
for m in D.materials: m.use_fake_user = True
for m in D.meshes:
    if m.name.startswith(('boat_', 'tuft', 'palm', 'blk')): m.use_fake_user = True
bpy.context.view_layer.update(); bpy.ops.wm.save_as_mainfile(filepath=HERE + 'film_base.blend', compress=True); print('BASE objects', len(O)); os.system('ls -la %sfilm_base.blend %sfilm_people.npz' % (HERE, HERE))
