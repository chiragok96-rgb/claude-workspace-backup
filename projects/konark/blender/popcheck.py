# every frame: which object turns on/off while inside the lens (and is not a landing/leaving piece)
import sys; sys.argv=['film']
from film import *
import time; t0=time.time(); bpy.context.view_layer.update()
cen={}; prev={}
WATCH=[g for g in GR]; rep={}
def infr(p,cam,rot,lens):
    q=rot.to_matrix().transposed()@(Vector(p)-cam)
    return q.z<-.3 and abs(q.x/-q.z)<10.125/lens*1.03 and abs(q.y/-q.z)<18/lens*1.03
def sample(g):
    P=[]
    for o in GR[g]['objs']:
        if o.type not in ('MESH',): continue
        M=o.matrix_world; b=[M@Vector(c) for c in o.bound_box]; P.append(sum(b,Vector())/8)
        if (b[6]-b[0]).length>3: P+=b
    return P
for g,q in GR.items():
    for a,b in q['win']:
        for T_,k in ((a,'ON'),(b,'OFF')):
            if T_<=0.02 or T_>=85.9: continue
            f=round(T_*24)/24; tt=f if k=='ON' else f-1/24
            state(max(0,tt),False); bpy.context.view_layer.update(); hit=[]
            for te in ((T_-1/24),T_+1/24):
                p,e,l,_=cam_at(te); hit.append(sum(infr(x,p,e,l) for x in sample(g)))
            if max(hit): print('%-9s %s %.2f  points in lens before/after: %s'%(g,k,T_,hit),flush=True)
print('done %.0fs'%(time.time()-t0))
