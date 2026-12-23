import bpy,sys,math
from mathutils import Vector
def setup(res=(700,700),spp=16):
    sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=spp;sc.cycles.use_denoising=True
    sc.render.resolution_x,sc.render.resolution_y=res;sc.view_settings.view_transform='AgX'
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.65,.8,1);w.node_tree.nodes['Background'].inputs[1].default_value=.6
    l=bpy.data.lights.new('s','SUN');l.energy=3.5;l.angle=.03;o=bpy.data.objects.new('s',l);sc.collection.objects.link(o);o.rotation_euler=(math.radians(50),0,math.radians(35))
    return sc
def shoot(sc,loc,tgt,path,ortho=None,lens=50):
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);sc.collection.objects.link(o);o.location=loc
    o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    if ortho:c.type='ORTHO';c.ortho_scale=ortho
    else:c.lens=lens
    sc.camera=o;sc.render.filepath=path;bpy.ops.render.render(write_still=True)
