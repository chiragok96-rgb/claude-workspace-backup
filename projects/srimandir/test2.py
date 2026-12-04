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
# NOTE: Blender's random-walk subsurface bleaches a dark base colour to grey. Calibrated on spheres:
# sss=0 keeps a rich brown, sss=.14 greys it, sss=.30 washes it out. Keep it minimal and the specular low.
M['skin2'] = pbsdf('skin2', (.168, .076, .034), rough=.52, spec=.18, sss=.04, sss_r=(1.0, .28, .14))
def skin_detail(m):
    """Real skin reads through its CREASES. Drive the colour with ambient occlusion and surface
    cavity (pointiness) from the mesh itself, then add multi-scale pore noise on top. This is what
    procedural object-space noise could never give: darkening in the armpit, the elbow, the neck
    fold, around the knuckles and under the jaw."""
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    geo = nt.nodes.new('ShaderNodeNewGeometry')
    ao = nt.nodes.new('ShaderNodeAmbientOcclusion')
    ao.samples = 12
    ao.inputs['Distance'].default_value = .085

    # cavity: pointiness is 0.5 flat, <0.5 concave, >0.5 convex
    cav = nt.nodes.new('ShaderNodeMapRange')
    cav.inputs['From Min'].default_value = .42
    cav.inputs['From Max'].default_value = .58
    cav.clamp = True
    nt.links.new(geo.outputs['Pointiness'], cav.inputs['Value'])

    # combine occlusion and cavity into one shading mask
    mul = nt.nodes.new('ShaderNodeMath'); mul.operation = 'MULTIPLY'
    nt.links.new(ao.outputs['AO'], mul.inputs[0])
    nt.links.new(cav.outputs['Result'], mul.inputs[1])
    gam = nt.nodes.new('ShaderNodeMath'); gam.operation = 'POWER'
    gam.inputs[1].default_value = .55
    nt.links.new(mul.outputs[0], gam.inputs[0])

    # pores and fine grain, two scales
    n1 = nt.nodes.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = 480.0
    n1.inputs['Detail'].default_value = 6.0
    n2 = nt.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 42.0
    n2.inputs['Detail'].default_value = 5.0
    blend = nt.nodes.new('ShaderNodeMixRGB'); blend.blend_type = 'OVERLAY'
    blend.inputs['Fac'].default_value = .30
    nt.links.new(n2.outputs['Fac'], blend.inputs['Color1'])
    nt.links.new(n1.outputs['Fac'], blend.inputs['Color2'])

    # crease shading tints toward a deeper, redder brown rather than just going dark
    ramp = nt.nodes.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].position = .05
    ramp.color_ramp.elements[0].color = (.046, .015, .007, 1)     # deep crease
    ramp.color_ramp.elements[1].position = .95
    ramp.color_ramp.elements[1].color = (.205, .094, .040, 1)     # lit skin
    e = ramp.color_ramp.elements.new(.52)
    e.color = (.118, .050, .022, 1)
    nt.links.new(gam.outputs[0], ramp.inputs['Fac'])

    tint = nt.nodes.new('ShaderNodeMixRGB'); tint.blend_type = 'SOFT_LIGHT'
    tint.inputs['Fac'].default_value = .20
    nt.links.new(ramp.outputs['Color'], tint.inputs['Color1'])
    nt.links.new(blend.outputs['Color'], tint.inputs['Color2'])
    nt.links.new(tint.outputs['Color'], b.inputs['Base Color'])

    # roughness: creases hold moisture and read glossier, high points are drier
    rr = nt.nodes.new('ShaderNodeMapRange')
    rr.inputs['To Min'].default_value = .42
    rr.inputs['To Max'].default_value = .64
    nt.links.new(gam.outputs[0], rr.inputs['Value'])
    nt.links.new(rr.outputs['Result'], b.inputs['Roughness'])

    bump = nt.nodes.new('ShaderNodeBump'); bump.inputs['Strength'].default_value = .16
    bump.inputs['Distance'].default_value = .004
    nt.links.new(blend.outputs['Color'], bump.inputs['Height'])
    nt.links.new(bump.outputs['Normal'], b.inputs['Normal'])
    return m


skin_detail(M['skin2'])
M['cloth2'] = noisy(pbsdf('cloth2', (.88, .86, .80), rough=.86, spec=.18, sheen=.55), 420, .14)
M['cloth_saf'] = noisy(pbsdf('cloth_saf', (.72, .30, .055), rough=.82, spec=.20, sheen=.6), 420, .16)
M['cloth_grn'] = noisy(pbsdf('cloth_grn', (.10, .32, .20), rough=.84, spec=.18, sheen=.5), 420, .16)
M['cloth_ylw'] = noisy(pbsdf('cloth_ylw', (.80, .58, .09), rough=.82, spec=.20, sheen=.6), 420, .16)
M['cloth_red'] = noisy(pbsdf('cloth_red', (.56, .075, .065), rough=.84, spec=.18, sheen=.5), 420, .16)
M['hair2'] = pbsdf('hair2', (.0135, .0092, .0078), rough=.74, spec=.05)
M['dark2'] = pbsdf('dark2', (.040, .028, .024), rough=.40, spec=.42)
M['tilak'] = pbsdf('tilak', (.86, .83, .74), rough=.88, spec=.06)
M['eyew'] = pbsdf('eyew', (.86, .84, .82), rough=.22, spec=.60)
M['border'] = noisy(pbsdf('border', (.46, .075, .065), rough=.82, spec=.16, sheen=.45), 520, .18)
M['cloth2'] = tex_mat('dhoti', f'{TEX}/f087/Fabric087_1K-JPG_Color.jpg', f'{TEX}/f087/Fabric087_1K-JPG_NormalGL.jpg', f'{TEX}/f087/Fabric087_1K-JPG_Roughness.jpg', scale=9.0, tint=(1.22,1.18,1.06))
M['dhoti_red'] = tex_mat('dhoti_red', f'{TEX}/f087/Fabric087_1K-JPG_Color.jpg', f'{TEX}/f087/Fabric087_1K-JPG_NormalGL.jpg', f'{TEX}/f087/Fabric087_1K-JPG_Roughness.jpg', scale=9.0, tint=(.58,.13,.10))
M['horse2'] = noisy(pbsdf('horse2', (.22, .135, .085), rough=.58, spec=.30), 200, .22)
M['wood'] = noisy(pbsdf('wood', (.21, .125, .062), rough=.78, spec=.20), 180, .22)
M['rope'] = noisy(pbsdf('rope', (.40, .305, .165), rough=.92, spec=.10), 900, .20)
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
sky.sun_elevation = math.radians(46); sky.sun_rotation = math.radians(-38); sky.sun_intensity = .35 if hasattr(sky,'sun_intensity') else None
wn.links.new(sky.outputs['Color'], bg.inputs['Color']); bg.inputs['Strength'].default_value = .78
wn.links.new(bg.outputs['Background'], out.inputs['Surface'])

sun = bpy.data.lights.new('sun', 'SUN'); sun.energy = 3.1; sun.angle = math.radians(1.6)
sun.color = (1.0, .965, .92)
so = bpy.data.objects.new('sun', sun); C.objects.link(so)
so.rotation_euler = (math.radians(44), 0, math.radians(-38))

fill = bpy.data.lights.new('fill', 'AREA'); fill.energy = 55; fill.size = 10; fill.color = (1.0, .93, .80)
fo = bpy.data.objects.new('fill', fill); C.objects.link(fo)
fo.location = (-5, -4.5, 4); fo.rotation_euler = (math.radians(62), 0, math.radians(-150))

# subjects
if WHAT in ('all', 'human'):
    import basemesh_load, rig, dress, importlib
    for m in (basemesh_load, rig, dress): importlib.reload(m)
    bod, J0 = basemesh_load.build(C, M['skin2'], height=1.70, name='h0')
    bod.modifiers.new('sub', 'SUBSURF').render_levels = 1
    # everything that rides on the skin is built at REST and skinned with the body,
    # so the rig carries it through any pose
    extra = (dress.hair(C, J0, M, body=bod)
             + dress.beard(C, J0, M, body=bod)
             + dress.tilak(C, J0, M, body=bod)
             + dress.brows(C, J0, M, body=bod)
             )
    extra = [o for o in extra if o]
    ao = rig.build(C, J0, [bod] + extra)
    rig.pose(ao, os.environ.get('POSE', 'haul'))
    rig.ground(ao, [bod] + extra)
    def jp(bone, tail=False):
        pb = ao.pose.bones.get(bone)
        return tuple(ao.matrix_world @ (pb.tail if tail else pb.head)) if pb else J0['pelvis']
    JP = dict(J0); JP['pelvis'] = jp('pelvis'); JP['l-knee'] = jp('shin_L'); JP['r-knee'] = jp('shin_R')
    cl, SETTLE = dress.dhoti(C, bod, JP, M, seed=2)
    print('assembled, pieces', len(extra), flush=True)

    # --- the shot: ropes running to a wooden sledge loaded with khondalite blocks ---
    import mathutils as _mu
    hL = ao.pose.bones.get('hand_L'); hR = ao.pose.bones.get('hand_R')
    gl = (ao.matrix_world @ hL.tail) if hL else _mu.Vector((-.2, -.5, .9))
    gr = (ao.matrix_world @ hR.tail) if hR else _mu.Vector((.2, -.5, .9))
    SLED = _mu.Vector((0.0, -3.05, 0.0))
    for g0, dx in ((gl, -.16), (gr, .16)):
        end = SLED + _mu.Vector((dx, .62, .17))
        d = end - g0; L = d.length
        bpy.ops.mesh.primitive_cylinder_add(radius=.016, depth=L, location=tuple((g0 + end) / 2))
        o = bpy.context.object
        o.rotation_mode = 'QUATERNION'
        o.rotation_quaternion = d.to_track_quat('Z', 'Y')
        o.data.materials.append(M['rope'])
        for pp in o.data.polygons: pp.use_smooth = True
    # sledge: two runners and a cross beam
    for dx in (-.30, .30):
        bpy.ops.mesh.primitive_cube_add(size=1, location=(SLED.x + dx, SLED.y, .085))
        r_ = bpy.context.object; r_.scale = (.065, .92, .085); r_.data.materials.append(M['wood'])
        bpy.ops.object.modifier_add(type='BEVEL'); r_.modifiers['Bevel'].width = .018
    bpy.ops.mesh.primitive_cube_add(size=1, location=(SLED.x, SLED.y + .66, .20))
    cb = bpy.context.object; cb.scale = (.40, .075, .058); cb.data.materials.append(M['wood'])
    import random as _rnd
    rr = _rnd.Random(5)
    for i in range(3):
        bpy.ops.mesh.primitive_cube_add(size=1,
            location=(SLED.x + (i - 1) * .30 + rr.uniform(-.03, .03), SLED.y - .18 + rr.uniform(-.18, .18), .30))
        st = bpy.context.object
        st.scale = (.17, .22, .14); st.rotation_euler = (0, 0, rr.uniform(-.3, .3))
        st.data.materials.append(M['stone'])
        bpy.ops.object.modifier_add(type='BEVEL'); st.modifiers['Bevel'].width = .035
        bpy.ops.object.modifier_add(type='SUBSURF'); st.modifiers['Subdivision'].levels = 1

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
sc.view_settings.exposure = -0.42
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
