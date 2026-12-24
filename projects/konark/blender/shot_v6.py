# Storyboard stills: /home/user/bpyenv/bin/python shot.py <res_pct> <samples> <id> [<id> ...]
import bpy, math, sys, os, re
from mathutils import Vector
HERE = os.path.dirname(os.path.abspath(__file__))
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
PCT, SAMP, IDS = int(args[0]), int(args[1]), args[2:]
bpy.ops.wm.open_mainfile(filepath=os.path.join(HERE, 'konark_v6.blend'))
sc = bpy.context.scene; O = bpy.data.objects
sc.render.resolution_percentage = PCT; sc.cycles.samples = SAMP
SKY = sc.world.node_tree.nodes['Sky Texture']; BG = sc.world.node_tree.nodes['Background']
SUN, MOON, CAM = O['sun'], O['moon'], O['cam']
PH, DX, JX = 4.0, -20.5, 14.0
PX0, PX1, PHW, NX, NHW = -40.0, 32.0, 18.0, 62.0, 10.5
HERO = O['wheel_S09'].location.copy()

TEMPLE = [o for o in O if o.users_collection and o.users_collection[0].name == 'temple']
EXTRA = [o for o in O if o.users_collection and o.users_collection[0].name == 'extras']
BASE = {o.name: o.location.copy() for o in O}
BASE_M = {o.name: o.matrix_world.copy() for o in O}
BASE_L = {o.name: [(sl.link, sl.material) for sl in o.material_slots] for o in O if o.type == 'MESH'}   # niche statues use OBJECT-linked stone over skin data
def bbz(o): return max((o.matrix_world @ Vector(c)).z for c in o.bound_box)
def bbminz(o): return min((o.matrix_world @ Vector(c)).z for c in o.bound_box)
JBT = 15.6
ZMAX = {o.name: bbz(o) for o in TEMPLE}; ZMIN = {o.name: bbminz(o) for o in TEMPLE}

def show(o, v): o.hide_render = not v
def group(prefixes): return [o for o in O if any(o.name.startswith(p) for p in prefixes)]
PLINTH = group(['plinth_', 'niche_', 'nfig_', 'stair', 'kerb'])
NATA = group(['nata_', 'nnfig_'])
PEOPLE = group(['crowd_deck', 'crowd_foot', 'crowd_front'])
def people(v=True, only=None):
    [show(o, False) for o in PEOPLE]   # v4: never any CG people
WHEELS = group(['wheel_']); HORSES = group(['horse_', 'horsebase_'])
DEULA = group(['v_']); JAGA = group(['jaga_', 'tfig_'])
CROWN = [o for o in DEULA if any(k in o.name for k in ('beki', 'amalaka', 'khapuri', 'kalasha'))]

def sun(el, az, energy=None):
    SKY.sun_elevation = math.radians(el); SKY.sun_rotation = math.radians(az)   # measured: the sky's rotation IS the compass azimuth (v2 had it mirrored)
    azr, elr = math.radians(az), math.radians(max(el, .4))
    d = Vector((math.sin(azr) * math.cos(elr), math.cos(azr) * math.cos(elr), math.sin(elr)))
    SUN.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler()
    warm = max(0, 1 - el / 30); SUN.data.color = (1, 1 - .25 * warm, 1 - .55 * warm)
    SUN.data.energy = energy if energy is not None else (0 if el < -1.5 else 1.2 + 3.6 * min(1, max(el, 0) / 25))
    BG.inputs['Strength'].default_value = .12 if el > -3 else max(.006, .12 * (1 + (el + 3) / 6))
    MOON.data.energy = 0
def night(moon_dir, strength=.35):
    SKY.sun_elevation = math.radians(-3.2); SKY.sun_rotation = math.radians(250); BG.inputs['Strength'].default_value = .05; SUN.data.energy = 0
    d = Vector(moon_dir).normalized(); MOON.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler(); MOON.data.energy = strength * 6
def mat_moon():
    m = bpy.data.materials.new('moonlit'); m.use_nodes = True; N = m.node_tree.nodes; b = N['Principled BSDF']
    b.inputs['Emission Color'].default_value = (.85, .9, 1, 1); b.inputs['Emission Strength'].default_value = 12; return m
def camera(pos, at, lens):
    CAM.location = pos; CAM.data.lens = lens
    CAM.rotation_euler = (Vector(at) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
def temple(stage, deula_h=None, jaga_h=None):
    """stage: 0 none, 1 plinth, 2 +wheels, 3 +horses, 4 +deula, 5 +jagamohana (full)"""
    for o in TEMPLE: show(o, False)
    if stage >= 1: [show(o, True) for o in PLINTH]
    if stage >= 2: [show(o, True) for o in WHEELS]
    if stage >= 3: [show(o, True) for o in HORSES]
    if stage >= 4: [show(o, deula_h is None or ZMIN[o.name] < deula_h) for o in DEULA]
    if stage >= 5: [show(o, jaga_h is None or ZMIN[o.name] < jaga_h) for o in JAGA]
    if stage >= 6: [show(o, True) for o in NATA]
def extras(*prefixes):
    for o in EXTRA: show(o, any(o.name.startswith(p) for p in prefixes))
    for o in O:
        if o.name.startswith('palm_'): show(o, False)
def reset():
    for o in O:
        if o.name in BASE_M and o.parent is None: o.matrix_world = BASE_M[o.name]
        elif o.name in BASE: o.location = BASE[o.name]
        o.color = (1, 1, 1, 1)
    dig(False)
    for o in O:
        if o.type == 'MESH':
            for sl, (lk, m) in zip(o.material_slots, BASE_L.get(o.name, [])):
                sl.link = lk
                if lk == 'OBJECT': sl.material = m
    sc.cycles.transparent_max_bounces = 64
    sc.world.mist_settings.start = 0; sc.view_settings.exposure = 0

def dig(on):
    """open the foundation pit: drop the sand inside its walls (the old boolean cut failed silently)"""
    T = O['terrain']; T.modifiers['pit'].show_render = False; m = T.modifiers.get('dig')
    if not m:
        vg = T.vertex_groups.new(name='dig'); vg.add([v.index for v in T.data.vertices if -52 < v.co.x < 50 and abs(v.co.y) < 33], 1, 'ADD')
        m = T.modifiers.new('dig', 'MASK'); m.vertex_group = 'dig'; m.invert_vertex_group = True
    m.show_render = on
    if on:      # a sloped sand pit with a flat lip that overlaps the opening
        rect = lambda g, z, w=0: [(-1 - (51 - g) , -33 + g, z), (-1 + (51 - g), -33 + g, z), (-1 + (51 - g), 33 - g, z), (-1 - (51 - g), 33 - g, z)]
        V = []; rows = [(-4.5, .27), (0, .30), (.5, .1), (5, -3.2), (5.8, -3.35), (10, -7), (30, -7)]
        for g, z in rows: V += rect(g, z)
        F_ = [(r * 4 + i, r * 4 + (i + 1) % 4, r * 4 + 4 + (i + 1) % 4, r * 4 + 4 + i) for r in range(len(rows) - 1) for i in range(4)]
        me = bpy.data.meshes.new('pit6'); me.from_pydata(V, [], F_); me.materials.append(T.data.materials[0]); o = O.new('pit6', me); sc.collection.objects.link(o)
        m = bpy.data.materials.get('foundation6')      # dressed foundation blocks with real joints
        if not m:
            m = bpy.data.materials['khondalite'].copy(); m.name = 'foundation6'; N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']
            for n in N:
                if n.type == 'MAPPING' and n.inputs['Scale'].default_value[2] < .1: n.inputs['Scale'].default_value = (.4, .4, .4)
            g = N.new('ShaderNodeNewGeometry'); s = N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'], s.inputs[0]); a = N.new('ShaderNodeMath'); L.new(s.outputs[0], a.inputs[0]); L.new(s.outputs[1], a.inputs[1])
            c = N.new('ShaderNodeCombineXYZ'); L.new(a.outputs[0], c.inputs[0]); L.new(s.outputs[2], c.inputs[1]); k = N.new('ShaderNodeTexBrick'); L.new(c.outputs[0], k.inputs['Vector'])
            for q, v in (('Scale', 1), ('Brick Width', 2.2), ('Row Height', .72), ('Mortar Size', .035), ('Color1', (1, 1, 1, 1)), ('Color2', (.72, .7, .68, 1)), ('Mortar', (.12, .1, .09, 1))): k.inputs[q].default_value = v
            x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; p, q = [i for i in x.inputs if i.type == 'RGBA']; L.new(b.inputs['Base Color'].links[0].from_socket, p); L.new(k.outputs[0], q); L.new([o for o in x.outputs if o.type == 'RGBA'][0], b.inputs['Base Color'])
        for f in O:
            if f.name.startswith('found_'):
                for sl in f.material_slots: sl.link = 'OBJECT'; sl.material = m
S = {}
def shot(i):
    def deco(f): S[i] = f; return f
    return deco
SUNAZ = 68.0   # summer sunrise, straight behind the temple from the opening camera


def ghost(objs, strength=1.25):
    g = bpy.data.materials.get('ghost')
    if not g:
        g = bpy.data.materials.new('ghost'); g.use_nodes = True; N = g.node_tree.nodes; L = g.node_tree.links
        for n in list(N): N.remove(n)
        out = N.new('ShaderNodeOutputMaterial'); em = N.new('ShaderNodeEmission'); em.inputs['Color'].default_value = (1, .66, .26, 1); em.inputs['Strength'].default_value = strength
        tr = N.new('ShaderNodeBsdfTransparent'); lw = N.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = .12
        mx = N.new('ShaderNodeMixShader'); rm = N.new('ShaderNodeFloatCurve'); L.new(lw.outputs['Facing'], rm.inputs['Value'])
        cv = rm.mapping.curves[0]; cv.points[0].location = (0, .05); cv.points[1].location = (1, 1.0); cv.points.new(.6, .22); rm.mapping.update()
        L.new(rm.outputs[0], mx.inputs[0]); L.new(tr.outputs[0], mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], out.inputs['Surface'])
    N, L = g.node_tree.nodes, g.node_tree.links
    if not [n for n in N if n.type == 'WIREFRAME']:
        wf = N.new('ShaderNodeWireframe'); wf.inputs['Size'].default_value = .05; mxs = [n for n in N if n.type == 'MIX_SHADER'][0]
        k = N.new('ShaderNodeMath'); k.operation = 'MULTIPLY_ADD'; k.inputs[1].default_value = .55; k.inputs[2].default_value = .012; L.new(wf.outputs[0], k.inputs[0]); L.new(k.outputs[0], mxs.inputs[0])
    [n for n in g.node_tree.nodes if n.type == 'EMISSION'][0].inputs['Strength'].default_value = strength
    for o in objs:
        if o.type != 'MESH': continue
        if re.search(r'_o\d+$|_d_o|v_bhumi', o.name): show(o, False); continue   # small carving would only clutter the glass
        for sl in o.material_slots: sl.link = 'OBJECT'; sl.material = g
def crowd(name, pts, figs='figs_haul'):
    return None   # v4: no CG people
def _crowd_old(name, pts, figs='figs_haul'):
    sys.path.insert(0, '/home/user/srimandir'); import people as PP
    return PP.crowd(name, pts, bpy.data.collections[figs], bpy.data.collections['extras'], bob=0, face=face, spread=.5)
SUNAZ = 68.0
HX, HY = HERO.x, HERO.y

@shot('01')   # HOOK: the finished temple in the first gold light, low from the sand, so it towers
def _(): sc.view_settings.exposure = .15; temple(6); extras(); people(False); sun(9, 122); camera((54, -76, 2.6), (-2, -2, 29), 19.5)
@shot('02')   # ଚନ୍ଦ୍ରଭାଗା କୂଳରେ: the camera rises, the temple is only a promise of gold over empty sand
def _():
    sc.view_settings.exposure = .5; temple(6); extras(); people(False); ghost([o for o in TEMPLE if not o.hide_render], .45); sun(1.2, SUNAZ); camera((150, -170, 95), (-14, 14, 4), 26)
@shot('03')   # ସାଧାରଣ ଦେଉଳ କାହିଁକି?
def _():
    sc.view_settings.exposure = .4; temple(0); extras('plainT_'); people(False); sun(3, SUNAZ); camera((26, -30, 4), (0, 0, 9), 30)
@shot('04')   # ସୂର୍ଯ୍ୟଦେବ ତ ରଥରେ: the low sun, its rays become spokes
def _(): sc.view_settings.exposure = -2.2; temple(0); extras(); people(False); sun(4.5, SUNAZ); camera((-80, -40, 9), (Vector((-80, -40, 9)) + 400 * Vector((math.sin(math.radians(SUNAZ)) * math.cos(math.radians(4.5)), math.cos(math.radians(SUNAZ)) * math.cos(math.radians(4.5)), math.sin(math.radians(4.5))))), 85)
@shot('05')   # ପଥରର ରଥ: the chariot drawn in gold on the sand, its ghost standing over it
def _():
    temple(3); extras('foot_'); people(False); ghost([o for o in TEMPLE if not o.hide_render], 1.6); sun(8, 72); camera((-74, -78, 36), (2, 0, 3), 26)
@shot('06')   # ଖାଲି ବାଲି: no stone here, only sand
def _():
    temple(0); extras('foot_'); people(False); sun(11, 78)
    for o in O:
        if o.name.startswith('foot_'): o.data.materials[0] = bpy.data.materials['redline']
    camera((34, -44, 2.4), (-6, -6, 0), 26)
@shot('07')   # ନଦୀ ବାଟେ ଡଙ୍ଗାରେ ପଥର
def _():
    temple(0); extras('boat'); people(False); sun(16, 215); sc.view_settings.exposure = -.3
    b0 = O['boat0_hull'].location; camera((b0.x + 27, b0.y - 2, 5.2), (b0.x - 8, b0.y + 5, 4.6), 24)
@shot('08')   # ବାଲି ଉପରେ ଭାରି ରଥ ବସିଯିବ: the far end has already gone under
def _():
    temple(3); extras(); people(False); sun(16, 124)
    from mathutils import Matrix
    [show(o, False) for o in HORSES]
    piv = Vector((PX1, -PHW, 0)); Rm = Matrix.Translation(piv) @ Matrix.Rotation(math.radians(-5), 4, 'Y') @ Matrix.Rotation(math.radians(5), 4, 'X') @ Matrix.Translation(-piv)
    for o in PLINTH + WHEELS: o.matrix_world = Matrix.Translation((0, 0, -.7)) @ Rm @ o.matrix_world
    camera((37, -30, 3.2), (12, -17, .9), 24)
@shot('09')   # ଗଭୀର ମୂଳଦୁଆ… ଉଚ୍ଚ ପଥର ମଞ୍ଚ: the section through the pit, strata, people at work
def _():
    temple(1); extras('found_'); people(False); sun(52, 150); dig(True)
    for o in PLINTH: o.location.z -= 1.6          # the platform is still rising out of the pit
    import random; Rr = random.Random(5)
    pts = [(Rr.uniform(-40, 18), Rr.choice((-1, 1)) * Rr.uniform(18.9, 20.4), .02) for _ in range(46)]
    crowd('pitcrew', pts)
    camera((60, -47, 12), (17, -19, -2.5), 23); sun(34, 112); sc.view_settings.exposure = -.3
@shot('10')   # ଚବିଶଟି ଚକ: the platform, wide and long, people on its deck and at its foot
def _(): temple(3); extras(); people(True); sun(24, 128); camera((30.6, -23.6, 1.9), (17, -PHW - .3, 2.5), 22)
@shot('11')   # ସାତଟି ପଥର ଘୋଡ଼ା
def _(): temple(3); extras(); people(True); sun(20, 118); sc.view_settings.exposure = .2; camera((50, -20, 1.5), (37, -8.5, 2.6), 30)
@shot('H1')
def _(): temple(3); extras(); people(False); sun(26, 128); sc.view_settings.exposure = .1; camera((40.6, -17.6, 1.9), (36.75, -11.0, 2.15), 40)
@shot('12')   # ଚକ କ'ଣ ଖାଲି ସଜା ପାଇଁ?
def _(): temple(3); extras(); people(False); sun(30, 140); camera((HX + 6.5, HY - 8.5, 1.7), (HX - 2.2, HY, 2.4), 28)
@shot('13')   # ସୂର୍ଯ୍ୟଘଡ଼ି: the spoke's shadow on the hub tells the hour
def _(): temple(3); extras(); people(False); sun(34, 118); camera((HX + .9, HY - 7.4, 2.15), (HX, HY, 2.05), 36)
@shot('14')   # ସୂର୍ଯ୍ୟଦେବ ବିରାଜିବେ କେଉଁଠି?
def _(): temple(3); extras('red_sanctum', 'lightbeam'); people(True); sun(58, 190); camera((62, -66, 38), (-12, 0, 6), 26)
@shot('15')   # ଦୁଇଶହ ତିରିଶ ଫୁଟ… ରେଖ ଦେଉଳ
def _(): temple(4); extras(); people(True); sun(38, 232); camera((54, -84, 16), (-20, 0, 33), 24)
@shot('16')   # Black Pagoda, from a ship at sunset
def _(): temple(4); extras('ship'); people(False); sun(1.5, 290); camera((660, -34, 7.5), (-20, 0, 36), 62)
@shot('17')   # ଭକ୍ତମାନେ ଏକାଠି ହେବେ କେଉଁଠି?
def _(): temple(4); extras('red_hall'); people(False); sun(7, 222); sc.view_settings.exposure = .4; camera((92, -36, 9), (10, 0, 14), 26)
@shot('18')   # ଜଗମୋହନ: three tiers, two terraces of musicians
def _(): temple(6); extras(); people(False); sun(13, 205); sc.view_settings.exposure = .1; camera((62, -66, 14), (12, 0, 24), 26)
@shot('19')   # ଏତେ ଭାରି ଛାତ ଧରିବ କିଏ?
def _():
    temple(6); extras('red_hall'); people(False); sun(8, 205); sc.view_settings.exposure = .4
    for o in JAGA:
        if ZMIN[o.name] > 15.4: o.location.z += 9.0
    O['red_hall'].location.z = 15.6 - PH - .05
    camera((78, -64, 13), (JX - 2, 0, 24), 26)
@shot('20')   # ପଇଁତିରିଶ ଫୁଟ ଲୁହା ବରଗା: the roof turns to glass, the iron beams across the walls show through
def _():
    temple(6); extras('beam', 'spark'); people(False); sun(9, 232); sc.view_settings.exposure = .2
    for o in JAGA:
        if ZMIN[o.name] > 15.4: show(o, False)   # roof not yet laid: the beams across the open walls
    for o in O:
        if o.name[:4] == 'beam' and o.name[4:].isdigit(): o.location.z += .55
    O['beam_hot'].location = (JX + 6, -2.5, JBT + 4.2); O['beam_hot'].rotation_euler = (0, 0, math.pi / 2 + .12)
    import random; Rr = random.Random(3)
    for s_ in [o for o in O if o.name.startswith('spark')]:
        s_.location = (JX + 6 + Rr.uniform(-1.2, 1.2), -2.5 + Rr.uniform(-5, 5), JBT + 4.3 + Rr.uniform(0, 1.6))
    camera((46, -38, 34), (JX, 0, 15), 30)
def moon_at(c, d, el, r, dist=900):
    """a moon disc seen from c along the horizontal direction d at elevation el"""
    v = Vector((d[0], d[1], 0)).normalized() * math.cos(math.radians(el)) + Vector((0, 0, math.sin(math.radians(el))))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, segments=64, ring_count=32, location=tuple(Vector(c) + v * dist)); mo = bpy.context.object
    mo.data.materials.append(bpy.data.materials.get('moonlit') or mat_moon()); mo.data.shade_smooth(); mo.visible_shadow = False; return mo
@shot('21')   # ଦଧିନଉତି: the crowning stone comes down onto the spire, against the moonlit sky
def _():
    sc.view_settings.exposure = .9; temple(6); extras(); people(False); night((.75, -.35, .45), 1.1)
    for o in CROWN: o.location.z += 5.0
    c = (DX + 27, -37, 51); camera(c, (DX, 0, 62.5), 34); m = moon_at(c, (DX - c[0] - 7, 37), 27.5, 36)
@shot('22')   # ବାରଶହ ଶିଳ୍ପୀ: the night camp of 1,200 artisans
def _():
    sc.view_settings.exposure = .9; temple(6); extras('torch'); people(False); night((.35, -.8, .5), .5)
    camera((96, -118, 38), (-4, 0, 14), 24)
@shot('23')   # ଧର୍ମପଦ: one flame on the crown; far below, the 1,200 lamps
def _():
    temple(6); extras('torch', 'diyahero'); people(False)
    top = ZMAX['v_amalaka']; hd = Vector((.1, -1, 0)).normalized(); tn = Vector((-hd.y, hd.x, 0)); spot = Vector((DX, 0, top - .62)) + hd * 6.3; rz = math.atan2(hd.y, hd.x) + .35
    for n in ('bowl', 'oil', 'wick', 'flame'): o = O['diyahero_' + n]; o.location = spot; o.rotation_euler = (0, 0, rz)
    tip = spot + Vector((math.cos(rz) * .67, math.sin(rz) * .67, .66))
    bpy.ops.object.light_add(type='POINT', location=tuple(tip)); lt = bpy.context.object; lt.data.energy = 34; lt.data.color = (1, .5, .16); lt.data.shadow_soft_size = .09
    c = spot - tn * 3.7 + hd * .55 + Vector((0, 0, 1.7)); look = tn * 1.0 + hd * .08 + Vector((0, 0, -.42))
    night((.7, .5, .45), .22); sc.view_settings.exposure = .55; camera(tuple(c), tuple(c + look), 21); moon_at(c, (tn.x + hd.x * .14, tn.y + hd.y * .14), 5.6, 22)
    from bpy_extras.object_utils import world_to_camera_view as wc
    bpy.context.view_layer.update(); print('MOON', wc(sc, CAM, bpy.context.object.location), CAM.data.clip_end)
@shot('24')   # ଆଜି ବି ସେଇ ଚକ ଉପରେ ସମୟ ଚାଲେ
def _(): temple(6); extras(); people(True, ('crowd_deck',)); sun(9, 108); sc.view_settings.exposure = .2; camera((HX + 4.6, HY - 6.6, 1.9), (HX, HY, 2.1), 34)
@shot('25')   # ଅଭିନନ୍ଦନ: the same light, further back, sky left for the title; loops into frame 1
def _(): sc.view_settings.exposure = .15; temple(6); extras(); people(False); sun(9, 122); camera((70, -98, 5), (4, 0, 41), 22)

OUTD = os.path.join(HERE, 'out_v6'); os.makedirs(OUTD, exist_ok=True)
KEEP = {o.name for o in O}
for i in IDS:
    for o in [o for o in O if o.name not in KEEP]: O.remove(o)
    reset(); S[i]()
    sc.render.filepath = os.path.join(OUTD, 'sb_%s.jpg' % i)
    bpy.ops.render.render(write_still=True); print('RENDERED', i, flush=True)
