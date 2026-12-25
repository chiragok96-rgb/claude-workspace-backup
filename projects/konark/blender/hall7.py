# v7: the Jagamohana rebuilt from the measured outline of the owner's picture (pack page 2); v6 blend -> konark_v7a.blend
import bpy, math, sys, random
from mathutils import Vector, Matrix
sys.path.insert(0, '/home/user/konark')
from geo import *
import temple as TP
HERE = '/home/user/konark/'
bpy.ops.wm.open_mainfile(filepath=HERE + 'konark_v6.blend')
D = bpy.data; O = D.objects; CT = D.collections['temple']; CX = D.collections['extras']
MT = {k: D.materials[v] for k, v in dict(stone='khondalite', dark='khondalite_dark', carve='carved', lite='khondalite_lite', frieze='frieze').items()}
pi = math.pi; R = random.Random(7); JX, PH, DX = 14.0, 4.0, -20.5
src = open(HERE + 'detail_v6.py').read(); exec(src[src.index('# ——— module kit'):src.index('def drop(')])
def drop(p):
    for o in [o for o in O if o.name.startswith(p)]: D.objects.remove(o)
drop('jaga_'); drop('nata_'); drop('nnfig')

# ——— stone: the red-brown of the pack, with real block joints on every flat wall ———
def restone(m, tint, joints=True, tone=1.0):
    N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']
    for n in N:
        if n.type == 'MIX' and n.blend_type == 'MULTIPLY':
            for i in n.inputs:
                if i.type == 'RGBA' and not i.links and abs(i.default_value[0] - 1.04) < .01: i.default_value = (*tint, 1)
        if n.type == 'MAP_RANGE' and abs(n.inputs['From Max'].default_value - 62) < .1: n.inputs['To Max'].default_value = .72; n.inputs['From Max'].default_value = 75
    if joints:
        g = N.new('ShaderNodeNewGeometry'); s = N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'], s.inputs[0]); a = N.new('ShaderNodeMath'); L.new(s.outputs[0], a.inputs[0]); L.new(s.outputs[1], a.inputs[1])
        c = N.new('ShaderNodeCombineXYZ'); L.new(a.outputs[0], c.inputs[0]); L.new(s.outputs[2], c.inputs[1]); k = N.new('ShaderNodeTexBrick'); L.new(c.outputs[0], k.inputs['Vector']); k.offset = .37
        for q, v in (('Scale', 1), ('Brick Width', 1.15), ('Row Height', .38), ('Mortar Size', .012), ('Mortar Smooth', .3), ('Bias', 0), ('Color1', (1.12, 1.05, 1, 1)), ('Color2', (.74, .72, .70, 1)), ('Mortar', (.33, .30, .28, 1))): k.inputs[q].default_value = v
        x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = .8; p, q = [i for i in x.inputs if i.type == 'RGBA']
        L.new(b.inputs['Base Color'].links[0].from_socket, p); L.new(k.outputs[0], q); L.new([o for o in x.outputs if o.type == 'RGBA'][0], b.inputs['Base Color'])
def weather(m):
    N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']; g = N.new('ShaderNodeNewGeometry'); s = N.new('ShaderNodeMapping'); s.inputs['Scale'].default_value = (.55, .55, .16); L.new(g.outputs['Position'], s.inputs[0])
    n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1; n.inputs['Detail'].default_value = 7; n.inputs['Roughness'].default_value = .68; L.new(s.outputs[0], n.inputs['Vector'])
    z = N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Normal'], z.inputs[0]); a = N.new('ShaderNodeMath'); a.operation = 'MULTIPLY_ADD'; a.inputs[1].default_value = .16; L.new(z.outputs['Z'], a.inputs[0]); L.new(n.outputs['Fac'], a.inputs[2])
    r = N.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position = .40; e[0].color = (1.0, 1.0, 1.0, 1); e[1].position = .70; e[1].color = (.36, .33, .32, 1); q = e.new(.54); q.color = (.80, .77, .75, 1); L.new(a.outputs[0], r.inputs[0])
    x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; p, q = [i for i in x.inputs if i.type == 'RGBA']; L.new(b.inputs['Base Color'].links[0].from_socket, p); L.new(r.outputs[0], q); L.new([o for o in x.outputs if o.type == 'RGBA'][0], b.inputs['Base Color'])
RED = (1.12, .56, .36)
for k in ('stone', 'lite', 'carve', 'frieze'): restone(MT[k], RED)
restone(MT['dark'], (.92, .47, .32))
for k in MT: weather(MT[k])
green = mat_basic('chlorite', (.030, .029, .015), .7); hol = D.materials['hollow']

# ——— plan and course profiles ———
SG = [(0, .30, .115), (.30, .345, -.02), (.345, .60, .055), (.60, .645, -.02), (.645, 1.0, 0)]
def plan7(hw, k=1.0, d=0.0):
    """CCW plan; hw is the half width at the side rahas (the silhouette); d grows the outline evenly"""
    w = hw / (1 + .115 * k); side = []; segs = [(-b, -a, p) for a, b, p in reversed(SG)] + SG
    for a, b, p in segs: side += [(w * (1 + p * k) + d, a * w), (w * (1 + p * k) + d, b * w)]
    side[0] = (side[0][0], -w - d); side[-1] = (side[-1][0], w + d); pts = []
    for r in range(4):
        c, s = math.cos(r * pi / 2), math.sin(r * pi / 2); pts += [(x * c - y * s, x * s + y * c) for x, y in side]
    out = []
    for p in pts:
        if not out or math.dist(p, out[-1]) > 1e-5: out.append(p)
    return out if math.dist(out[0], out[-1]) > 1e-5 else out[:-1]
def course(name, hw, k, z, prof, mt='stone'):
    """prof: [(dz, offset)]; one stone course swept round the plan"""
    rings = [[(x + JX, y, z + dz) for x, y in plan7(hw, k, d)] for dz, d in prof]; n = min(len(r) for r in rings); assert all(len(r) == n for r in rings), name
    V, Fc = loft(rings); o = mesh_obj(name, V, Fc, MT[mt], CT); bevel(o, .02, 1); return o
K['knob'] = mod('knob', [lathe([(.10, 0), (.16, .05), (.12, .12), (.20, .22), (.17, .36), (.05, .46), (.07, .52), (.001, .62)], 12)])
K['ashp'] = mod('ashp', [sbox(-.5, 0, .5, 1, 1)], 'stone', .012, False)
def col7(h=1.0):      # slender ringed round column
    r = .5; P = [lathe([(r * 1.1, 0), (r * 1.1, .02), (r * .85, .03)] + sum([[(r * .85, a), (r * 1.15, a + .012), (r * 1.15, a + .022), (r * .85, a + .034)] for a in (.05, .10, .30, .34, .47, .51, .55, .72, .76, .90, .94)], []) + [(r * 1.2, .985), (r * 1.2, 1)], 14)]; return P
K['col'] = mod('col', col7())
def kumbha():       # the swelling cluster at the wall foot
    P = []; z = 0
    for h, f, d in ((.10, 1.0, .5), (.05, .86, .32), (.20, 1.02, .62), (.05, .84, .3), (.09, .98, .52), (.05, .82, .28), (.10, .92, .48)): P.append(cush(z, h, .5 * f, d) if h > .06 else sbox(-.5 * f, z, .5 * f, z + h, d * .8)); z += h
    P += [sbox(-.24, z, .24, 1, .3), off(rosette(.13), 0, .3, z + .17)]; return P
K['kumbha'] = mod('kumbha', kumbha())
def lotuspanel():   # a tall relief: a lotus stem rising from a pot (where the real wall has figures)
    P = [sbox(-.5, 0, -.42, 1, .16), sbox(.42, 0, .5, 1, .16), sbox(-.5, .95, .5, 1, .2), sbox(-.5, 0, .5, .04, .2)]
    P.append(off(lathe([(.08, 0), (.17, .03), (.2, .08), (.13, .13), (.09, .15), (.14, .17)], 16), 0, .05, .05))
    P.append(tube([(.0 + .06 * math.sin(i * .7), .08, .2 + .055 * i) for i in range(11)], .022))
    for s, z in ((1, .32), (-1, .42), (1, .54), (-1, .64)): P.append(ell((s * .17, .09, z), (.13, .05, .035), 9, 5, Matrix.Rotation(-s * .5, 3, 'Y')))
    P.append(off(rosette(.24, 10), 0, .05, .80)); return P
K['lotus'] = mod('lotus', lotuspanel())

# ——— the wall: W = silhouette width 32 m; wall .38 W, roof .46 W, bell .36 W ———
HW = 16.0; Z0 = PH
z = Z0
for i, (h, d, mt) in enumerate(((.34, .85, 'stone'), (.22, .55, 'carve'), (.26, .72, 'lite'), (.18, .42, 'stone'))):
    course('jagaW_pitha%d' % i, HW, 1, z, [(0, d), (h * .25, d + .05), (h * .8, d + .05), (h, d - .03)], mt); z += h
ZW = z; WH = 11.2                                            # body of the wall
nb = 12
for i in range(nb): course('jagaW_body%02d' % i, HW - .30, 1, ZW + WH * i / nb, [(0, 0), (WH / nb - .015, 0)], 'stone')
ZB = ZW + WH * .82                                           # baranda: five thin rolls under the eave
for i in range(5):
    h = WH * .18 / 5; d = -.12 + .15 * i; course('jagaW_bar%d' % i, HW, 1, ZB + i * h, [(0, d - .22), (h * .12, d), (h * .4, d + .06), (h * .62, d), (h * .7, d - .24), (h, d - .24)], 'lite')
ZE = ZW + WH
def onraha(e): return min(abs(e[0] - JX), abs(e[1])) < .3 and e[3] > 5
E = edges(plan7(HW - .30, 1), JX, 0, 1.2)
for e in E:
    if onraha(e): continue
    x, y, n, l = e; hw = l / 2; h = ZB - ZW; pw = .62 if l < 4.5 else .80
    for s in (-1, 1): a, b = at(e, s * (hw - pw / 2)); put('jagaW', 'ashp', a, b, ZW, n, pw, .36, h)            # broad plain ashlar piers
    if l > 4.5: put('jagaW', 'ashp', x, y, ZW, n, pw, .36, h); bays = [-(hw - pw / 2) / 2 - .0, (hw - pw / 2) / 2]; bw = hw - pw * 1.5
    else: bays = [0]; bw = l - 2 * pw
    for t in bays:
        a, b = at(e, t); f = h * .27
        put('jagaW', 'kumbha', a, b, ZW, n, bw * 1.10, 1.15, f)
        for s in (-1, 1):
            for q in (.42, .28): c, d_ = at(e, t + s * bw * q); put('jagaW', 'col', c, d_, ZW + f, n, .30, .30, h * .335, .10); put('jagaW', 'col', c, d_, ZW + f + h * .385, n, .30, .30, h * .345, .10)
        put('jagaW', 'lotus', a, b, ZW + f + .05, n, bw * .42, 1.0, h * .32); put('jagaW', 'lotus', a, b, ZW + f + h * .395, n, bw * .42, 1.0, h * .325)
        for q in range(3): put('jagaW', 'roll', a, b, ZW + f + h * (.335 + q * .018), n, bw * .78, .9 - .2 * (q != 1), h * .02)
    for s in (-1, 1): run('jagaW', 'vine', (*at(e, s * (hw - pw / 2)), n, pw), ZW + h * .02, .4, 1.2, 1.4, .28)
# the door bays: a plain masonry block, a corbelled pointed recess, a greenish frame, steps
def doorbay():
    P = []; b, H, Dp = 4.15, ZE - ZW - .55, 1.35; a0 = 2.35; zs, zt = H * .60, H * .93      # half width, height, depth, arch springing
    P += [boxv(-b, -.3, 0, -a0, Dp, zs), boxv(a0, -.3, 0, b, Dp, zs)]; n = 13
    for i in range(n):
        z0, z1 = zs + (zt - zs) * i / n, zs + (zt - zs) * (i + 1) / n; w = a0 * (1 - (i + 1) / n) ** .8
        P += [boxv(-b, -.3, z0, -w, Dp - .02 * (i % 2), z1 - .012), boxv(w, -.3, z0, b, Dp - .02 * (i % 2), z1 - .012)]
    P.append(boxv(-b, -.3, zt, b, Dp, H))
    for s in (-1, 1):
        for i in range(5): P.append(boxv(min(s * (a0 - .02), s * (b + .06 + .05 * i)), .2, zs - .95 + i * .20, max(s * (a0 - .02), s * (b + .06 + .05 * i)), Dp + .04 + .07 * i, zs - .80 + i * .20))    # rolled imposts
    P.append(boxv(-a0, -.3, 0, a0, .12, H * .9))                                  # back of the recess
    return P
K['door7'] = mod('door7', doorbay(), 'stone', .015, False)
GF = [boxv(s * w0 if s > 0 else -w0, .1, .5, s * (w0 - .3) if s > 0 else -w0 + .3, .62 - j * .13, 6.0 - j * .3) for j, w0 in enumerate((2.2, 1.9, 1.6)) for s in (-1, 1)] + [boxv(-2.2 + j * .3, .1, 5.7 - j * .3, 2.2 - j * .3, .62 - j * .13, 6.0 - j * .3) for j in range(3)]
GF = [([(min(q, 9), y, zz) for q, y, zz in p[0]], p[1]) for p in GF]
K['gframe'] = mod('gframe', GF, 'lite', .015, False); K['gframe'].materials[0] = green
K['dark7'] = mod('dark7', [boxv(-1.32, .1, .5, 1.32, .2, 5.12)], 'lite', 0, False); K['dark7'].materials[0] = hol
K['steps7'] = mod('steps7', [boxv(-2.9, -.2, 0, 2.9, .55 + .36 * (5 - j), .28 * (j + 1)) for j in range(6)], 'stone', .015, False)
for a in range(4):
    n = [(1, 0), (0, 1), (-1, 0), (0, -1)][a]; r = HW - .30
    for k in ('door7', 'gframe', 'dark7'): put('jagaW', k, JX + n[0] * r, n[1] * r, ZW, n)
    put('jagaW', 'steps7', JX + n[0] * (r + 1.2), n[1] * (r + 1.2), Z0 - .0 if a else Z0, n)
    e = (JX + n[0] * (r + 1.35), n[1] * (r + 1.35), n, 8.3); run('jagaW', 'vine', e, ZE - 1.35, .8, 1.2, 1.6)

# ——— the roof: thin rolled pidhas, studded with finials, three tiers divided by two carved terraces ———
z = ZE; rid = 0
def tier(t, n, hw0, hw1, H, km):
    global z, rid
    h = H / n
    for i in range(n):
        u = i / max(1, n - 1); hw = hw0 + (hw1 - hw0) * u; r = min(.5, h * .5)
        o = course('jagaR_%02d_c' % rid, hw, km, z, [(0, -.60), (h * .03, -.12), (h * .14, .03), (h * .34, .10), (h * .54, .06), (h * .68, -.06), (h * .74, -.42), (h, -.46)], 'stone')
        for e in edges(plan7(hw, km), JX, 0, .9):
            c = max(1, round(e[3] / 1.25)); s = e[3] / c
            for j in range(c + 1):
                q = -e[3] / 2 + j * s; q = max(-e[3] / 2 + .15, min(e[3] / 2 - .15, q)); a, b = at(e, q); put('jagaR_%02d' % rid, 'knob', a, b, z + h * .50, e[2], .62, .62, h * .85, -.30)
        for a in range(4):                                    # the stacked small roof over each door bay
            nn = [(1, 0), (0, 1), (-1, 0), (0, -1)][a]; w = hw * .30 * (1 - .62 * u ** 1.3) * 2; q = hw + .28 - .30 * u
            put('jagaR_%02d' % rid, 'roll', JX + nn[0] * q, nn[1] * q, z + h * .02, nn, w * .68, 1.25, h * .80)
            put('jagaR_%02d' % rid, 'knob', JX + nn[0] * (q + .1), nn[1] * (q + .1), z + h * .9, nn, .8, .8, h * .95)
        z += h; rid += 1
def terrace(hw, H, km):
    global z, rid
    course('jagaR_%02d_c' % rid, hw, km, z, [(0, 0), (H, 0)], 'stone'); course('jagaR_%02d_t' % rid, hw, km, z + H * .86, [(0, .0), (H * .02, .22), (H * .10, .24), (H * .13, .05)], 'lite')
    for e in edges(plan7(hw, km), JX, 0, .9):
        c = max(1, round(e[3] / 1.7)); s = e[3] / c
        for j in range(c + 1): a, b = at(e, -e[3] / 2 + max(.2, min(e[3] - .2, j * s))); put('jagaR_%02d' % rid, 'col', a, b, z, e[2], .34, .34, H * .88, .08)
        for j in range(c): a, b = at(e, -e[3] / 2 + (j + .5) * s); put('jagaR_%02d' % rid, 'lotus', a, b, z + .04, e[2], min(.95, s * .5), 1.3, H * .80); put('jagaR_%02d' % rid, 'knob', a, b, z, e[2], 1.5, 1.3, H * .8, .55)
    z += H; rid += 1
tier(0, 7, 16.55, 13.5, 4.75, .85); terrace(11.6, 2.0, .8)
tier(1, 6, 12.3, 9.5, 3.15, .8); terrace(8.2, 1.45, .7)
tier(2, 5, 8.9, 6.75, 2.35, .7)
ZC = z
# ——— the crown: short neck with stubby pillars, the great ribbed bell, a second bell, the amalaka (then a stone kalasha) ———
def crown(name, prof, ribs=0, dep=.05, seg=360, mt='stone', z=0):
    rib = (lambda th, zz: 1 - dep * (1 - abs(math.sin(ribs * th / 2)) ** .55)) if ribs else None
    V, Fc = lathe(prof, seg, rib); o = mesh_obj('jagaC_' + name, [(x + JX, y, zz + z) for x, y, zz in V], Fc, MT[mt], CT, smooth=True); o.data.set_sharp_from_angle(angle=math.radians(50)); return o
crown('neck', [(4.9, -.6), (4.9, .9)], z=ZC)
for i in range(36): a = 2 * pi * i / 36; put('jagaC', 'col', JX + 5.0 * math.cos(a), 5.0 * math.sin(a), ZC - .1, (math.cos(a), math.sin(a)), .42, .42, 1.0)
crown('bell1', [(5.45, 0), (5.85, .12), (5.95, .5), (5.75, 1.0), (5.2, 1.45), (4.6, 1.75), (4.35, 1.85)], 64, .055, z=ZC + .85)
crown('bell2', [(4.25, 0), (4.4, .1), (4.35, .35), (4.0, .75), (3.6, 1.1), (3.2, 1.35), (2.9, 1.45)], 56, .05, z=ZC + 2.62)
for r_, zz in ((5.98, 1.36), (4.42, 2.86)):
    n = int(2 * pi * r_ / .34)
    for i in range(n): a = 2 * pi * i / n; put('jagaC', 'ros', JX + r_ * math.cos(a), r_ * math.sin(a), ZC + zz, (math.cos(a), math.sin(a)), .12, .6, .12)
crown('amla', [(2.7, 0), (3.1, .08), (3.4, .35), (3.5, .7), (3.42, 1.05), (3.1, 1.4), (2.5, 1.62), (1.4, 1.75), (.6, 1.8)], 44, .10, z=ZC + 4.0)
crown('kal', [(.7, 0), (1.0, .1), (.6, .28), (.8, .4), (1.15, .75), (1.1, 1.05), (.7, 1.3), (.55, 1.4), (.85, 1.52), (.3, 1.7), (.4, 1.82), (.02, 2.35)], 16, .05, 128, 'lite', z=ZC + 5.7)
print('HALL wall top %.2f roof top %.2f crown %.2f' % (ZE, ZC, ZC + 8.05), 'objects', len(O))

# ——— the tower cap: narrower than the shoulder, as in the pack (pages 1 and 4) ———
for o in list(O):
    if o.name.startswith(('v_amalaka', 'v_khapuri')):
        if o.name.startswith(('v_amalaka_d', 'v_khapuri_d')): o.location.x = DX + (o.location.x - DX) * .80; o.location.y *= .80; continue
        for v in o.data.vertices: v.co.x = DX + (v.co.x - DX) * .80; v.co.y *= .80
bpy.context.view_layer.update(); bpy.ops.wm.save_as_mainfile(filepath=HERE + 'konark_v7a.blend')
