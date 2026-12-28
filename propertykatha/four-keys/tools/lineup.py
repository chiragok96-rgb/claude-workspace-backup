import bpy,sys,os,math,time
from mathutils import Vector as V
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,H)
out=sys.argv[1];names=sys.argv[2].split(',');mode=sys.argv[3] if len(sys.argv)>3 else 'full';spp=int(sys.argv[4]) if len(sys.argv)>4 else 24
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
for i,n in enumerate(names):
    with bpy.data.libraries.load(f'{H}/assets/cast/{n}_s.blend') as(a,b):b.objects=a.objects
    for o in b.objects:sc.collection.objects.link(o)
    r=bpy.data.objects[n+'_rig'];r.location.x=(i-(len(names)-1)/2)*.75;r.rotation_euler.z=float(sys.argv[5]) if len(sys.argv)>5 else 0
g=bpy.data.meshes.new('g');g.from_pydata([(-20,-20,0),(20,-20,0),(20,20,0),(-20,20,0)],[],[(0,1,2,3)]);o=bpy.data.objects.new('g',g);sc.collection.objects.link(o);m=bpy.data.materials.new('g');m.use_nodes=True;m.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.24,.13,.07,1);g.materials.append(m)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;nt=w.node_tree;e=nt.nodes.new('ShaderNodeTexEnvironment');e.image=bpy.data.images.load(H+'/assets/hdr/qwantani_late_afternoon_puresky.hdr');nt.links.new(e.outputs[0],nt.nodes['Background'].inputs[0])
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);sc.collection.objects.link(co);sc.camera=co
if mode=='full':co.location=(0,-6.2,1.35);c.lens=50;tgt=V((0,0,.92))
else:co.location=(0,-2.9,1.62);c.lens=50;tgt=V((0,0,1.5))
co.rotation_euler=(tgt-co.location).to_track_quat('-Z','Y').to_euler()
sc.render.engine='CYCLES';cy=sc.cycles;cy.samples=spp;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.max_bounces=5;sc.render.resolution_x,sc.render.resolution_y=1200,700;sc.view_settings.view_transform='AgX';sc.render.filepath=out;t=time.time();bpy.ops.render.render(write_still=True);print('TIME',time.time()-t)
