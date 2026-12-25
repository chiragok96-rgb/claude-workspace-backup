# hall beside the pack picture at the same angle, on white
import bpy, math, sys
from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath='/home/user/konark/' + (sys.argv[2] if len(sys.argv) > 2 else 'konark_v7a.blend'))
sc = bpy.context.scene; O = bpy.data.objects
for o in O:
    if o.type in ('MESH', 'LIGHT'): o.hide_render = not (o.name.startswith(('jaga', 'plinth_', 'stair', 'kerb', 'wheel_')) or (sys.argv[1] == 'all' and o.name.startswith('v_')) or o.name == 'sun')
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1100, 1000, 70; sc.cycles.samples = 24
S = sc.world.node_tree.nodes['Sky Texture']; S.sun_elevation = math.radians(38); S.sun_rotation = math.radians(118)
d = Vector((math.sin(math.radians(118)) * .79, math.cos(math.radians(118)) * .79, .61)); O['sun'].rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler(); O['sun'].data.energy = 4.2; O['sun'].data.color = (1, .95, .88)
sc.view_settings.exposure = 0; c = O['cam']
for n, p, a, l in (('34', (100, -52, 13), (12, 0, 18), 47), ('F', (118, 0, 12), (14, 0, 19), 56)):
    c.location = p; c.data.lens = l; c.rotation_euler = (Vector(a) - Vector(p)).to_track_quat('-Z', 'Y').to_euler(); sc.render.filepath = '/home/user/konark/ref/cmp_%s.jpg' % n; bpy.ops.render.render(write_still=True)
