import sys;sys.path.insert(0,'/home/user/konark/horse')
import bpy;from view import *
bpy.ops.wm.read_factory_settings(use_empty=True);sc=setup()
bpy.ops.import_scene.gltf(filepath='/home/user/konark/dl/horse/horse_statue_01_2k.gltf')
h=[o for o in bpy.data.objects if o.type=='MESH'][0]
if h.data.shape_keys:
    print('keys',[k.name for k in h.data.shape_keys.key_blocks]);h.shape_key_clear()
h.data.transform(h.matrix_world);h.matrix_world.identity()
vs=[v.co for v in h.data.vertices];lo=[min(v[i] for v in vs) for i in range(3)];hi=[max(v[i] for v in vs) for i in range(3)]
s=3.6/(hi[2]-lo[2])
for v in h.data.vertices:v.co=Vector(((v.co.x-(lo[0]+hi[0])/2)*s,(v.co.y-(lo[1]+hi[1])/2)*s,(v.co.z-lo[2])*s))
import bmesh;b=bmesh.new();b.from_mesh(h.data);b.verts.ensure_lookup_table()
seen=set();n=[]
for v in b.verts:
    if v.index in seen:continue
    st=[v];c=0;seen.add(v.index)
    while st:
        a=st.pop();c+=1
        for e in a.link_edges:
            q=e.other_vert(a)
            if q.index not in seen:seen.add(q.index);st.append(q)
    n.append(c)
print('verts',len(h.data.vertices),'islands',sorted(n)[-10:],'size',[(hi[i]-lo[i])*s for i in range(3)])
bpy.ops.wm.save_as_mainfile(filepath='/home/user/konark/horse/src.blend')
for i,l in enumerate([(0,-10,1.8),(10,0,1.8),(-10,0,1.8)]):shoot(sc,l,(0,0,1.8),f'/home/user/konark/horse/src{i}.png',ortho=4.2)
