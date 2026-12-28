import bpy,sys,os;H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,H)
bpy.ops.wm.read_factory_settings(use_empty=True)
import numpy as np
from actor import *;from mathutils.bvhtree import BVHTree
for n,c,sh in(('elder','gamucha','polo'),('sister','pallu','t-shirt')):
    a=Actor(n);g=[o for o in a.obs if o.name.endswith(c)][0];w=[o for o in a.obs if sh in o.name][0];print('G',g.name,w.name,len(g.data.vertices),[m.type for m in g.modifiers],[m.type for m in w.modifiers])
    for nm,f in(('rest',lambda:B.reset(a.r)),('key',lambda:(B.reset(a.r),a.stance(),POSES['key'](a)))):
        f();dg=bpy.context.evaluated_depsgraph_get();t=BVHTree.FromObject(w,dg);e=g.evaluated_get(dg);d=[]
        for v in e.data.vertices:
            h=t.find_nearest(v.co);d.append((v.co-h[0]).dot(h[1]))
        d=np.array(d);z=np.array([v.co[:] for v in e.data.vertices]);print('G',n,nm,'under shirt %',round((d<0.001).mean()*100,1),'min',d.min().round(4),'med',np.median(d).round(4),'bbox',z.min(0).round(2),z.max(0).round(2))
    import collections;q=collections.Counter()
    for v in g.data.vertices:
        for x in v.groups:q[g.vertex_groups[x.group].name]+=x.weight
    print('G',[(k,round(v)) for k,v in q.most_common(8)])
