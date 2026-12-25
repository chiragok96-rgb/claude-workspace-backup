# fully clothed 13th-century figures: MPFB2 body + long-sleeved shirt + trousers underneath, then a cloth-simulated dhoti/saree, waist cloth, turban.
# every figure is covered neck to calf before the drape goes on. usage: people7.py <pose,...|all>  -> people7/<pose>.blend (one joined mesh each)
import bpy, sys, os, math, addon_utils, random
from mathutils import Vector, Matrix
HERE = '/home/user/konark/'; OUT = HERE + 'people7/'; os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, HERE); sys.path.insert(0, '/root/.claude/skills/blender-walk-example/scripts')
from doc_pose import aim, rot_world, relaxed_hands
X, Y, Z = Vector((1, 0, 0)), Vector((0, 1, 0)), Vector((0, 0, 1))
# direction shorthand: figures face -Y; f = forward, u = up, o = outward (to that limb's own side)
def D3(s, o, f, u): return Vector((s * o, -f, u)).normalized()
# arms: ((upper o,f,u), (fore o,f,u)) for L then R; legs: ((thigh), (shin)); spine lean in degrees (forward +), twist, head pitch (down +)
P = {
 'stand':  dict(arms=[((.25, .05, -1), (.10, .30, -1))] * 2, legs=[((.10, .02, -1), (.02, 0, -1)), ((.10, .06, -1), (.02, -.10, -1))], lean=0, head=-14),
 'point':  dict(arms=[((.35, -.05, -1), (-.55, .55, -.35)), ((.55, 1, .30), (.35, 1, .42))], legs=[((.12, .10, -1), (.02, -.04, -1)), ((.12, -.08, -1), (.02, -.14, -1))], lean=3, head=-16),
 'carry':  dict(arms=[((.75, .25, .55), (-.45, .10, 1))] * 2, legs=[((.05, .42, -1), (.02, .02, -1)), ((.05, -.20, -1), (.02, -.62, -1))], lean=2, head=0, prop='block'),
 'pull':   dict(arms=[((.10, .75, -.55), (-.10, 1, .02)), ((.10, .55, -.75), (-.15, 1, .06))], legs=[((.10, .75, -1), (.02, .10, -1)), ((.10, -.32, -1), (.02, -.62, -1))], lean=-20, head=-6),
 'push':   dict(arms=[((.15, 1, -.10), (.0, 1, .12)), ((.15, 1, -.20), (.0, 1, .05))], legs=[((.10, .72, -1), (.02, -.10, -1)), ((.10, -.35, -1), (.02, -.80, -1))], lean=34, head=-22),
 'chisel': dict(arms=[((.25, .80, -.62), (-.35, 1, .10)), ((.62, .35, -.30), (-.25, .55, 1))], legs=[((.55, 1, .02), (-.80, -.10, -.62)), ((.55, 1, .02), (-.80, -.16, -.62))], lean=12, head=16, prop='chisel', sit=1),
 'chiselup': dict(arms=[((.22, .85, .10), (-.22, 1, .32)), ((.70, .25, .15), (-.15, .75, .85))], legs=[((.12, .12, -1), (.02, -.02, -1)), ((.12, -.10, -1), (.02, -.22, -1))], lean=3, head=-8, prop='chisel'),
 'hammer': dict(arms=[((.15, .75, .75), (-.35, -.05, 1)), ((.25, .70, .80), (-.30, -.15, 1))], legs=[((.22, .38, -1), (.04, -.05, -1)), ((.22, -.22, -1), (.04, -.32, -1))], lean=-7, head=8, prop='sledge'),
 'draw':   dict(arms=[((.20, .45, -1), (-.12, .72, -.35)), ((.15, .78, -.72), (-.10, .72, -.80))], legs=[((.18, 1, -.10), (.02, -.12, -1)), ((.14, .06, -1), (.02, -1, -.06))], lean=30, head=22, prop='stick', kneel=1),
 'namaste': dict(arms=[((.30, .32, -1), (-.62, .55, .72))] * 2, legs=[((.08, .02, -1), (.01, 0, -1))] * 2, lean=3, head=8),
 'lamp':   dict(arms=[((.25, .35, -1), (-.45, 1, .10))] * 2, legs=[((.08, .02, -1), (.01, 0, -1)), ((.08, .08, -1), (.01, -.06, -1))], lean=2, head=12, prop='lamp'),
 'boystand': dict(arms=[((.22, .02, -1), (.12, .16, -1))] * 2, legs=[((.08, .02, -1), (.01, 0, -1)), ((.08, .05, -1), (.01, -.06, -1))], lean=0, head=4),
 'boyleap': dict(arms=[((.75, .55, .62), (.45, .75, .60)), ((.75, .55, .62), (.45, .75, .60))], legs=[((.08, .22, -1), (.02, -.30, -1)), ((.08, -.18, -1), (.02, -.72, -1))], lean=14, head=-14),
 'boypush': dict(arms=[((.15, 1, -.05), (.0, 1, .18)), ((.15, 1, -.12), (.0, 1, .12))], legs=[((.10, .60, -1), (.02, -.08, -1)), ((.10, -.30, -1), (.02, -.62, -1))], lean=24, head=-18),
}
KIND = {'boystand': 'boy', 'boyleap': 'boy', 'boypush': 'boy'}
COL = {   # shirt, dhoti, sash, turban: strong handloom colours, never near a skin tone
 'stand': ((.62, .55, .42), (.70, .66, .56), (.15, .012, .012), (.42, .03, .02)), 'point': ((.66, .62, .52), (.72, .67, .55), (.60, .30, .02), (.74, .70, .60)),
 'carry': ((.03, .07, .20), (.62, .57, .46), (.24, .02, .012), (.55, .10, .02)), 'pull': ((.55, .50, .40), (.05, .10, .22), (.20, .012, .012), (.62, .32, .03)),
 'push': ((.05, .16, .12), (.66, .60, .48), (.50, .20, .02), (.38, .03, .03)), 'chisel': ((.68, .62, .50), (.38, .04, .03), (.05, .09, .20), (.60, .28, .02)),
 'chiselup': ((.04, .10, .20), (.70, .65, .54), (.20, .012, .012), (.45, .04, .02)), 'hammer': ((.03, .08, .20), (.62, .57, .46), (.05, .07, .15), (.05, .09, .20)),
 'draw': ((.72, .68, .58), (.72, .68, .58), (.50, .22, .02), (.50, .04, .02)), 'namaste': ((.02, .13, .07), (.55, .30, .03), (.35, .015, .02), (.40, .02, .03)),
 'lamp': ((.68, .64, .54), (.72, .68, .58), (.17, .012, .012), (.70, .66, .55)), 'boystand': ((.78, .74, .64), (.78, .74, .64), (.60, .22, .015), None), 'boyleap': ((.78, .74, .64), (.78, .74, .64), (.60, .22, .015), None), 'boypush': ((.78, .74, .64), (.78, .74, .64), (.60, .22, .015), None)}
KIND['namaste'] = 'woman'
def cloth_mat(name, col, border=None):
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']; b.inputs['Roughness'].default_value = .92; b.inputs['Sheen Weight'].default_value = .25; oi = N.new('ShaderNodeObjectInfo'); hs = N.new('ShaderNodeHueSaturation'); hr = N.new('ShaderNodeMapRange'); hr.inputs['To Min'].default_value = .475; hr.inputs['To Max'].default_value = .535; L.new(oi.outputs['Random'], hr.inputs['Value']); (None if border else L.new(hr.outputs[0], hs.inputs['Hue'])); hs.inputs['Saturation'].default_value = 1.12; hs.inputs['Value'].default_value = .85
    tc = N.new('ShaderNodeTexCoord'); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 14; n.inputs['Detail'].default_value = 6; L.new(tc.outputs['Object'], n.inputs['Vector']); r = N.new('ShaderNodeMapRange'); r.inputs['To Min'].default_value = .70; r.inputs['To Max'].default_value = 1.2; L.new(n.outputs['Fac'], r.inputs['Value'])
    x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; p, q = [i for i in x.inputs if i.type == 'RGBA']; p.default_value = (*col, 1); c = N.new('ShaderNodeCombineColor'); [L.new(r.outputs[0], c.inputs[i]) for i in range(3)]; L.new(c.outputs[0], q); L.new([o for o in x.outputs if o.type == 'RGBA'][0], hs.inputs['Color']); L.new(hs.outputs[0], b.inputs['Base Color'])
    w = N.new('ShaderNodeTexWave'); w.inputs['Scale'].default_value = 160; L.new(tc.outputs['Object'], w.inputs['Vector']); bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .08; bp.inputs['Distance'].default_value = .002; L.new(w.outputs['Fac'], bp.inputs['Height']); L.new(bp.outputs[0], b.inputs['Normal']); return m
def flat(name, col, rough=.8, metal=0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal; return m
def obj(name, V, F, m, smooth=True):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in V], [], F); me.materials.append(m); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    if smooth: me.shade_smooth()
    return o
def upd(): bpy.context.view_layer.update()
def build(pose):
    bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('bl_ext.user_default.mpfb', default_set=True)
    from bl_ext.user_default.mpfb.services.humanservice import HumanService
    sc = bpy.context.scene; q = P[pose]; kd = KIND.get(pose, 'man'); cs = COL[pose]
    info = HumanService._create_default_human_info_dict()
    info['phenotype'].update({'gender': 0.0 if kd == 'woman' else 1.0, 'age': .20 if kd == 'boy' else (.62 if pose == 'draw' else .48), 'muscle': .62 if kd == 'man' else .45, 'weight': .42, 'height': .5, 'proportions': .6, 'race': {'caucasian': .55, 'asian': .15, 'african': .30}})
    info['rig'] = 'default'; info['eyes'] = 'high-poly/high-poly.mhclo'; info['eyebrows'] = 'eyebrow001/eyebrow001.mhclo'
    info['hair'] = 'long01/long01.mhclo' if kd == 'woman' else 'short02/short02.mhclo'
    suit = 'female_casualsuit01' if kd == 'woman' else 'male_casualsuit02'; info['clothes'] = ['%s/%s.mhclo' % (suit, suit)]
    info['skin_mhmat'] = {'woman': 'young_asian_female/young_asian_female.mhmat'}.get(kd, 'young_asian_male/young_asian_male.mhmat'); info['skin_material_type'] = 'ENHANCED_SSS'
    st = HumanService.get_default_deserialization_settings(); st['scale'] = .1; body = HumanService.deserialize_from_dict(info, st)
    arm = [o for o in bpy.data.objects if o.type == 'ARMATURE'][0]; B = arm.pose.bones; bpy.context.view_layer.objects.active = arm; bpy.ops.object.mode_set(mode='POSE')
    for o in bpy.data.objects:                       # warm brown skin; plain handloom instead of the printed modern outfit
        if o.type != 'MESH': continue
        for sl in o.material_slots:
            if suit in o.name or suit in sl.material.name: sl.material = cloth_mat('shirt', cs[0], 1)
    import numpy as np
    for o in bpy.data.objects:
        if o.type == 'MESH' and ('short0' in o.name or 'long0' in o.name):
            for m in o.data.materials:
                b = m.node_tree.nodes.get('Principled BSDF') or next((n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None)
                if b:
                    for l in list(b.inputs['Base Color'].links): m.node_tree.links.remove(l)
                    b.inputs['Base Color'].default_value = (.010, .007, .005, 1); b.inputs['Roughness'].default_value = .75; b.inputs['Specular IOR Level'].default_value = .15
    for m in body.data.materials:
        stack = [m.node_tree]; seen = set()
        while stack:
            t = stack.pop()
            for n in t.nodes:
                if n.type == 'GROUP' and n.node_tree: stack.append(n.node_tree)
                im = getattr(n, 'image', None) if n.type == 'TEX_IMAGE' else None
                if im and im.colorspace_settings.name == 'sRGB' and im.name not in seen:
                    seen.add(im.name); im.scale(1024, 1024); px = np.empty(1024 * 1024 * 4, 'f'); im.pixels.foreach_get(px); px = px.reshape(-1, 4); px[:, :3] = px[:, :3] ** 1.25 * np.array([.62, .49, .39], 'f'); im.pixels.foreach_set(px.ravel()); im.update(); im.pack()
    for o in bpy.data.objects:
        if suit in o.name: dm = o.modifiers.new('loose', 'DISPLACE'); dm.strength = .014; dm.mid_level = 0
    upd(); W = lambda n, t=0: arm.matrix_world @ (B[n].tail if t else B[n].head)
    # ——— the drape, modelled in the rest pose, pinned at the waist ———
    hipz = W('upperleg01.L').z; waist = hipz + .10 * hipz / .95; hem = {'man': .22, 'boy': .20, 'woman': .025}[kd] * hipz / .95; dg = bpy.context.evaluated_depsgraph_get()
    pts = [];
    for o in bpy.data.objects:
        if o.type == 'MESH': ev = o.evaluated_get(dg); pts += [o.matrix_world @ v.co for v in ev.data.vertices]
    seg, nr = 96, 34
    def radius(z, a, pad):
        d = Vector((math.cos(a), math.sin(a))); c = [p for p in pts if abs(p.z - z) < .03 and abs(p.x) < .34 * hipz]
        return max([p.x * d.x + p.y * d.y for p in c] or [.12]) + pad
    rw = [radius(waist, 2 * math.pi * j / seg, .012) for j in range(seg)]; rh = [radius(hipz - .02, 2 * math.pi * j / seg, .03) for j in range(seg)]
    V, F = [], []
    for i in range(nr + 1):
        u = i / nr; z = waist + (hem - waist) * u
        for j in range(seg):
            a = 2 * math.pi * j / seg; f = min(1, u * 5); r = rw[j] * (1 - f) + max(rh[j], .15) * f + .05 * u + .014 * math.sin(a * 16) * min(1, u * 3); V.append((r * math.cos(a), r * math.sin(a), z))
    for i in range(nr):
        for j in range(seg): F.append((i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + (j + 1) % seg, (i + 1) * seg + j))
    dh = obj('drape', V, F, cloth_mat('dhoti', cs[1])); dh.data.materials.append(cloth_mat('border', cs[2]))
    for p in dh.data.polygons:
        if p.index // seg >= nr - (3 if kd == 'woman' else 2): p.material_index = 1
    pin = dh.vertex_groups.new(name='pin'); pin.add(list(range(seg * 3)), 1, 'ADD'); pin.add(list(range(seg * 3, seg * 5)), .4, 'ADD')
    g = dh.vertex_groups.new(name='spine05'); g.add(list(range(len(V))), 1, 'ADD')
    root = 'spine05' if 'spine05' in B else 'root'; dh.vertex_groups['spine05'].name = root; am = dh.modifiers.new('arm', 'ARMATURE'); am.object = arm; am.use_vertex_groups = True
    # ——— pose, eased in from rest so the cloth can follow ———
    names = [b.name for b in B]
    for b in B: b.rotation_mode = 'QUATERNION'; b.keyframe_insert('rotation_quaternion', frame=1); b.keyframe_insert('location', frame=1)
    if q['lean']:
        for n in ('spine04', 'spine03', 'spine02'): rot_world(arm, B[n], X, q['lean'] / 3); upd()
    for i, (sd, s) in enumerate((('L', 1), ('R', -1))):
        th, sh = q['legs'][i]; t, k = D3(s, *th), D3(s, *sh)
        for n in ('upperleg01.', 'upperleg02.'): aim(arm, B[n + sd], t); upd()
        for n in ('lowerleg01.', 'lowerleg02.'): aim(arm, B[n + sd], k); upd()
        if not q.get('sit') and k.z < -.8: aim(arm, B['foot.' + sd], Vector((s * .12, -1, -.45 if 'leap' not in pose else -1.2))); upd()
        ua, fa = q['arms'][i]; a, f = D3(s, *ua), D3(s, *fa)
        for n in ('upperarm01.', 'upperarm02.'): aim(arm, B[n + sd], a); upd()
        for n in ('lowerarm01.', 'lowerarm02.'): aim(arm, B[n + sd], f); upd()
        grip = 1.0 if q.get('prop') in ('chisel', 'sledge', 'stick') or pose == 'pull' else .35 if q.get('prop') in ('block', 'lamp') else .12 if pose in ('namaste', 'push', 'boypush') else .4
        for fi in range(2, 6):
            for j in (1, 2, 3):
                pb = B.get('finger%d-%d.%s' % (fi, j, sd))
                if pb and not (pose == 'point' and sd == 'R' and fi == 2): pb.rotation_quaternion = Matrix.Rotation(math.radians(62 * grip), 4, 'X').to_quaternion()
    for n in ('neck01', 'head'): rot_world(arm, B[n], X, q['head'] / 2); upd()
    for b in B: b.keyframe_insert('rotation_quaternion', frame=40); b.keyframe_insert('location', frame=40)
    bpy.ops.object.mode_set(mode='OBJECT')
    # ——— cloth: collides with the clothed legs ———
    for o in bpy.data.objects:
        if o.type == 'MESH' and (o == body or suit in o.name): o.modifiers.new('col', 'COLLISION'); o.collision.thickness_outer = .008; o.collision.cloth_friction = 12
    if q.get('sit') or q.get('kneel'):
        z = min(W(n + s, 1).z for n in ('foot.', 'lowerleg02.', 'upperleg02.') for s in 'LR') if 0 else None
    c = dh.modifiers.new('cloth', 'CLOTH'); c.settings.quality = 8; c.settings.mass = .25; c.settings.tension_stiffness = 12; c.settings.compression_stiffness = 10; c.settings.shear_stiffness = 5; c.settings.bending_stiffness = .25; c.settings.vertex_group_mass = 'pin'; c.settings.air_damping = 2
    c.collision_settings.distance_min = .008; c.collision_settings.use_self_collision = False; c.point_cache.frame_start = 1; c.point_cache.frame_end = 66
    for f in range(1, 67): sc.frame_set(f)
    upd(); dg = bpy.context.evaluated_depsgraph_get(); lo = min((o.matrix_world @ v.co).z for o in (body,) for v in o.evaluated_get(dg).data.vertices)
    # ——— waist cloth, shoulder cloth, turban or veil, wrapped on the posed body by ray casting ———
    out = []
    for o in [o for o in bpy.data.objects if o.type == 'MESH']:
        ev = o.evaluated_get(dg); me = bpy.data.meshes.new_from_object(ev, depsgraph=dg); me.transform(o.matrix_world); n = bpy.data.objects.new('b_' + o.name, me); sc.collection.objects.link(n); out.append(n)
    from mathutils.bvhtree import BVHTree
    tv, tf = [], []
    for o in out:
        if 'hair' in o.name or 'eye' in o.name: continue
        k = len(tv); tv += [v.co.copy() for v in o.data.vertices]; tf += [tuple(k + i for i in p.vertices) for p in o.data.polygons]
    T = BVHTree.FromPolygons(tv, tf)
    def hug(p, c, pad):       # push point p outward from centre c onto the clothed surface
        d = (p - c).normalized(); r = T.ray_cast(c + d * .60, -d, .60); return (r[0] + d * pad) if r[0] else p
    M = lambda n: arm.matrix_world @ B[n].matrix
    from doc_pose import Vector as _v
    def band(name, path, width, mat, pad=.012, up=None, folds=4):
        """path: list of (point, outward centre, width direction)"""
        V, F = [], []; nw = 9
        for i, (p, c, w) in enumerate(path):
            for j in range(nw): t = j / (nw - 1) - .5; h = hug(p + w * width * t, c + w * width * t, pad + .006 * (1 + math.sin(j * 2.4 + i * .15))); V.append(h)
        for i in range(len(path) - 1):
            for j in range(nw - 1): a = i * nw + j; F.append((a, a + 1, a + nw + 1, a + nw))
        o = obj(name, V, F, mat); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .006; ss = o.modifiers.new('ss', 'SUBSURF'); ss.levels = ss.render_levels = 1; return o
    sp = M(root); up = (arm.matrix_world @ B['spine03'].head - arm.matrix_world @ B[root].head).normalized(); ct = arm.matrix_world @ B[root].head
    ex = []
    sash = cloth_mat('sash', cs[2]); wc = ct + up * (.06 * hipz)
    bx = up.orthogonal().normalized(); by = up.cross(bx)
    ex.append(band('waist', [(wc + (bx * math.cos(a) + by * math.sin(a)) * .3, wc, up) for a in [2 * math.pi * i / 48 for i in range(49)]], .10 * hipz, sash, .010))
    ch = arm.matrix_world @ B['spine01'].head; fw = (Matrix.Rotation(0, 3, 'Z') @ -Y); fw = (fw - up * fw.dot(up)).normalized(); rt = up.cross(fw).normalized()
    # the uttariya: over the left shoulder, across the chest to the right hip, front and back
    path = []; sh = arm.matrix_world @ B['shoulder01.L'].tail; hp = ct - rt * 0
    sh = sh.lerp(arm.matrix_world @ B['neck01'].head, .42); lowp = wc + rt * .10 * (-1 if rt.dot(sh - ct) > 0 else 1); mid = (sh + lowp) / 2; ax = sh - lowp; ax = ax.normalized(); nrm = fw
    for i in range(61):
        a = 2 * math.pi * i / 60; c = mid; r1 = (sh - lowp).length * .5; p = c + (ax * math.cos(a) * r1 + nrm * math.sin(a) * .22); w = ax.cross(nrm).normalized(); path.append((p, c + ax * math.cos(a) * r1 * .55, w))
    if q.get('prop') not in ('block', 'sledge') and pose != 'boyleap': ex.append(band('uttariya', path, .17 * hipz if kd != 'woman' else .24 * hipz, sash if kd != 'woman' else dh.data.materials[0], .014))
    hd = arm.matrix_world @ B['head'].head; ht = arm.matrix_world @ B['head'].tail; hu = (ht - hd).normalized(); hc = hd + (ht - hd) * .62
    if cs[3] and kd == 'man':                           # turban: a rope of cloth wound in crossing layers
        tm = cloth_mat('turban', cs[3]); hx = hu.cross(fw).normalized(); hf = hx.cross(hu).normalized()
        if hf.dot(fw) < 0: hf = -hf
        L_ = (ht - hd).length; r0 = L_ * .52
        for k in range(7):
            tl = math.radians((-14, 12, -8, 16, -18, 6, 0)[k]); rr = L_ * (.155 - .006 * k); R_ = r0 * 1.12 * (1.0, 1.02, .98, .92, .84, .70, .45)[k]; cz = hc + hu * L_ * (.12 + .085 * k); V, F = [], []
            for i in range(40):
                a = 2 * math.pi * i / 40; e = hx * math.cos(a) * R_ * .92 + hf * math.sin(a) * R_ * 1.12; pz = cz + e + hu * math.sin(a) * math.tan(tl) * R_ * .6
                for j in range(10): b = 2 * math.pi * j / 10; V.append(pz + e.normalized() * rr * math.cos(b) * .8 + hu * rr * math.sin(b) * (1 + .12 * math.sin(a * 9 + k)))
            for i in range(40):
                for j in range(10): F.append((i * 10 + j, ((i + 1) % 40) * 10 + j, ((i + 1) % 40) * 10 + (j + 1) % 10, i * 10 + (j + 1) % 10))
            ex.append(obj('turban%d' % k, V, F, tm))
        import bmesh
        me = bpy.data.meshes.new('tcap'); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=24, v_segments=14, radius=1); bm.to_mesh(me); bm.free(); me.materials.append(tm); o = bpy.data.objects.new('tcap', me); sc.collection.objects.link(o)
        o.matrix_world = Matrix.Translation(hc + hu * L_ * .28) @ Matrix((hx * r0 * 1.02, hf * r0 * 1.2, hu * L_ * .56)).transposed().to_4x4(); ex.append(o)
    if kd == 'woman':                                   # the saree end drawn over the head and down the back
        V, F = [], []; L_ = (ht - hd).length; hx = hu.cross(fw).normalized(); nu, nv = 26, 24
        for i in range(nv + 1):
            for j in range(nu + 1):
                a = (j / nu - .5) * math.radians(236); u = i / nv
                if u < .45: ph = u / .45 * math.pi * .52; r = L_ * .66 * math.sin(max(.02, ph)); z = L_ * .80 * math.cos(ph); c = hc + hu * L_ * .06
                else: k = (u - .45) / .55; r = L_ * (.66 + .55 * k) ; z = -L_ * 2.6 * k; c = hc + hu * L_ * .06
                d = -fw * math.cos(a) + hx * math.sin(a); V.append(c + d * r * (1 + .03 * math.sin(j * 1.9)) + hu * z)
        for i in range(nv):
            for j in range(nu): a = i * (nu + 1) + j; F.append((a, a + 1, a + nu + 2, a + nu + 1))
        o = obj('veil', V, F, dh.data.materials[0]); o.data.materials.append(dh.data.materials[1]); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .006
        for p in o.data.polygons:
            if p.index % nu in (0, nu - 1): p.material_index = 1
        ex.append(o)
    # ——— tools ———
    from geo import lathe, boxv
    hL, hR = [arm.matrix_world @ B['wrist.' + s].tail for s in 'LR']; pr = q.get('prop'); steel, wd, stn = flat('steel', (.10, .10, .11), .45, .6), flat('wood', (.16, .08, .04)), flat('khondalite', (.24, .12, .08), .95)
    def rod(a, b, r, m, n=10):
        d = (b - a); t = d.normalized(); x = t.orthogonal().normalized(); y = t.cross(x); V = [p + (x * math.cos(2 * math.pi * i / n) + y * math.sin(2 * math.pi * i / n)) * r for p in (a, b) for i in range(n)]; ex.append(obj('tool', V, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(range(n)), tuple(range(n, 2 * n))], m, False))
    if pr == 'block':
        c = (hL + hR) / 2; c.z = max(ht.z + L_ * .52 if cs[3] else ht.z, min(hL.z, hR.z) - .02); v, f = boxv(-.30, -.20, 0, .30, .20, .24); ex.append(obj('load', [(x + c.x, y + hc.y, z + c.z) for x, y, z in v], [tuple(k) for k in f], stn, False))
    if pr == 'chisel': d = D3(1, -.1, 1, .05 if q.get('sit') else .18); rod(hL - d * .06, hL + d * .17, .011, steel); u_ = (hR - (arm.matrix_world @ B['lowerarm02.R'].tail)).normalized(); s_ = D3(1, 0, 1, 0); s_ = (s_ - u_ * s_.dot(u_)).normalized(); w_ = u_.cross(s_); rod(hR - w_ * .05, hR + w_ * .20, .014, wd); rod(hR + w_ * .18 - s_ * .07, hR + w_ * .18 + s_ * .07, .034, steel)
    if pr == 'sledge': c = (hL + hR) / 2; d = D3(1, 0, -.35, 1); rod(c - d * .25, c + d * .55, .017, wd); f_ = d.cross(X).normalized(); rod(c + d * .55 - f_ * .11, c + d * .55 + f_ * .11, .05, steel)
    if pr == 'stick': d = D3(1, .0, .35, -1); rod(hR - d * .10, hR + d * max(.1, (hR.z - lo) / abs(d.z)), .010, wd)
    if pr == 'lamp':
        c = (hL + hR) / 2 + Vector((0, -.03, .03)); v, f = lathe([(0, 0), (.035, 0), (.065, .03), (.07, .045), (.055, .035), (0, .02)], 20); ex.append(obj('lamp', [(x + c.x, y + c.y, z + c.z) for x, y, z in v], [tuple(k) for k in f], flat('clay', (.34, .11, .045))))
        fm = bpy.data.materials.new('flamep'); fm.use_nodes = True; bb = fm.node_tree.nodes['Principled BSDF']; bb.inputs['Emission Color'].default_value = (1, .5, .14, 1); bb.inputs['Emission Strength'].default_value = 30
        v, f = lathe([(0, 0), (.012, .012), (.013, .028), (.007, .05), (0, .07)], 10); ex.append(obj('flame', [(x + c.x, y + c.y, z + c.z + .035) for x, y, z in v], [tuple(k) for k in f], fm))
    # ——— join, ground, save ———
    dg = bpy.context.evaluated_depsgraph_get(); fin = []
    for o in ex: me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), depsgraph=dg); me.transform(o.matrix_world); n = bpy.data.objects.new('x', me); sc.collection.objects.link(n); fin.append(n)
    fin += out; keep = set(fin)
    for o in list(bpy.data.objects):
        if o not in keep: bpy.data.objects.remove(o)
    bpy.ops.object.select_all(action='DESELECT')
    for o in fin: o.select_set(True)
    bpy.context.view_layer.objects.active = fin[0]; bpy.ops.object.join(); o = bpy.context.object
    zs = sorted(v.co.z for v in o.data.vertices if v.co.z < 1.2); o.data.transform(Matrix.Translation((0, 0, -lo))); o.name = o.data.name = 'fig_' + pose
    print('FIG', pose, len(o.data.vertices), 'h %.2f' % max(v.co.z for v in o.data.vertices), flush=True)
    for im in bpy.data.images:
        if im.size[0] > 1024 and not im.is_dirty: im.scale(1024, 1024); im.pack()
    bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=OUT + pose + '.blend', compress=True)
if __name__ == '__main__':
    for p in (P if sys.argv[1] == 'all' else sys.argv[1].split(',')): build(p)
