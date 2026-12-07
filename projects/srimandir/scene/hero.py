# The sevayat who climbs the gandi and changes the flag, built on the real base mesh.
#
# He is ~20% of frame height at t=76, so he cannot be the jointed-tube figure: this is the shot the
# owner named. Body + hair + jura + beard + moustache + brows + eyes + tilak are skinned to the rig
# at rest, so one armature carries the whole head through the climb.
import bpy, math, sys
sys.path.insert(0, '/home/user/srimandir')
import basemesh_load, rig as RIG, dress
from mathutils import Matrix

R = math.radians


def _pb(name, base, rough=.6, spec=.5):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*base, 1)
    b.inputs['Roughness'].default_value = rough
    if 'Specular IOR Level' in b.inputs:
        b.inputs['Specular IOR Level'].default_value = spec
    return m


def mats(M):
    """the materials dress.py expects, which live only in the look-dev scene otherwise"""
    d = {'hair2': ((.0135, .0092, .0078), .74, .05),
         'tilak': ((.86, .83, .74), .88, .06),
         'sclera': ((.74, .72, .70), .16, .62),
         'iris': ((.108, .058, .026), .22, .70),
         'pupil': ((.006, .005, .005), .26, .60),
         'cloth2': ((.88, .86, .80), .86, .18),
         'dhoti_red': ((.40, .085, .065), .84, .18)}
    for k, (c, r, sp) in d.items():
        if k not in M:
            M[k] = _pb(k, c, r, sp)
    return M


def _dome(name, cx, cy, cz, rx, ry, rz, mat, coll, keep=None, nu=22, nv=12):
    """half-ellipsoid shell; `keep` culls faces whose centre fails the test"""
    V, F = [], []
    for j in range(nv + 1):
        v = math.pi * j / nv
        for i in range(nu):
            u = 2 * math.pi * i / nu
            V.append((cx + rx * math.sin(v) * math.cos(u),
                      cy + ry * math.sin(v) * math.sin(u),
                      cz + rz * math.cos(v)))
    for j in range(nv):
        for i in range(nu):
            a = j * nu + i; b = j * nu + (i + 1) % nu
            F.append((a, b, b + nu, a + nu))
    if keep:
        F = [f for f in F if keep(tuple(sum(V[i][k] for i in f) / len(f) for k in range(3)))]
    me = bpy.data.meshes.new(name); me.from_pydata(V, [], F); me.validate(); me.update()
    ob = bpy.data.objects.new(name, me); coll.objects.link(ob)
    if mat: ob.data.materials.append(mat)
    for p in me.polygons: p.use_smooth = True
    return ob


def head_pieces(coll, M, h=1.70):
    """hair cap + jura, measured off the base mesh head (face is -Y, nape +Y)"""
    k = h / 1.70
    hair = M.get('hair2') or M.get('hair')
    out = []
    # skull cap: tight to the crown, stopping at the hairline so the forehead and tilak stay clear
    out.append(_dome('sev_hair', 0, .008 * k, 1.600 * k, .0985 * k, .1045 * k, .1095 * k, hair, coll,
                     keep=lambda c: c[2] > 1.642 * k or c[1] > -.022 * k, nu=26, nv=14))
    # the jura every Jagannath sevayat wears: small, high, set back off the crown
    out.append(_dome('sev_jura', 0, .052 * k, 1.688 * k, .040 * k, .038 * k, .036 * k, hair, coll, nu=14, nv=9))
    return out


def build(M, coll, h=1.78):
    """a single rigged sevayat; returns (armature, [meshes])"""
    k = h / 1.70
    mats(M)
    skin = M.get('skin2') or M['skin']
    bod, J = basemesh_load.build(coll, skin, height=h, name='sev_body')
    bod.modifiers.new('sub', 'SUBSURF').render_levels = 1
    extra = []
    for fn in (dress.beard, dress.brows, dress.tilak):
        try:
            extra += [o for o in fn(coll, J, M, h=h, body=bod) or [] if o]
        except Exception as e:
            print('hero: skipped', fn.__name__, e, flush=True)
    try:
        extra += [o for o in dress.eyes(coll, J, M, h=h) or [] if o]
    except Exception as e:
        print('hero: skipped eyes', e, flush=True)
    extra += head_pieces(coll, M, h)
    garm = []

    # kachha dhoti, modelled not simulated: a cloth sim cannot be stepped inside the 1561-object
    # temple scene without evaluating the whole depsgraph 110 times
    cm = M.get('cloth2') or M.get('garment') or skin
    gm = M.get('gamucha') or M.get('cloth_saf') or cm
    # Kachha dhoti. The first version had 6 rings, so automatic weights stretched it between the
    # thigh bones into a flat sheet and he read as nude; it needs rows close enough together that
    # each one is dominated by a single bone.
    waist, hem = .565, .300
    N, ROWS = 28, 18
    V, F = [], []
    for r_ in range(ROWS + 1):
        u = r_ / ROWS
        zf = waist + (hem - waist) * u
        rf = .116 + .018 * math.sin(math.pi * min(u * 1.5, 1.0)) - .014 * u
        for i in range(N):
            a = 2 * math.pi * i / N
            w = 1 + .045 * math.cos(6 * a + u * 1.4)
            V.append((rf * h * w * math.cos(a), rf * h * w * .90 * math.sin(a), zf * h))
    for sgi in range(ROWS):
        for i in range(N):
            a = sgi * N + i; b = sgi * N + (i + 1) % N
            F.append((a, b, b + N, a + N))
    # tucked rear panel (the kachha pleat) so the silhouette is not a plain cone
    me = bpy.data.meshes.new('sev_dhoti'); me.from_pydata(V, [], F); me.validate(); me.update()
    dh = bpy.data.objects.new('sev_dhoti', me); coll.objects.link(dh); dh.data.materials.append(cm)
    for p in me.polygons: p.use_smooth = True
    garm.append((dh, 'pelvis'))

    # red wrapped panel over the dhoti, as in the reference
    rm = M.get('dhoti_red') or cm
    pv, pf = [], []
    for r_ in range(10):
        u = r_ / 9.0
        zf = .560 + (.360 - .560) * u
        rf = (.126 - .010 * u) * h
        for i in range(10):
            a = math.radians(-58 + 116 * i / 9)
            pv.append((rf * math.cos(a), rf * .90 * math.sin(a), zf * h))
    for sgi in range(9):
        for i in range(9):
            a = sgi * 10 + i
            pf.append((a, a + 1, a + 11, a + 10))
    pme = bpy.data.meshes.new('sev_panel'); pme.from_pydata(pv, [], pf); pme.validate(); pme.update()
    po = bpy.data.objects.new('sev_panel', pme); coll.objects.link(po); po.data.materials.append(rm)
    for p in pme.polygons: p.use_smooth = True
    garm.append((po, 'pelvis'))

    # gamucha over the left shoulder, the one flash of colour on him
    gv, gf = [], []
    for t in range(13):
        u = t / 12.0
        cx = (-.075 + .030 * u) * h
        cz = (.805 - .300 * u) * h
        cy = (-.004 - .018 * math.sin(math.pi * u)) * h
        wx, wy = .034 * h, .010 * h * (1 + .5 * u)
        o0 = len(gv)
        gv += [(cx - wx, cy - wy, cz), (cx + wx, cy - wy, cz), (cx + wx, cy + wy, cz), (cx - wx, cy + wy, cz)]
        if t:
            for q in range(4):
                a = o0 - 4 + q; b = o0 - 4 + (q + 1) % 4
                gf.append((a, b, b + 4, a + 4))
    gme = bpy.data.meshes.new('sev_gam'); gme.from_pydata(gv, [], gf); gme.validate(); gme.update()
    go = bpy.data.objects.new('sev_gam', gme); coll.objects.link(go); go.data.materials.append(gm)
    for p in gme.polygons: p.use_smooth = True
    garm.append((go, 'chest'))

    ao = RIG.build(coll, J, [bod] + extra, name='sev_rig')
    # Garments are bone-parented, not skinned. Bone-heat weighting gave each closed garment shell
    # to a single limb bone, which crushed the dhoti to a flat sheet and threw the red panel up
    # onto the shoulder. Rigid follow of the hips and chest is both correct and predictable.
    bpy.context.view_layer.update()
    for ob, bn in garm:
        pb = ao.pose.bones.get(bn)
        if not pb:
            continue
        ob.parent = ao
        ob.parent_type = 'BONE'
        ob.parent_bone = bn
        ob.matrix_parent_inverse = (ao.matrix_world @ pb.matrix
                                    @ Matrix.Translation((0, pb.length, 0))).inverted()
    return ao, [bod] + extra + [o for o, _b in garm]


# climb cycle: the reaching arm nearly straight overhead, the other pulling in at the chest;
# the driving knee high, the other leg extended on the stone
UP_A, DN_A = (-158, 10), (-74, -58)
UP_L, DN_L = (74, -96), (6, -14)
TOP = [('pelvis', 2, 0, 0), ('spine_low', -3, 0, 0), ('neck', 10, 0, 0), ('head', 6, 0, 0),
       ('clav_L', 0, 0, -16), ('arm_L', -168, 0, 12), ('fore_L', -6, 0, 0),
       ('clav_R', 0, 0, 16), ('arm_R', -168, 0, -12), ('fore_R', -6, 0, 0),
       ('thigh_L', 4, 0, 4), ('shin_L', -8, 0, 0), ('thigh_R', -4, 0, -4), ('shin_R', -6, 0, 0)]


def climber(M, coll, path, t0, t1, t_top, hide=None, fps=None):
    """drop-in for people.climber, with the real figure"""
    fps = fps or bpy.context.scene.render.fps
    F = lambda t: int(round(fps * t))
    ao, obs = build(M, coll)
    RIG.pose(ao, 'stand')
    bpy.context.view_layer.update()
    # the base mesh faces -Y; the old tube figure faced +Y, so the path's rotations need a half turn
    for t, x, y, z, rotz in path:
        ao.location = (x, y, z)
        ao.rotation_euler = (R(14) if t < t_top else 0, 0, rotz + math.pi)
        ao.keyframe_insert('location', frame=F(t))
        ao.keyframe_insert('rotation_euler', frame=F(t))

    def key(bn, x, y, z, fr):
        pb = ao.pose.bones.get(bn)
        if not pb: return
        pb.rotation_mode = 'XYZ'
        pb.rotation_euler = (R(x), R(y), R(z))
        pb.keyframe_insert('rotation_euler', frame=fr)

    t, kk = t0, 0
    while t <= t1 + .5:
        fr = F(t)
        if t >= t_top:
            for bn, x, y, z in TOP: key(bn, x, y, z, fr)
        else:
            ph = kk % 2
            for S, up in (('L', ph), ('R', 1 - ph)):
                a1, a2 = (UP_A if up else DN_A)
                key(f'clav_{S}', 0, 0, (-14 if S == 'L' else 14), fr)
                key(f'arm_{S}', a1, 0, (12 if S == 'L' else -12), fr)
                key(f'fore_{S}', a2, 0, 0, fr)
            for S, up in (('L', 1 - ph), ('R', ph)):
                l1, l2 = (UP_L if up else DN_L)
                key(f'thigh_{S}', l1, 0, (6 if S == 'L' else -6), fr)
                key(f'shin_{S}', l2, 0, 0, fr)
            key('pelvis', 6 + (4 if ph else -4), 0, 0, fr)
            key('spine_low', -6, 0, 0, fr); key('neck', 16, 0, 0, fr); key('head', 8, 0, 0, fr)
        t += .45; kk += 1
    for o in [ao] + obs:
        if hide: hide(o, t0 - .1)
    return ao
