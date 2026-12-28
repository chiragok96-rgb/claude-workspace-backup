# Gives each person a natural standing pose as their new rest pose, then drapes the dhoti / saree / gamucha with a real cloth simulation.   python3 settle.py <name>
import bpy,sys,math,os,numpy as np,bmesh
from mathutils import Vector as V
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H);import body as B;from people import CAST
from mathutils import kdtree
name=sys.argv[1];c=CAST[name];bpy.ops.wm.open_mainfile(filepath=f'{H}/assets/cast/{name}.blend');sc=bpy.context.scene
r=bpy.data.objects[name+'_rig'];b=bpy.data.objects[name];B.reset(r)
for s,x in(('L',1),('R',-1)):
    d=B.seg(r,'clavicle.'+s,'upperarm01.'+s);d.z-=.018;B.aim(r,'clavicle.'+s,'upperarm01.'+s,d)
    B.aim(r,'upperarm01.'+s,'lowerarm01.'+s,(x*.17,.05,-1));B.aim(r,'lowerarm01.'+s,'wrist.'+s,(x*.10,-.20,-1));B.hand(r,s,(x*.02,-.16,-1),(-x,.15,0));B.curl(r,s,[10,14,17,20],(10,8))
    B.aim(r,'upperleg01.'+s,'lowerleg01.'+s,(-x*.012,-.02,-1));B.aim(r,'lowerleg01.'+s,'foot.'+s,(-x*.004,.045,-1))
    f=B.seg(r,'foot.'+s,'toe3-1.'+s);B.aim(r,'foot.'+s,'toe3-1.'+s,(x*.03,-.15,f.z))
r.pose.bones['head'].scale=(1.045,)*3
B.upd();dg=bpy.context.evaluated_depsgraph_get()
ms=[o for o in bpy.data.objects if o.type=='MESH']
full={}                                                   # the un-hidden body is what cloth collides with
for m in b.modifiers:
    if m.type=='MASK' and m.name!='Hide helpers':m.show_viewport=False
B.upd();dg=bpy.context.evaluated_depsgraph_get();coll=bpy.data.meshes.new_from_object(b.evaluated_get(dg),depsgraph=dg)
if c.get('dhoti') or c.get('saree'):pass
else:
    for m in b.modifiers:m.show_viewport=True
B.upd();dg=bpy.context.evaluated_depsgraph_get()
new={o:bpy.data.meshes.new_from_object(o.evaluated_get(dg),preserve_all_data_layers=True,depsgraph=dg) for o in ms}
for o,m in new.items():
    if o.data.shape_keys:o.shape_key_clear()
    o.modifiers.clear();o.data=m
bpy.context.view_layer.objects.active=r;r.select_set(True);bpy.ops.object.mode_set(mode='POSE');bpy.ops.pose.armature_apply(selected=False);bpy.ops.object.mode_set(mode='OBJECT')
lo=min(v.co.z for o in ms for v in o.data.vertices)
for o in ms:
    for v in o.data.vertices:v.co.z-=lo
    md=o.modifiers.new('Armature','ARMATURE');md.object=r
for v in coll.vertices:v.co.z-=lo
bpy.ops.object.mode_set(mode='EDIT')
for eb in r.data.edit_bones:
    pass
bpy.ops.transform.translate(value=(0,0,-lo)) if False else None
import mathutils
conn=[(eb,eb.use_connect) for eb in r.data.edit_bones]
for eb,_ in conn:eb.use_connect=False
P={eb.name:(eb.head.copy(),eb.tail.copy()) for eb in r.data.edit_bones}
for eb in r.data.edit_bones:h,t=P[eb.name];eb.head=(h.x,h.y,h.z-lo);eb.tail=(t.x,t.y,t.z-lo)
bpy.ops.object.mode_set(mode='OBJECT')
J=lambda n:r.data.bones[n].head_local.copy()
# ---------- cloth
import bmesh as _b
_g={g.index for g in b.vertex_groups if g.name.startswith(('lowerarm','wrist','finger','metacarpal','upperarm02'))}
_bm=_b.new();_bm.from_mesh(coll);_dl=_bm.verts.layers.deform.verify();_b.ops.delete(_bm,geom=[v for v in _bm.verts if sum(w for g,w in v[_dl].items() if g in _g)>.5],context='VERTS');_bm.to_mesh(coll);_bm.free()
import importlib;cl=importlib.import_module('cloth')
if c.get('dhoti'):
    cl.skirt(b,coll,r,name+'.dhoti',top=J('spine05').z+.045,bot=.085,mat=cl.woven(name+'.dhoti',c['dhoti'],border=(.30,.03,.02),bw=.035),pleat=(.9,7))
    cl.strip(b,coll,r,name+'.gamucha',kind='gamucha',mat=cl.gamucha(name+'.gamucha'))
if c.get('saree'):
    m=cl.sambalpuri(name+'.saree');cl.skirt(b,coll,r,name+'.saree',top=J('spine05').z+.095,bot=.02,mat=m,pleat=(1.15,9));cl.strip(b,coll,r,name+'.pallu',kind='pallu',mat=m)
if c.get('mous'):cl.moustache(b,r,name+'.moustache',(.50,.48,.45) if c.get('grey') else (.02,.014,.011),c['mous'])
if not c['g']:
    from mathutils.bvhtree import BVHTree;ez=J('eye.L').z;t=BVHTree.FromPolygons([v.co[:] for v in b.data.vertices],[p.vertices[:] for p in b.data.polygons]);h=t.ray_cast(V((0,-1,ez+.024)),V((0,1,0)));bm=bmesh.new();bmesh.ops.create_circle(bm,cap_ends=True,segments=24,radius=.0048);m=bpy.data.meshes.new('b');bm.to_mesh(m);o=bpy.data.objects.new(name+'.bindi',m);sc.collection.objects.link(o)
    q=h[1].to_track_quat('Z','Y')
    for v in m.vertices:v.co=h[0]+h[1]*.0008+q@v.co
    mt=bpy.data.materials.new('bindi');mt.use_nodes=True;mt.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.35,.01,.01,1);m.materials.append(mt);o.vertex_groups.new(name='head').add(range(len(m.vertices)),1,'REPLACE');o.modifiers.new('A','ARMATURE').object=r;o.parent=r
for o in bpy.data.objects:
    if o.type=='MESH':
        for p in o.data.polygons:p.use_smooth=True
for o in list(bpy.data.objects):
    if o.name.startswith('_'):bpy.data.objects.remove(o)
bpy.ops.wm.save_as_mainfile(filepath=f'{H}/assets/cast/{name}_s.blend');print('SETTLED',name,round(max(v.co.z for v in coll.vertices),3),[o.name for o in bpy.data.objects])
