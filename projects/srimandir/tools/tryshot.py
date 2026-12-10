"""Try a camera WITHOUT rebuilding: tools/tryshot.py <frame> cx,cy,cz tx,ty,tz lens <patterns...>
Aims by moving cam_target (the camera has a TRACK_TO on it) and reports each match's pixel box."""
import bpy, sys, mathutils
from bpy_extras.object_utils import world_to_camera_view
a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
F = int(a[0]); C_ = [float(x) for x in a[1].split(',')]; T_ = [float(x) for x in a[2].split(',')]
LENS = float(a[3]); pats = a[4:]
bpy.ops.wm.open_mainfile(filepath='/home/user/srimandir/srimandir.blend')
sc = bpy.context.scene; cam = sc.camera; sc.frame_set(F)
cam.animation_data_clear(); tgt = bpy.data.objects['cam_target']; tgt.animation_data_clear()
cam.location = mathutils.Vector(C_); tgt.location = mathutils.Vector(T_); cam.data.lens = LENS
bpy.context.view_layer.update()
dg = bpy.context.evaluated_depsgraph_get()
RX, RY = sc.render.resolution_x, sc.render.resolution_y
print('frame %d (picture %.2fs) cam %s -> %s lens %g' % (F, F / 24, C_, T_, LENS))
for ob in bpy.data.objects:
    if ob.type != 'MESH' or not any(p in ob.name for p in pats): continue
    oe = ob.evaluated_get(dg)
    if oe.hide_render: continue
    cs = [oe.matrix_world @ mathutils.Vector(c) for c in oe.bound_box]
    vs = [world_to_camera_view(sc, cam, c) for c in cs]
    if all(v.z <= 0 for v in vs): continue
    xs = [v.x * RX for v in vs]; ys = [(1 - v.y) * RY for v in vs]
    ctr = sum(cs, mathutils.Vector((0, 0, 0))) / 8
    d = ctr - cam.location
    hit, loc, n, i, hob, mw = sc.ray_cast(dg, cam.location, d.normalized(), distance=d.length - .05)
    note = 'clear'
    if hit:
        if hob.evaluated_get(dg).hide_render: note = 'clear (%s not rendered)' % hob.name
        elif hob.name.rsplit('_', 1)[0] == ob.name.rsplit('_', 1)[0]: note = 'clear (self)'
        else: note = 'BLOCKED by ' + hob.name
    print('  %-26s x %6.0f..%-6.0f  y %6.0f..%-6.0f  %s' % (ob.name, min(xs), max(xs), min(ys), max(ys), note))
