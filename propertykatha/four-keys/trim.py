# clean straight hem for the saree blouse (run after settle.py sister)
import bpy,bmesh,os
f=os.path.dirname(os.path.abspath(__file__))+'/assets/cast/sister_s.blend';bpy.ops.wm.open_mainfile(filepath=f)
o=[o for o in bpy.data.objects if 't-shirt' in o.name][0];z=1.025;bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,z),plane_no=(0,0,1),clear_inner=True)
e=[q for q in bm.edges if q.is_boundary and all(v.co.z<z+.002 for v in q.verts)];r=bmesh.ops.extrude_edge_only(bm,edges=e);vs=[g for g in r['geom'] if isinstance(g,bmesh.types.BMVert)]
for v in vs:v.co.z+=.006;v.co.x*=.985;v.co.y=v.co.y*.985
bm.to_mesh(o.data);bm.free();bpy.ops.wm.save_as_mainfile(filepath=f);print('TRIM ok',len(e))
