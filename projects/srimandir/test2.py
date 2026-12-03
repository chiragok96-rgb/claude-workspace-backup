# Fast look-dev scene for the rebuilt assets. Renders small and quick so the figures can be iterated
# without touching the 1536-object temple blend.
import bpy, sys, os, math, importlib
sys.path.insert(0, '/home/user/srimandir')
import assets2; importlib.reload(assets2)
from assets2 import human, horse

OUT = sys.argv[-1]
WHAT = sys.argv[-2] if len(sys.argv) > 2 else 'all'

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
C = bpy.context.collection


def pbsdf(name, base, rough=.6, spec=.5, sss=0.0, sss_r=(1, .2, .1), sheen=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*base, 1)
    b.inputs['Roughness'].default_value = rough
    if 'Specular IOR Level' in b.inputs: b.inputs['Specular IOR Level'].default_value = spec
    if sss and 'Subsurface Weight' in b.inputs:
        b.inputs['Subsurface Weight'].default_value = sss
        b.inputs['Subsurface Radius'].default_value = sss_r
        if 'Subsurface Scale' in b.inputs: b.inputs['Subsurface Scale'].default_value = .018
    if sheen and 'Sheen Weight' in b.inputs:
        b.inputs['Sheen Weight'].default_value = sheen
        b.inputs['Sheen Roughness'].default_value = .35
    return m


def noisy(mat, scale=120.0, amt=.35):
    """break up flat colour with a fine procedural variation — the v3 materials were uniform, which reads as plastic"""
    nt = mat.node_tree; b = nt.nodes['Principled BSDF']
    tex = nt.nodes.new('ShaderNodeTexNoise'); tex.inputs['Scale'].default_value = scale
    tex.inputs['Detail'].default_value = 8.0; tex.inputs['Roughness'].default_value = .62
    ramp = nt.nodes.new('ShaderNodeValToRGB')
    base = b.inputs['Base Color'].default_value
    lo = tuple(max(0, c * (1 - amt)) for c in base[:3]); hi = tuple(min(1, c * (1 + amt * .6)) for c in base[:3])
    ramp.color_ramp.elements[0].color = (*lo, 1); ramp.color_ramp.elements[1].color = (*hi, 1)
    ramp.color_ramp.elements[0].position = .32; ramp.color_ramp.elements[1].position = .68
    nt.links.new(tex.outputs['Fac'], ramp.inputs['Fac'])
    nt.links.new(ramp.outputs['Color'], b.inputs['Base Color'])
    bump = nt.nodes.new('ShaderNodeBump'); bump.inputs['Strength'].default_value = .18
    nt.links.new(tex.outputs['Fac'], bump.inputs['Height'])
    nt.links.new(bump.outputs['Normal'], b.inputs['Normal'])
    return mat



TEX = '/home/user/srimandir/tex'
def tex_mat(name, diff=None, nor=None, rough=None, scale=1.0, tint=None, rough_fallback=.8):
    """PBR material from real CC0 maps (Poly Haven, CC0). Falls back to flat colour if a map is missing."""
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    co = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping')
    mp.inputs['Scale'].default_value = (scale, scale, scale)
    nt.links.new(co.outputs['UV' if diff and 'UV' else 'Generated'], mp.inputs['Vector'])
    def img(path, noncolor):
        im = bpy.data.images.load(path, check_existing=True)
        if noncolor: im.colorspace_settings.name = 'Non-Color'
        n = nt.nodes.new('ShaderNodeTexImage'); n.image = im
        nt.links.new(mp.outputs['Vector'], n.inputs['Vector']); return n
    if diff and os.path.exists(diff):
        d = img(diff, False)
        if tint:
            mx = nt.nodes.new('ShaderNodeMixRGB'); mx.blend_type = 'MULTIPLY'; mx.inputs['Fac'].default_value = 1.0
            mx.inputs['Color2'].default_value = (*tint, 1)
            nt.links.new(d.outputs['Color'], mx.inputs['Color1']); nt.links.new(mx.outputs['Color'], b.inputs['Base Color'])
        else:
            nt.links.new(d.outputs['Color'], b.inputs['Base Color'])
    if rough and os.path.exists(rough):
        r = img(rough, True); nt.links.new(r.outputs['Color'], b.inputs['Roughness'])
    else:
        b.inputs['Roughness'].default_value = rough_fallback
    if nor and os.path.exists(nor):
        n = img(nor, True); nm = nt.nodes.new('ShaderNodeNormalMap'); nm.inputs['Strength'].default_value = .85
        nt.links.new(n.outputs['Color'], nm.inputs['Color']); nt.links.new(nm.outputs['Normal'], b.inputs['Normal'])
    return m

M = {}
M['skin2'] = pbsdf('skin2', (.205, .106, .058), rough=.46, spec=.42, sss=.34, sss_r=(1.0, .36, .21))
def skin_detail(m):
    '''tonal variation plus fine pore bump — flat uniform skin is what reads as plastic'''
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    big = nt.nodes.new('ShaderNodeTexNoise'); big.inputs['Scale'].default_value = 5.5
    big.inputs['Detail'].default_value = 4.0
    ramp = nt.nodes.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].color = (.148, .066, .032, 1); ramp.color_ramp.elements[0].position = .34
    ramp.color_ramp.elements[1].color = (.252, .124, .062, 1); ramp.color_ramp.elements[1].position = .66
    nt.links.new(big.outputs['Fac'], ramp.inputs['Fac'])
    nt.links.new(ramp.outputs['Color'], b.inputs['Base Color'])
    pore = nt.nodes.new('ShaderNodeTexNoise'); pore.inputs['Scale'].default_value = 420.0
    pore.inputs['Detail'].default_value = 6.0
    bump = nt.nodes.new('ShaderNodeBump'); bump.inputs['Strength'].default_value = .10
    nt.links.new(pore.outputs['Fac'], bump.inputs['Height'])
    nt.links.new(bump.outputs['Normal'], b.inputs['Normal'])
    rv = nt.nodes.new('ShaderNodeValToRGB')
    rv.color_ramp.elements[0].color = (.38, .38, .38, 1); rv.color_ramp.elements[1].color = (.56, .56, .56, 1)
    nt.links.new(pore.outputs['Fac'], rv.inputs['Fac']); nt.links.new(rv.outputs['Color'], b.inputs['Roughness'])
    return m
skin_detail(M['skin2'])
M['cloth2'] = noisy(pbsdf('cloth2', (.88, .86, .80), rough=.86, spec=.18, sheen=.55), 420, .14)
M['cloth_saf'] = noisy(pbsdf('cloth_saf', (.72, .30, .055), rough=.82, spec=.20, sheen=.6), 420, .16)
M['cloth_grn'] = noisy(pbsdf('cloth_grn', (.10, .32, .20), rough=.84, spec=.18, sheen=.5), 420, .16)
M['cloth_ylw'] = noisy(pbsdf('cloth_ylw', (.80, .58, .09), rough=.82, spec=.20, sheen=.6), 420, .16)
M['cloth_red'] = noisy(pbsdf('cloth_red', (.56, .075, .065), rough=.84, spec=.18, sheen=.5), 420, .16)
M['hair2'] = pbsdf('hair2', (.030, .021, .018), rough=.36, spec=.45)
M['dark2'] = pbsdf('dark2', (.040, .028, .024), rough=.40, spec=.42)
M['eyew'] = pbsdf('eyew', (.86, .84, .82), rough=.22, spec=.60)
M['border'] = noisy(pbsdf('border', (.50, .085, .075), rough=.80, spec=.22, sheen=.5), 520, .18)
M['horse2'] = noisy(pbsdf('horse2', (.22, .135, .085), rough=.58, spec=.30), 200, .22)
M['sand'] = tex_mat('sand', f'{TEX}/aerial_sand_diff.jpg', f'{TEX}/aerial_sand_nor.jpg', f'{TEX}/aerial_sand_rough.jpg', scale=14.0, tint=(1.02,.96,.84))
M['stone'] = tex_mat('stone', f'{TEX}/rock_wall_09_diff.jpg', f'{TEX}/rock_wall_09_nor.jpg', f'{TEX}/rock_wall_09_rough.jpg', scale=3.0, tint=(1.05,1.02,.96))

# ground
bpy.ops.mesh.primitive_plane_add(size=120)
gp = bpy.context.object; gp.data.materials.append(M['sand'])
for p in gp.data.polygons: p.use_smooth = False

# sky: a warm gradient world, sun low like the film's golden hour
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
wn = w.node_tree; wn.nodes.clear()
bg = wn.nodes.new('ShaderNodeBackground'); out = wn.nodes.new('ShaderNodeOutputWorld')
sky = wn.nodes.new('ShaderNodeTexSky'); sky.sky_type = 'MULTIPLE_SCATTERING'
sky.sun_elevation = math.radians(13); sky.sun_rotation = math.radians(-42); sky.sun_intensity = .35 if hasattr(sky,'sun_intensity') else None
wn.links.new(sky.outputs['Color'], bg.inputs['Color']); bg.inputs['Strength'].default_value = .55
wn.links.new(bg.outputs['Background'], out.inputs['Surface'])

sun = bpy.data.lights.new('sun', 'SUN'); sun.energy = 3.0; sun.angle = math.radians(1.6)
sun.color = (1.0, .86, .68)
so = bpy.data.objects.new('sun', sun); C.objects.link(so)
so.rotation_euler = (math.radians(68), 0, math.radians(-52))

fill = bpy.data.lights.new('fill', 'AREA'); fill.energy = 110; fill.size = 9; fill.color = (.95, .80, .62)
fo = bpy.data.objects.new('fill', fill); C.objects.link(fo)
fo.location = (-5, -4.5, 4); fo.rotation_euler = (math.radians(62), 0, math.radians(-150))

# subjects
if WHAT in ('all', 'human'):
    import basemesh_load, rig, dress, importlib
    for m in (basemesh_load, rig, dress): importlib.reload(m)
    bod, J0 = basemesh_load.build(C, M['skin2'], height=1.70, name='h0')
    bod.modifiers.new('sub', 'SUBSURF').render_levels = 1
    # hair and beard are built on the REST skull, then skinned with the body so the rig carries them
    extra = dress.hair(C, J0, M, body=bod) + dress.beard(C, J0, M, body=bod)
    ao = rig.build(C, J0, [bod] + extra)
    rig.pose(ao, os.environ.get('POSE', 'haul'))
    rig.ground(ao, [bod] + extra)
    # the dhoti is simulated onto the body AFTER posing, so it drapes over the real legs
    dg = bpy.context.evaluated_depsgraph_get()
    def jpos(bone, tail=False):
        pb = ao.pose.bones.get(bone)
        return tuple(ao.matrix_world @ (pb.tail if tail else pb.head)) if pb else J0['pelvis']
    JP = dict(J0)
    JP['pelvis'] = jpos('pelvis'); JP['l-knee'] = jpos('shin_L'); JP['r-knee'] = jpos('shin_R')
    cl, SETTLE = dress.dhoti(C, bod, JP, M, seed=2)
    print('dressed, settle', SETTLE, flush=True)

if WHAT in ('all', 'horse'):
    hz, hm = horse('hz', M, C)
    hz.location = (0, 2.6, 0); hz.rotation_euler = (0, 0, math.radians(-105))
    r, rc, rh = human('rider', M, C, h=1.66, kind='dhoti', pose='walk', seed=9, cloth_mat=M['cloth_red'])
    r.location = (0, 2.6, 1.08); r.rotation_euler = (0, 0, math.radians(-105))

# camera — framed from the subject's actual bounding box so the figure is never cut off
cam = bpy.data.cameras.new('cam'); cam.lens = 55
co = bpy.data.objects.new('cam', cam); C.objects.link(co); sc.camera = co
bpy.context.view_layer.update()
import mathutils
pts = []
for o in C.objects:
    if o.type != 'MESH' or o.name in ('Plane',): continue
    if o.name.startswith(('Cylinder', 'Cube')) and WHAT == 'human': continue   # rope/stone are context, not the subject
    for c in o.bound_box: pts.append(o.matrix_world @ mathutils.Vector(c))
if not pts: pts = [mathutils.Vector((0, 0, 0)), mathutils.Vector((0, 0, 1.7))]
mn = mathutils.Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
mx = mathutils.Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
ctr = (mn + mx) / 2
size = max((mx - mn).length, .6)
AZ = math.radians(float(os.environ.get('AZ', 70)))      # 0 = front (-Y side), 90 = right side
dist = size * float(os.environ.get('DIST', 1.55))
co.location = (ctr.x + dist * math.sin(AZ), ctr.y - dist * math.cos(AZ), ctr.z + size * .18)
tg = bpy.data.objects.new('tgt', None); C.objects.link(tg); tg.location = ctr
tc = co.constraints.new('TRACK_TO'); tc.target = tg; tc.track_axis = 'TRACK_NEGATIVE_Z'; tc.up_axis = 'UP_Y'
bpy.context.view_layer.update()

sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'
sc.cycles.samples = int(os.environ.get('SPP', 64)); sc.cycles.use_denoising = True
sc.cycles.max_bounces = 6; sc.cycles.use_adaptive_sampling = True
sc.render.resolution_x, sc.render.resolution_y = 720, 1280
sc.render.resolution_percentage = int(os.environ.get('PCT', 100))
sc.view_settings.view_transform = 'AgX'
sc.view_settings.exposure = -0.15
try: sc.view_settings.look = 'AgX - Punchy'
except Exception: pass
sc.render.image_settings.file_format = 'PNG'
N_ = globals().get('SETTLE', 1)
sc.frame_start = 1; sc.frame_end = N_
for fr in range(1, N_ + 1):
    sc.frame_set(fr)
sc.render.filepath = OUT
bpy.ops.render.render(write_still=True)
print('TEST DONE', OUT, flush=True)
