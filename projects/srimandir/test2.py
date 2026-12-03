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
M['skin2'] = noisy(pbsdf('skin2', (.337, .180, .102), rough=.52, spec=.35, sss=.22, sss_r=(1.0, .33, .19)), 260, .13)
M['cloth2'] = noisy(pbsdf('cloth2', (.88, .86, .80), rough=.86, spec=.18, sheen=.55), 420, .14)
M['cloth_saf'] = noisy(pbsdf('cloth_saf', (.72, .30, .055), rough=.82, spec=.20, sheen=.6), 420, .16)
M['cloth_grn'] = noisy(pbsdf('cloth_grn', (.10, .32, .20), rough=.84, spec=.18, sheen=.5), 420, .16)
M['cloth_ylw'] = noisy(pbsdf('cloth_ylw', (.80, .58, .09), rough=.82, spec=.20, sheen=.6), 420, .16)
M['cloth_red'] = noisy(pbsdf('cloth_red', (.56, .075, .065), rough=.84, spec=.18, sheen=.5), 420, .16)
M['hair2'] = pbsdf('hair2', (.030, .021, .018), rough=.36, spec=.45)
M['dark2'] = pbsdf('dark2', (.045, .032, .026), rough=.42, spec=.40)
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

fill = bpy.data.lights.new('fill', 'AREA'); fill.energy = 90; fill.size = 9; fill.color = (.62, .74, 1.0)
fo = bpy.data.objects.new('fill', fill); C.objects.link(fo)
fo.location = (-5, -4.5, 4); fo.rotation_euler = (math.radians(62), 0, math.radians(-150))

# subjects
if WHAT in ('all', 'human'):
    for i, (pose, kind, x, cm) in enumerate((('haul', 'dhoti', -1.20, 'cloth2'), ('namaste', 'sari', 0.05, 'cloth_red'), ('carry', 'dhoti', 1.25, 'cloth_saf'))):
        b, cl, hr = human(f'h{i}', M, C, h=1.70, kind=kind, pose=pose, seed=i, cloth_mat=M.get(cm) if cm else None)
        b.location = (x, 0, 0); b.rotation_euler = (0, 0, math.radians(182 + i * 9))
if WHAT in ('all', 'horse'):
    hz, hm = horse('hz', M, C)
    hz.location = (0, 2.6, 0); hz.rotation_euler = (0, 0, math.radians(-105))
    r, rc, rh = human('rider', M, C, h=1.66, kind='dhoti', pose='walk', seed=9, cloth_mat=M['cloth_red'])
    r.location = (0, 2.6, 1.08); r.rotation_euler = (0, 0, math.radians(-105))

# camera
cam = bpy.data.cameras.new('cam'); cam.lens = 62
co = bpy.data.objects.new('cam', cam); C.objects.link(co); sc.camera = co
if WHAT == 'horse':
    co.location = (3.9, -0.6, 1.55); tgt = (0, 2.4, 1.0)
else:
    co.location = (1.5, -5.0, 1.36); tgt = (0.05, 0, 1.00)
tg = bpy.data.objects.new('tgt', None); C.objects.link(tg); tg.location = tgt
tc = co.constraints.new('TRACK_TO'); tc.target = tg; tc.track_axis = 'TRACK_NEGATIVE_Z'; tc.up_axis = 'UP_Y'
bpy.context.view_layer.update()

sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'
sc.cycles.samples = int(os.environ.get('SPP', 64)); sc.cycles.use_denoising = True
sc.cycles.max_bounces = 6; sc.cycles.use_adaptive_sampling = True
sc.render.resolution_x, sc.render.resolution_y = 720, 1280
sc.render.resolution_percentage = int(os.environ.get('PCT', 100))
sc.view_settings.view_transform = 'AgX'
sc.view_settings.exposure = -0.35
try: sc.view_settings.look = 'AgX - Punchy'
except Exception: pass
sc.render.image_settings.file_format = 'PNG'
sc.render.filepath = OUT
bpy.ops.render.render(write_still=True)
print('TEST DONE', OUT, flush=True)
