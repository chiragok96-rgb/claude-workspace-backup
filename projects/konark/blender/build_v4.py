# Konark Sun Temple, procedurally, for the storyboard (Blender 5, metres, x = east, y = north, z = up).
# Run: /home/user/bpyenv/bin/python build.py   → konark.blend
import bpy, math, random, os, sys
from mathutils import Vector, Matrix
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from geo import *
import temple as TP

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
R = random.Random(1250)
CT = coll('temple'); CW = coll('world'); CX = coll('extras')

# ———————————————————————————— materials ————————————————————————————
def img(name, cs='sRGB'):
    im = bpy.data.images.load(os.path.join(HERE, name)); im.colorspace_settings.name = cs; return im

def khondalite(name, tint=(.62, .55, .47), rough=.9, carve=0.0, scale=.35, dark=1.0):
    """weathered khondalite: real rock albedo/normal (Poly Haven rock_wall_09), box-projected, tinted dark;
    carve > 0 adds a deep relief pattern (friezes of figures/scrolls) as bump"""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; L = nt.links; b = N['Principled BSDF']
    tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (scale, scale, scale); L.new(tc.outputs['Object'], mp.inputs[0])
    if scale: mp.inputs['Scale'].default_value = (1.6, 1.6, 1.6)
    d = N.new('ShaderNodeTexImage'); d.image = img('rock_wall_09_diff.jpg'); d.projection = 'BOX'; d.projection_blend = .3; L.new(mp.outputs[0], d.inputs[0])
    n = N.new('ShaderNodeTexImage'); n.image = img('rock_wall_09_nor.jpg', 'Non-Color'); n.projection = 'BOX'; n.projection_blend = .3; L.new(mp.outputs[0], n.inputs[0])
    hsv = N.new('ShaderNodeHueSaturation'); hsv.inputs['Saturation'].default_value = .36; hsv.inputs['Value'].default_value = 1.0 * dark;
    flat = N.new('ShaderNodeMix'); flat.data_type = 'RGBA'; flat.inputs['Factor'].default_value = .55; flat.inputs['B'].default_value = (.29, .265, .24, 1); L.new(d.outputs['Color'], hsv.inputs['Color'])
    tint_n = N.new('ShaderNodeMix'); tint_n.data_type = 'RGBA'; tint_n.blend_type = 'MULTIPLY'; tint_n.inputs['Factor'].default_value = 1
    L.new(hsv.outputs['Color'], flat.inputs['A']); L.new(flat.outputs['Result'], tint_n.inputs['A']); tint_n.inputs['B'].default_value = (*tint, 1)
    # large-scale weathering: dark streaks running down, lighter sun-bleached patches
    gp = N.new('ShaderNodeNewGeometry'); st = N.new('ShaderNodeMapping'); st.inputs['Scale'].default_value = (.9, .9, .05); L.new(gp.outputs['Position'], st.inputs[0])
    sn = N.new('ShaderNodeTexNoise'); sn.inputs['Scale'].default_value = 1.7; sn.inputs['Detail'].default_value = 4; L.new(st.outputs[0], sn.inputs['Vector'])
    sr = N.new('ShaderNodeMapRange'); sr.inputs['From Min'].default_value = .4; sr.inputs['From Max'].default_value = .72; sr.inputs['To Min'].default_value = 1.12; sr.inputs['To Max'].default_value = .42; L.new(sn.outputs['Fac'], sr.inputs['Value'])
    mul = N.new('ShaderNodeMix'); mul.data_type = 'RGBA'; mul.blend_type = 'MULTIPLY'; mul.inputs['Factor'].default_value = 1
    L.new(tint_n.outputs['Result'], mul.inputs['A']); cc = N.new('ShaderNodeCombineColor'); [L.new(sr.outputs['Result'], cc.inputs[i]) for i in range(3)]; L.new(cc.outputs[0], mul.inputs['B'])
    # height patina: khondalite blackens with height (the 'Black Pagoda'), dark ochre lower down
    hz = N.new('ShaderNodeSeparateXYZ'); L.new(gp.outputs['Position'], hz.inputs[0])
    hn = N.new('ShaderNodeTexNoise'); hn.inputs['Scale'].default_value = .35; hn.inputs['Detail'].default_value = 3; L.new(gp.outputs['Position'], hn.inputs['Vector'])
    ha = N.new('ShaderNodeMath'); ha.operation = 'MULTIPLY_ADD'; ha.inputs[1].default_value = 9.0; L.new(hn.outputs['Fac'], ha.inputs[0]); L.new(hz.outputs['Z'], ha.inputs[2])
    hr = N.new('ShaderNodeMapRange'); hr.inputs['From Min'].default_value = 12; hr.inputs['From Max'].default_value = 62; hr.inputs['To Min'].default_value = 1.0; hr.inputs['To Max'].default_value = .5; L.new(ha.outputs[0], hr.inputs['Value'])
    hc = N.new('ShaderNodeCombineColor'); [L.new(hr.outputs['Result'], hc.inputs[i]) for i in range(3)]
    pm = N.new('ShaderNodeMix'); pm.data_type = 'RGBA'; pm.blend_type = 'MULTIPLY'; pm.inputs['Factor'].default_value = 1
    L.new(mul.outputs['Result'], pm.inputs['A']); L.new(hc.outputs[0], pm.inputs['B']); mul = pm
    L.new(mul.outputs['Result'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = rough
    nm = N.new('ShaderNodeNormalMap'); nm.inputs['Strength'].default_value = .7; L.new(n.outputs['Color'], nm.inputs['Color'])
    if carve > 0:
        # carved frieze: rows of rounded figures/medallions (voronoi cells inside brick courses) + scrolls (wave)
        cm = N.new('ShaderNodeMapping'); cm.inputs['Scale'].default_value = (1.6, 1.6, 1.6); L.new(gp.outputs['Position'], cm.inputs[0])
        br = N.new('ShaderNodeTexBrick'); br.inputs['Scale'].default_value = 1.0; br.inputs['Mortar Size'].default_value = .05; br.offset = .5; br.squash = 1; L.new(cm.outputs[0], br.inputs['Vector'])
        vo = N.new('ShaderNodeTexVoronoi'); vo.feature = 'SMOOTH_F1'; vo.inputs['Scale'].default_value = 3.2; L.new(cm.outputs[0], vo.inputs['Vector'])
        vr = N.new('ShaderNodeMapRange'); vr.inputs['From Min'].default_value = .0; vr.inputs['From Max'].default_value = .5; vr.inputs['To Min'].default_value = 1; vr.inputs['To Max'].default_value = 0; L.new(vo.outputs['Distance'], vr.inputs['Value'])
        wv = N.new('ShaderNodeTexWave'); wv.inputs['Scale'].default_value = 2.4; wv.inputs['Distortion'].default_value = 5; wv.inputs['Detail'].default_value = 4; L.new(cm.outputs[0], wv.inputs['Vector'])
        a1 = N.new('ShaderNodeMath'); a1.operation = 'MULTIPLY'; L.new(vr.outputs['Result'], a1.inputs[0]); L.new(br.outputs['Fac'], a1.inputs[1])
        a2 = N.new('ShaderNodeMath'); a2.operation = 'MULTIPLY_ADD'; a2.inputs[1].default_value = .35; L.new(wv.outputs['Fac'], a2.inputs[0]); L.new(a1.outputs[0], a2.inputs[2])
        bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = carve; bp.inputs['Distance'].default_value = .06; L.new(a2.outputs[0], bp.inputs['Height']); L.new(nm.outputs['Normal'], bp.inputs['Normal'])
        L.new(bp.outputs['Normal'], b.inputs['Normal'])
        ao = N.new('ShaderNodeMapRange'); ao.inputs['To Min'].default_value = .55; ao.inputs['To Max'].default_value = 1.05; L.new(a2.outputs[0], ao.inputs['Value'])
        m2 = N.new('ShaderNodeMix'); m2.data_type = 'RGBA'; m2.blend_type = 'MULTIPLY'; m2.inputs['Factor'].default_value = 1; L.new(mul.outputs['Result'], m2.inputs['A'])
        c2 = N.new('ShaderNodeCombineColor'); [L.new(ao.outputs['Result'], c2.inputs[i]) for i in range(3)]; L.new(c2.outputs[0], m2.inputs['B']); L.new(m2.outputs['Result'], b.inputs['Base Color'])
    else:
        L.new(nm.outputs['Normal'], b.inputs['Normal'])
    # build glow (driven by object colour R: 1 = normal, 0 = glowing gold) — used for "this is being built" beats
    oi = N.new('ShaderNodeObjectInfo'); sp = N.new('ShaderNodeSeparateColor'); L.new(oi.outputs['Color'], sp.inputs[0])
    inv = N.new('ShaderNodeMath'); inv.operation = 'SUBTRACT'; inv.inputs[0].default_value = 1; L.new(sp.outputs[0], inv.inputs[1])
    k = N.new('ShaderNodeMath'); k.operation = 'MULTIPLY'; k.inputs[1].default_value = 2.2; L.new(inv.outputs[0], k.inputs[0])
    b.inputs['Emission Color'].default_value = (1.0, .62, .22, 1); L.new(k.outputs[0], b.inputs['Emission Strength'])
    return m

M = {}
M['stone'] = khondalite('khondalite', (.57, .51, .45))
M['dark'] = khondalite('khondalite_dark', (.42, .38, .345), dark=.8)
M['carve'] = khondalite('carved', (.61, .54, .47), carve=.9)
M['lite'] = khondalite('khondalite_lite', (.67, .60, .52), dark=1.05)
M['frieze'] = khondalite('frieze', (.61, .54, .47), carve=1.3)
M['whitewash'] = M['stone']; M['ochre'] = M['dark']; M['ochre_y'] = M['dark']; M['kalasha'] = M['lite']; M['iron'] = mat_basic('iron', (.08, .075, .07), .45, .8)
M['gold'] = mat_emit('goldline', (1.0, .72, .3), 18.0)
M['red'] = mat_emit('redline', (1.0, .12, .04), 22.0)
M['torch'] = mat_emit('torch', (1.0, .5, .15), 60.0)
M['forge'] = mat_emit('forge', (1.0, .35, .06), 25.0)
M['moonboy'] = mat_basic('silhouette', (.02, .018, .016), .9)
M['wood'] = mat_basic('wood', (.22, .13, .07), .7)
M['sail'] = mat_basic('sail', (.75, .68, .55), .8)
M['cloth'] = [mat_basic('cl%d' % i, c, .8) for i, c in enumerate([(.75, .72, .65), (.6, .25, .05), (.55, .08, .04), (.7, .55, .3), (.35, .1, .05)])]
M['skin'] = mat_basic('skin', (.28, .15, .09), .6)

# sand: Poly Haven aerial sand, world-projected, with wind ripples
def sand_mat():
    m = bpy.data.materials.new('sand'); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; L = nt.links; b = N['Principled BSDF']
    gp = N.new('ShaderNodeNewGeometry'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.12, .12, .12); L.new(gp.outputs['Position'], mp.inputs[0])
    d = N.new('ShaderNodeTexImage'); d.image = img('aerial_sand_diff.jpg'); L.new(mp.outputs[0], d.inputs[0])
    mp2 = N.new('ShaderNodeMapping'); mp2.inputs['Scale'].default_value = (.037, .037, .037); mp2.inputs['Rotation'].default_value = (0, 0, .7); L.new(gp.outputs['Position'], mp2.inputs[0])
    d2 = N.new('ShaderNodeTexImage'); d2.image = d.image; L.new(mp2.outputs[0], d2.inputs[0])
    vn = N.new('ShaderNodeTexNoise'); vn.inputs['Scale'].default_value = .02; vn.inputs['Detail'].default_value = 2; L.new(gp.outputs['Position'], vn.inputs['Vector'])
    vr = N.new('ShaderNodeMapRange'); vr.inputs['From Min'].default_value = .42; vr.inputs['From Max'].default_value = .58; L.new(vn.outputs['Fac'], vr.inputs['Value'])
    dm = N.new('ShaderNodeMix'); dm.data_type = 'RGBA'; L.new(vr.outputs['Result'], dm.inputs['Factor']); L.new(d.outputs['Color'], dm.inputs['A']); L.new(d2.outputs['Color'], dm.inputs['B'])
    n = N.new('ShaderNodeTexImage'); n.image = img('aerial_sand_nor.jpg', 'Non-Color'); L.new(mp.outputs[0], n.inputs[0])
    hsv = N.new('ShaderNodeHueSaturation'); hsv.inputs['Value'].default_value = .9; hsv.inputs['Saturation'].default_value = 1.25;
    tn = N.new('ShaderNodeMix'); tn.data_type = 'RGBA'; tn.blend_type = 'MULTIPLY'; tn.inputs['Factor'].default_value = 1; tn.inputs['B'].default_value = (1.0, .84, .62, 1); L.new(d.outputs['Color'], hsv.inputs['Color'])
    big = N.new('ShaderNodeTexNoise'); big.inputs['Scale'].default_value = .004; big.inputs['Detail'].default_value = 3; L.new(gp.outputs['Position'], big.inputs['Vector'])
    mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; L.new(big.outputs['Fac'], mx.inputs['Factor']); L.new(hsv.outputs['Color'], tn.inputs['A']); L.new(dm.outputs['Result'], hsv.inputs['Color']); L.new(tn.outputs['Result'], mx.inputs['A']); mx.inputs['B'].default_value = (.78, .62, .44, 1)
    L.new(mx.outputs['Result'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .93
    n2 = N.new('ShaderNodeTexImage'); n2.image = n.image; L.new(mp2.outputs[0], n2.inputs[0])
    nmx = N.new('ShaderNodeMix'); nmx.data_type = 'RGBA'; L.new(vr.outputs['Result'], nmx.inputs['Factor']); L.new(n.outputs['Color'], nmx.inputs['A']); L.new(n2.outputs['Color'], nmx.inputs['B'])
    nm = N.new('ShaderNodeNormalMap'); nm.inputs['Strength'].default_value = .55; L.new(nmx.outputs['Result'], nm.inputs['Color'])
    wv = N.new('ShaderNodeTexWave'); wv.inputs['Scale'].default_value = 1.1; wv.inputs['Distortion'].default_value = 7; wv.inputs['Detail'].default_value = 3; L.new(gp.outputs['Position'], wv.inputs['Vector'])
    bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .18; bp.inputs['Distance'].default_value = .02; L.new(wv.outputs['Fac'], bp.inputs['Height']); L.new(nm.outputs['Normal'], bp.inputs['Normal'])
    L.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m
M['sand'] = sand_mat()

def water_mat():
    m = bpy.data.materials.new('sea'); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links; b = N['Principled BSDF']
    b.inputs['Base Color'].default_value = (.01, .045, .055, 1); b.inputs['Roughness'].default_value = .05; b.inputs['IOR'].default_value = 1.333
    at = N.new('ShaderNodeAttribute'); at.attribute_name = 'foam'
    rm = N.new('ShaderNodeMapRange'); rm.inputs['From Min'].default_value = .5; rm.inputs['From Max'].default_value = .8; L.new(at.outputs['Fac'], rm.inputs['Value'])
    mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs['A'].default_value = (.01, .045, .055, 1); mx.inputs['B'].default_value = (.8, .82, .8, 1); L.new(rm.outputs['Result'], mx.inputs['Factor']); L.new(mx.outputs['Result'], b.inputs['Base Color'])
    return m
M['water'] = water_mat()

# ———————————————————————————— terrain, sea, river ————————————————————————————
SHORE_X = 230.0
RIVER = [(1400, 60), (300, 150), (120, 165), (-60, 190), (-260, 260), (-520, 400), (-900, 560), (-1500, 700), (-2600, 900)]   # north of the temple
def river_d(x, y):
    d = 1e9
    for (ax, ay), (bx, by) in zip(RIVER, RIVER[1:]):
        vx, vy, wx, wy = bx - ax, by - ay, x - ax, y - ay; u = max(0, min(1, (wx * vx + wy * vy) / (vx * vx + vy * vy)))
        d = min(d, math.hypot(wx - u * vx, wy - u * vy))
    return d
def ground(x, y):
    r = math.hypot(x, y)
    def sm(a, b, v): v = max(0, min(1, (v - a) / (b - a))); return v * v * (3 - 2 * v)
    h = .25 + sm(70, 220, r) * (1.4 + math.sin(x * .013 + y * .007) * 1.1 + math.sin(x * .031 - y * .023) * .45 + math.sin(y * .05 + x * .004) * .25)
    h += 3.0 * sm(300, 1200, r) * (1 + math.sin(x * .004 + 1.3) * math.cos(y * .003))
    h -= max(0, x - SHORE_X) * .07 * (1 + sm(SHORE_X, SHORE_X + 60, x))
    h -= 7.0 * math.exp(-(river_d(x, y) / 38) ** 2)
    return h
def terrain():
    S, n = 7000.0, 360
    V, Fc = [], []
    for j in range(n + 1):
        for i in range(n + 1):
            u, v = i / n * 2 - 1, j / n * 2 - 1
            x = math.copysign(abs(u) ** 1.9, u) * S / 2; y = math.copysign(abs(v) ** 1.9, v) * S / 2
            V.append((x, y, ground(x, y)))
    for j in range(n):
        for i in range(n):
            a = j * (n + 1) + i; Fc.append((a, a + 1, a + n + 2, a + n + 1))
    ob = mesh_obj('terrain', V, Fc, M['sand'], CW, smooth=True); return ob
TERR = terrain()
# the foundation pit (dug for line 6), cut out of the terrain with a boolean shown only for that beat
pit = mesh_obj('pit_cutter', *boxv(-47, -25, -14, 40, 25, 6), None, CW); pit.hide_render = True; pit.display_type = 'WIRE'
bm = TERR.modifiers.new('pit', 'BOOLEAN'); bm.object = pit; bm.operation = 'DIFFERENCE'; bm.solver = 'EXACT'; bm.show_render = bm.show_viewport = False
pitwall = mesh_obj('pit_walls', *merge([boxv(-46.8, -24.8, -14, 39.8, -24.6, .32), boxv(-46.8, 24.6, -14, 39.8, 24.8, .32), boxv(-46.8, -24.8, -14, -46.6, 24.8, .32), boxv(39.6, -24.8, -14, 39.8, 24.8, .32), boxv(-46.8, -24.8, -14.2, 39.8, 24.8, -14)]), M['sand'], CX)

def sea():
    bpy.ops.mesh.primitive_plane_add(size=2, location=(0, 0, -.25)); ob = bpy.context.object; ob.name = 'sea'
    for c in ob.users_collection: c.objects.unlink(ob)
    CW.objects.link(ob)
    oc = ob.modifiers.new('ocean', 'OCEAN'); oc.geometry_mode = 'GENERATE'; oc.spatial_size = 300; oc.repeat_x = 6; oc.repeat_y = 12; oc.resolution = 12
    oc.wave_scale = 1.6; oc.choppiness = 1.0; oc.wind_velocity = 9; oc.wave_alignment = .5; oc.wave_direction = math.radians(180); oc.use_foam = True; oc.foam_layer_name = 'foam'; oc.foam_coverage = .05
    ob.data.materials.append(M['water'])
    dg = bpy.context.evaluated_depsgraph_get(); ev = ob.evaluated_get(dg); me = ev.to_mesh()
    xs = [(ob.matrix_world @ v.co).x for v in me.vertices]; ys = [(ob.matrix_world @ v.co).y for v in me.vertices]; ev.to_mesh_clear()
    ob.location.x += (SHORE_X - 40) - min(xs); ob.location.y -= (min(ys) + max(ys)) / 2
    bpy.ops.mesh.primitive_plane_add(size=60000, location=(30000 + SHORE_X + 1500, 0, -.35)); far = bpy.context.object; far.name = 'far_sea'; far.data.materials.append(M['water'])
    for c in far.users_collection: c.objects.unlink(far)
    CW.objects.link(far)
    # river water: a ribbon under the channel
    rv = []; rf = []
    pts = []
    for (ax, ay), (bx, by) in zip(RIVER, RIVER[1:]):
        L_ = math.hypot(bx - ax, by - ay); k = max(2, int(L_ / 25))
        for s in range(k): u = s / k; pts.append((ax + (bx - ax) * u, ay + (by - ay) * u))
    pts.append(RIVER[-1])
    for i, (x, y) in enumerate(pts):
        j = min(i + 1, len(pts) - 1); i0 = max(i - 1, 0); dx, dy = pts[j][0] - pts[i0][0], pts[j][1] - pts[i0][1]; l = math.hypot(dx, dy) or 1
        nx, ny = -dy / l * 60, dx / l * 60; rv += [(x + nx, y + ny, -.3), (x - nx, y - ny, -.3)]
        if i: a = 2 * (i - 1); rf.append((a, a + 1, a + 3, a + 2))
    mesh_obj('river', rv, rf, M['water'], CW)
    return ob
SEA = sea()

# sky (Nishita) + sun; set per shot by shot.py
w = bpy.data.worlds.new('sky'); sc.world = w; w.use_nodes = True; nt = w.node_tree
SKY = nt.nodes.new('ShaderNodeTexSky'); SKY.sky_type = 'MULTIPLE_SCATTERING'; SKY.sun_disc = True; SKY.air_density = 1.2; SKY.aerosol_density = 2.2
BG = nt.nodes['Background']; BG.inputs['Strength'].default_value = .1; nt.links.new(SKY.outputs[0], BG.inputs[0])
bpy.ops.object.light_add(type='SUN'); SUN = bpy.context.object; SUN.name = 'sun'; SUN.data.angle = math.radians(.6)
bpy.ops.object.light_add(type='SUN'); MOON = bpy.context.object; MOON.name = 'moon'; MOON.data.angle = math.radians(.5); MOON.data.color = (.62, .72, 1.0); MOON.data.energy = 0
ms = sc.world.mist_settings

# ———————————————————————————— the temple (v3: real Konark proportions) ————————————————————————————
# Axis east–west. One chariot platform carries the deula (west) and the jagamohana (east); 24 wheels,
# 12 a side, each ~3.4 m, nearly the full height of the 4 m platform wall; a 4–6 m walkway on top
# (where people stand and take pictures); the east stair with the seven horses; and the Natamandira on
# its own carved platform further east.
PX0, PX1, PHW, PH = -40.0, 32.0, 18.0, 4.0
DX, JX = -20.5, 14.0
NX, NHW, NPH = 62.0, 10.5, 4.2
WR = 1.66                         # wheel rim radius → ~3.45 m overall
WZ = 2.05                         # wheel centre height
WXS = [PX0 + 4.4 + i * 5.72 for i in range(12)]
plinth_parts = []

def moulded_box(name, x0, y0, x1, y1, prof, coll, parts):
    for z0, z1, o, mt in prof:
        ob = mesh_obj('%s_%.2f' % (name, z0), *boxv(x0 - o, y0 - o, z0, x1 + o, y1 + o, z1), M[mt], coll); bevel(ob, .035); parts.append(ob)

PROF = [(0, .28, .75, 'stone'), (.28, .62, .48, 'frieze'), (.62, .74, .6, 'lite'), (.74, 3.5, 0, 'carve'),
        (3.5, 3.68, .38, 'lite'), (3.68, PH, .62, 'stone')]
def plinth():
    moulded_box('plinth', PX0, -PHW, PX1, PHW, PROF, CT, plinth_parts)
    # between the wheels: projecting pilaster frames holding a carved figure niche (the famous panels)
    for s in (-1, 1):
        for i in range(13):
            x = (WXS[0] - 2.86) + i * 5.72
            y = s * (PHW + .02)
            fr = mesh_obj('niche_%d_%d' % (s, i), *merge([boxv(x - .92, y - .34, .74, x - .66, y + .34, 3.5), boxv(x + .66, y - .34, .74, x + .92, y + .34, 3.5),
                                                          boxv(x - 1.02, y - .42, 3.18, x + 1.02, y + .42, 3.5), boxv(x - 1.02, y - .42, .74, x + 1.02, y + .42, 1.02)]), M['lite'], CT)
            bevel(fr, .03); plinth_parts.append(fr)
    # the west (rear) wall gets niches too
    for j in range(5):
        y = -PHW + 4 + j * 7.0; x = PX0 - .02
        fr = mesh_obj('niche_w_%d' % j, *merge([boxv(x - .34, y - .92, .74, x + .34, y - .66, 3.5), boxv(x - .34, y + .66, .74, x + .34, y + .92, 3.5), boxv(x - .42, y - 1.02, 3.18, x + .42, y + 1.02, 3.5)]), M['lite'], CT); plinth_parts.append(fr)
    # east stair: 9 m wide, eleven risers, carved side walls (ramps) — the horses stand either side of it
    nst = 11; run = .62
    for i in range(nst):
        st = mesh_obj('stair_%d' % i, *boxv(PX1 + .2 + i * run, -4.5, 0, PX1 + .2 + (i + 1) * run + .3, 4.5, PH - (i + .5) * PH / nst), M['stone'], CT); bevel(st, .025); plinth_parts.append(st)
    for s in (-1, 1):
        L_ = nst * run + .4
        sw2 = mesh_obj('stairramp_%d' % s, [(PX1, s * 4.5, 0), (PX1 + L_, s * 4.5, 0), (PX1 + L_, s * 5.4, 0), (PX1, s * 5.4, 0), (PX1, s * 4.5, PH + .5), (PX1 + L_, s * 4.5, 1.0), (PX1 + L_, s * 5.4, 1.0), (PX1, s * 5.4, PH + .5)],
                       [(0, 1, 2, 3), (4, 7, 6, 5), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], M['carve'], CT)
        plinth_parts.append(sw2)
    # a low kerb round the top walkway, so the deck reads as a deck
    for (a, b, c, d) in [(PX0 + .1, -PHW + .1, PX1 - .1, -PHW + .45), (PX0 + .1, PHW - .45, PX1 - .1, PHW - .1), (PX0 + .1, -PHW + .1, PX0 + .45, PHW - .1)]:
        k = mesh_obj('kerb', *boxv(a, b, PH, c, d, PH + .32), M['lite'], CT); bevel(k, .03); plinth_parts.append(k)
plinth()

# ——— the Natamandira: its own high carved platform, pillared hall, pidha roof ———
nata = []
moulded_box('nplinth', NX - NHW, -NHW, NX + NHW, NHW, [(z0 * NPH / PH, z1 * NPH / PH, o, m) for z0, z1, o, m in PROF], CT, nata)
for s in (-1, 1):
    for i in range(5):
        x = NX - NHW + 2.1 + i * 4.2
        fr = mesh_obj('nniche_%d_%d' % (s, i), *merge([boxv(x - .9, s * NHW - .34, .78, x - .64, s * NHW + .34, 3.7), boxv(x + .64, s * NHW - .34, .78, x + .9, s * NHW + .34, 3.7), boxv(x - 1.0, s * NHW - .42, 3.36, x + 1.0, s * NHW + .42, 3.7)]), M['lite'], CT); nata.append(fr)
for side in (-1, 1):   # stairs on the west (towards the horses) and the east
    for i in range(8):
        x0 = NX + side * (NHW + .15 + i * .62)
        st = mesh_obj('nstair_%d_%d' % (side, i), *boxv(min(x0, x0 + side * .92), -3.2, 0, max(x0, x0 + side * .92), 3.2, NPH - (i + .5) * NPH / 8), M['stone'], CT); nata.append(st)
for i in range(5):
    for j in range(5):
        if 0 < i < 4 and 0 < j < 4 and not (i == 2 and j == 2): continue
        x, y = NX - NHW + 1.6 + i * (2 * NHW - 3.2) / 4, -NHW + 1.6 + j * (2 * NHW - 3.2) / 4
        p = mesh_obj('npil_%d_%d' % (i, j), *merge([boxv(x - .55, y - .55, NPH, x + .55, y + .55, NPH + .6), boxv(x - .42, y - .42, NPH + .6, x + .42, y + .42, NPH + 6.4), boxv(x - .6, y - .6, NPH + 6.4, x + .6, y + .6, NPH + 7.0)]), M['carve'], CT)
        bevel(p, .03); nata.append(p)
z = NPH + 7.0; w = NHW + .4
for k, (dw, h, mt) in enumerate([(0, .5, 'stone'), (.5, .45, 'lite')]):
    ob = mesh_obj('nroof_base%d' % k, *boxv(NX - w - dw, -w - dw, z, NX + w + dw, w + dw, z + h), M[mt], CT); bevel(ob, .04); nata.append(ob); z += h
w = NHW * .98
for t, n in enumerate((5, 4)):
    for k in range(n):
        ob = mesh_obj('npidha_%d_%d' % (t, k), [(x + NX, y, zz) for x, y, zz in prism(TP.plan(w, .3), z, z + .8)[0]], prism(TP.plan(w, .3), z, z + .8)[1], M['stone'], CT); bevel(ob, .05); nata.append(ob)
        ob = mesh_obj('npidhak_%d_%d' % (t, k), [(x + NX, y, zz) for x, y, zz in prism(TP.plan(w * .92, .3), z + .8, z + 1.05)[0]], prism(TP.plan(w * .92, .3), z + .8, z + 1.05)[1], M['dark'], CT); nata.append(ob)
        z += 1.05; w -= NHW * .075
    if t == 0:
        ob = mesh_obj('nkanthi', [(x + NX, y, zz) for x, y, zz in prism(TP.plan(w * .8, .3), z, z + 1.3)[0]], prism(TP.plan(w * .8, .3), z, z + 1.3)[1], M['carve'], CT); nata.append(ob); z += 1.3; w *= .92
gh = lathe([(w * 1.0, 0), (w * .9, .7), (w * .7, 1.6), (w * .45, 2.2), (w * .3, 2.5)], 48, TP.rib_amalaka(24, .05))
nata.append(mesh_obj('nghanta', [(x + NX, y, zz + z) for x, y, zz in gh[0]], gh[1], M['stone'], CT, smooth=True))
am = lathe([(w * .25, 0), (w * .42, .35), (w * .46, .7), (w * .4, 1.0), (w * .2, 1.2)], 48, TP.rib_amalaka(24, .1))
nata.append(mesh_obj('namalaka', [(x + NX, y, zz + z + 2.5) for x, y, zz in am[0]], am[1], M['stone'], CT, smooth=True))
ka = lathe([(.12, 0), (.4, .2), (.55, .5), (.48, .75), (.24, .9), (.32, 1.0), (.04, 1.3)], 24)
nata.append(mesh_obj('nkalasha', [(x + NX, y, zz + z + 3.7) for x, y, zz in ka[0]], ka[1], M['lite'], CT, smooth=True))
for o in nata: o.name = 'nata_' + o.name

# ——— stone figures (real base-mesh bodies, baked in stone): niche panels, the jagamohana's musicians ———
sys.path.insert(0, '/home/user/srimandir')
import people as PP, people2 as P2
PP.people_mats(M); P2.skin_mat(M)
# Odia skin, not the pale end of the stock ramp: at storyboard distance the light tones read as unclothed
_r = [n for n in M['skin2'].node_tree.nodes if n.type == 'VALTORGB'][0].color_ramp
_tones = [(.66, .50, .38), (.60, .45, .33), (.55, .40, .29), (.50, .36, .26), (.45, .32, .23), (.41, .29, .21), (.37, .26, .19)]
for _e, _c in zip(_r.elements, _tones): _e.color = (*_c, 1)
STONE_M = {'skin': M['lite'], 'skin2': M['lite'], 'garment': M['lite'], 'hair': M['lite']}
STAT = P2.figure_collection(STONE_M, 'statue_src', 'stand', kinds=('sari', 'dhoti', 'sari', 'kurta', 'sari'))
STAT_MESHES = [o.data for o in STAT.objects]
for me in STAT_MESHES:
    me.materials.clear(); me.materials.append(M['lite'])
    for p in me.polygons: p.material_index = 0
figs = []
_MED = None
def place_fig(name, x, y, z, h, rotz, k=0):
    # carved lotus medallion in the niche (petal rim + boss), never a human figure
    global _MED
    if _MED is None:
        pr = [(0, .0), (.5, .0), (.55, .05), (.56, .1), (.5, .13), (.36, .14), (.3, .2), (.18, .24), (.0, .26)]
        V, Fc = lathe(pr, 48, TP.rib_amalaka(16, .04)); _MED = mesh_obj('lotus_med_src', V, Fc, M['carve'], CT, smooth=True).data
        bpy.data.objects['lotus_med_src'].hide_render = True; bpy.data.objects['lotus_med_src'].hide_viewport = True
    ob = bpy.data.objects.new(name, _MED); ob.location = (x, y, z + h * .52); s = h / 1.25; ob.scale = (s, s, s)
    ob.rotation_euler = (math.pi / 2, 0, rotz + math.pi / 2); CT.objects.link(ob); figs.append(ob); return ob
for s in (-1, 1):
    for i in range(13):
        place_fig('nfig_%d_%d' % (s, i), (WXS[0] - 2.86) + i * 5.72, s * (PHW - .12), 1.04, 2.0, math.pi / 2 if s > 0 else -math.pi / 2, i)
    for i in range(5):
        place_fig('nnfig_%d_%d' % (s, i), NX - NHW + 2.1 + i * 4.2, s * (NHW - .12), 1.08, 2.1, math.pi / 2 if s > 0 else -math.pi / 2, i + 2)

# ——— wheels: 24, twelve a side; the sundial detail is on every one (linked duplicates) ———
def ring(profile, seg):
    rings = [[(r * math.cos(2 * math.pi * i / seg), r * math.sin(2 * math.pi * i / seg), z) for i in range(seg)] for r, z in profile]
    return loft(rings, False, False)
def spoke_quad(a, w0, w1, L0, L1, z0, z1):
    ca, sa = math.cos(a), math.sin(a)
    quad = [(L0, -w0), (L1, -w1), (L1, w1), (L0, w0)]
    return prism([(x * ca - y * sa, x * sa + y * ca) for x, y in quad], z0, z1)
def wheel_mesh():
    """Konark wheel, built in the XY plane (axle = z), face towards +z. ~3.45 m. Hub ≈ 20 % of the diameter,
    8 broad spokes with a medallion at mid-length, 8 slender spokes with one bead, a carved rim band with a
    beaded outer edge and a scalloped inner edge, and a projecting axle cap with its pin."""
    P = []; R0 = WR
    # rim: outer tyre band (raised), carved middle band (recessed), inner lip
    P.append(ring([(R0 - .02, -.26), (R0 + .06, -.26), (R0 + .1, -.18), (R0 + .1, .2), (R0 + .06, .26), (R0 - .02, .26)], 128))
    P.append(ring([(R0 - .02, .26), (R0 - .02, .19), (R0 - .3, .19), (R0 - .3, .26), (R0 - .36, .26), (R0 - .36, -.24), (R0 - .02, -.24)], 128))
    for i in range(64):                                   # beads on the outer edge
        a = i / 64 * 2 * math.pi; P.append(lathe([(0, -.045), (.045, -.025), (.045, .025), (0, .045)], 8, x0=(R0 + .04) * math.cos(a), y0=(R0 + .04) * math.sin(a), z0=.24))
    for i in range(40):                                   # leaf/scroll lozenges in the carved band
        a = (i + .5) / 40 * 2 * math.pi; r = R0 - .16
        P.append(lathe([(0, 0), (.07, .02), (.06, .06), (0, .075)], 10, lambda th, z: 1 + .5 * abs(math.cos(th)), x0=r * math.cos(a), y0=r * math.sin(a), z0=.18))
    for i in range(32):                                   # scallops on the inner edge
        a = i / 32 * 2 * math.pi; r = R0 - .36
        P.append(lathe([(0, -.1), (.075, -.08), (.075, .14), (0, .18)], 10, x0=r * math.cos(a), y0=r * math.sin(a)))
    # hub: lotus boss, radius .36 (≈ 21 % of the diameter)
    P.append(lathe([(.0, -.3), (.3, -.3), (.36, -.2), (.36, .14), (.31, .24), (.2, .3), (0, .32)], 64, lambda th, z: 1 + .07 * abs(math.cos(8 * th))))
    for i in range(16):                                   # lotus petals round the boss
        a = i / 16 * 2 * math.pi
        P.append(lathe([(0, 0), (.06, .02), (.05, .06), (0, .07)], 8, lambda th, z: 1 + .9 * abs(math.cos(th)), x0=.31 * math.cos(a), y0=.31 * math.sin(a), z0=.2))
    # axle: projecting drum, cap, pin
    P.append(lathe([(.17, .3), (.17, .62), (.23, .66), (.23, .78), (.16, .84), (0, .86)], 32))
    pin = boxv(-.035, -.27, .67, .035, .27, .74); P.append(pin)
    for i in range(16):
        a = i / 16 * 2 * math.pi; ca, sa = math.cos(a), math.sin(a)
        if i % 2 == 0:
            P.append(spoke_quad(a, .11, .16, .3, R0 - .32, -.17, .17))
            r = .98; mx, my = r * ca, r * sa                # medallion at mid-length, carved rings + boss
            P.append(lathe([(0, .17), (.22, .17), (.245, .2), (.245, .24), (.21, .26), (.16, .25), (.13, .29), (.06, .31), (0, .32)], 40, lambda th, z: 1 + .05 * math.cos(10 * th), x0=mx, y0=my))
            for k in range(10):
                b = k / 10 * 2 * math.pi; P.append(lathe([(0, 0), (.03, .015), (.03, .03), (0, .04)], 6, x0=mx + .19 * math.cos(b), y0=my + .19 * math.sin(b), z0=.25))
        else:
            V, Fc = lathe([(.042, 0), (.042, 1)], 10)
            Vr = []
            for x, y, z in V:
                r = .3 + z * (R0 - .32 - .3); Vr.append((r * ca - x * sa, r * sa + x * ca, y))
            P.append((Vr, Fc))
            P.append(lathe([(0, -.075), (.08, -.035), (.08, .035), (0, .075)], 12, x0=.98 * ca, y0=.98 * sa))
    V, Fc = merge(P)
    V = [(x, z, y) for x, y, z in V]                       # stand it up: axle → +y (face looks along +y)
    me = bpy.data.meshes.new('wheel'); me.from_pydata(V, [], Fc); me.validate(); me.update()
    for p in me.polygons: p.use_smooth = False
    return me
WHEEL = wheel_mesh(); WHEEL.materials.append(M['lite'])
wheels = []
for k, s in enumerate((-1, 1)):
    for i in range(12):
        ob = bpy.data.objects.new('wheel_%s%02d' % ('S' if s < 0 else 'N', i), WHEEL); CT.objects.link(ob)
        ob.location = (WXS[i], s * (PHW + .5), WZ); ob.rotation_euler = (0, 0, math.pi if s < 0 else 0)
        bv = ob.modifiers.new('bevel', 'BEVEL'); bv.width = .012; bv.segments = 1
        wheels.append(ob)
HERO = [w for w in wheels if w.name == 'wheel_S09'][0]

# ——— horses: seven harnessed chariot horses striding east, either side of the stair ———
from mathutils import Euler
def metaball_mesh(name, elems, res=.05, thr=.6):
    mb = bpy.data.metaballs.new(name); mb.resolution = res; mb.render_resolution = res; mb.threshold = thr
    for kind, co, r, sz, rot in elems:
        e = mb.elements.new(type=kind); e.co = co; e.radius = r
        if kind in ('CAPSULE', 'ELLIPSOID'): e.size_x, e.size_y, e.size_z = sz
        if rot: e.rotation = Euler(rot).to_quaternion()
    ob = bpy.data.objects.new(name + '_mb', mb); bpy.context.scene.collection.objects.link(ob)
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg)); me.name = name
    bpy.data.objects.remove(ob); bpy.data.metaballs.remove(mb)
    for p in me.polygons: p.use_smooth = True
    return me
def leg(E, hip, knee, fet, hoof, r):
    """a horse leg as three tapering capsules between joints (x fwd, z up)"""
    def cap(a, b, ra):
        mx, mz = (a[0] + b[0]) / 2, (a[2] + b[2]) / 2; L_ = math.hypot(b[0] - a[0], b[2] - a[2])
        ang = math.atan2(b[2] - a[2], b[0] - a[0])
        E.append(('CAPSULE', (mx, a[1], mz), ra, (L_ / 2, 1, 1), (0, -ang, 0)))
    cap(hip, knee, r); cap(knee, fet, r * .55); cap(fet, hoof, r * .5)
    E.append(('BALL', knee, r * .72, None, None)); E.append(('ELLIPSOID', (hoof[0] + .03, hoof[1], hoof[2] + .02), r * .62, (1.1, 1, .8), None))
def horse_mesh():
    D = math.radians; E = []
    E += [('ELLIPSOID', (0, 0, 1.55), .5, (1.55, .78, .82), None),             # barrel
          ('ELLIPSOID', (.72, 0, 1.6), .52, (.8, .86, 1.0), None),              # chest / shoulder
          ('ELLIPSOID', (-.74, 0, 1.62), .55, (.95, .86, .92), None),           # quarters
          ('ELLIPSOID', (-.95, 0, 1.92), .35, (.9, .8, .7), None),              # croup
          ('CAPSULE', (1.08, 0, 2.22), .3, (.46, 1, 1), (0, D(-62), 0)),        # neck (arched, strong)
          ('ELLIPSOID', (1.0, 0, 2.5), .2, (1.2, .5, .7), (0, D(-55), 0)),      # crest
          ('CAPSULE', (1.46, 0, 2.5), .17, (.3, 1, 1), (0, D(58), 0)),          # head, nose tucked down
          ('ELLIPSOID', (1.62, 0, 2.2), .15, (1.0, .9, .9), None),              # muzzle
          ('BALL', (1.33, .09, 2.88), .07, None, None), ('BALL', (1.33, -.09, 2.88), .07, None, None),
          ('CAPSULE', (-1.4, 0, 1.4), .12, (.55, 1, 1), (0, D(75), 0))]         # tail, falling
    leg(E, (.8, .24, 1.3), (1.12, .24, .78), (1.32, .24, .62), (1.34, .24, .42), .17)      # raised foreleg (striding)
    leg(E, (.76, -.24, 1.3), (.8, -.24, .68), (.84, -.24, .26), (.86, -.24, .06), .17)     # planted foreleg
    leg(E, (-.85, .25, 1.35), (-.68, .25, .82), (-.92, .25, .32), (-.92, .25, .06), .2)    # hind legs
    leg(E, (-.85, -.25, 1.35), (-1.05, -.25, .8), (-1.15, -.25, .3), (-1.12, -.25, .06), .2)
    me = metaball_mesh('horse', E, .03)
    # harness and ornament: breast collar, girth, bridle, neck garland as torus straps (Konark horses are dressed)
    def torus(R_, r_, cx, cz, rot, n=40, m=8):
        V, Fc = [], []
        for i in range(n):
            u = i / n * 2 * math.pi
            for j in range(m):
                v = j / m * 2 * math.pi; x = (R_ + r_ * math.cos(v)) * math.cos(u); y = (R_ + r_ * math.cos(v)) * math.sin(u); zz = r_ * math.sin(v)
                p = Matrix.Rotation(rot, 3, 'Y') @ Vector((zz, y, x)); V.append((p.x + cx, p.y, p.z + cz))
        for i in range(n):
            for j in range(m): Fc.append((i * m + j, ((i + 1) % n) * m + j, ((i + 1) % n) * m + (j + 1) % m, i * m + (j + 1) % m))
        return V, Fc
    parts = [torus(.5, .06, .05, 1.55, D(90)), torus(.47, .075, .95, 1.95, D(140)), torus(.24, .04, 1.52, 2.42, D(150)), torus(.36, .07, 1.15, 2.2, D(120)), torus(.42, .05, -.55, 1.6, D(90))]
    V0 = [v.co[:] for v in me.vertices]; F0 = [tuple(p.vertices) for p in me.polygons]
    Vh, Fh = merge(parts)
    me2 = bpy.data.meshes.new('horse_full'); me2.from_pydata(V0 + Vh, [], F0 + [tuple(i + len(V0) for i in f) for f in Fh]); me2.update()
    for p in me2.polygons: p.use_smooth = True
    bpy.data.meshes.remove(me)
    return me2
# the CC0 Poly Haven "Horse Statue 01" (a carved horse, 22 k faces), re-skinned in khondalite; its round base
# sinks into our pedestal. Downloaded to dl/horse (untrusted data: geometry and textures only).
bpy.ops.import_scene.gltf(filepath=os.path.join(HERE, 'dl/horse/horse_statue_01_2k.gltf'))
_h = [o for o in bpy.context.selected_objects if o.type == 'MESH'][0]
HORSE = _h.data; HORSE.name = 'horse_full'
if HORSE.shape_keys:
    _h.shape_key_clear()
HORSE.transform(_h.matrix_world)
_zs = [v.co.z for v in HORSE.vertices]; _hs = 3.6 / (max(_zs) - min(_zs))
HORSE.transform(Matrix.Translation((0, 0, -min(_zs)))); HORSE.transform(Matrix.Scale(_hs, 4)); HORSE.update()
print('horse verts', len(HORSE.vertices), 'height', max(v.co.z for v in HORSE.vertices), 'len x', max(v.co.x for v in HORSE.vertices) - min(v.co.x for v in HORSE.vertices))
HORSE.materials.clear(); HORSE.materials.append(M['stone'])
for p in HORSE.polygons: p.material_index = 0; p.use_smooth = True
for o in list(bpy.context.selected_objects): bpy.data.objects.remove(o)
horses = []
HPOS = [(PX1 + 4.5, -7.2), (PX1 + 8.8, -8.3), (PX1 + 4.5, -11.0), (PX1 + 4.5, 7.2), (PX1 + 8.8, 8.3), (PX1 + 4.5, 11.0), (PX1 + 8.8, 12.1)]
for i, (x, y) in enumerate(HPOS):
    base = mesh_obj('horsebase_%d' % i, *merge([boxv(x - 1.7, y - 1.35, 0, x + 1.7, y + 1.35, .55), boxv(x - 1.5, y - 1.15, .55, x + 1.5, y + 1.15, .78)]), M['carve'], CT); bevel(base, .04)
    ob = bpy.data.objects.new('horse_%d' % i, HORSE); CT.objects.link(ob); ob.location = (x, y, .45); ob.rotation_euler = (0, 0, math.pi + math.radians(R.uniform(-6, 6)))
    horses.append((ob, base))

# ——— the rekha deula (sanctum tower, ~70 m as built) ———
TP.H_BADA, TP.H_GANDI = 15.0, 52.0
dparts, dtop, dwt = TP.vimana(M, CT, cx=DX, cy=0, w0=13.2, z0=PH, t0=0, t_bada=1, t_top=2, blocks=False)
deula = [o for o, t in dparts]
for o in deula:
    if o.data.materials and o.data.materials[0] == M['stone']:
        bb = [o.matrix_world @ Vector(c) for c in o.bound_box]; zmid = sum(v.z for v in bb) / 8
        if zmid < PH + 14 and R.random() < .6: o.data.materials[0] = M['carve']

# ——— the jagamohana: Konark's own silhouette — three pidha tiers split by two deep terraces with musicians ———
jaga = []
def jcourse(nm, w, k, za, zb, mt, bev=.05):
    V, Fc = prism(TP.plan(w, k), za, zb); ob = mesh_obj('jaga_' + nm, [(x + JX, y, z) for x, y, z in V], Fc, M[mt], CT); bevel(ob, bev, 2); jaga.append(ob); return ob
JW = 14.4
z = PH
for i, (f, h, mt) in enumerate([(1.12, .5, 'stone'), (1.08, .55, 'frieze'), (1.1, .45, 'lite'), (1.06, .5, 'carve')]):
    jcourse('pitha%d' % i, JW * f, 1, z, z + h, mt); z += h
JB0 = z
mould = [(1.05, .6, 'lite'), (1.0, .9, 'carve'), (1.04, .35, 'lite'), (.99, 1.5, 'carve'), (1.03, .35, 'lite'), (1.0, 2.6, 'carve'), (1.02, .4, 'lite'), (1.0, 2.0, 'carve'), (1.05, .45, 'lite'), (1.08, .5, 'stone')]
for i, (f, h, mt) in enumerate(mould):
    jcourse('bada%d' % i, JW * f, 1, z, z + h, mt, .04); z += h
JBADA_TOP = z
# doorways on the four faces (dark recesses with a carved frame) — the east one is the main door
for a in range(4):
    ca, sa = math.cos(a * math.pi / 2), math.sin(a * math.pi / 2); r = JW * 1.0 + .7
    V, Fc = boxv(-.6, -2.0, JB0 + .3, .6, 2.0, JB0 + 6.8); V = [(x * ca - y * sa + JX + r * ca, x * sa + y * ca + r * sa, zz) for x, y, zz in V]
    jaga.append(mesh_obj('jaga_doorframe%d' % a, V, Fc, M['carve'], CT))
    V, Fc = boxv(-.75, -1.45, JB0 + .35, .7, 1.45, JB0 + 6.0); V = [(x * ca - y * sa + JX + r * ca, x * sa + y * ca + r * sa, zz) for x, y, zz in V]
    jaga.append(mesh_obj('jaga_door%d' % a, V, Fc, M['moonboy'], CT))
w = JW * 1.13; tiers = (6, 5, 4); terr = []
for t, n in enumerate(tiers):
    for k in range(n):
        jcourse('pidha%d_%d' % (t, k), w, .45, z, z + .78, 'stone', .07)
        jcourse('pidhak%d_%d' % (t, k), w * .93, .45, z + .78, z + 1.1, 'dark', .03)
        z += 1.1; w -= JW * .052
    if t < 2:
        ledge_w = w; jcourse('kanthi%d' % t, w * .7, .45, z, z + 2.7, 'dark', .04)
        terr.append((z, w, w * .7)); z += 2.7; w = w * .84
JPIDHA_TOP = z
wt = w * 1.05
gh = lathe([(wt * 1.0, 0), (wt * .96, .7), (wt * .82, 1.9), (wt * .58, 2.8), (wt * .36, 3.2)], 64, TP.rib_amalaka(32, .05))
jaga.append(mesh_obj('jaga_ghanta', [(x + JX, y, zz + z) for x, y, zz in gh[0]], gh[1], M['stone'], CT, smooth=True))
am = lathe([(wt * .28, 0), (wt * .5, .45), (wt * .56, .9), (wt * .5, 1.35), (wt * .26, 1.65)], 64, TP.rib_amalaka(28, .12))
jaga.append(mesh_obj('jaga_amalaka', [(x + JX, y, zz + z + 3.2) for x, y, zz in am[0]], am[1], M['stone'], CT, smooth=True))
ka = lathe([(.18, 0), (.6, .3), (.8, .7), (.7, 1.05), (.35, 1.3), (.46, 1.45), (.06, 1.9)], 32)
jaga.append(mesh_obj('jaga_kalasha', [(x + JX, y, zz + z + 4.85) for x, y, zz in ka[0]], ka[1], M['lite'], CT, smooth=True))
jtop = z + 6.75
# the musicians on the two terraces (drummers, cymbal and flute players in Konark; here stone base-mesh figures)
for ti, (zt, wo, wi) in enumerate(terr):
    rr = (wo + wi) / 2 + .1; n = 5 if ti == 0 else 3; h = 3.3 if ti == 0 else 2.8
    for side in range(4):
        a = side * math.pi / 2
        for j in range(n):
            u = (j - (n - 1) / 2) * wi * (.42 if ti == 0 else .5)
            x = JX + math.cos(a) * rr - math.sin(a) * u; y = math.cos(a) * u + math.sin(a) * rr
            pass   # v4: no figures on the terraces (they read as unclothed people)
print('jagamohana bada top %.1f, pidha top %.1f, crown top %.1f' % (JBADA_TOP, JPIDHA_TOP, jtop))

# crown of the deula as one group (the Dadhinauti beat lowers it)
crown = [o for o in deula if any(k in o.name for k in ('beki', 'amalaka', 'kalasha', 'khapuri', 'ghanta'))]
def _zr(o):
    zs = [(o.matrix_world @ Vector(c)).z for c in o.bound_box]; return min(zs), max(zs)
bpy.context.view_layer.update()
lift = bpy.data.objects.get('v_mast_lift'); kids = [o for o in bpy.data.objects if o.parent == lift] if lift else []
for o in kids:
    mw = o.matrix_world.copy(); o.parent = None; o.matrix_world = mw
    if o.animation_data: o.animation_data_clear()
if lift and lift.animation_data: lift.animation_data_clear()
bpy.context.view_layer.update()
crown = list(set(crown + [o for o in kids if o.type == 'MESH']))
gtop = max(_zr(o)[1] for o in deula if o not in crown); cb = min(_zr(o)[0] for o in crown)
for o in crown: o.location.z += gtop - cb - .05
bpy.context.view_layer.update()
print('deula gandi top %.1f, crown top %.1f' % (gtop, max(_zr(o)[1] for o in crown)))

# ——— living people (real base-mesh crowd, cotton dhotis/saris) for scale: instanced via geometry nodes ———
CP = coll('people')
FIG_STAND = P2.figure_collection(M, 'figs_stand', 'stand')
FIG_HAUL = P2.figure_collection(M, 'figs_haul', 'pull')
FIG_CARRY = P2.figure_collection(M, 'figs_carry', 'bhoga')
FIG_HAUL.use_fake_user = True; FIG_CARRY.use_fake_user = True
def scatter_pts(rect, n, seed, z, minsep=1.1, avoid=None):
    rnd = random.Random(seed); x0, y0, x1, y1 = rect; pts = []
    for _ in range(n * 6):
        if len(pts) >= n: break
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        if avoid and avoid(x, y): continue
        if all((x - a) ** 2 + (y - b) ** 2 > minsep ** 2 for a, b, _ in pts): pts.append((x, y, z(x, y) if callable(z) else z))
    return pts
def on_jaga(x, y): return abs(x - JX) < JW * 1.16 and abs(y) < JW * 1.16
def on_deula(x, y): return abs(x - DX) < 13.2 and abs(y) < 13.2
# visitors on the platform walkway (south side + east deck) — the "people go up and take pictures" deck
deck = scatter_pts((PX0 + 1, -PHW + .8, PX1 - .8, PHW - .8), 46, 11, PH, 1.6, lambda x, y: on_jaga(x, y) or on_deula(x, y))
pass  # v4: no CG people
# people at the foot of the wheels (south side), and on the ground in front of the stair
foot = scatter_pts((PX0 + 2, -PHW - 6.5, PX1 + 2, -PHW - 1.6), 26, 12, lambda x, y: max(0, ground(x, y)) - .02, 2.4)
pass  # v4: no CG people
front = scatter_pts((PX1 + 13, -14, NX - NHW - 2, 14), 30, 13, lambda x, y: max(0, ground(x, y)) - .02, 1.8)
pass  # v4: no CG people


# ———————————————————————————— story props ————————————————————————————
def lineobj(name, pts, w, mat, z=.42, closed=False):
    V, Fc = [], []
    P = pts + ([pts[0]] if closed else [])
    for (ax, ay), (bx, by) in zip(P, P[1:]):
        dx, dy = bx - ax, by - ay; l = math.hypot(dx, dy); nx, ny = -dy / l * w / 2, dx / l * w / 2
        o = len(V); V += [(ax + nx, ay + ny, z), (bx + nx, by + ny, z), (bx - nx, by - ny, z), (ax - nx, ay - ny, z), (ax + nx, ay + ny, z + .06), (bx + nx, by + ny, z + .06), (bx - nx, by - ny, z + .06), (ax - nx, ay - ny, z + .06)]
        Fc += [(o, o + 1, o + 2, o + 3), (o + 4, o + 7, o + 6, o + 5), (o, o + 4, o + 5, o + 1), (o + 1, o + 5, o + 6, o + 2), (o + 2, o + 6, o + 7, o + 3), (o + 3, o + 7, o + 4, o)]
    return mesh_obj(name, V, Fc, mat, CX)
def ring_pts(cx, cy, r, n=28): return [(cx + r * math.cos(i / n * 2 * math.pi), cy + r * math.sin(i / n * 2 * math.pi)) for i in range(n)]
gold_lines = [lineobj('foot_outline', [(PX0, -PHW), (PX1, -PHW), (PX1, PHW), (PX0, PHW)], .35, M['gold'], closed=True),
              lineobj('foot_div1', [(-7, -PHW), (-7, PHW)], .25, M['gold']), lineobj('foot_div2', [(-1, -PHW), (-1, PHW)], .25, M['gold']),
              lineobj('foot_axis', [(PX1, 0), (PX1 + 14, 0)], .25, M['gold'])]
for s in (-1, 1):
    for i in range(12): gold_lines.append(lineobj('foot_ring_%d_%d' % (s, i), ring_pts(WXS[i], s * (PHW + 2.2), WR), .2, M['gold'], closed=True))
red_lines = [lineobj('red_' + o.name, [(v[0], v[1]) for v in []] or [(0, 0), (1, 0)], .3, M['red']) for o in []]
# the plain generic temple of line 1
_before = set(bpy.data.objects)
TP.shrine(M, CX, 'plain', 0, 0, 5.0, z0=.2, kind='rekha')
plain = [o for o in bpy.data.objects if o not in _before]
for o in plain: o.name = 'plainT_' + o.name
plain_red = lineobj('plain_red', [(-12.2, -10.2), (10.2, -10.2), (10.2, 10.2), (-12.2, 10.2)], .3, M['red'], z=11.05, closed=True)
# heavy stone chariot block that sinks (line 5) and its red crack lines
heavy = mesh_obj('heavy', *boxv(PX0, -PHW, -2.6, PX1, PHW, 2.0), M['stone'], CX); bevel(heavy, .1)
heavy_red = lineobj('heavy_red', [(PX0 - .3, -PHW - .3), (PX1 + .3, -PHW - .3), (PX1 + .3, PHW + .3), (PX0 - .3, PHW + .3)], .4, M['red'], z=.35, closed=True)
# foundation layers in the pit (line 6)
found = []
for i in range(6):
    z0 = -13.5 + i * 2.25; o = mesh_obj('found_%d' % i, *boxv(-46.6 + i * .9, -24.6 + i * .9, z0, 39.6 - i * .9, 24.6 - i * .9, z0 + 2.2), M['dark'] if i % 2 else M['stone'], CX); bevel(o, .06); found.append(o)
# river boats with stone (line 4)
boats = []
def hull_mesh(Lh=18.0, B=4.6, D=1.5, nl=28, nc=11):
    V, Fc = [], []
    for i in range(nl + 1):
        t = -1 + 2 * i / nl; at = abs(t)
        w = B / 2 * max(.02, (1 - at ** 2.4)) ** .55; zs = D + 2.2 * at ** 3.2; zb = 1.1 * at ** 3.5
        for j in range(nc):
            a_ = -math.pi / 2 + math.pi * j / (nc - 1)
            V.append((t * Lh / 2, w * math.sin(a_), zb + (zs - zb) * (1 - math.cos(a_)) ** .8))
    for i in range(nl):
        for j in range(nc - 1):
            q = i * nc + j; Fc.append((q, q + 1, q + nc + 1, q + nc))
    return V, Fc
M['plank'] = mat_basic('plank', (.16, .09, .05), .75)
def boat(name, x, y, rot, scale=1.0):
    V, Fc = hull_mesh(); V = [(a * scale, b * scale, c * scale) for a, b, c in V]
    hull = mesh_obj(name + '_hull', V, Fc, M['plank'], CX, smooth=True)
    sol = hull.modifiers.new('sol', 'SOLIDIFY'); sol.thickness = .14 * scale
    hull.location = (x, y, -.75 * scale); hull.rotation_euler = (0, 0, rot)
    for k in range(4):
        st = mesh_obj(name + '_st%d' % k, *boxv(-1.0, -.85, 0, 1.0, .85, 1.1 + .25 * (k % 2)), M['stone'], CX); st.parent = hull; st.location = ((-4.8 + k * 3.0) * scale, 0, .35 * scale); st.scale = (scale,) * 3
    mast = mesh_obj(name + '_mast', *boxv(-.1, -.1, 0, .1, .1, 10.5), M['wood'], CX); mast.parent = hull; mast.location = (2.6 * scale, 0, .4 * scale); mast.scale = (scale,) * 3
    yard = mesh_obj(name + '_yard', *boxv(-.07, -3.4, -.07, .07, 3.4, .07), M['wood'], CX); yard.parent = mast; yard.location = (0, 0, 9.6)
    sv, sf = [], []
    for i in range(7):
        for j in range(7):
            u, v = -3.0 + 6.0 * j / 6, 2.6 + 6.8 * i / 6
            sv.append((.9 * math.sin(math.pi * j / 6) * math.sin(math.pi * (i + 1) / 8), u * (1 - .08 * (1 - i / 6)), v))
    for i in range(6):
        for j in range(6): q = i * 7 + j; sf.append((q, q + 1, q + 8, q + 7))
    sail = mesh_obj(name + '_sail', sv, sf, M['sail'], CX, smooth=True); sail.parent = mast; sail.location = (.25, 0, 0)
    boats.append(hull); return hull
# convoy on the river upstream (north-west)
for i, (x, y) in enumerate([(-300, 285), (-350, 315), (-410, 350), (-470, 385), (-540, 420), (-610, 455)]):
    boat('boat%d' % i, x + R.uniform(-8, 8), y + R.uniform(-10, 10), math.atan2(-35, 50) + R.uniform(-.1, .1))
# sea ship for the Black Pagoda beat: sailors at the rail
SHIP = boat('ship', 575, -78, math.radians(170), 2.2)
crew = []
def person(name, x, y, z, h=1.7, mat=None, parent=None):
    E = [('ELLIPSOID', (0, 0, .62), .16, (.8, .6, 1.4), None), ('BALL', (0, 0, .93), .1, None, None), ('CAPSULE', (0, 0, .25), .1, (.28, 1, 1), (0, math.radians(90), 0))]
    if 'PERSON' not in bpy.data.meshes: metaball_mesh('PERSON', E, .04)
    ob = bpy.data.objects.new(name, bpy.data.meshes['PERSON']); CX.objects.link(ob); ob.location = (x, y, z); ob.scale = (h,) * 3
    if mat: ob.material_slots and None
    ob.data.materials.clear() if False else None
    if parent: ob.parent = parent
    return ob
bpy.data.meshes.get('PERSON') or None
for i in range(0):
    p = person('sailor%d' % i, (-6 - i * 1.3) / 2.2, (.6 - i * .5) / 2.4, 1.1 / 1.4 + .2, 1.7 / 2.2, parent=SHIP); crew.append(p)
pass  # v4: no person mesh
# devotees (line 13) and the 1,200 artisans with torches (line 18): instanced through a particle-free scatter of linked duplicates
crowd = []
# devotees with no hall to stand in (line 13), in front of the stair
dev_pts = scatter_pts((PX1 + 14, -20, NX + 16, 20), 220, 21, lambda x, y: max(0, ground(x, y)) - .02, 1.0, lambda x, y: abs(x - NX) < NHW + 5.5 and abs(y) < NHW + .5)
pass  # v4: no CG people
# the 1,200 artisans at night (line 18): a ring of real figures round the temple, torches every few metres
art_pts = []
rnd_a = random.Random(31)
for i in range(700):
    a = rnd_a.random() * 2 * math.pi; d = 44 + rnd_a.random() * 34; x, y = math.cos(a) * d * 1.3 - 6, math.sin(a) * d
    art_pts.append((x, y, max(0, ground(x, y)) - .02))
pass  # v4: no CG people
artisans, torches = [], []
# v4: the 1,200 artisans are 1,200 clay lamps (diyas) set out in rows round the work site — one flame per artisan
M['clay'] = mat_basic('clay', (.30, .14, .07), .8)
dsh = lathe([(0, 0), (.22, .0), (.34, .1), (.36, .16), (.3, .14), (0, .08)], 16); fl = lathe([(0, .1), (.07, .18), (.05, .32), (0, .55)], 10)
_dv = [(x, y, z) for x, y, z in dsh[0]] + [(x, y, z) for x, y, z in fl[0]]; _o = len(dsh[0])
_df = [tuple(i for i in f) for f in dsh[1]] + [tuple(i + _o for i in f) for f in fl[1]]
dme = bpy.data.meshes.new('diya'); dme.from_pydata(_dv, [], _df); dme.materials.append(M['clay']); dme.materials.append(M['torch'])
for k, f in enumerate(dme.polygons): f.material_index = 0 if k < len(dsh[1]) else 1
lamp_pts = []; rnd_l = random.Random(41)
for ring_i in range(14):
    d = 9 + ring_i * 2.6; x0, x1, y0, y1 = PX0 - d, NX + NHW + d * .6, -PHW - d, PHW + d
    per = 2 * ((x1 - x0) + (y1 - y0)); n = int(per / 2.4)
    for j in range(n):
        t = (j + rnd_l.random() * .3) / n * per
        if t < x1 - x0: x, y = x0 + t, y0
        elif t < (x1 - x0) + (y1 - y0): x, y = x1, y0 + t - (x1 - x0)
        elif t < 2 * (x1 - x0) + (y1 - y0): x, y = x1 - (t - (x1 - x0) - (y1 - y0)), y1
        else: x, y = x0, y1 - (t - 2 * (x1 - x0) - (y1 - y0))
        if abs(y) < 5 and x > PX1: continue          # keep the processional axis open
        lamp_pts.append((x + rnd_l.uniform(-.4, .4), y + rnd_l.uniform(-.4, .4)))
        if len(lamp_pts) >= 1200: break
    if len(lamp_pts) >= 1200: break
print('lamps', len(lamp_pts))
for i, (x, y) in enumerate(lamp_pts):
    o = bpy.data.objects.new('torch%d' % i, dme); o.location = (x, y, max(0, ground(x, y)) - .02); o.scale = (1.6,) * 3; CX.objects.link(o); torches.append(o)
for i, (x, y) in enumerate(lamp_pts[::14]):
    bpy.ops.object.light_add(type='POINT', location=(x, y, max(0, ground(x, y)) + 1.2)); l = bpy.context.object; l.name = 'torchL%d' % i; l.data.energy = 420; l.data.color = (1, .55, .22); l.data.shadow_soft_size = .4
    for c in l.users_collection: c.objects.unlink(l)
    CX.objects.link(l); torches.append(l)
# Dharmapada on the amalaka (line 18), against the moon
BOYM = [o.data for o in FIG_STAND.objects][1]
# v4: no boy figure; Dharmapada is one lamp on the crown (shot 23)
# iron beams (line 16)
beams = []
for i in range(6):
    o = mesh_obj('beam%d' % i, *boxv(-5.35, -.3, -.3, 5.35, .3, .3), M['iron'], CX); o.location = (JX - 7.5 + i * 3.0, 0, JBADA_TOP - .3); o.rotation_euler = (0, 0, math.pi / 2); beams.append(o)
hot = mesh_obj('beam_hot', *boxv(-5.35, -.32, -.32, 5.35, .32, .32), M['forge'], CX)
sparks = []
for i in range(80):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.04, segments=6, ring_count=4); s_ = bpy.context.object; s_.name = 'spark%d' % i; s_.data.materials.append(M['torch'])
    for c in s_.users_collection: c.objects.unlink(s_)
    CX.objects.link(s_); sparks.append(s_)
# the gold beam of light that becomes the spire (line 10)
lightbeam = mesh_obj('lightbeam', *boxv(-.6, -.6, 0, .6, .6, 90), M['gold'], CX); lightbeam.location = (DX, 0, PH)
red_sanctum = lineobj('red_sanctum', [(DX - 13, -13), (DX + 13, -13), (DX + 13, 13), (DX - 13, 13)], .45, M['red'], z=PH + .05, closed=True)
red_hall = lineobj('red_hall', [(JX - 14, -14), (JX + 14, -14), (JX + 14, 14), (JX - 14, 14)], .45, M['red'], z=PH + .05, closed=True)
# casuarina / palm groves inland for life
def palm(x, y, s):
    trunk = lathe([(.25, 0), (.2, 6), (.15, 12)], 8); tr = mesh_obj('palm_t', [(vx + x, vy + y, vz * s + ground(x, y)) for vx, vy, vz in trunk[0]], trunk[1], M['wood'], CW)
    for k in range(9):
        a = k / 9 * 2 * math.pi + R.random(); L_ = 4.2 * s
        V = [(0, 0, 0), (L_ * .5, -.5, .6), (L_, 0, -.6), (L_ * .5, .5, .6)]
        V = [(x + (vx * math.cos(a) - vy * math.sin(a)), y + (vx * math.sin(a) + vy * math.cos(a)), vz + 12 * s + ground(x, y)) for vx, vy, vz in V]
        mesh_obj('palm_l', V, [(0, 1, 2, 3)], M['cloth'][0] if False else bpy.data.materials.get('leaf') or mat_basic('leaf', (.05, .14, .03), .6), CW)
for i in range(70):
    a = R.uniform(1.6, 4.7); d = R.uniform(150, 420); x, y = math.cos(a) * d, math.sin(a) * d
    if river_d(x, y) > 70 and ground(x, y) > .3: palm(x, y, R.uniform(.8, 1.2))

for _o in bpy.context.scene.objects:
    if _o.name.startswith('_p2_'): _o.hide_render = True
# ———————————————————————————— camera, render ————————————————————————————
bpy.ops.object.camera_add(); cam = bpy.context.object; cam.name = 'cam'; sc.camera = cam; cam.data.clip_end = 60000; cam.data.sensor_fit = 'VERTICAL'; cam.data.sensor_height = 24
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 64; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 90
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, 'konark_v4.blend'))
print('saved', len(bpy.data.objects), 'objects')
