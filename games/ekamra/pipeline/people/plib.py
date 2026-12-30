"""Mesh, distance-field and cloth helpers for the people of Ekamra. Metres, y up, people face +z, their left is +x."""
import numpy as np,numba as nb,os
from scipy.spatial import cKDTree,ConvexHull
from scipy.ndimage import map_coordinates,distance_transform_edt
from scipy.sparse import coo_matrix,diags
B=['Pelvis','Spine','Spine1','Spine2','Neck','Head','L Clavicle','L UpperArm','L Forearm','L Hand','R Clavicle','R UpperArm','R Forearm','R Hand','L Thigh','L Calf','L Foot','L Toe0','R Thigh','R Calf','R Foot','R Toe0','L Finger2','R Finger2']; ix={n:i for i,n in enumerate(B)}
KEYS='PNUWCLKASG'  # position normal uv weights tint layer channel ao sway gloss
DIM=dict(P=3,N=3,U=2,W=24,C=3,L=0,K=0,A=0,S=0,G=0); DEF=dict(P=0,N=0,U=0,W=0,C=1,L=0,K=0,A=1,S=0,G=.35)
sst=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((np.asarray(x,float)-a)/(b-a),0,1))
nrm=lambda v:v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-12)
class M:
    def __init__(s,P,F,**k):
        s.P=np.asarray(P,float).reshape(-1,3); s.F=np.asarray(F,np.int64).reshape(-1,3); n=len(s.P)
        for q in KEYS[1:]:
            v=k.get(q); d=DIM[q]; sh=(n,d) if d else (n,); a=np.zeros(sh)+(DEF[q] if v is None else np.asarray(v,float)); setattr(s,q,a)
        if k.get('N') is None: s.normals()
    def copy(s): return M(s.P.copy(),s.F.copy(),**{q:getattr(s,q).copy() for q in KEYS[1:]})
    def normals(s,keep=None):
        a,b,c=s.P[s.F].transpose(1,0,2); f=np.cross(b-a,c-a); _,i=np.unique(np.round(s.P*2e4).astype(np.int64),axis=0,return_inverse=True); i=i.ravel(); n=np.zeros((i.max()+1,3))
        for k in range(3): np.add.at(n,i[s.F[:,k]],f)
        s.N=nrm(n)[i]; return s
    def pick(s,mask):
        F=s.F[mask]; u,i=np.unique(F.ravel(),return_inverse=True); return M(s.P[u],i.reshape(-1,3),**{q:getattr(s,q)[u] for q in KEYS[1:]})
    def set(s,**k):
        for q,v in k.items(): a=getattr(s,q); a[...]=v
        return s
    def flip(s): s.F=s.F[:,::-1].copy(); s.N=-s.N; return s
    @property
    def fp(s): return s.P[s.F]
def cat(ms):
    ms=[m for m in ms if m is not None and len(m.F)]; o=np.cumsum([0]+[len(m.P) for m in ms]); return M(np.concatenate([m.P for m in ms]),np.concatenate([m.F+o[i] for i,m in enumerate(ms)]),**{q:np.concatenate([getattr(m,q) for m in ms]) for q in KEYS[1:]})
def clip(m,f):
    """keep the part of the mesh where f>0, cutting triangles cleanly along f=0"""
    f=np.where(np.abs(f)<1e-7,1e-7,f); F=m.F; s=f[F]>0; c=s.sum(1); out=[F[c==3]]; base=len(m.P); A={q:[getattr(m,q)] for q in KEYS}
    for cnt in (1,2):
        T=F[c==cnt]
        if not len(T): continue
        S=s[c==cnt]; odd=(S if cnt==1 else ~S).argmax(1); r=np.arange(len(T)); a,b,d=[T[r,(odd+i)%3] for i in range(3)]; t1=f[a]/(f[a]-f[b]); t2=f[a]/(f[a]-f[d]); i1=base+r; i2=i1+len(T); base+=2*len(T)
        for q in KEYS:
            v=getattr(m,q); w=lambda t:t[:,None] if v.ndim>1 else t; A[q]+=[v[a]+(v[b]-v[a])*w(t1),v[a]+(v[d]-v[a])*w(t2)]
        out+= [np.stack([a,i1,i2],1)] if cnt==1 else [np.stack([i1,b,d],1),np.stack([i1,d,i2],1)]
    n=M(np.concatenate(A['P']),np.concatenate(out),**{q:np.concatenate(A[q]) for q in KEYS[1:]}); n.N=nrm(n.N); return n.pick(np.ones(len(n.F),bool))
def grid(P,cu=False,cv=False,U=None,flip=False,**k):
    """P: (nv,nu,3) grid -> mesh; cu closes the u direction (the seam is doubled so texture runs on)"""
    if cu: P=np.concatenate([P,P[:,:1]],1)
    if cv: P=np.concatenate([P,P[:1]],0)
    nv,nu=P.shape[:2]; i=np.arange(nv*nu).reshape(nv,nu); a,b,c,d=i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]; F=np.concatenate([np.stack([a,d,c],-1).reshape(-1,3),np.stack([a,c,b],-1).reshape(-1,3)]); F=F[:,::-1] if flip else F
    if U is None: v,u=np.mgrid[0:1:nv*1j,0:1:nu*1j]; U=np.stack([u,v],-1)
    return M(P.reshape(-1,3),F,U=np.asarray(U).reshape(-1,2),**k)
def dens(m,k):
    """subdivide every triangle into 4, k times"""
    for _ in range(k):
        F=m.F; E=np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1); u,i=np.unique(E,axis=0,return_inverse=True); i=i.ravel().reshape(3,-1)+len(m.P); a,b,c=F.T; x,y,z=i; F2=np.concatenate([np.stack(q,1) for q in((a,x,z),(x,b,y),(z,y,c),(x,y,z))]); m=M(np.concatenate([m.P,(m.P[u[:,0]]+m.P[u[:,1]])/2]),F2,**{q:np.concatenate([getattr(m,q),(getattr(m,q)[u[:,0]]+getattr(m,q)[u[:,1]])/2]) for q in KEYS[1:]}); m.N=nrm(m.N)
    return m
class Near:
    """nearest point on a surface, through dense samples"""
    def __init__(s,m,h=.007):
        T=m.fp; e=np.linalg.norm(T-np.roll(T,1,1),axis=2).max(1); k=np.clip(np.ceil(e/h),1,40).astype(int); I=[];Bc=[]
        for q in np.unique(k):
            t=np.nonzero(k==q)[0]; i,j=np.meshgrid(np.arange(q),np.arange(q)); a=np.stack([(i+1/3)/q,(j+1/3)/q],-1)[i+j<q]; b=np.stack([(i+2/3)/q,(j+2/3)/q],-1)[i+j<q-1]; ab=np.concatenate([a,b]); bc=np.column_stack([1-ab.sum(1),ab]); I.append(np.repeat(t,len(bc))); Bc.append(np.tile(bc,(len(t),1)))
        s.m=m; s.I=np.concatenate(I); s.B=np.concatenate(Bc); s.P=np.einsum('nk,nkd->nd',s.B,T[s.I]); s.N=nrm(np.einsum('nk,nkd->nd',s.B,m.N[m.F][s.I])); s.t=cKDTree(s.P)
    def __call__(s,x):
        d,i=s.t.query(x,workers=-1); return d,i
    def at(s,i,q): return np.einsum('nk,nk...->n...',s.B[i],getattr(s.m,q)[s.m.F[s.I[i]]])
class SDF:
    def __init__(s,m,h=.012,pad=.16,near=None):
        n=near or Near(m); s.lo=m.P.min(0)-pad; s.h=h; q=4; s.n=(np.ceil((m.P.max(0)+pad-s.lo)/h/q).astype(int)+1)*q+1; cn=(s.n-1)//q+1
        def ev(g): d,i=n(g); sg=np.sign(((g-n.P[i])*n.N[i]).sum(1)); return d*np.where(sg==0,1,sg)
        c=ev(np.stack(np.meshgrid(*[np.arange(k) for k in cn],indexing='ij'),-1).reshape(-1,3)*h*q+s.lo).reshape(cn).astype('f4'); from scipy.ndimage import zoom
        G=np.stack(np.meshgrid(*[np.arange(k)/q for k in s.n],indexing='ij')); s.f=map_coordinates(c,G.reshape(3,-1),order=1).reshape(s.n).astype('f4'); k=np.nonzero(np.abs(s.f)<h*q*.95); s.f[k]=ev(np.stack(k,1)*h+s.lo)
    def __call__(s,x): return map_coordinates(s.f,((np.asarray(x)-s.lo)/s.h).reshape(-1,3).T,order=1,mode='nearest').reshape(np.asarray(x).shape[:-1])
    def grad(s,x,e=.008): x=np.asarray(x,float); return nrm(np.stack([s(x+np.eye(3)[k]*e)-s(x-np.eye(3)[k]*e) for k in range(3)],-1))
    def closed(s,r):
        """the same body with hollows narrower than 2r bridged, as taut cloth does"""
        from scipy.ndimage import distance_transform_edt as edt
        o=object.__new__(SDF); o.lo,o.h,o.n=s.lo,s.h,s.n; D=edt(s.f<r)*s.h; o.f=np.where(s.f<r,np.minimum(r-D+s.h*.5,s.f),s.f).astype('f4'); from scipy.ndimage import gaussian_filter as gf; o.f=gf(o.f,.8); return o
    def proj(s,x,d,it=8,pull=1.):
        x=np.array(x,float)
        for _ in range(it): q=d-s(x); q=np.where(q<0,q*pull,q); x+=s.grad(x)*np.clip(q,-.03,.03)[...,None]
        return x
def adj(m):
    _,i=np.unique(np.round(m.P*2e4).astype(np.int64),axis=0,return_inverse=True); i=i.ravel(); n=i.max()+1; F=i[m.F]; r=np.concatenate([F[:,0],F[:,1],F[:,2],F[:,1],F[:,2],F[:,0]]); c=np.concatenate([F[:,1],F[:,2],F[:,0],F[:,0],F[:,1],F[:,2]]); A=coo_matrix((np.ones(len(r)),(r,c)),shape=(n,n)).tocsr(); A.data[:]=1; return i,A
def smooth(m,v,it=10,lam=.6,pin=None):
    i,A=adj(m); n=A.shape[0]; D=diags(1/np.maximum(np.asarray(A.sum(1)).ravel(),1)); L=D@A; x=np.zeros((n,)+v.shape[1:]); cnt=np.bincount(i,minlength=n); np.add.at(x,i,v); x/=cnt.reshape(-1,*[1]*(v.ndim-1)); x0=x.copy(); p=np.zeros(n,bool)
    if pin is not None: p[i[pin]]=True
    for _ in range(it): x=x+(L@x-x)*lam; x[p]=x0[p]
    return x[i]
def skin(m,near,it=6,drop=(),off=0):
    """copy bone weights from the body surface, then smooth them"""
    _,i=near(m.P-m.N*off); w=near.at(i,'W').copy(); w[:,[ix[b] for b in drop]]=0; bad=w.sum(1)<.05; w[bad,ix['Spine1']]=1; w=w/w.sum(1,keepdims=True); m.W=smooth(m,w,it) if it else w; m.W/=m.W.sum(1,keepdims=True); return m
def ring(m):
    """edges used by one triangle only -> boundary vertices"""
    i,_=adj(m); F=i[m.F]; e=np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1); u,c=np.unique(e,axis=0,return_counts=True); b=np.zeros(i.max()+1,bool); b[u[c==1].ravel()]=True; return b[i]
# ---------- avatars
AV=os.environ.get('AV','pp/av'); _c={}
def av(n):
    if n in _c: return {k:v.copy() for k,v in _c[n].items()}
    z=np.load(f'{AV}/{n}.npz'); o={}; names=[str(x).split('_',1)[1] for x in z['mats']]; U=z['UV'].copy(); U[:,1]=1-U[:,1]
    for k,nm in enumerate(names):
        s=np.repeat(z['M'],3)==k; key=np.column_stack([z['V'][s],np.round(U[s]*4096),np.round(z['N'][s]*32)]).astype(np.int64); _,f,i=np.unique(key,axis=0,return_index=True,return_inverse=True); o[nm]=M(z['P'][s][f],i.reshape(-1,3),N=z['N'][s][f],U=U[s][f],W=z['W'][s][f]); o[nm].E=z['E'][s][f]
    _c[n]=o; return {k:v.copy() for k,v in o.items()}
def rig(n): z=np.load(f'{AV}/{n}.npz'); return z['bq'],z['bp'],z['par']
def eyes(n,part='head'): av(n); return _c[n][part].E
# ---------- texture-space maps
@nb.njit(cache=True)
def _ras(T,A,O,H,W):
    for t in range(len(T)):
        x0,y0=T[t,0]; x1,y1=T[t,1]; x2,y2=T[t,2]; D=(x1-x0)*(y2-y0)-(x2-x0)*(y1-y0)
        if abs(D)<1e-9: continue
        e=.6*(abs(x1-x0)+abs(x2-x0)+abs(y1-y0)+abs(y2-y0)+1)/abs(D)*.5
        for y in range(max(0,int(min(y0,y1,y2)-1)),min(H-1,int(max(y0,y1,y2)+2))+1):
            for x in range(max(0,int(min(x0,x1,x2)-1)),min(W-1,int(max(x0,x1,x2)+2))+1):
                px=x+.5;py=y+.5; b=((px-x0)*(y2-y0)-(x2-x0)*(py-y0))/D; c=((x1-x0)*(py-y0)-(px-x0)*(y1-y0))/D; a=1-b-c; m=min(a,b,c)
                if m>=-e and (m>=0 or O[y,x,-1]==0):
                    for k in range(A.shape[2]): O[y,x,k]=a*A[t,0,k]+b*A[t,1,k]+c*A[t,2,k]
                    O[y,x,-1]=1
def uvmap(m,size,attrs,fill=True):
    """bake per-vertex attributes (n,k) into the texture square"""
    O=np.zeros((size,size,attrs.shape[1]+1)); _ras((m.U[m.F]*size).astype(float),attrs[m.F].astype(float),O,size,size); k=O[...,-1]>0
    if fill: i=distance_transform_edt(~k,return_distances=False,return_indices=True); O=O[i[0],i[1]]
    return O[...,:-1],k
# ---------- cloth: extended position based dynamics on particles
@nb.njit(cache=True,fastmath=True)
def _sam(f,lo,h,x,y,z):
    a=(x-lo[0])/h;b=(y-lo[1])/h;c=(z-lo[2])/h; n0,n1,n2=f.shape; a=min(max(a,0.),n0-1.001);b=min(max(b,0.),n1-1.001);c=min(max(c,0.),n2-1.001); i=int(a);j=int(b);k=int(c);a-=i;b-=j;c-=k
    return ((f[i,j,k]*(1-c)+f[i,j,k+1]*c)*(1-b)+(f[i,j+1,k]*(1-c)+f[i,j+1,k+1]*c)*b)*(1-a)+((f[i+1,j,k]*(1-c)+f[i+1,j,k+1]*c)*(1-b)+(f[i+1,j+1,k]*(1-c)+f[i+1,j+1,k+1]*c)*b)*a
@nb.njit(cache=True,fastmath=True)
def _sim(x,w,E,L,C,f,lo,h,mg,mu,steps,sub,g,damp,tgt,tw):
    n=len(x); v=np.zeros_like(x); p=x.copy(); dt=1/60/sub; e=h*.8
    for s in range(steps*sub):
        for i in range(n):
            if w[i]==0:
                for k in range(3): p[i,k]=x[i,k]+(tgt[i,k]-x[i,k])*min(1.,(s+1)/(steps*sub*.35))
                continue
            for k in range(3): v[i,k]*=damp; p[i,k]=x[i,k]+v[i,k]*dt
            p[i,1]-=g*dt*dt; v[i,1]-=g*dt
        for q in range(len(E)):
            i=E[q,0]; j=E[q,1]; W=w[i]+w[j]
            if W==0: continue
            dx=p[i,0]-p[j,0]; dy=p[i,1]-p[j,1]; dz=p[i,2]-p[j,2]; l=np.sqrt(dx*dx+dy*dy+dz*dz)+1e-9; c=l-L[q]; al=C[q]/(dt*dt); k=-c/(W+al)/l; a=k*w[i]; b=k*w[j]; p[i,0]+=dx*a;p[i,1]+=dy*a;p[i,2]+=dz*a;p[j,0]-=dx*b;p[j,1]-=dy*b;p[j,2]-=dz*b
        for i in range(n):
            if w[i]==0: continue
            if tw[i]>0:
                for k in range(3): p[i,k]+=(tgt[i,k]-p[i,k])*tw[i]
            d=_sam(f,lo,h,p[i,0],p[i,1],p[i,2])-mg[i]
            if d<0:
                gx=_sam(f,lo,h,p[i,0]+e,p[i,1],p[i,2])-_sam(f,lo,h,p[i,0]-e,p[i,1],p[i,2]); gy=_sam(f,lo,h,p[i,0],p[i,1]+e,p[i,2])-_sam(f,lo,h,p[i,0],p[i,1]-e,p[i,2]); gz=_sam(f,lo,h,p[i,0],p[i,1],p[i,2]+e)-_sam(f,lo,h,p[i,0],p[i,1],p[i,2]-e); l=np.sqrt(gx*gx+gy*gy+gz*gz)+1e-9; gx/=l;gy/=l;gz/=l; d=max(d,-.02); p[i,0]-=gx*d;p[i,1]-=gy*d;p[i,2]-=gz*d
                tx=p[i,0]-x[i,0];ty=p[i,1]-x[i,1];tz=p[i,2]-x[i,2]; q=tx*gx+ty*gy+tz*gz; tx-=q*gx;ty-=q*gy;tz-=q*gz; p[i,0]-=tx*mu;p[i,1]-=ty*mu;p[i,2]-=tz*mu
        for i in range(n):
            if w[i]==0: x[i]=p[i]; continue
            for k in range(3): v[i,k]=(p[i,k]-x[i,k])/dt; x[i,k]=p[i,k]
    return x
def cloth(m,sdf,R,pin=None,tgt=None,hold=None,margin=.006,mu=.5,steps=90,sub=12,g=9.8,damp=.995,bend=2e-6,stretch=1e-9,seed=1):
    """relax mesh m under gravity over the body field; R = flat cloth coordinates in metres (n,2) that give the rest lengths"""
    i,_=adj(m); n=i.max()+1; first=np.zeros(n,int); first[i[::-1]]=np.arange(len(i))[::-1]; X=m.P[first].copy(); F=i[m.F]; E0=np.concatenate([m.F[:,[0,1]],m.F[:,[1,2]],m.F[:,[2,0]]]); Ei=np.sort(i[E0],1); R=m.P*np.array(R) if np.ndim(R)==1 else R; L0=np.linalg.norm(R[E0[:,0]]-R[E0[:,1]],axis=1); u,f,inv=np.unique(Ei,axis=0,return_index=True,return_inverse=True); L=L0[f]
    opp={}; be=[];bl=[]
    for t,tr in enumerate(F):
        for k in range(3):
            e=(min(tr[k],tr[(k+1)%3]),max(tr[k],tr[(k+1)%3])); o=(tr[(k+2)%3],m.F[t,(k+2)%3],m.F[t,k],m.F[t,(k+1)%3])
            if e in opp:
                q=opp[e]
                if q[0]!=o[0]:
                    a=R[q[1]];b=R[o[1]]; mid0=(R[q[2]]+R[q[3]])/2; mid1=(R[o[2]]+R[o[3]])/2; be.append((q[0],o[0])); bl.append(np.linalg.norm(a-mid0)+np.linalg.norm(b-mid1))
            else: opp[e]=o
    E=np.concatenate([u,np.array(be,int).reshape(-1,2)]); LL=np.concatenate([L,np.array(bl)]); C=np.concatenate([np.full(len(u),stretch),np.full(len(be),bend)]); r=np.random.default_rng(seed).permutation(len(E)); w=np.ones(n); T=X.copy(); tw=np.zeros(n)
    if tgt is not None: T=tgt[first].copy()
    if pin is not None: w[i[pin]]=0
    if hold is not None: tw[:]=hold[first]
    mg=np.broadcast_to(np.asarray(margin,float),(len(m.P),))[first].copy(); X=_sim(X,w,E[r].astype(np.int64),LL[r],C[r],sdf.f.astype(np.float64),sdf.lo,sdf.h,mg,mu,steps,sub,g,damp,T,tw); m.P=X[i]; return m.normals()
def ao(ms,sdf,far=(.02,.05,.12)):
    for m in ms:
        a=np.zeros(len(m.P))
        for d in far: a+=np.clip(sdf(m.P+m.N*d)/d,0,1)
        m.A=np.clip(.25+.75*a/len(far),0,1)

def field(n,m=None,**k):
    """cached signed distance field of an avatar's body and head"""
    f=f'{AV}/../c_{n}.npz'; m=m or cat(list(av(n).values())[:2]); q=Near(m)
    if os.path.exists(f):
        z=np.load(f); o=object.__new__(SDF); o.lo,o.h,o.n,o.f=z['lo'],float(z['h']),z['n'],z['f']; return o,q
    o=SDF(m,near=q,**k); np.savez(f,lo=o.lo,h=o.h,n=o.n,f=o.f); return o,q
def catmull(K,n):
    """smooth curve through the rows of K, evenly resampled"""
    K=np.asarray(K,float); Q=np.concatenate([2*K[:1]-K[1:2],K,2*K[-1:]-K[-2:-1]]); t=np.linspace(0,len(K)-1-1e-9,n); i=t.astype(int); f=(t-i).reshape(-1,*[1]*(K.ndim-1)); a,b,c,d=Q[i],Q[i+1],Q[i+2],Q[i+3]; return .5*(2*b+(c-a)*f+(2*a-5*b+4*c-d)*f*f+(3*b-a-3*c+d)*f**3)
def tube(C,r,k=4,closed=False,**q):
    """thin round cord along the curve C"""
    C=np.asarray(C,float); T=nrm(np.roll(C,-1,0)-np.roll(C,1,0) if closed else np.gradient(C,axis=0)); up=np.tile([0.,1,0],(len(C),1)); up[np.abs(T[:,1])>.9]=[1,0,0]; n=nrm(np.cross(T,up)); b=np.cross(T,n); a=np.arange(k)*2*np.pi/k; r=np.broadcast_to(np.asarray(r,float),(len(C),))[:,None,None]; P=C[:,None]+(n[:,None]*np.cos(a)[None,:,None]+b[:,None]*np.sin(a)[None,:,None])*r; return grid(P,cu=True,cv=closed,**q)
