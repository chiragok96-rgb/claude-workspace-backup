# view7.py <pose,...> : front-3/4, back-3/4 of each figure in one row -> people7/view.jpg
import bpy, sys, math
from mathutils import Vector
P = sys.argv[1].split(','); bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
for i, p in enumerate(P):
    with bpy.data.libraries.load('/home/user/konark/people7/%s.blend' % p) as (a, b): b.objects = [n for n in a.objects if n.startswith('fig_')]
    o = b.objects[0]
    for k, r in enumerate((35, 200)):
        c = o.copy(); sc.collection.objects.link(c); c.location = (i * 2.9 + k * 1.45, 0, 0); c.rotation_euler.z = math.radians(r)
w = len(P) * 2.9
me = bpy.data.meshes.new('g'); me.from_pydata([(-50, -50, 0), (50, -50, 0), (50, 50, 0), (-50, 50, 0)], [], [(0, 1, 2, 3)]); g = bpy.data.objects.new('g', me); sc.collection.objects.link(g)
m = bpy.data.materials.new('g'); m.use_nodes = True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.36, .27, .18, 1); me.materials.append(m)
W = bpy.data.worlds.new('w'); sc.world = W; W.use_nodes = True; W.node_tree.nodes['Background'].inputs[0].default_value = (.55, .68, .9, 1); W.node_tree.nodes['Background'].inputs[1].default_value = .7
l = bpy.data.lights.new('s', 'SUN'); l.energy = 3.6; l.color = (1, .88, .72); l.angle = .02; s = bpy.data.objects.new('s', l); s.rotation_euler = (math.radians(48), 0, math.radians(35)); sc.collection.objects.link(s)
c = bpy.data.cameras.new('c'); c.type = 'ORTHO'; c.ortho_scale = max(w, 2.6); C = bpy.data.objects.new('c', c); C.location = (w / 2 - .72, -20, 3.2); C.rotation_euler = ((Vector((w / 2 - .72, 0, 1.05)) - C.location).to_track_quat('-Z', 'Y')).to_euler(); sc.collection.objects.link(C); sc.camera = C
sc.render.engine = 'CYCLES'; sc.cycles.samples = 20; sc.cycles.use_denoising = True; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
sc.render.resolution_x = int(min(1600, 760 * w / 2.9)); sc.render.resolution_y = int(sc.render.resolution_x * 2.5 / max(w, 2.6)); sc.render.filepath = '/home/user/konark/people7/view.jpg'; sc.render.image_settings.file_format = 'JPEG'; bpy.ops.render.render(write_still=True)
