# view8.py <out.jpg> <mode> <action...>: mode seq = 6 phases side on + front/back; face = close-ups
import bpy, sys, math, numpy as np
from mathutils import Vector
H='/home/user/konark/people8/'; out, mode, acts = sys.argv[1], sys.argv[2], sys.argv[3:]
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; D=bpy.data
def lnk(o): sc.collection.objects.link(o); return o
lod = 0
for r,a in enumerate(acts):
    with D.libraries.load(H+a+'.blend') as (s,d): d.meshes=['A_%s_%d'%(a,l) for l in (0,1,2)]
    z=np.load(H+a+'.npz'); K=int(z['K']); base=[D.meshes['A_%s_%d'%(a,l)] for l in (0,1,2)]
    def inst(lod,k,x,y,rz):
        m=base[lod].copy(); co=np.empty(len(m.vertices)*3,'f'); m.vertices.foreach_get('co',co); co+=(z['d%d'%lod][k]/32767*z['m%d'%lod]).astype('f').ravel(); m.vertices.foreach_set('co',co); m.update(); o=lnk(D.objects.new('p',m)); o.location=(x,y,0); o.rotation_euler.z=rz; return o
    if mode=='seq':
        for i in range(6): inst(0,i*K//6,i*1.35,r*0,math.radians(90 if a!='x' else 0)).location.z=-r*2.35
        inst(0,0,8.2,0,0).location.z=-r*2.35; inst(0,K//2,9.3,0,math.pi).location.z=-r*2.35; inst(1,0,10.4,0,.6).location.z=-r*2.35; inst(2,0,11.4,0,.6).location.z=-r*2.35
        g=lnk(D.objects.new('g',D.meshes.new('g'))); g.data.from_pydata([(-1,-2,-r*2.35),(12.2,-2,-r*2.35),(12.2,.8,-r*2.35),(-1,.8,-r*2.35)],[],[(0,1,2,3)])
    else:
        o=inst(0,0,r*.62,0,.35); h=max(v.co.z for v in o.data.vertices); o.location.z=1.75-h if a not in ('chisel',) else 1.75-h
n=len(acts); sc.world=D.worlds.new('w'); sc.world.use_nodes=True; sc.world.node_tree.nodes['Background'].inputs[0].default_value=(.45,.6,.85,1); sc.world.node_tree.nodes['Background'].inputs[1].default_value=.55
l=lnk(D.objects.new('s',D.lights.new('s','SUN'))); l.data.energy=4; l.data.color=(1,.82,.6); l.data.angle=.03; l.rotation_euler=(math.radians(52),0,math.radians(-38))
c=lnk(D.objects.new('c',D.cameras.new('c'))); c.data.type='ORTHO'; sc.camera=c; c.rotation_euler=(math.radians(88),0,0)
if mode=='seq': sc.render.resolution_x=1900; sc.render.resolution_y=int(1900*2.35*n/13.0); c.data.ortho_scale=13; c.location=(5.55,-20,.95+.7-(n-1)*2.35/2)
else: sc.render.resolution_x=min(1900,520*n); sc.render.resolution_y=560; c.data.ortho_scale=.62*max(1,n); c.location=((n-1)*.31,-6,1.72)
sc.render.engine='CYCLES'; sc.cycles.samples=14; sc.cycles.use_denoising=True; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.render.image_settings.file_format='JPEG'; sc.render.filepath=out; bpy.ops.render.render(write_still=True)
