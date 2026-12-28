import bpy,glob,os,sys
from mathutils import Vector as V
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for d in sorted(glob.glob(H+'/assets/ph/*')):
    f=d+'/'+os.path.basename(d)+'.blend'
    if not os.path.exists(f):print('NONE',d);continue
    bpy.ops.wm.read_factory_settings(use_empty=True)
    with bpy.data.libraries.load(f) as(a,b):b.objects=a.objects
    for o in b.objects:
        if o:bpy.context.scene.collection.objects.link(o)
    bpy.context.view_layer.update();r=[]
    for o in b.objects:
        if o and o.type=='MESH':
            P=[o.matrix_world@V(c) for c in o.bound_box];r.append((o.name[:28],len(o.data.polygons),[round(min(p[i] for p in P),2) for i in range(3)],[round(max(p[i] for p in P),2) for i in range(3)]))
    print('##',os.path.basename(d),len(r),r[:5] if len(r)>5 else r)
