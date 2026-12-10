"""What does the camera ACTUALLY see at a frame?

Two mistakes this exists to stop (both made on 2026-12-10):
  1. Framing computed from source constants instead of the built scene. build.py does not place
     things where the tables in rath.py say, and objects sit elsewhere once their appear() has run,
     so every number must come from the evaluated depsgraph at the frame being shot.
  2. Lens arithmetic that assumes the 36 mm sensor spans the frame WIDTH. sensor_fit is AUTO and
     the frame is 1080x1920, so Blender maps 36 mm to the 1920 axis: the horizontal field is
     36*1080/1920 = 20.25 mm, and a hand-computed width is 1.78x too wide. world_to_camera_view
     gets this right, so ask it instead of doing the trigonometry.

  tools/framecheck.py <frame> <object-name-substring> [more...]
prints each match's pixel bounding box and whether a ray from the camera reaches its centre.
"""
import bpy, sys, mathutils
from bpy_extras.object_utils import world_to_camera_view
a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
bpy.ops.wm.open_mainfile(filepath='/home/user/srimandir/srimandir.blend')
sc = bpy.context.scene; cam = sc.camera
F = int(a[0]); pats = a[1:]
sc.frame_set(F)
dg = bpy.context.evaluated_depsgraph_get()
RX, RY = sc.render.resolution_x, sc.render.resolution_y
print(f'frame {F}  picture {F/24:.2f}s  lens {cam.data.lens:.1f}  cam '
      f'({cam.matrix_world.translation.x:.1f},{cam.matrix_world.translation.y:.1f},{cam.matrix_world.translation.z:.1f})')
print('%-30s %-21s %-19s %s' % ('object', 'px x', 'px y', 'centre ray'))
for ob in bpy.data.objects:
    if ob.type != 'MESH' or not any(p in ob.name for p in pats): continue
    oe = ob.evaluated_get(dg)
    if oe.hide_render: continue
    cs = [oe.matrix_world @ mathutils.Vector(c) for c in oe.bound_box]
    vs = [world_to_camera_view(sc, cam, c) for c in cs]
    if all(v.z <= 0 for v in vs): continue
    xs = [v.x * RX for v in vs]; ys = [(1 - v.y) * RY for v in vs]
    ctr = sum(cs, mathutils.Vector((0, 0, 0))) / 8
    o = cam.matrix_world.translation; d = (ctr - o)
    hit, loc, n, i, hob, mw = sc.ray_cast(dg, o, d.normalized(), distance=d.length - .05)
    # ray_cast ignores hide_render, so an object that does not render yet still "blocks". Say so.
    note = 'clear'
    if hit:
        hidden = hob.evaluated_get(dg).hide_render
        selfhit = hob.name == ob.name or hob.name.rsplit('_', 1)[0] == ob.name.rsplit('_', 1)[0]
        note = ('clear (%s not rendered)' % hob.name) if hidden else \
               ('clear (self)' if selfhit else 'BLOCKED by ' + hob.name)
    print('%-30s %7.0f..%-7.0f %7.0f..%-7.0f  %s' % (ob.name, min(xs), max(xs), min(ys), max(ys), note))
