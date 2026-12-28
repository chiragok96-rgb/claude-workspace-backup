# Falling and spilling paddy: every grain is a pure function of time, so any frame can be rendered on its own.
import bpy,numpy as np,math
ST=[]
def _base():
    P=[];u=6
    for j,(r,x) in enumerate(((0,-1),(.8,-.55),(1,0),(.8,.55),(0,1))):
        for k in range(u):P.append((x*.0046,r*.0016*math.cos(k*6.283/u),r*.0013*math.sin(k*6.283/u)))
    F=[(j*u+k,j*u+(k+1)%u,(j+1)*u+(k+1)%u,(j+1)*u+k) for j in range(4) for k in range(u)];return np.array(P),F
BP,BF=_base()
def stream(name,mat,n,t0,t1,p0,v0,z1,spill=None,seed=1,spread=.006):
    "p0 lip, v0 first speed, z1(t) height where a grain disappears into the pile. spill=(centre, r0, r1, ztable): roll out over a rim instead"
    r=np.random.default_rng(seed);me=bpy.data.meshes.new(name);nb=len(BP);vs=np.zeros((n*nb,3));fs=[tuple(i*nb+q for q in f) for i in range(n) for f in BF];me.from_pydata(vs.tolist(),[],fs);me.materials.append(mat)
    for p in me.polygons:p.use_smooth=True
    o=bpy.data.objects.new(name,me);bpy.context.scene.collection.objects.link(o)
    q=r.normal(size=(n,4));q/=np.linalg.norm(q,axis=1)[:,None];w,x,y,z=q.T;Rm=np.stack([1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w),2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w),2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)],1).reshape(n,3,3)
    ST.append(dict(o=o,n=n,te=np.sort(r.uniform(t0,t1,n)),p=np.array(p0)+r.normal(0,spread,(n,3)),v=np.array(v0)*r.uniform(.8,1.25,(n,1))+r.normal(0,.05,(n,3)),z1=z1,sp=spill,B=np.einsum('nij,kj->nki',Rm,BP),a=r.uniform(0,6.283,n),d=r.random(n),r=r));return o
def update(t):
    for s in ST:
        T=t-s['te'];on=T>=0
        if s['sp'] is None:
            c=s['p']+s['v']*T[:,None];c[:,2]-=4.905*T**2;on&=c[:,2]>s['z1'](t)
        else:
            C,r0,r1,zt=s['sp'];sp=.22+.28*s['d'];h=C[2]-zt;tf=(2*h/9.81)**.5;q=np.clip(T,0,None);air=np.minimum(q,tf);rad=r0+sp*air;roll=np.clip(q-tf,0,None);far=r0+sp*tf+(r1-r0)*s['d']**1.4*(1-np.exp(-roll*5));rad=np.where(q<tf,rad,far);c=np.stack([C[0]+rad*np.cos(s['a']),C[1]+rad*np.sin(s['a']),np.maximum(C[2]-4.905*air**2,zt+.0015+.004*(s['a']%1)*np.exp(-(rad-r0)*18))],1)
        V=np.where(on[:,None,None],s['B']+c[:,None,:],np.array([0,0,-50.])).reshape(-1);m=s['o'].data;m.vertices.foreach_set('co',V.astype(np.float32));m.update()
