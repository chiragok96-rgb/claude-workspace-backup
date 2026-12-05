# Drop-in replacement for people.figure_collection that yields real base-mesh characters.
#
# crowd() instances 5 source objects per pose set via geometry nodes, so swapping those 5 upgrades
# every figure in the film at once. Memory stays flat because instances share one mesh.
#
# Strategy: decimate ONCE, rig ONCE, then bake a static posed mesh per variant. Auto-weighting a
# 19k-vert body 25 times would take far longer than the render.
import bpy, math, random, sys
sys.path.insert(0, '/home/user/srimandir')
import basemesh_load, rig as RIG

_CACHE = {}


def _src(decimate=0.18):
    """one decimated, rigged body we can re-pose and bake from"""
    key = ('src', round(decimate, 3))
    if key in _CACHE:
        return _CACHE[key]
    tmp = bpy.data.collections.new('_p2_src')
    # must be in the view layer: rigging uses operators, which need an active object
    bpy.context.scene.collection.children.link(tmp)
    bod, J = basemesh_load.build(tmp, None, height=1.70, name='_p2_body')
    if decimate < 1.0:
        # left unapplied on purpose — _bake evaluates the depsgraph, which applies
        # decimate and the armature together without needing an operator
        dm = bod.modifiers.new('dec', 'DECIMATE')
        dm.ratio = decimate
    ao = RIG.build(tmp, J, [bod])
    _CACHE[key] = (bod, ao, J, tmp)
    return _CACHE[key]


def _garment_geo(h, kind, seed):
    """verts/faces for a crowd garment, in the body's own space"""
    rnd = random.Random(seed)
    if kind == 'sari':
        prof = [(.035, .112), (.20, .106), (.40, .103), (.56, .100),
                (.66, .104), (.73, .098), (.785, .072)]
    elif kind == 'kurta':
        prof = [(.30, .118), (.42, .112), (.55, .106), (.66, .110),
                (.745, .104), (.80, .070)]
    else:
        prof = [(.235, .116), (.33, .110), (.42, .104), (.50, .099), (.565, .092)]
    N = 20
    V, F = [], []
    ph = rnd.uniform(0, 6.28)
    for (zf, rf) in prof:
        z = h * zf; r = h * rf
        for i in range(N):
            a_ = 2 * math.pi * i / N
            w = 1.0 + 0.05 * math.cos(7 * a_ + ph)
            V.append((r * w * math.cos(a_), r * w * 0.87 * math.sin(a_), z))
    for srow in range(len(prof) - 1):
        for i in range(N):
            a_ = srow * N + i; b_ = srow * N + (i + 1) % N
            F.append((a_, b_, b_ + N, a_ + N))
    return V, F


def _head_geo(V, h, kind):
    """hair cap, jura and (for men) a beard, measured off the BAKED verts.

    Every crowd figure was bald, beardless and browless: _bake joined body + garment only.
    Faces point -Y, so the crown/nape keep is y > centre and the beard keep is y < centre.
    """
    hv = [v for v in V if v[2] > 0.905 * h]
    if not hv:
        return [], []
    cx = sum(p[0] for p in hv) / len(hv); cy = sum(p[1] for p in hv) / len(hv)
    zlo = min(p[2] for p in hv); zhi = max(p[2] for p in hv)
    rx = max((max(p[0] for p in hv) - min(p[0] for p in hv)) / 2, .02) * 1.05
    ry = max((max(p[1] for p in hv) - min(p[1] for p in hv)) / 2, .02) * 1.05
    cz = zlo + .58 * (zhi - zlo); rz = (zhi - cz) * 1.04
    OV, OF = [], []

    def dome(ox, oy, oz, ax, ay, az, keep=None, nu=16, nv=9):
        base = len(OV); loc = []
        for j in range(nv + 1):
            vv = math.pi * j / nv
            for i in range(nu):
                uu = 2 * math.pi * i / nu
                loc.append((ox + ax * math.sin(vv) * math.cos(uu),
                            oy + ay * math.sin(vv) * math.sin(uu),
                            oz + az * math.cos(vv)))
        ff = []
        for j in range(nv):
            for i in range(nu):
                a = j * nu + i; b = j * nu + (i + 1) % nu
                ff.append((a, b, b + nu, a + nu))
        if keep:
            ff = [f for f in ff if keep(tuple(sum(loc[i][k] for i in f) / 4 for k in range(3)))]
        OV.extend(loc); OF.extend(tuple(i + base for i in f) for f in ff)

    dome(cx, cy, cz, rx, ry, rz, keep=lambda c: c[2] > cz + .25 * rz or c[1] > cy - .10 * ry)
    dome(cx, cy + .55 * ry, zhi - .02 * rz, .50 * rx, .48 * ry, .44 * rz, nu=12, nv=7)   # jura
    if kind != 'sari':
        jv = [v for v in V if 0.858 * h < v[2] < 0.905 * h]
        if jv:
            jx = sum(p[0] for p in jv) / len(jv); jy = sum(p[1] for p in jv) / len(jv)
            jz = sum(p[2] for p in jv) / len(jv)
            jrx = max((max(p[0] for p in jv) - min(p[0] for p in jv)) / 2, .02) * 1.02
            jry = max((max(p[1] for p in jv) - min(p[1] for p in jv)) / 2, .02) * 1.02
            dome(jx, jy, jz + .006 * h, jrx, jry, .055 * h,
                 keep=lambda c: c[1] < jy + .15 * jry, nu=14, nv=8)
    else:
        # a long plait down the nape
        dome(cx, cy + .80 * ry, cz - 1.9 * rz, .42 * rx, .40 * ry, 2.1 * rz, nu=10, nv=8)
    return OV, OF


def _bake(bod, name, coll, h, kind, seed, skin, cloth, hair=None):
    """Evaluate the posed body, scale to height, and JOIN the garment into the same mesh.

    The garment cannot be a separate object: crowd() instances the collection with
    'Separate Children', so any extra object becomes another instance choice and ends up
    scattered on the ground on its own.
    """
    dg = bpy.context.evaluated_depsgraph_get()
    ev = bod.evaluated_get(dg)
    src = bpy.data.meshes.new_from_object(ev, depsgraph=dg)

    zs = [v.co.z for v in src.vertices]
    lo, hi = (min(zs), max(zs)) if zs else (0.0, 1.0)
    sf = h / max(hi - lo, 1e-4)
    V = [(v.co.x * sf, v.co.y * sf, (v.co.z - lo) * sf) for v in src.vertices]
    F = [tuple(p.vertices) for p in src.polygons]
    nbody = len(F)

    gv, gf = _garment_geo(h, kind, seed)
    off = len(V)
    V += gv
    F += [tuple(i + off for i in f) for f in gf]
    ncloth = len(F)

    hv, hf = _head_geo(V[:nbody], h, kind)
    off = len(V)
    V += hv
    F += [tuple(i + off for i in f) for f in hf]

    me = bpy.data.meshes.new(name)
    me.from_pydata(V, [], F); me.validate(verbose=False); me.update()
    ob = bpy.data.objects.new(name, me)
    coll.objects.link(ob)
    ob.data.materials.append(skin)
    ob.data.materials.append(cloth)
    ob.data.materials.append(hair or cloth)
    for i, p in enumerate(me.polygons):
        p.use_smooth = True
        if i >= ncloth:
            p.material_index = 2
        elif i >= nbody:
            p.material_index = 1
    bpy.data.meshes.remove(src)
    return ob


def figure_collection(M, name='figures', pose='stand', kinds=('dhoti', 'sari', 'kurta', 'dhoti', 'sari'),
                      decimate=0.18):
    """same signature as people.figure_collection, but every figure is the real base mesh"""
    bod, ao, J, _tmp = _src(decimate)
    RIG.pose(ao, {'stand': 'stand', 'namaste': 'stand', 'walk': 'stand',
                  'pull': 'haul', 'bhoga': 'carry', 'dance': 'stand'}.get(pose, 'stand'))
    bpy.context.view_layer.update()
    c = bpy.data.collections.new(name)      # not linked to the scene: instancing only
    for i, k in enumerate(kinds):
        # NOT hash(): Python randomises str hashing per process, so every render worker would
        # build a differently-proportioned crowd and the figures would pop at every chunk seam.
        nseed = sum((ci + 1) * (j + 3) for j, ci in enumerate(name.encode())) % 97
        h = random.Random(i + nseed).uniform(1.55, 1.78)
        _bake(bod, f'{name}_{k}{i}', c, h, k, i + 7,
              M.get('skin2') or M['skin'], M['garment'], M.get('hair'))
    return c


SKIN_TEX = '/home/user/srimandir/mhskin/skins/young_lightskinned_male_diffuse3.png'


def skin_mat(M):
    """the real CC0 skin photo mapped through the base mesh UVs, with AO/cavity shading over it"""
    m = bpy.data.materials.new('skin2'); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value = .52
    if 'Specular IOR Level' in b.inputs: b.inputs['Specular IOR Level'].default_value = .18
    if 'Subsurface Weight' in b.inputs: b.inputs['Subsurface Weight'].default_value = .04

    import os
    if os.path.exists(SKIN_TEX):
        img = bpy.data.images.load(SKIN_TEX, check_existing=True)
        tex = nt.nodes.new('ShaderNodeTexImage'); tex.image = img
        uv = nt.nodes.new('ShaderNodeUVMap'); uv.uv_map = 'UVMap'
        nt.links.new(uv.outputs['UV'], tex.inputs['Vector'])
        tint = nt.nodes.new('ShaderNodeMixRGB'); tint.blend_type = 'MULTIPLY'
        tint.inputs['Fac'].default_value = 1.0
        tint.inputs['Color2'].default_value = (.955, .885, .825, 1)
        nt.links.new(tex.outputs['Color'], tint.inputs['Color1'])
        # occlusion and cavity off the mesh, multiplied over the photo
        geo = nt.nodes.new('ShaderNodeNewGeometry')
        ao = nt.nodes.new('ShaderNodeAmbientOcclusion'); ao.samples = 8
        ao.inputs['Distance'].default_value = .07
        cav = nt.nodes.new('ShaderNodeMapRange')
        cav.inputs['From Min'].default_value = .42; cav.inputs['From Max'].default_value = .58
        cav.inputs['To Min'].default_value = .6; cav.clamp = True
        nt.links.new(geo.outputs['Pointiness'], cav.inputs['Value'])
        mul = nt.nodes.new('ShaderNodeMath'); mul.operation = 'MULTIPLY'
        nt.links.new(ao.outputs['AO'], mul.inputs[0]); nt.links.new(cav.outputs['Result'], mul.inputs[1])
        gam = nt.nodes.new('ShaderNodeMath'); gam.operation = 'POWER'; gam.inputs[1].default_value = .45
        nt.links.new(mul.outputs[0], gam.inputs[0])
        sh = nt.nodes.new('ShaderNodeMixRGB'); sh.blend_type = 'MULTIPLY'
        sh.inputs['Fac'].default_value = .55
        nt.links.new(tint.outputs['Color'], sh.inputs['Color1'])
        nt.links.new(gam.outputs[0], sh.inputs['Color2'])
        nt.links.new(sh.outputs['Color'], b.inputs['Base Color'])
    else:
        b.inputs['Base Color'].default_value = (.46, .30, .20, 1)
    M['skin2'] = m
    return m


def army(M, C, PP, hide=None, seed=18, n_col=18):
    """Eighteen raiding columns of real figures.

    The v3 army was a merged mesh of hexagonal posts with a blob head and a box spear — about
    2700 of them. Merging real 3.5k-vert bodies would be 9.4M verts, so each column is an
    instanced crowd on a point grid instead, parented to an animated empty.
    """
    import random as _r
    rnd = _r.Random(seed)
    figs = figure_collection(M, 'figs_army', 'walk',
                             ('dhoti', 'kurta', 'dhoti', 'kurta', 'dhoti'))
    # Raiders read as a mass, not individuals — but a mass of unarmed bodies reads as rocks from
    # the shot's altitude, so each one carries a raised spear.
    for ob in figs.objects:
        me = ob.data
        zs = [v.co.z for v in me.vertices]
        h = (max(zs) - min(zs)) if zs else 1.7
        nv = len(me.vertices)
        sv, sf = [], []
        sx, sy = 0.30 * h / 1.7, -0.06 * h / 1.7
        shaft = [(-.012, -.012), (.012, -.012), (.012, .012), (-.012, .012)]
        for zz in (0.18 * h, 1.95 * h):
            for dx, dy in shaft:
                sv.append((sx + dx, sy + dy, zz))
        for i in range(4):
            sf.append((i, (i + 1) % 4, (i + 1) % 4 + 4, i + 4))
        b0 = len(sv)
        sv += [(sx, sy - .010, 1.95 * h), (sx + .030, sy, 1.95 * h),
               (sx, sy + .010, 1.95 * h), (sx, sy, 2.14 * h)]
        sf += [(b0, b0 + 1, b0 + 3), (b0 + 1, b0 + 2, b0 + 3), (b0 + 2, b0, b0 + 3)]
        me.vertices.add(len(sv))
        for i, co in enumerate(sv):
            me.vertices[nv + i].co = co
        me.update()
        bm_v = [list(p.vertices) for p in me.polygons]
        nvt = [tuple(i + nv for i in f) for f in sf]
        allv = [tuple(v.co) for v in me.vertices]
        mats_ = [p.material_index for p in me.polygons]
        new = bpy.data.meshes.new(ob.name + '_m')
        new.from_pydata(allv, [], bm_v + nvt); new.validate(); new.update()
        for i, p in enumerate(new.polygons):
            p.use_smooth = i < len(bm_v)
        old = ob.data; ob.data = new; bpy.data.meshes.remove(old)
        ob.data.materials.clear()
        ob.data.materials.append(M['dark_army'])
    out = []
    for k in range(n_col):
        ang = math.radians(-15 + k * (210 / (n_col - 1)) + rnd.uniform(-4, 4))
        r0 = 720 + rnd.uniform(-60, 60)
        r1 = 205 + rnd.uniform(-10, 25)
        pts = []
        for row in range(24):
            wdt = min(9, 3 + row // 2)
            for col in range(wdt):
                pts.append((-row * 1.8 + rnd.uniform(-.35, .35),
                            (col - (wdt - 1) / 2) * 1.2 + rnd.uniform(-.25, .25), 0.0))
        ob = PP.crowd(f'army{k}', pts, figs, C, bob=.05, face=math.pi / 2, spread=.18)
        ob.rotation_euler = (0, 0, ang + math.pi)
        cx, cy = 25, 0
        d = (math.cos(ang), math.sin(ang))
        fps = bpy.context.scene.render.fps
        for t, r in ((49.0, r0), (53.4, r1 + 60), (56.0, r1)):
            ob.location = (cx + d[0] * r, cy + d[1] * r, .2)
            ob.keyframe_insert('location', frame=int(fps * t))
        if hide: hide(ob, 48.9, 60.2)
        # tall banners: from the camera height of this shot a 1.7 m figure is a few pixels,
        # so the columns need something vertical to read as an advancing army
        bV, bF = [], []
        for row in range(2, 24, 6):
            for sgn in (1, -1):
                bx, by = -row * 1.8, sgn * 2.4
                o0 = len(bV)
                bV += [(bx - .05, by - .05, 0), (bx + .05, by - .05, 0), (bx + .05, by + .05, 0), (bx - .05, by + .05, 0),
                       (bx - .05, by - .05, 5.2), (bx + .05, by - .05, 5.2), (bx + .05, by + .05, 5.2), (bx - .05, by + .05, 5.2),
                       (bx + .05, by - .02, 4.0), (bx + 2.0, by - .02, 4.0), (bx + 2.0, by + .02, 5.2), (bx + .05, by + .02, 5.2)]
                bF += [(o0+0,o0+1,o0+5,o0+4),(o0+1,o0+2,o0+6,o0+5),(o0+2,o0+3,o0+7,o0+6),(o0+3,o0+0,o0+4,o0+7),
                       (o0+8,o0+9,o0+10,o0+11)]
        bm = bpy.data.meshes.new(f'army{k}_ban'); bm.from_pydata(bV, [], bF); bm.validate(); bm.update()
        bo = bpy.data.objects.new(f'army{k}_ban', bm); C.objects.link(bo)
        bo.data.materials.append(M['dark_army']); bo.parent = ob
        out.append(ob)
    return out
