# v8 people: Odia dress (pleated white dhoti with a red border, plain kurta, checked gamuchha), and every action baked as a looping
# "flipbook": one mesh + K vertex-delta samples of a real rig + cloth simulation.  people8.py <action,...|all> -> people8/<action>.blend + .npz
import bpy, sys, os, math, addon_utils, random
import numpy as np
from mathutils import Vector, Matrix
from mathutils.kdtree import KDTree
HERE = '/home/user/konark/'; OUT = HERE + 'people8/'; sys.path.insert(0, HERE); sys.path.insert(0, '/root/.claude/skills/blender-walk-example/scripts')
from doc_pose import aim, rot_world
from geo import lathe, boxv
X, Y, Z = Vector((1, 0, 0)), Vector((0, 1, 0)), Vector((0, 0, 1)); pi = math.pi; rad = math.radians
def D3(s, o, f, u): return Vector((s * o, -f, u)).normalized()
def mixv(a, b, t): return tuple(x + (y - x) * t for x, y in zip(a, b))
def per(xs, ys, p): return float(np.interp(p % 1, xs, ys))
def leg(th, kn, o=.07, foot=0): return ((o, math.sin(rad(th)), -math.cos(rad(th))), (o * .4, math.sin(rad(th - kn)), -math.cos(rad(th - kn))), foot)
def gait(p, A=21, B=18, K=56, st=6, crouch=0):
    """stance 0-.6, swing .6-1 -> thigh, knee, foot pitch"""
    th = per((0, .3, .6, .78, .92, 1), (A, 1, -B, 6, A + 2, A), p); kn = per((0, .12, .32, .48, .62, .74, .9, 1), (st, st + 9, st, st + 3, K * .62, K, K * .3, st), p); ft = per((0, .1, .42, .62, .74, .9, 1), (14, 0, 0, -38, -14, 8, 14), p); return leg(th + crouch, kn + 2 * crouch, .06, ft)
def arm(a, b, o=.34, i=.16): return ((o, math.sin(rad(a)), -math.cos(rad(a))), (i, math.sin(rad(a + b)), -math.cos(rad(a + b))))
def bump(s, a, b): u = (s - a) / (b - a); return .5 - .5 * math.cos(2 * pi * u) if 0 < u < 1 else 0
def strike(s):    # 0 = raised, 1 = struck: slow lift, fast blow, tiny rebound
    return per((0, .10, .40, .50, .56, .64, 1), (0, 0, 0, 1, .86, .96, 0), s)
W = lambda s: math.sin(2 * pi * s)
stand = [leg(3, 3, .10), leg(-2, 5, .10)]
def q(arms, legs, lean=0, head=0, tw=0, side=0): return dict(arms=arms, legs=legs, lean=lean, head=head, tw=tw, side=side)
ACT = {   # name: (K samples, seconds per loop, function, options)
 'walk':   (16, 1.12, lambda s: q([arm(-20 * W(s + .25), 20), arm(20 * W(s + .25), 20)], [gait(s), gait(s + .5)], 2, -2, 5 * W(s + .25)), dict(body='a', shoulder=1)),
 'carry':  (16, 1.16, lambda s: q([((.75, .25, .55), (-.45, .10, 1))] * 2, [gait(s, 19, 16, 50), gait(s + .5, 19, 16, 50)], 1, 0, 2 * W(s + .25)), dict(body='b', prop='block')),
 'pulla':  (16, 1.7, lambda s: q([((.10, .62, -.78 + .06 * W(2 * s)), (-.55, .62, .22)), ((.22, .30, -.92 + .06 * W(2 * s)), (-.12, .62, .62))], [gait(s, 34, 26, 58, 10, 5), gait(s + .5, 34, 26, 58, 10, 5)], 30 + 4 * W(2 * s), -20, 4 * W(s)), dict(body='b')),
 'pullb':  (16, 1.7, lambda s: q([((.22, -.42 + .08 * W(2 * s), -.9), (.02, -.55, -.8)), ((.18, .55, -.75), (-.35, .30, -.55))], [gait(s, 30, 28, 60, 12, 6), gait(s + .5, 30, 28, 60, 12, 6)], 34 + 3 * W(2 * s), -26, 7 * W(s)), dict(body='c')),
 'pullc':  (16, 1.7, lambda s: q([((.10, .75, -.55 - .1 * W(2 * s)), (-.10, 1, .02)), ((.10, .55, -.75 - .1 * W(2 * s)), (-.15, 1, .06))], [gait(-s, 30, 12, 46, 16, 6), gait(-s + .5, 30, 12, 46, 16, 6)], -17 + 4 * W(2 * s), 4, 0), dict(body='a')),
 'hoist':  (16, 1.6, lambda s: q([(mixv((.12, .95, .45), (.22, .10, -1), .5 - .5 * math.cos(2 * pi * s)), mixv((-.05, .8, .85), (-.15, 1, .10), .5 - .5 * math.cos(2 * pi * s))), (mixv((.12, .95, .15), (.25, -.10, -1), .5 - .5 * math.cos(2 * pi * s)), mixv((-.05, .9, .6), (-.15, 1, .0), .5 - .5 * math.cos(2 * pi * s)))], [leg(26 + 8 * W(s - .25), 20 + 14 * bump(s, 0, 1), .16), leg(-16, 14, .16)], -14 * W(s - .25) , -10), dict(body='c')),
 'push':   (16, 1.7, lambda s: q([((.15, 1, -.10), (.0, 1, .12)), ((.15, 1, -.20), (.0, 1, .05))], [gait(s, 34, 24, 56, 10, 6), gait(s + .5, 34, 24, 56, 10, 6)], 33 + 3 * W(2 * s), -24, 4 * W(s)), dict(body='a')),
 'chisel': (12, .80, lambda s: q([((.25, .80, -.62), (-.35, 1, .10)), ((.62, .35, -.30), mixv((-.25, .45, 1), (-.25, 1, .22), strike(s)))], [((.55, 1, .02), (-.80, -.10, -.62), None), ((.55, 1, .02), (-.80, -.16, -.62), None)], 13 + 2 * strike(s), 18), dict(body='b', prop='chisel', sit=1)),
 'chiselup': (12, .74, lambda s: q([((.22, .85, .10), (-.22, 1, .32)), (mixv((.70, .20, .15), (.45, .60, .05), strike(s)), mixv((-.15, .55, 1), (-.20, 1, .28), strike(s)))], [leg(8, 6, .12), leg(-7, 7, .12)], 3 + 3 * strike(s), -8), dict(body='a', prop='chisel')),
 'hammer': (16, 1.5, lambda s: q([(mixv((-.12, .50, .95), (-.25, .95, -.36), strike(s)), mixv((-.75, -.25, 1), (-.60, 1, -.24), strike(s))), (mixv((-.08, .42, .95), (-.22, .85, -.52), strike(s)), mixv((-.75, -.35, 1), (-.60, 1, -.30), strike(s)))], [leg(20 + 6 * strike(s), 16 + 12 * strike(s), .20), leg(-14, 12 + 6 * strike(s), .20)], -9 + 34 * strike(s), 6 + 6 * strike(s)), dict(body='c', prop='sledge')),
 'stand':  (8, 4.2, lambda s: q([((.25, .05, -1), (.10, .30 + .05 * W(s), -1)), ((.45, -.12, -1), (-.75, .45, -.42))], stand, 1 + 1.2 * W(s), -8 + 4 * W(s), 3 * W(s + .2)), dict(body='d', shoulder=1)),
 'point':  (8, 3.6, lambda s: q([((.35, -.05, -1), (-.55, .55, -.35)), ((.55, 1, .30 + .10 * W(s)), (.35, 1, .42 + .12 * W(s)))], [leg(7, 5, .12), leg(-5, 5, .12)], 3 + 1.5 * W(s), -14, 4 * W(s)), dict(body='d', shoulder=1)),
 'namaste': (8, 4.0, lambda s: q([((.30, .32, -1), (-.62, .55, .72))] * 2, [leg(2, 2, .08), leg(0, 2, .08)], 4 + 3 * W(s), 8 + 3 * W(s)), dict(body='w')),
 'wwalk':  (16, 1.16, lambda s: q([((.30, .32, -1), (-.62, .55, .72))] * 2, [gait(s, 16, 14, 40), gait(s + .5, 16, 14, 40)], 3, 4, 2 * W(s + .25)), dict(body='w')),
 'mnam':   (8, 4.0, lambda s: q([((.30, .32, -1), (-.62, .55, .72))] * 2, stand, 6 + 3 * W(s), 10 + 3 * W(s)), dict(body='a', shoulder=1)),
 'lamp':   (8, 4.0, lambda s: q([((.25, .35, -1), (-.45, 1, .10 + .04 * W(s)))] * 2, stand, 2 + W(s), 12), dict(body='b', prop='lamp', shoulder=1)),
 'drawwalk': (16, 1.9, lambda s: q([((.30, -.25, -1), (-.10, -.30, -1)), ((.20, .55, -.85), (.0, .55, -.90))], [gait(s, 15, 13, 34, 10, 4), gait(s + .5, 15, 13, 34, 10, 4)], 20, 14, 3 * W(s)), dict(body='d', prop='stick', shoulder=1)),
 'boystand': (8, 3.8, lambda s: q([((.30, .02, -1), (.16, .22, -1))] * 2, [leg(2, 3, .09), leg(-1, 4, .09)], 1 + W(s), -6 + 4 * W(s), 4 * W(s + .3)), dict(body='boy')),
 'boypoint': (8, 3.0, lambda s: q([((.22, .02, -1), (.12, .16, -1)), ((.45, 1, .55 + .08 * W(s)), (.25, 1, .70 + .10 * W(s)))], [leg(4, 3, .09), leg(-3, 4, .09)], -2, -20 + 3 * W(s), 4 * W(s)), dict(body='boy')),
 'boywalk': (16, 1.0, lambda s: q([arm(-24 * W(s + .25), 18), arm(24 * W(s + .25), 18)], [gait(s, 23, 20, 58), gait(s + .5, 23, 20, 58)], 2, -4, 5 * W(s + .25)), dict(body='boy')),
 'boypush': (16, 1.8, lambda s: q([((.15, 1, -.05), (.0, 1, .18)), ((.15, 1, -.12), (.0, 1, .12))], [gait(s, 32, 24, 56, 10, 6), gait(s + .5, 32, 24, 56, 10, 6)], 28 + 4 * W(2 * s), -20, 3 * W(s)), dict(body='boy')),
 'boyrun': (16, .66, lambda s: q([arm(-46 * W(s + .25) + 6, 78, .30, -.02), arm(46 * W(s + .25) + 6, 78, .30, -.02)], [gait(s, 40, 32, 98, 16, 4), gait(s + .5, 40, 32, 98, 16, 4)], 12, -8, 9 * W(s + .25)), dict(body='boy')),
 'boylamp': (8, 3.6, lambda s: q([((.22, .40, -1), (-.42, 1, .20 + .04 * W(s)))] * 2, [leg(2, 3, .08), leg(-1, 3, .08)], 2 + W(s), 10), dict(body='boy', prop='lamp')),
 'boyleap': (12, .9, lambda s: (lambda u: q([(mixv((.3, -.5, -.9), (1, .35, .75), u), mixv((.1, -.2, -1), (.85, .45, .85), u))] * 2, [leg(30 - 6 * u, 62 - 50 * u, .10, -30 * u), leg(22 - 48 * u, 70 - 34 * u, .10, -40 * u)], 22 - 26 * u, -14 - 10 * u))(min(1, s / .55) ** .8), dict(body='boy', once=1)),
}
BODY = {   # phenotype per body: working men of different ages and builds, a woman, a twelve-year-old
 'a': dict(gender=1., age=.50, muscle=.64, weight=.42, height=.52, race=(.45, .15, .40)), 'b': dict(gender=1., age=.44, muscle=.70, weight=.34, height=.46, race=(.35, .15, .50)),
 'c': dict(gender=1., age=.58, muscle=.74, weight=.55, height=.55, race=(.45, .10, .45)), 'd': dict(gender=1., age=.74, muscle=.45, weight=.46, height=.50, race=(.50, .12, .38)),
 'w': dict(gender=0., age=.46, muscle=.45, weight=.46, height=.46, race=(.50, .15, .35)), 'boy': dict(gender=.92, age=.195, muscle=.30, weight=.36, height=.46, race=(.50, .15, .35))}
def nd(N, t, **k):
    n = N.new(t)
    for a, b in k.items(): setattr(n, a, b)
    return n
def base_mat(name, rough=.92, sheen=.2):
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']; b.inputs['Roughness'].default_value = rough; b.inputs['Sheen Weight'].default_value = sheen; return m, N, L, b
def weave(N, L, b, col, amp=(.74, 1.12), scale=16):
    """soft creases + a fine weave over any colour socket"""
    tc = nd(N, 'ShaderNodeTexCoord'); n = nd(N, 'ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = 6; L.new(tc.outputs['Object'], n.inputs['Vector']); r = nd(N, 'ShaderNodeMapRange'); r.inputs['To Min'].default_value, r.inputs['To Max'].default_value = amp; L.new(n.outputs['Fac'], r.inputs['Value'])
    h = nd(N, 'ShaderNodeHueSaturation'); L.new(col, h.inputs['Color']); L.new(r.outputs[0], h.inputs['Value']); L.new(h.outputs[0], b.inputs['Base Color'])
    w = nd(N, 'ShaderNodeTexWave'); w.inputs['Scale'].default_value = 160; L.new(tc.outputs['Object'], w.inputs['Vector']); bp = nd(N, 'ShaderNodeBump'); bp.inputs['Strength'].default_value = .08; bp.inputs['Distance'].default_value = .002; L.new(w.outputs['Fac'], bp.inputs['Height']); L.new(bp.outputs[0], b.inputs['Normal'])
def palette(name, cols, amp=(.74, 1.12)):
    """one cloth, a colour picked per person (object random)"""
    m, N, L, b = base_mat(name); oi = nd(N, 'ShaderNodeObjectInfo'); r = nd(N, 'ShaderNodeValToRGB'); r.color_ramp.interpolation = 'CONSTANT'; e = r.color_ramp.elements
    while len(e) > 1: e.remove(e[0])
    e[0].position = 0; e[0].color = (*cols[0][1], 1); p = cols[0][0]
    for w, c in cols[1:]: q_ = e.new(p); q_.color = (*c, 1); p += w
    L.new(oi.outputs['Random'], r.inputs[0]); weave(N, L, b, r.outputs[0], amp); return m
OFF, WHITE, INDIGO, LEAF = (.62, .56, .44), (.70, .66, .57), (.030, .060, .150), (.045, .105, .060)
def gamcha(name, red=(.36, .018, .014), uv='UVMap', n=(5, 46)):
    """the red-and-white checked gamuchha"""
    m, N, L, b = base_mat(name); u = nd(N, 'ShaderNodeUVMap'); u.uv_map = uv; s = nd(N, 'ShaderNodeSeparateXYZ'); L.new(u.outputs[0], s.inputs[0]); acc = None
    for i, k in ((0, n[1]), (1, n[0])):
        a = nd(N, 'ShaderNodeMath', operation='MULTIPLY'); a.inputs[1].default_value = k; L.new(s.outputs[i], a.inputs[0]); f = nd(N, 'ShaderNodeMath', operation='FRACT'); L.new(a.outputs[0], f.inputs[0]); g = nd(N, 'ShaderNodeMath', operation='GREATER_THAN'); g.inputs[1].default_value = .62; L.new(f.outputs[0], g.inputs[0])
        if acc: h = nd(N, 'ShaderNodeMath', operation='ADD'); L.new(acc, h.inputs[0]); L.new(g.outputs[0], h.inputs[1]); acc = h.outputs[0]
        else: acc = g.outputs[0]
    hv = nd(N, 'ShaderNodeMath', operation='MULTIPLY'); hv.inputs[1].default_value = .5; L.new(acc, hv.inputs[0]); r = nd(N, 'ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].color = (*red, 1); e[1].color = (.80, .76, .66, 1); q_ = e.new(.5); q_.color = (.52, .17, .12, 1); L.new(hv.outputs[0], r.inputs[0]); weave(N, L, b, r.outputs[0], (.8, 1.1)); return m
def flat(name, col, rough=.8, metal=0): m, N, L, b = base_mat(name, rough, 0); b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Metallic'].default_value = metal; return m
UVN = 'UVMap'
def obj(name, V, F, m, smooth=True, uv=None):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in V], [], F); me.materials.append(m); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    if smooth: me.shade_smooth()
    if uv: l = me.uv_layers.new(name=UVN); l.data.foreach_set('uv', [c for lp in me.loops for c in uv[lp.vertex_index]])
    return o
def upd(): bpy.context.view_layer.update()
def hands(a, b, s): d = D3(1, *mixv((0, -.55, 1), (0, 1, -.10), strike(s % 1))); c = (a + b) / 2; y = X.cross(d).normalized(); return Matrix.Translation(c) @ Matrix((X, d, y)).transposed().to_4x4()
def mesh_np(me):
    a = np.empty(len(me.vertices) * 3, 'f'); me.vertices.foreach_get('co', a); return a.reshape(-1, 3)
def build(name):
    global UVN
    K, T_, fn, opt = ACT[name]; bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('bl_ext.user_default.mpfb', default_set=True)
    from bl_ext.user_default.mpfb.services.humanservice import HumanService
    sc = bpy.context.scene; bd = BODY[opt['body']]; kd = {'w': 'woman', 'boy': 'boy'}.get(opt['body'], 'man'); info = HumanService._create_default_human_info_dict()
    info['phenotype'].update({k: bd[k] for k in ('gender', 'age', 'muscle', 'weight', 'height')}); info['phenotype'].update({'proportions': .62, 'race': dict(zip(('caucasian', 'asian', 'african'), bd['race']))})
    info['rig'] = 'default'; info['eyes'] = 'high-poly/high-poly.mhclo'; info['eyebrows'] = 'eyebrow00%d/eyebrow00%d.mhclo' % ((1, 1) if kd != 'boy' else (6, 6)); info['hair'] = {'woman': 'long01/long01.mhclo', 'boy': 'short04/short04.mhclo'}.get(kd, 'short02/short02.mhclo')
    suit = 'female_casualsuit01' if kd == 'woman' else 'male_casualsuit02'; info['clothes'] = ['%s/%s.mhclo' % (suit, suit)]
    sk = {'w': 'young_asian_female', 'd': 'middleage_asian_male', 'c': 'middleage_asian_male'}.get(opt['body'], 'young_asian_male'); info['skin_mhmat'] = '%s/%s.mhmat' % (sk, sk); info['skin_material_type'] = 'ENHANCED_SSS'
    st = HumanService.get_default_deserialization_settings(); st['scale'] = .1; body = HumanService.deserialize_from_dict(info, st)
    arm_ = [o for o in bpy.data.objects if o.type == 'ARMATURE'][0]; B = arm_.pose.bones; MW = arm_.matrix_world; bpy.context.view_layer.objects.active = arm_
    M0 = [o for o in bpy.data.objects if o.type == 'MESH']; cl = [o for o in M0 if suit in o.name][0]; UVN = cl.data.uv_layers.active.name if cl.data.uv_layers else 'UVMap'
    old = opt['body'] == 'd'
    for o in M0:
        if o is not body and o is not cl and ('short0' in o.name or 'long0' in o.name or 'eyebrow' in o.name):
            for m in o.data.materials:
                b = next((n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None)
                if b:
                    for l in list(b.inputs['Base Color'].links): m.node_tree.links.remove(l)
                    b.inputs['Base Color'].default_value = (.30, .28, .26, 1) if old else (.010, .007, .005, 1); b.inputs['Roughness'].default_value = .7; b.inputs['Specular IOR Level'].default_value = .2
    for m in body.data.materials:            # deep warm brown skin
        stack = [m.node_tree]; seen = set()
        while stack:
            t = stack.pop()
            for n in t.nodes:
                if n.type == 'GROUP' and n.node_tree: stack.append(n.node_tree)
                im = getattr(n, 'image', None) if n.type == 'TEX_IMAGE' else None
                if im and im.colorspace_settings.name == 'sRGB' and im.name not in seen: seen.add(im.name); im.scale(1024, 1024); px = np.empty(1024 * 1024 * 4, 'f'); im.pixels.foreach_get(px); px = px.reshape(-1, 4); px[:, :3] = px[:, :3] ** 1.25 * np.array([.60, .47, .37] if kd != 'boy' else [.70, .56, .45], 'f'); im.pixels.foreach_set(px.ravel()); im.update(); im.pack()
    # kurta above the waist, loose white leg wraps below it
    upd(); Wd = lambda n, t=0: MW @ (B[n].tail if t else B[n].head); hipz = Wd('upperleg01.L').z; k_ = hipz / .95; waist = hipz + .10 * k_
    sari = [(.30, (.38, .02, .025)), (.22, (.05, .16, .075)), (.20, (.30, .012, .05)), (.16, (.04, .07, .22)), (.12, (.62, .56, .44))]
    kurta = palette('kurta', [(.52, OFF), (.22, WHITE), (.16, INDIGO), (.10, LEAF)]) if kd == 'man' else palette('blouse', sari) if kd == 'woman' else palette('bkurta', [(1, WHITE)]); dhoti = palette('dhoti', [(.7, OFF), (.3, WHITE)]) if kd == 'man' else palette('bdhoti', [(1, WHITE)]) if kd == 'boy' else kurta
    red = flat('border', (.42, .02, .015), .9) if kd != 'woman' else flat('zari', (.55, .34, .06), .55); chk = gamcha('gamcha', uv=UVN); 
    cl.data.materials.clear(); cl.data.materials.append(kurta); cl.data.materials.append(dhoti); cw = cl.matrix_world; hemk = hipz - .17 * k_
    for p in cl.data.polygons: p.material_index = int((cw @ p.center).z < hemk)
    dg = bpy.context.evaluated_depsgraph_get(); ev = cl.evaluated_get(dg); vg = cl.vertex_groups.new(name='loose_')
    for i, v in enumerate(cl.data.vertices):
        z = (cw @ v.co).z; f = max(0, min(1, (hipz - .05 * k_ - z) / (.25 * k_))); a = abs((cw @ v.co).x); vg.add([i], (.40 + .20 * max(0, 1 - a / (.13 * k_))) * (1 if z < 1.38 * k_ else .4) + .55 * f * min(1, max(0, (z - .10) / (.12))), 'REPLACE')
    dm = cl.modifiers.new('loose', 'DISPLACE'); dm.strength = .034 * k_; dm.mid_level = 0; dm.vertex_group = 'loose_'
    tx = bpy.data.textures.new('fold', 'CLOUDS'); tx.noise_scale = .075; tx.noise_depth = 2; d2 = cl.modifiers.new('folds', 'DISPLACE'); d2.texture = tx; d2.texture_coords = 'LOCAL'; d2.strength = .042; d2.mid_level = .5; d2.vertex_group = 'loose_'; upd()
    # ——— the dhoti drape: wrapped to below the knee, a fan of pleats falling longer in front ———
    dg = bpy.context.evaluated_depsgraph_get(); pts = np.concatenate([np.array(mesh_np(o.evaluated_get(dg).data)) @ np.array(o.matrix_world.to_3x3()).T + np.array(o.matrix_world.translation) for o in M0]); seg, nr = 112, 30
    def radius(z, a, pad):
        c = pts[(abs(pts[:, 2] - z) < .03) & (abs(pts[:, 0]) < .30 * hipz)]; return (max(c[:, 0] * math.cos(a) + c[:, 1] * math.sin(a)) if len(c) else .12) + pad
    rw = [radius(waist, 2 * pi * j / seg, .010) for j in range(seg)]; rh = [radius(hipz - .02, 2 * pi * j / seg, .02) for j in range(seg)]; V, F, uv = [], [], []
    for i in range(nr + 1):
        u = i / nr
        for j in range(seg):
            a = 2 * pi * j / seg; fr = math.exp(-((math.atan2(math.sin(a + pi / 2), math.cos(a + pi / 2))) / .34) ** 2)       # 1 at the front centre (-y)
            hem = {'man': .40 - .20 * fr, 'boy': .36 - .16 * fr, 'woman': .03}[kd] * k_; z = waist + (hem - waist) * u; f = min(1, u * 5)
            pl = (.010 + .020 * fr) * math.sin(a * (18 + 0 * fr) + fr * 3) * min(1, u * 4); r = rw[j] * (1 - f) + max(rh[j], .14 * k_) * f + (.045 if kd != 'woman' else .035) * u + pl + .03 * fr * min(1, u * 3); V.append((r * math.cos(a), r * math.sin(a), z)); uv.append((j / seg, u))
    F = [(i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + (j + 1) % seg, (i + 1) * seg + j) for i in range(nr) for j in range(seg)]
    dh = obj('drape', V, F, dhoti, uv=uv); dh.data.materials.append(red)
    for p in dh.data.polygons: p.material_index = int(p.index // seg >= nr - (3 if kd == 'woman' else 1))
    root = 'spine05' if 'spine05' in B else 'root'; pin = dh.vertex_groups.new(name='pin'); pin.add(list(range(seg * 3)), 1, 'ADD'); pin.add(list(range(seg * 3, seg * 5)), .4, 'ADD'); g = dh.vertex_groups.new(name=root); g.add(list(range(len(V))), 1, 'ADD'); am = dh.modifiers.new('arm', 'ARMATURE'); am.object = arm_
    # ——— key the loop ———
    step = 2 if T_ < 2.5 else 3; Lf = K * step; F0 = 30; sc.render.fps = max(12, round(Lf / T_)); bpy.ops.object.select_all(action='DESELECT'); bpy.context.view_layer.objects.active = arm_; bpy.ops.object.mode_set(mode='POSE')
    for o in bpy.data.objects:
        if o.type == 'MESH': o.hide_viewport = True
    for b in B: b.rotation_mode = 'QUATERNION'
    rest = {b.name: (b.rotation_quaternion.copy(), b.location.copy()) for b in B}; prev = {}
    def key(fr):
        for b in B:
            r = b.rotation_quaternion
            if b.name in prev and prev[b.name].dot(r) < 0: b.rotation_quaternion = -r
            prev[b.name] = b.rotation_quaternion.copy(); b.keyframe_insert('rotation_quaternion', frame=fr); b.keyframe_insert('location', frame=fr)
    key(1); once = opt.get('once'); loops = 1 if once else 2; cache = {}
    for i in range(K * loops + 1):
        k = i % K if not once else i
        if k in cache:
            for b, (r_, l_) in zip(B, cache[k]): b.rotation_quaternion, b.location = r_.copy(), l_.copy()
            key(F0 + i * step); continue
        for b in B: b.rotation_quaternion, b.location = rest[b.name][0].copy(), rest[b.name][1].copy()
        s = k / K if not once else min(1, i / (K - 1)); Q = fn(s)
        for n in ('spine04', 'spine03', 'spine02'):
            if Q['lean']: rot_world(arm_, B[n], X, Q['lean'] / 3)
            if Q['tw']: rot_world(arm_, B[n], Z, Q['tw'] / 3)
        for j, (sd, s_) in enumerate((('L', 1), ('R', -1))):
            th, sh, ft = Q['legs'][j]; t, kk = D3(s_, *th), D3(s_, *sh)
            for n in ('upperleg01.', 'upperleg02.'): aim(arm_, B[n + sd], t)
            for n in ('lowerleg01.', 'lowerleg02.'): aim(arm_, B[n + sd], kk)
            if ft is not None: a = rad(-24 + ft); aim(arm_, B['foot.' + sd], Vector((s_ * .10, -math.cos(a), math.sin(a))))
            ua, fa = Q['arms'][j]; a, f = D3(s_, *ua), D3(s_, *fa)
            for n in ('upperarm01.', 'upperarm02.'): aim(arm_, B[n + sd], a)
            for n in ('lowerarm01.', 'lowerarm02.'): aim(arm_, B[n + sd], f)
            grip = 1.0 if opt.get('prop') in ('chisel', 'sledge', 'stick') or name.startswith(('pull', 'hoist')) else .35 if opt.get('prop') in ('block', 'lamp') else .10 if name in ('namaste', 'push', 'boypush', 'wwalk', 'mnam') else .4
            for fi in range(2, 6):
                for jj in (1, 2, 3):
                    pb = B.get('finger%d-%d.%s' % (fi, jj, sd))
                    if pb and not (name.endswith('point') and sd == 'R' and fi == 2): pb.rotation_quaternion = Matrix.Rotation(rad(62 * grip), 4, 'X').to_quaternion()
        for n in ('neck01', 'head'): rot_world(arm_, B[n], X, Q['head'] / 2)
        upd(); key(F0 + i * step); cache[k] = [(b.rotation_quaternion.copy(), b.location.copy()) for b in B]
    bpy.ops.object.mode_set(mode='OBJECT')
    for o in bpy.data.objects:
        if o.type == 'MESH': o.hide_viewport = False
    for o in M0:
        if o is body or o is cl: o.modifiers.new('col', 'COLLISION'); o.collision.thickness_outer = .007; o.collision.cloth_friction = 14
    c = dh.modifiers.new('cloth', 'CLOTH'); cs = c.settings; cs.quality = 7; cs.mass = .22; cs.tension_stiffness = 14; cs.compression_stiffness = 12; cs.shear_stiffness = 6; cs.bending_stiffness = .35; cs.vertex_group_mass = 'pin'; cs.air_damping = 2.5; c.collision_settings.distance_min = .007; c.collision_settings.use_self_collision = False; c.point_cache.frame_start = 1; c.point_cache.frame_end = F0 + Lf * loops + 2
    RB = ('head', 'wrist.L', 'wrist.R', 'foot.L', 'foot.R', 'spine01'); S, BM = [], []; meshes = [o for o in bpy.data.objects if o.type == 'MESH']; first = F0 + Lf * (loops - 1); merged = None
    for f in range(1, F0 + Lf * loops + 1):
        sc.frame_set(f)
        if f >= first and (f - first) % step == 0:
            dg = bpy.context.evaluated_depsgraph_get(); P = []
            for o in meshes:
                e = o.evaluated_get(dg); co = mesh_np(e.data); mw = np.array(o.matrix_world); P.append(co @ mw[:3, :3].T + mw[:3, 3])
            S.append(np.concatenate(P)); BM.append({**{n: (MW @ B[n].matrix).copy() for n in RB}, 'hands': hands(MW @ B['wrist.L'].tail, MW @ B['wrist.R'].tail, ((f - first) / Lf))})
            if merged is None:
                merged = []
                for o in meshes: me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), depsgraph=dg); me.transform(o.matrix_world); merged.append(me)
                off = np.cumsum([0] + [len(p) for p in P]); REF = {n: (MW @ B[n].head, MW @ B[n].tail) for n in ('head', 'neck01', 'wrist.L', 'wrist.R', 'lowerarm02.R', 'spine01', 'spine03', root, 'shoulder01.L')}; lip = [MW @ B[n].head for n in B.keys() if n.startswith('oris')]
    if not once:                                     # close the loop
        e = S[K] - S[0]; S = [S[i] - e * (i / K) for i in range(K)]; BM = BM[:K]
    else: S, BM = S[:K], BM[:K]
    S = np.stack(S)
    # ——— accessories, wrapped once on the first sample, then carried by the cloth and skin around them ———
    from mathutils.bvhtree import BVHTree
    tv, tf = [], []; ARMV = set()
    for me, o, a in zip(merged, meshes, off):
        gi = {g.index for g in o.vertex_groups if any(w in g.name.lower() for w in ('lowerarm', 'wrist', 'finger', 'metacarpal'))}; bad = {v.index for v in me.vertices if sum(g.weight for g in v.groups if g.group in gi) > .45} if (o is body or o is cl) else set(); ARMV |= {int(a) + i for i in bad}
        if any(w in me.name for w in ('short0', 'long0', 'eye', 'high-poly')): continue
        k = len(tv); tv += [v.co.copy() for v in me.vertices]; tf += [tuple(k + i for i in p.vertices) for p in me.polygons if not any(i in bad for i in p.vertices)]
    BV = BVHTree.FromPolygons(tv, tf); ex = []                      # (object, bone or None)
    def hug(p, c, pad): d = (p - c).normalized(); r = BV.ray_cast(c + d * .60, -d, .60); return (r[0] + d * pad) if r[0] else c + d * min((p - c).length, .10 * k_)
    def band(name_, path, width, mat, pad=.012, nw=9):
        V, F, uv = [], [], []
        for i, (p, c, w) in enumerate(path):
            for j in range(nw): t = j / (nw - 1) - .5; V.append(hug(p + w * width * t, c + w * width * t, pad + .005 * (1 + math.sin(j * 2.4 + i * .15)))); uv.append((i / (len(path) - 1), j / (nw - 1)))
        F = [(i * nw + j, i * nw + j + 1, i * nw + nw + j + 1, i * nw + nw + j) for i in range(len(path) - 1) for j in range(nw - 1)]; o = obj(name_, V, F, mat, uv=uv); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .006; ss = o.modifiers.new('ss', 'SUBSURF'); ss.levels = ss.render_levels = 1; ex.append((o, None)); return o
    ct = REF[root][0]; up = (REF['spine03'][0] - ct).normalized(); wc = ct + up * (.05 * hipz); bx = up.orthogonal().normalized(); by = up.cross(bx); sash = flat('sash', (.40, .02, .015), .9) if kd == 'boy' else chk
    band('waist', [(wc + (bx * math.cos(a) + by * math.sin(a)) * .3, wc, up) for a in [2 * pi * i / 48 for i in range(49)]], .085 * hipz, sash if kd != 'woman' else red, .012)
    fw = (-Y - up * (-Y).dot(up)).normalized(); rt = up.cross(fw).normalized(); hd, ht = REF['head']; hu = (ht - hd).normalized(); hc = hd + (ht - hd) * .62; L_ = (ht - hd).length
    shp = REF['shoulder01.L'][1].lerp(REF['neck01'][0], .38)
    if opt.get('shoulder') or kd == 'woman':          # over the left shoulder, hanging down the chest and the back
        path = []; m0 = shp - up * .10 * k_
        for i in range(41):
            t = i / 40 * 2 - 1; drop = max(0, abs(t) - .32) / .68 * (.34 if kd != 'woman' else .38) * k_; a = max(-1, min(1, t / .32)) * pi / 2; d = up * math.cos(a) - fw * math.sin(a); c = m0 - up * drop; path.append((c + d * .3, c, rt))
        band('gamcha', path, .15 * k_ if kd != 'woman' else .20 * k_, chk if kd == 'man' else kurta, .014)
    if kd == 'boy':                                   # a small red-bordered cloth across the chest
        sh = shp; low = wc + up * .05 * k_ + rt * .10 * (-1 if rt.dot(sh - ct) > 0 else 1); mid = (sh + low) / 2; ax = (sh - low); r1 = ax.length * .5; ax.normalize(); w = ax.cross(fw).normalized(); band('uttari', [(mid + ax * math.cos(a) * r1 + fw * math.sin(a) * .22, mid + ax * math.cos(a) * r1 * .55, w) for a in [2 * pi * i / 60 for i in range(61)]], .10 * k_, flat('saffron', (.58, .19, .015), .9), .013)
    hx = hu.cross(fw).normalized(); hf = hx.cross(hu).normalized(); hf = -hf if hf.dot(fw) < 0 else hf; r0 = L_ * .52
    if kd == 'man' and name not in ('stand', 'mnam'):  # the gamuchha tied round the head: twisted turns, the hair showing above, a tail behind
        for k in range(4):
            tl = rad((-12, 9, -5, 13)[k]); rr = L_ * (.120, .115, .105, .085)[k]; R_ = r0 * 1.10 * (1.03, 1.06, 1.02, .92)[k]; cz = hc + hu * L_ * (.05 + .080 * k) - hf * L_ * .02; V, F, uv = [], [], []
            for i in range(41):
                a = 2 * pi * i / 40; e = hx * math.cos(a) * R_ * .92 + hf * math.sin(a) * R_ * 1.12; pz = cz + e + hu * math.sin(a) * math.tan(tl) * R_ * .6
                for j in range(9): b = 2 * pi * j / 8 + a * 1.0; V.append(pz + e.normalized() * rr * math.cos(b) * .75 + hu * rr * math.sin(b) * (1 + .15 * math.sin(a * 9 + k))); uv.append((i / 40 * .55, j / 8 * .8))
            F = [(i * 9 + j, i * 9 + 9 + j, i * 9 + 10 + j, i * 9 + j + 1) for i in range(40) for j in range(8)]; ex.append((obj('turban%d' % k, V, F, chk, uv=uv), 'head'))
        V, uv = [], []
        for i in range(9):
            for j in range(6): t = i / 8; V.append(hc + hu * L_ * (.10 - .95 * t) - hf * (r0 * 1.22 + .02 * t) + hx * (L_ * (.10 + .16 * t) * (j / 2.5 - 1) + .03) + hf * .012 * math.sin(j * 2.2 + 1)); uv.append((t * .2, j / 5))
        o = obj('tail', V, [(i * 6 + j, i * 6 + j + 1, i * 6 + j + 7, i * 6 + j + 6) for i in range(8) for j in range(5)], chk, uv=uv); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .005; ex.append((o, 'head'))
    if kd == 'boy':                                   # a small tied topknot
        V, F = lathe([(0, -.02), (.022, 0), (.030, .014), (.027, .032), (.014, .043), (0, .045)], 18); hm = flat('hairk', (.010, .007, .005), .7); M_ = Matrix.Translation(hc + hu * L_ * .40 - hf * L_ * .30) @ Matrix((hx, hf, hu)).transposed().to_4x4(); ex.append((obj('knot', [M_ @ Vector(v) for v in V], [tuple(f) for f in F], hm), 'head'))
    if kd == 'man' and lip:                           # moustache, laid on the upper lip
        hm = flat('hairm', (.30, .28, .26) if old else (.012, .008, .006), .75); c0 = sum(lip, Vector()) / len(lip); V, F = [], []; top = max((p - c0).dot(hu) for p in lip)
        for i in range(25):
            t = i / 12 - 1; p = c0 + hx * t * L_ * .30 + hu * (top + L_ * (.022 - .105 * abs(t) ** 1.7)); w = L_ * .024 * (1 - abs(t) ** 2.2) * (.55 + .45 * min(1, abs(t) * 5)) + .0006
            for j in range(4): h = hug(p + hf * .2 + hu * w * (j / 1.5 - 1), hc * 0 + p - hf * .10 + hu * w * (j / 1.5 - 1), .0035 * (1 if 0 < j < 3 else .2)); V.append(h)
        F = [(i * 4 + j, i * 4 + j + 1, i * 4 + j + 5, i * 4 + j + 4) for i in range(24) for j in range(3)]; ex.append((obj('mous', V, F, hm), 'head'))
    if kd == 'woman':                                 # the saree end drawn over the head and down the back
        V, F, uv = [], [], []; nu, nv = 26, 24
        for i in range(nv + 1):
            for j in range(nu + 1):
                a = (j / nu - .5) * rad(236); u = i / nv; c = hc + hu * L_ * .06
                if u < .45: ph = u / .45 * pi * .52; r = L_ * .68 * math.sin(max(.02, ph)); z = L_ * .82 * math.cos(ph)
                else: k = (u - .45) / .55; r = L_ * (.68 + .45 * k); z = -L_ * 2.4 * k
                V.append(c + (-fw * math.cos(a) + hx * math.sin(a)) * r * (1 + .03 * math.sin(j * 1.9)) + hu * z); uv.append((j / nu, u))
        F = [(i * (nu + 1) + j, i * (nu + 1) + j + 1, i * (nu + 1) + j + nu + 2, i * (nu + 1) + j + nu + 1) for i in range(nv) for j in range(nu)]; o = obj('veil', V, F, kurta, uv=uv); o.data.materials.append(red); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .006
        for p in o.data.polygons: p.material_index = int(p.index % nu in (0, nu - 1))
        ex.append((o, None))
    hL, hR = REF['wrist.L'][1], REF['wrist.R'][1]; pr = opt.get('prop'); steel, wd, stn = flat('steel', (.10, .10, .11), .45, .6), flat('wood', (.16, .08, .04)), flat('khondalite', (.24, .12, .08), .95)
    def rod(a, b, r, m, bone, n=10): d = b - a; t = d.normalized(); x = t.orthogonal().normalized(); y = t.cross(x); V = [p + (x * math.cos(2 * pi * i / n) + y * math.sin(2 * pi * i / n)) * r for p in (a, b) for i in range(n)]; ex.append((obj('tool', V, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(range(n)), tuple(range(n, 2 * n))], m, False), bone))
    if pr == 'block': c = (hL + hR) / 2; c.z = max(ht.z + L_ * .40, min(hL.z, hR.z) - .02); v, f = boxv(-.26, -.17, 0, .26, .17, .20); ex.append((obj('load', [(x + c.x, y + hc.y, z + c.z) for x, y, z in v], [tuple(k) for k in f], stn, False), 'head'))
    if pr == 'chisel': d = D3(1, -.1, 1, .05 if opt.get('sit') else .18); rod(hL - d * .06, hL + d * .17, .011, steel, 'wrist.L'); u_ = (hR - REF['lowerarm02.R'][1]).normalized(); s_ = D3(1, 0, 1, 0); s_ = (s_ - u_ * s_.dot(u_)).normalized(); w_ = u_.cross(s_); rod(hR - w_ * .05, hR + w_ * .20, .014, wd, 'wrist.R'); rod(hR + w_ * .18 - s_ * .07, hR + w_ * .18 + s_ * .07, .034, steel, 'wrist.R')
    if pr == 'sledge': c = (hL + hR) / 2; d = D3(1, 0, -.55, 1); rod(c - d * .22, c + d * .58, .017, wd, 'hands'); f_ = d.cross(X).normalized(); rod(c + d * .58 - f_ * .11, c + d * .58 + f_ * .11, .05, steel, 'hands')
    if pr == 'stick': d = D3(1, .0, .50, -1); lo = S[0][:, 2].min(); rod(hR - d * .25, hR + d * max(.1, (hR.z - lo) / abs(d.z)), .012, wd, 'wrist.R')
    if pr == 'lamp':
        c = (hL + hR) / 2 + Vector((0, -.03, .03)); v, f = lathe([(0, 0), (.035, 0), (.065, .03), (.07, .045), (.055, .035), (0, .02)], 20); ex.append((obj('lamp', [(x + c.x, y + c.y, z + c.z) for x, y, z in v], [tuple(k) for k in f], flat('clay', (.34, .11, .045))), 'wrist.R'))
        fm = flat('flamep', (1, .5, .14)); bb = fm.node_tree.nodes['Principled BSDF']; bb.inputs['Emission Color'].default_value = (1, .5, .14, 1); bb.inputs['Emission Strength'].default_value = 30; v, f = lathe([(0, 0), (.012, .012), (.013, .028), (.007, .05), (0, .07)], 10); ex.append((obj('flame', [(x + c.x, y + c.y, z + c.z + .035) for x, y, z in v], [tuple(k) for k in f], fm), 'wrist.R'))
    # carry them through the samples
    upd(); dg = bpy.context.evaluated_depsgraph_get(); drv = np.concatenate([np.arange(a, b) for me, a, b in zip(merged, off, off[1:]) if (suit in me.name or me.name.startswith('drape') or 'Human' in me.name or me is merged[meshes.index(body)])]); drv = np.array([i for i in drv if int(i) not in ARMV]); kt = KDTree(len(drv)); [kt.insert(S[0][i], n) for n, i in enumerate(drv)]; kt.balance(); EX = []
    for o, bone in ex:
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), depsgraph=dg); me.transform(o.matrix_world); merged.append(me); P0 = mesh_np(me); tr = []
        if bone:
            M0i = np.array(BM[0][bone].inverted())
            for bm in BM: m = np.array(bm[bone]) @ M0i; tr.append(P0 @ m[:3, :3].T + m[:3, 3])
        else:
            idx = np.empty((len(P0), 14), 'i'); wt = np.empty((len(P0), 14), 'f')
            for i, p in enumerate(P0): r = kt.find_n(p, 14); idx[i] = [drv[x[1]] for x in r]; wt[i] = [1 / (x[2] + .01) for x in r]
            wt /= wt.sum(1, keepdims=True)
            for s in S: tr.append(P0 + ((s[idx] - S[0][idx]) * wt[..., None]).sum(1))
        EX.append(np.stack(tr))
    S = np.concatenate([S] + EX, 1); low = np.array([s[off[meshes.index(body)]:off[meshes.index(body) + 1], 2].min() for s in S])
    ft = np.array([[bm['foot.L'].translation.y, bm['foot.R'].translation.y] for bm in BM])
    S[:, :, 2] -= (low[:, None] if not once else low[0]); q0 = [i for i in range(K) if .12 <= i / K <= .42]; stride = float((ft[q0[-1], 0] - ft[q0[0], 0]) / (q0[-1] - q0[0]) * K) if K == 16 else 0
    # ——— one merged mesh, three levels of detail ———
    mats = []; vs, lv, ls, lt, mi, sm, uvs = [], [], [], [], [], [], []; vo = lo_ = 0
    for me in merged:
        n, l, p = len(me.vertices), len(me.loops), len(me.polygons); mp = []
        for m in me.materials: mats.append(m) if m not in mats else None; mp.append(mats.index(m))
        a = np.empty(l, 'i'); me.loops.foreach_get('vertex_index', a); lv.append(a + vo); a = np.empty(p, 'i'); me.polygons.foreach_get('loop_start', a); ls.append(a + lo_); a = np.empty(p, 'i'); me.polygons.foreach_get('loop_total', a); lt.append(a); a = np.empty(p, 'i'); me.polygons.foreach_get('material_index', a); mi.append(np.array(mp or [0])[np.minimum(a, max(0, len(mp) - 1))]); a = np.empty(p, bool); me.polygons.foreach_get('use_smooth', a); sm.append(a)
        u = np.zeros(l * 2, 'f'); (me.uv_layers.active.data.foreach_get('uv', u) if me.uv_layers.active else None); uvs.append(u); vo += n; lo_ += l
    M = bpy.data.meshes.new('A_%s_0' % name); M.vertices.add(vo); M.vertices.foreach_set('co', S[0].astype('f').ravel()); lv = np.concatenate(lv); M.loops.add(len(lv)); M.loops.foreach_set('vertex_index', lv); ls = np.concatenate(ls); M.polygons.add(len(ls)); M.polygons.foreach_set('loop_start', ls); M.polygons.foreach_set('loop_total', np.concatenate(lt)); [M.materials.append(m) for m in mats]; M.polygons.foreach_set('material_index', np.concatenate(mi)); M.polygons.foreach_set('use_smooth', np.concatenate(sm)); M.uv_layers.new(name=UVN).data.foreach_set('uv', np.concatenate(uvs)); M.update(calc_edges=True); M.validate()
    assert len(M.vertices) == S.shape[1]
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    o0 = bpy.data.objects.new(M.name, M); sc.collection.objects.link(o0); data = {}; rng = {}
    kd0 = KDTree(vo); [kd0.insert(p, i) for i, p in enumerate(S[0])]; kd0.balance()
    for lod, ratio in ((0, 1), (1, .34), (2, .06)):
        if lod:
            dc = o0.modifiers.new('d', 'DECIMATE'); dc.ratio = ratio; upd(); dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o0.evaluated_get(dg), depsgraph=dg); me.name = 'A_%s_%d' % (name, lod); o0.modifiers.remove(dc); idx = np.array([kd0.find(v.co)[1] for v in me.vertices]); P = S[:, idx]; me.vertices.foreach_set('co', P[0].astype('f').ravel()); me.update(); o = bpy.data.objects.new(me.name, me); sc.collection.objects.link(o)
        else: P = S
        d = P - P[:1]; mx = float(abs(d).max()) or 1; data['d%d' % lod] = np.round(d / mx * 32767).astype('<i2'); data['m%d' % lod] = mx
    np.savez_compressed(OUT + name + '.npz', K=K, T=T_, stride=stride, **data); h = S[0][:, 2].max()
    for im in bpy.data.images:
        if im.size[0] > 1024 and not im.is_dirty: im.scale(1024, 1024); im.pack()
    bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=OUT + name + '.blend', compress=True); print('ACT', name, 'verts', vo, 'h %.2f' % h, 'stride %.2f' % stride, 'maxd %.2f' % data['m0'], [len(o.data.vertices) for o in bpy.data.objects], flush=True)
if __name__ == '__main__':
    import time
    for p in (ACT if sys.argv[1] == 'all' else sys.argv[1].split(',')): t0 = time.time(); build(p); print('time', p, round(time.time() - t0), flush=True)
