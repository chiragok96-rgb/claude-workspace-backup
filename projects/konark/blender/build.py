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
    hsv = N.new('ShaderNodeHueSaturation'); hsv.inputs['Saturation'].default_value = .45; hsv.inputs['Value'].default_value = 1.0 * dark;
    flat = N.new('ShaderNodeMix'); flat.data_type = 'RGBA'; flat.inputs['Factor'].default_value = .55; flat.inputs['B'].default_value = (.34, .30, .26, 1); L.new(d.outputs['Color'], hsv.inputs['Color'])
    tint_n = N.new('ShaderNodeMix'); tint_n.data_type = 'RGBA'; tint_n.blend_type = 'MULTIPLY'; tint_n.inputs['Factor'].default_value = 1
    L.new(hsv.outputs['Color'], flat.inputs['A']); L.new(flat.outputs['Result'], tint_n.inputs['A']); tint_n.inputs['B'].default_value = (*tint, 1)
    # large-scale weathering: dark streaks running down, lighter sun-bleached patches
    gp = N.new('ShaderNodeNewGeometry'); st = N.new('ShaderNodeMapping'); st.inputs['Scale'].default_value = (.9, .9, .05); L.new(gp.outputs['Position'], st.inputs[0])
    sn = N.new('ShaderNodeTexNoise'); sn.inputs['Scale'].default_value = 1.7; sn.inputs['Detail'].default_value = 4; L.new(st.outputs[0], sn.inputs['Vector'])
    sr = N.new('ShaderNodeMapRange'); sr.inputs['From Min'].default_value = .4; sr.inputs['From Max'].default_value = .72; sr.inputs['To Min'].default_value = 1.12; sr.inputs['To Max'].default_value = .55; L.new(sn.outputs['Fac'], sr.inputs['Value'])
    mul = N.new('ShaderNodeMix'); mul.data_type = 'RGBA'; mul.blend_type = 'MULTIPLY'; mul.inputs['Factor'].default_value = 1
    L.new(tint_n.outputs['Result'], mul.inputs['A']); cc = N.new('ShaderNodeCombineColor'); [L.new(sr.outputs['Result'], cc.inputs[i]) for i in range(3)]; L.new(cc.outputs[0], mul.inputs['B'])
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
M['stone'] = khondalite('khondalite', (.66, .58, .50))
M['dark'] = khondalite('khondalite_dark', (.5, .45, .4), dark=.8)
M['carve'] = khondalite('carved', (.70, .61, .52), carve=.9)
M['lite'] = khondalite('khondalite_lite', (.78, .69, .58), dark=1.1)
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
    mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; L.new(big.outputs['Fac'], mx.inputs['Factor']); L.new(hsv.outputs['Color'], tn.inputs['A']); L.new(tn.outputs['Result'], mx.inputs['A']); mx.inputs['B'].default_value = (.78, .62, .44, 1)
    L.new(mx.outputs['Result'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .93
    nm = N.new('ShaderNodeNormalMap'); nm.inputs['Strength'].default_value = .8; L.new(n.outputs['Color'], nm.inputs['Color'])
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
pit = mesh_obj('pit_cutter', *boxv(-44, -22, -14, 38, 22, 6), None, CW); pit.hide_render = True; pit.display_type = 'WIRE'
bm = TERR.modifiers.new('pit', 'BOOLEAN'); bm.object = pit; bm.operation = 'DIFFERENCE'; bm.solver = 'EXACT'; bm.show_render = bm.show_viewport = False
pitwall = mesh_obj('pit_walls', *merge([boxv(-44, -22.4, -14, 38, -22, .3), boxv(-44, 22, -14, 38, 22.4, .3), boxv(-44.4, -22, -14, -44, 22, .3), boxv(38, -22, -14, 38.4, 22, .3), boxv(-44, -22, -14.4, 38, 22, -14)]), M['sand'], CX)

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

# ———————————————————————————— the temple ————————————————————————————
# Axis east–west. Plinth x -38..30, y ±15.5, 4.6 m high. Jagamohana centred x=13 (east), deula x=-20 (west).
PX0, PX1, PHW, PH = -38.0, 30.0, 15.5, 4.6
DX, JX = -20.0, 13.0
plinth_parts = []
def plinth():
    # mouldings bottom→top: (z0, z1, outset, material)
    prof = [(0, .45, .9, 'stone'), (.45, .75, .55, 'lite'), (.75, 1.35, .35, 'carve'), (1.35, 1.6, .5, 'lite'), (1.6, 3.55, 0, 'carve'), (3.55, 3.85, .45, 'lite'), (3.85, 4.25, .25, 'carve'), (4.25, PH, .6, 'stone')]
    for z0, z1, o, mt in prof:
        ob = mesh_obj('plinth_%.2f' % z0, *boxv(PX0 - o, -PHW - o, z0, PX1 + o, PHW + o, z1), M[mt], CT); bevel(ob, .04); plinth_parts.append(ob)
    # niches between the wheels on both long sides: a deep recess with a pilaster frame (the figures go in them)
    for s in (-1, 1):
        for i in range(13):
            x = PX0 + 2.4 + i * 5.3
            y = s * (PHW + .02)
            fr = mesh_obj('niche_%d_%d' % (s, i), *merge([boxv(x - .95, y - .25, 1.7, x - .7, y + .25, 3.45), boxv(x + .7, y - .25, 1.7, x + .95, y + .25, 3.45), boxv(x - 1.05, y - .3, 3.3, x + 1.05, y + .3, 3.55)]), M['lite'], CT); plinth_parts.append(fr)
    # east stair between the horses
    for i in range(10):
        st = mesh_obj('stair_%d' % i, *boxv(PX1 + .2 + i * .72, -5.2, 0, PX1 + .2 + (i + 1) * .72 + .3, 5.2, PH - (i + .5) * .46), M['stone'], CT); bevel(st, .03); plinth_parts.append(st)
    # stair side walls
    for s in (-1, 1):
        sw = mesh_obj('stairwall_%d' % s, *prism([(PX1, s * 5.2), (PX1 + 7.6, s * 5.2), (PX1 + 7.6, s * 6.0), (PX1, s * 6.0)], 0, 1.2), M['carve'], CT)
        sw2 = mesh_obj('stairramp_%d' % s, [(PX1, s * 5.2, 0), (PX1 + 7.6, s * 5.2, 0), (PX1 + 7.6, s * 6, 0), (PX1, s * 6, 0), (PX1, s * 5.2, PH + .3), (PX1 + 7.6, s * 5.2, 1.2), (PX1 + 7.6, s * 6, 1.2), (PX1, s * 6, PH + .3)], [(0, 1, 2, 3), (4, 7, 6, 5), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], M['carve'], CT)
        plinth_parts.extend([sw, sw2])
plinth()

# a relief figure (dancer / musician) made from metaballs → one mesh, reused everywhere as linked duplicates
def metaball_mesh(name, elems, res=.05):
    mb = bpy.data.metaballs.new(name); mb.resolution = res; mb.render_resolution = res; mb.threshold = .6
    for kind, co, r, sz, rot in elems:
        e = mb.elements.new(type=kind); e.co = co; e.radius = r
        if kind in ('CAPSULE', 'ELLIPSOID'): e.size_x, e.size_y, e.size_z = sz
        if rot: e.rotation = Euler(rot).to_quaternion()
    ob = bpy.data.objects.new(name + '_mb', mb); bpy.context.scene.collection.objects.link(ob)
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg)); me.name = name
    bpy.data.objects.remove(ob); bpy.data.metaballs.remove(mb)
    for p in me.polygons: p.use_smooth = True
    return me
from mathutils import Euler
def figure_mesh():
    # a tribhanga dancer, 1 unit tall, facing +y
    E = [('ELLIPSOID', (0, 0, .78), .13, (.9, .6, 1.2), None), ('BALL', (.02, 0, .93), .075, None, None),             # torso, head
         ('ELLIPSOID', (-.02, 0, .58), .12, (1.1, .7, .8), None),                                                      # hips
         ('CAPSULE', (-.05, 0, .35), .05, (.2, 1, 1), (0, math.radians(80), 0)), ('CAPSULE', (.07, 0, .32), .05, (.2, 1, 1), (0, math.radians(105), 0)),
         ('CAPSULE', (-.06, 0, .12), .045, (.13, 1, 1), (0, math.radians(95), 0)), ('CAPSULE', (.1, 0, .12), .045, (.13, 1, 1), (0, math.radians(70), 0)),
         ('CAPSULE', (-.13, 0, .86), .035, (.12, 1, 1), (0, math.radians(35), 0)), ('CAPSULE', (.15, 0, .9), .035, (.14, 1, 1), (0, math.radians(-50), 0)),
         ('CAPSULE', (-.16, 0, 1.0), .03, (.08, 1, 1), (0, math.radians(-20), 0)), ('CAPSULE', (.22, 0, 1.02), .03, (.09, 1, 1), (0, math.radians(60), 0)),
         ('ELLIPSOID', (.02, 0, 1.02), .06, (1.2, 1, .6), None)]                                                      # crown
    return metaball_mesh('figure', E, .035)
FIG = figure_mesh()
figs = []
def place_fig(name, x, y, z, s, rotz, mat):
    ob = bpy.data.objects.new(name, FIG); ob.location = (x, y, z); ob.scale = (s, s, s); ob.rotation_euler = (0, 0, rotz)
    if not ob.data.materials: ob.data.materials.append(mat)
    CT.objects.link(ob); figs.append(ob); return ob
for s in (-1, 1):
    for i in range(13):
        place_fig('nfig_%d_%d' % (s, i), PX0 + 2.4 + i * 5.3, s * (PHW - .05), 1.72, 1.6, 0 if s > 0 else math.pi, M['stone'])

# ——— wheels: 24, twelve a side ———
def ring(profile, seg):
    rings = [[(r * math.cos(2 * math.pi * i / seg), r * math.sin(2 * math.pi * i / seg), z) for i in range(seg)] for r, z in profile]
    return loft(rings, False, False)
def wheel_mesh():
    parts = []
    R0 = 1.45
    # outer rim with beaded edge and a carved band
    parts.append(ring([(R0 - .26, -.22), (R0 + .02, -.22), (R0 + .06, -.12), (R0 + .06, .12), (R0 + .02, .22), (R0 - .26, .22), (R0 - .26, -.22)], 96))
    parts.append(ring([(R0 - .34, -.16), (R0 - .26, -.16), (R0 - .26, .16), (R0 - .34, .16), (R0 - .34, -.16)], 96))
    for i in range(48):
        a = i / 48 * 2 * math.pi; parts.append(lathe([(0, -.05), (.05, -.03), (.05, .03), (0, .05)], 8, x0=(R0 + .05) * math.cos(a), y0=(R0 + .05) * math.sin(a), z0=.18))
    # hub: a lotus — stepped boss with petals
    parts.append(lathe([(.0, -.35), (.42, -.35), (.5, -.2), (.5, .2), (.38, .32), (.2, .42), (0, .45)], 48, lambda th, z: 1 + .08 * abs(math.cos(8 * th))))
    # 8 broad spokes each with a medallion; 8 thin spokes between
    for i in range(16):
        a = i / 16 * 2 * math.pi; ca, sa = math.cos(a), math.sin(a)
        if i % 2 == 0:
            w0, w1, L0, L1 = .16, .23, .45, R0 - .3
            quad = [(-w0, L0), (w0, L0), (w1, L1), (-w1, L1)]
            V, Fc = prism([(x * ca - y * sa, x * sa + y * ca) for x, y in [(y_, -x_) for x_, y_ in quad]], -.14, .14)
            parts.append((V, Fc))
            mx, my = .86 * ca, .86 * sa
            parts.append(lathe([(0, .14), (.2, .14), (.24, .19), (.2, .24), (.12, .27), (0, .28)], 32, lambda th, z: 1 + .06 * math.cos(12 * th), x0=mx, y0=my))
        else:
            parts.append(lathe([(.055, 0), (.055, 1)], 10))
            V, Fc = parts.pop()
            # thin spoke along the radius: rotate a vertical cylinder into the wheel plane
            Vr = []
            for x, y, z in V:
                r = .48 + z * (R0 - .3 - .48); Vr.append((r * ca - x * sa, r * sa + x * ca, y))
            parts.append((Vr, Fc))
            parts.append(lathe([(0, -.08), (.09, -.04), (.09, .04), (0, .08)], 12, x0=.95 * ca, y0=.95 * sa))
    # axle stub
    parts.append(lathe([(.2, .3), (.2, .75), (.28, .8), (.28, .95), (0, 1.0)], 24))
    V, Fc = merge(parts)
    # wheel built in XY plane (axis z); stand it up: axis → y
    V = [(x, z, y) for x, y, z in V]
    me = bpy.data.meshes.new('wheel'); me.from_pydata(V, [], Fc); me.validate(); me.update()
    for p in me.polygons: p.use_smooth = False
    return me
WHEEL = wheel_mesh(); WHEEL.materials.append(M['lite'])
wheels = []
for k, s in enumerate((-1, 1)):
    for i in range(12):
        x = PX0 + 5.0 + i * 5.3
        ob = bpy.data.objects.new('wheel_%s%02d' % ('S' if s < 0 else 'N', i), WHEEL); CT.objects.link(ob)
        ob.location = (x, s * (PHW + .55), 1.62); ob.rotation_euler = (0, 0, 0 if s < 0 else math.pi)
        bv = ob.modifiers.new('bevel', 'BEVEL'); bv.width = .015; bv.segments = 1
        wheels.append(ob)
HERO = [w for w in wheels if w.name == 'wheel_S11'][0]

# ——— horses: seven, rearing, harnessed (metaballs) ———
def horse_mesh():
    """a harnessed stone horse in stride, ~2.9 m long; built side-on (x forward, z up) from metaballs"""
    D = math.radians
    E = [('ELLIPSOID', (0, 0, 1.38), .62, (1.55, .72, .8), None),                         # barrel
         ('ELLIPSOID', (.78, 0, 1.5), .55, (.85, .78, .95), None),                         # chest
         ('ELLIPSOID', (-.8, 0, 1.5), .6, (.95, .82, .9), None),                           # hindquarters
         ('CAPSULE', (1.12, 0, 2.08), .34, (.42, 1, 1), (0, D(-58), 0)),                  # neck
         ('CAPSULE', (1.5, 0, 2.32), .21, (.3, 1, 1), (0, D(50), 0)),                     # head (nose down)
         ('BALL', (1.33, .1, 2.74), .09, None, None), ('BALL', (1.33, -.1, 2.74), .09, None, None),     # ears
         ('ELLIPSOID', (1.02, 0, 2.3), .2, (1.4, .35, .45), (0, D(-58), 0)),              # mane
         ('CAPSULE', (.8, .22, .98), .17, (.26, 1, 1), (0, D(90), 0)), ('CAPSULE', (.82, .22, .45), .11, (.24, 1, 1), (0, D(90), 0)), ('BALL', (.84, .22, .14), .13, None, None),
         ('CAPSULE', (1.05, -.22, 1.05), .16, (.24, 1, 1), (0, D(35), 0)), ('CAPSULE', (1.32, -.22, .82), .11, (.2, 1, 1), (0, D(110), 0)), ('BALL', (1.36, -.22, .56), .12, None, None),   # raised foreleg
         ('CAPSULE', (-.9, .23, 1.0), .2, (.28, 1, 1), (0, D(75), 0)), ('CAPSULE', (-1.0, .23, .45), .11, (.25, 1, 1), (0, D(95), 0)), ('BALL', (-.98, .23, .13), .13, None, None),
         ('CAPSULE', (-.75, -.23, 1.0), .2, (.28, 1, 1), (0, D(100), 0)), ('CAPSULE', (-.68, -.23, .45), .11, (.25, 1, 1), (0, D(85), 0)), ('BALL', (-.66, -.23, .13), .13, None, None),
         ('CAPSULE', (-1.48, 0, 1.25), .12, (.38, 1, 1), (0, D(68), 0)),                 # tail
         ('ELLIPSOID', (.1, 0, 1.92), .42, (.9, 1.1, .22), None),                          # saddle cloth
         ('ELLIPSOID', (.95, 0, 1.72), .2, (.35, 1.9, .35), None)]                         # breast band
    E = [(k, co, r * (1.22 if k != 'BALL' or r > .1 else 1.0), sz, rot) for k, co, r, sz, rot in E]
    return metaball_mesh('horse', E, .04)
HORSE = horse_mesh(); HORSE.materials.append(M['stone'])
horses = []
HPOS = [(PX1 + 10.5, -13.5), (PX1 + 9.0, -10.4), (PX1 + 10.5, -7.3), (PX1 + 9.0, 7.3), (PX1 + 10.5, 10.4), (PX1 + 9.0, 13.5), (PX1 + 12.0, 16.6)]
for i, (x, y) in enumerate(HPOS):
    base = mesh_obj('horsebase_%d' % i, *boxv(x - 2.0, y - .9, 0, x + 1.8, y + .9, .7), M['carve'], CT); bevel(base, .04)
    ob = bpy.data.objects.new('horse_%d' % i, HORSE); CT.objects.link(ob); ob.location = (x, y, .62); ob.scale = (1.15, 1.15, 1.15); ob.rotation_euler = (0, 0, math.radians(R.uniform(-6, 6)))
    horses.append((ob, base))

# ——— the rekha deula (sanctum tower) and the jagamohana, from the shared Kalinga-temple builders ———
TP.H_BADA, TP.H_GANDI = 16.0, 63.0
dparts, dtop, dwt = TP.vimana(M, CT, cx=DX, cy=0, w0=11.8, z0=PH, t0=0, t_bada=1, t_top=2, blocks=False)
deula = [o for o, t in dparts]
jparts, jtop = TP.pidha_deul(M, CT, 'jaga', JX, 0, 12.8, 12.5, pots=(6, 5, 4), pidha_h=1.15, z0=PH, t0=0, t1=1)
jaga = [o for o, t in jparts]
# Konark detail: carved surfaces on the bada of both, and figures on the two jagamohana terraces
for o in deula + jaga:
    if o.data.materials and o.data.materials[0] == M['stone'] and o.location.z < 1e-3:
        bb = [o.matrix_world @ Vector(c) for c in o.bound_box]; zmid = sum(v.z for v in bb) / 8
        if zmid < PH + 14 and R.random() < .55: o.data.materials[0] = M['carve']
kanthi = [o for o in jaga if 'kanthi' in o.name]
for k, o in enumerate(kanthi):
    bb = [o.matrix_world @ Vector(c) for c in o.bound_box]; z1 = max(v.z for v in bb); hw = max(v.x for v in bb) - JX
    for side in range(4):
        for j in range(5):
            u = (j - 2) * hw * .38; a = side * math.pi / 2
            x = JX + math.cos(a) * (hw + .2) - math.sin(a) * u; y = math.cos(a) * u + math.sin(a) * (hw + .2)
            place_fig('tfig_%d_%d_%d' % (k, side, j), x, y, z1 - 1.4, 1.9, a - math.pi / 2, M['stone'])

# crown of the deula as one group (the Dadhinauti beat lowers it): everything above the gandi top
crown = [o for o in deula if any(k in o.name for k in ('beki', 'amalaka', 'kalasha', 'khapuri', 'ghanta'))]
def _zr(o):
    zs = [(o.matrix_world @ Vector(c)).z for c in o.bound_box]; return min(zs), max(zs)
bpy.context.view_layer.update()
lift = bpy.data.objects.get('v_mast_lift'); kids = [o for o in bpy.data.objects if o.parent == lift] if lift else []
print('lift children:', [o.name for o in kids], 'lift anim:', bool(lift and lift.animation_data))
for o in kids:
    mw = o.matrix_world.copy(); o.parent = None; o.matrix_world = mw
    if o.animation_data: o.animation_data_clear()
if lift and lift.animation_data: lift.animation_data_clear()
bpy.context.view_layer.update()
crown = list(set(crown + [o for o in kids if o.type == 'MESH']))
gtop = max(_zr(o)[1] for o in deula if o not in crown); cb = min(_zr(o)[0] for o in crown)
for o in crown: o.location.z += gtop - cb - .05
bpy.context.view_layer.update()
print('crown lifted by', gtop - cb)
print('crown parts:', [o.name for o in crown], 'deula top', dtop, 'jaga top', jtop)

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
    for i in range(12): gold_lines.append(lineobj('foot_ring_%d_%d' % (s, i), ring_pts(PX0 + 5 + i * 5.3, s * (PHW + 1.8), 1.45), .2, M['gold'], closed=True))
red_lines = [lineobj('red_' + o.name, [(v[0], v[1]) for v in []] or [(0, 0), (1, 0)], .3, M['red']) for o in []]
# the plain generic temple of line 1
plain = [mesh_obj('plain_a', *boxv(-12, -10, 0, 10, 10, 11), M['stone'], CX), mesh_obj('plain_b', *boxv(-8, -7, 11, 6, 7, 14.5), M['stone'], CX), mesh_obj('plain_c', *boxv(-5, -4, 14.5, 3, 4, 17), M['stone'], CX)]
plain_red = lineobj('plain_red', [(-12.2, -10.2), (10.2, -10.2), (10.2, 10.2), (-12.2, 10.2)], .3, M['red'], z=11.05, closed=True)
# heavy stone chariot block that sinks (line 5) and its red crack lines
heavy = mesh_obj('heavy', *boxv(PX0, -PHW, -2.6, PX1, PHW, 2.0), M['stone'], CX); bevel(heavy, .1)
heavy_red = lineobj('heavy_red', [(PX0 - .3, -PHW - .3), (PX1 + .3, -PHW - .3), (PX1 + .3, PHW + .3), (PX0 - .3, PHW + .3)], .4, M['red'], z=.35, closed=True)
# foundation layers in the pit (line 6)
found = []
for i in range(6):
    z0 = -13.5 + i * 2.25; o = mesh_obj('found_%d' % i, *boxv(PX0 - 4 + i * .4, -PHW - 4 + i * .4, z0, PX1 + 4 - i * .4, PHW + 4 - i * .4, z0 + 2.2), M['dark'] if i % 2 else M['stone'], CX); bevel(o, .06); found.append(o)
# river boats with stone (line 4)
boats = []
def boat(name, x, y, rot, scale=1.0):
    parts = [lathe([(0, 0), (.9, .1), (1.0, .9)], 16)]
    V, Fc = parts[0]; V = [(vx * 9 * scale, vy * 2.4 * scale, vz * 1.4 * scale) for vx, vy, vz in V]
    hull = mesh_obj(name + '_hull', V, Fc, M['wood'], CX, smooth=True)
    hull.location = (x, y, -.6); hull.rotation_euler = (0, 0, rot)
    for k in range(3):
        st = mesh_obj(name + '_st%d' % k, *boxv(-1.1, -.9, 0, 1.1, .9, 1.4), M['stone'], CX); st.parent = hull; st.location = ((-4.5 + k * 4.3) * scale, 0, 1.0 * scale); st.scale = (scale,) * 3
    mast = mesh_obj(name + '_mast', *boxv(-.08, -.08, 0, .08, .08, 9), M['wood'], CX); mast.parent = hull; mast.location = (1.5 * scale, 0, 1.2); mast.scale = (scale,) * 3
    sail = mesh_obj(name + '_sail', [(0, -2.4, 2.5), (0, 2.4, 2.5), (0, 2.6, 8.6), (0, -2.6, 8.6)], [(0, 1, 2, 3)], M['sail'], CX); sail.parent = mast; sail.location = (.2, 0, 0)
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
for i in range(3):
    p = person('sailor%d' % i, (-6 - i * 1.3) / 2.2, (.6 - i * .5) / 2.4, 1.1 / 1.4 + .2, 1.7 / 2.2, parent=SHIP); crew.append(p)
PM = bpy.data.meshes['PERSON']; PM.materials.append(M['moonboy'])
# devotees (line 13) and the 1,200 artisans with torches (line 18): instanced through a particle-free scatter of linked duplicates
crowd = []
for i in range(260):
    x, y = PX1 + 14 + R.random() * 50, (R.random() - .5) * 44
    o = bpy.data.objects.new('dev%d' % i, PM); CX.objects.link(o); o.location = (x, y, ground(x, y) - .05); o.scale = (1.6 + R.random() * .25,) * 3; crowd.append(o)
artisans, torches = [], []
for i in range(420):
    a = R.random() * 2 * math.pi; d = 46 + R.random() * 36; x, y = math.cos(a) * d * 1.25 - 4, math.sin(a) * d
    o = bpy.data.objects.new('art%d' % i, PM); CX.objects.link(o); o.location = (x, y, ground(x, y) - .05); o.scale = (1.65,) * 3; artisans.append(o)
    if i % 4 == 0:
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.16, segments=8, ring_count=6, location=(x + .3, y, ground(x, y) + 2.3)); t = bpy.context.object; t.name = 'torch%d' % i; t.data.materials.append(M['torch'])
        for c in t.users_collection: c.objects.unlink(t)
        CX.objects.link(t); torches.append(t)
# Dharmapada on the amalaka (line 18), against the moon
boy = person('dharmapada', DX, 0, 0, 1.45)
# iron beams (line 16)
beams = []
for i in range(6):
    o = mesh_obj('beam%d' % i, *boxv(-5.35, -.3, -.3, 5.35, .3, .3), M['iron'], CX); o.location = (JX - 7.5 + i * 3.0, 0, PH + 12.5 + .3); o.rotation_euler = (0, 0, math.pi / 2); beams.append(o)
hot = mesh_obj('beam_hot', *boxv(-5.35, -.32, -.32, 5.35, .32, .32), M['forge'], CX)
sparks = []
for i in range(80):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.04, segments=6, ring_count=4); s_ = bpy.context.object; s_.name = 'spark%d' % i; s_.data.materials.append(M['torch'])
    for c in s_.users_collection: c.objects.unlink(s_)
    CX.objects.link(s_); sparks.append(s_)
# the gold beam of light that becomes the spire (line 10)
lightbeam = mesh_obj('lightbeam', *boxv(-.6, -.6, 0, .6, .6, 90), M['gold'], CX); lightbeam.location = (DX, 0, PH)
red_sanctum = lineobj('red_sanctum', [(DX - 12.5, -12.5), (DX + 12.5, -12.5), (DX + 12.5, 12.5), (DX - 12.5, 12.5)], .45, M['red'], z=PH + .05, closed=True)
red_hall = lineobj('red_hall', [(JX - 13.5, -13.5), (JX + 13.5, -13.5), (JX + 13.5, 13.5), (JX - 13.5, 13.5)], .45, M['red'], z=PH + .05, closed=True)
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

# ———————————————————————————— camera, render ————————————————————————————
bpy.ops.object.camera_add(); cam = bpy.context.object; cam.name = 'cam'; sc.camera = cam; cam.data.clip_end = 60000; cam.data.sensor_fit = 'VERTICAL'; cam.data.sensor_height = 24
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 64; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 90
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, 'konark.blend'))
print('saved', len(bpy.data.objects), 'objects')
