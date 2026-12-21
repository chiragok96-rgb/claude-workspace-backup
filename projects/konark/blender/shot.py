# Storyboard stills: /home/user/bpyenv/bin/python shot.py <res_pct> <samples> <id> [<id> ...]
import bpy, math, sys, os
from mathutils import Vector
HERE = os.path.dirname(os.path.abspath(__file__))
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
PCT, SAMP, IDS = int(args[0]), int(args[1]), args[2:]
bpy.ops.wm.open_mainfile(filepath=os.path.join(HERE, 'konark.blend'))
sc = bpy.context.scene; O = bpy.data.objects
sc.render.resolution_percentage = PCT; sc.cycles.samples = SAMP
SKY = sc.world.node_tree.nodes['Sky Texture']; BG = sc.world.node_tree.nodes['Background']
SUN, MOON, CAM = O['sun'], O['moon'], O['cam']
PH, DX, JX = 4.6, -20.0, 13.0
HERO = O['wheel_S11'].location.copy()

TEMPLE = [o for o in O if o.users_collection and o.users_collection[0].name == 'temple']
EXTRA = [o for o in O if o.users_collection and o.users_collection[0].name == 'extras']
BASE = {o.name: o.location.copy() for o in O}
def bbz(o): return max((o.matrix_world @ Vector(c)).z for c in o.bound_box)
def bbminz(o): return min((o.matrix_world @ Vector(c)).z for c in o.bound_box)
ZMAX = {o.name: bbz(o) for o in TEMPLE}; ZMIN = {o.name: bbminz(o) for o in TEMPLE}

def show(o, v): o.hide_render = not v
def group(prefixes): return [o for o in O if any(o.name.startswith(p) for p in prefixes)]
PLINTH = group(['plinth_', 'niche_', 'nfig_', 'stair'])
WHEELS = group(['wheel_']); HORSES = group(['horse_', 'horsebase_'])
DEULA = group(['v_']); JAGA = group(['jaga_', 'tfig_'])
CROWN = [o for o in DEULA if any(k in o.name for k in ('beki', 'amalaka', 'khapuri', 'kalasha'))]

def sun(el, az, energy=None):
    SKY.sun_elevation = math.radians(el); SKY.sun_rotation = math.radians(90 - az) + math.pi / 2
    azr, elr = math.radians(az), math.radians(max(el, .4))
    d = Vector((math.sin(azr) * math.cos(elr), math.cos(azr) * math.cos(elr), math.sin(elr)))
    SUN.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler()
    warm = max(0, 1 - el / 30); SUN.data.color = (1, 1 - .25 * warm, 1 - .55 * warm)
    SUN.data.energy = energy if energy is not None else (0 if el < -1.5 else 1.2 + 3.6 * min(1, max(el, 0) / 25))
    BG.inputs['Strength'].default_value = .12 if el > -3 else max(.006, .12 * (1 + (el + 3) / 6))
    MOON.data.energy = 0
def night(moon_dir, strength=.35):
    SKY.sun_elevation = math.radians(-3.2); SKY.sun_rotation = math.radians(90 - 250) + math.pi / 2; BG.inputs['Strength'].default_value = .05; SUN.data.energy = 0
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
def extras(*prefixes):
    for o in EXTRA: show(o, any(o.name.startswith(p) for p in prefixes))
def reset():
    for o in O:
        if o.name in BASE: o.location = BASE[o.name]
        o.color = (1, 1, 1, 1)
    O['terrain'].modifiers['pit'].show_render = False
    sc.world.mist_settings.start = 0; sc.view_settings.exposure = 0

S = {}
def shot(i):
    def deco(f): S[i] = f; return f
    return deco
SUNAZ = 68.0   # summer sunrise, straight behind the temple from the opening camera

@shot('01')
def _():
    sc.view_settings.exposure = .9; temple(0); extras(); sun(-1.2, SUNAZ); camera((-150, -60, 5.5), (360, 146, 34), 28)
@shot('02')
def _():
    sc.view_settings.exposure = .7; temple(0); extras(); sun(.6, SUNAZ); camera((-128, -52, 6.5), (360, 146, 24), 32)
@shot('03')
def _():
    sc.view_settings.exposure = .5; temple(0); extras('plain'); sun(2.0, SUNAZ); camera((-92, -38, 10), (0, 0, 9), 30)
@shot('04')
def _(): temple(0); extras(); sun(4.5, SUNAZ); camera((-80, -40, 9), (Vector((-80, -40, 9)) + 400 * Vector((math.sin(math.radians(SUNAZ)) * math.cos(math.radians(4.5)), math.cos(math.radians(SUNAZ)) * math.cos(math.radians(4.5)), math.sin(math.radians(4.5))))), 85)
@shot('05')
def _(): temple(0); extras('foot_'); sun(7, 72); camera((-82, -86, 52), (-2, 0, 0), 28)
@shot('06')
def _():
    temple(0); extras('foot_'); sun(10, 76)
    for o in O:
        if o.name.startswith('foot_'): o.data.materials[0] = bpy.data.materials['redline']
    camera((-110, -40, 70), (-8, 30, 0), 28)
@shot('07')
def _(): temple(0); extras('boat'); sun(13, 82); camera((-230, 150, 120), (-430, 360, 0), 30)
@shot('08')
def _():
    temple(0); extras('heavy'); sun(16, 95); O['heavy'].location.z = -1.6; O['heavy_red'].location.z = 0
    camera((46, -72, 10), (-4, 0, -1), 28)
@shot('09')
def _():
    temple(0); extras('found_0', 'found_1', 'found_2', 'pit_walls'); sun(19, 100); O['terrain'].modifiers['pit'].show_render = True
    camera((66, -78, 38), (-4, 0, -7), 26)
@shot('10')
def _(): temple(2); extras(); sun(22, 112); camera((6, -36, 3.3), (-26, -16.2, 1.8), 28)
@shot('11')
def _(): temple(3); extras(); sun(26, 122); camera((52, -26, 6), (38, -6, 3.2), 32)
@shot('12')
def _(): temple(3); extras(); sun(28, 128); camera((HERO.x + 6, HERO.y - 8, 2.6), tuple(HERO), 35)
@shot('13')
def _(): temple(3); extras(); sun(46, 165); camera((HERO.x + 2.0, HERO.y - 5.2, 2.1), tuple(HERO), 42)
@shot('14')
def _(): temple(3); extras('red_sanctum', 'lightbeam'); sun(58, 190); camera((72, -78, 30), (-12, 0, 12), 28)
@shot('15')
def _(): temple(4, deula_h=PH + 44); extras(); sun(42, 232); camera((62, -98, 34), (-20, 0, 36), 26)
@shot('16')
def _(): temple(4); extras('ship', 'sailor'); sun(1.5, 290); camera((660, -34, 7.5), (-20, 0, 36), 62)
@shot('17')
def _(): temple(4); extras('dev', 'red_hall'); sun(.6, 292); sc.view_settings.exposure = .4; camera((112, -42, 13), (6, 0, 14), 28)
@shot('18')
def _(): temple(5); extras('dev'); sun(-.4, 295); sc.view_settings.exposure = 1.0; camera((104, -74, 30), (8, 0, 24), 28)
@shot('19')
def _():
    temple(5); extras(); sun(-.8, 298); sc.view_settings.exposure = 1.2
    for o in JAGA:
        if ZMIN[o.name] > PH + 12.4: o.location.z += 7.0
    camera((62, -46, 24), (JX, 0, 22), 28)
@shot('20')
def _():
    temple(5, jaga_h=PH + 12.4); extras('beam', 'spark'); sun(-1.2, 300); sc.view_settings.exposure = 1.2
    O['beam_hot'].location = (JX + 9, -6, PH + 14.5); O['beam_hot'].rotation_euler = (0, 0, .3)
    import random; R = random.Random(3)
    for s_ in [o for o in O if o.name.startswith('spark')]:
        s_.location = (JX + 9 + R.uniform(-2, 2), -6 + R.uniform(-1.5, 1.5), PH + 14.6 + R.uniform(0, 2.2))
    camera((44, -36, 24), (JX + 2, 0, PH + 12), 30)
@shot('21')
def _():
    sc.view_settings.exposure = .6;
    temple(5); extras(); night((-.55, .75, .35), .5)
    for o in CROWN: o.location.z += 9.0
    camera((28, -48, 76), (DX, 0, 74), 38)
@shot('22')
def _():
    sc.view_settings.exposure = .5;
    temple(5); extras('art', 'torch', 'dharmapada');
    am = [o for o in CROWN if 'amalaka' in o.name][0]; top = ZMAX[am.name]
    cpos = Vector((DX + 15, -15, top + .9)); hd = Vector((cpos.x - DX, cpos.y, 0)).normalized(); sd = Vector((-hd.y, hd.x, 0))
    boy = Vector((DX, 0, top - .35)) + hd * 2.4 + sd * 2.6
    O['dharmapada'].location = boy; O['dharmapada'].scale = (1.9,) * 3
    md = (boy + Vector((0, 0, 1.0)) - cpos).normalized()
    night(tuple(-md + Vector((0, 0, .4))), .5)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=9, location=tuple(boy + md * 900 + Vector((0, 0, 60)))); mo = bpy.context.object
    mo.data.materials.append(bpy.data.materials.get('moonlit') or mat_moon())
    sc.view_settings.exposure = .8
    camera(tuple(cpos), tuple(boy + Vector((0, 0, 2.4))), 50)
@shot('23')
def _():
    sc.view_settings.exposure = .6;
    temple(5); extras(); night((-.4, .7, .4), .3)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=2.2, location=(420, 80, 40)); orb = bpy.context.object; orb.data.materials.append(bpy.data.materials['torch'])
    camera((40, -40, 70), (420, 80, 40), 35)
@shot('24')
def _(): temple(5); extras(); sun(7, 105); sc.view_settings.exposure = .3; camera((HERO.x + 4.5, HERO.y - 6.5, 2.3), tuple(HERO), 36)
@shot('25')
def _():
    sc.view_settings.exposure = 1.0; temple(5); extras(); sun(.8, SUNAZ); camera((-150, -60, 6), (360, 146, 70), 30)
@shot('26')
def _(): temple(5); extras(); sun(6, SUNAZ); camera((118, -96, 16), (-2, 0, 26), 26)

os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
for i in IDS:
    reset(); S[i]()
    sc.render.filepath = os.path.join(HERE, 'out', 'sb_%s.jpg' % i)
    bpy.ops.render.render(write_still=True); print('RENDERED', i, flush=True)
