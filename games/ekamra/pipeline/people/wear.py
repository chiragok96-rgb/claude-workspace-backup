"""Odia clothes cut and draped on the bodies: saree with pleats and pallu, blouse, dhoti, lungi, kurta, ganji, gamucha, turban, veil, jewellery."""
from plib import *
FB='Sports_Female_01'; MB='Sports_Male_01'; pi=np.pi
def section(sd,ys,th,mg,cz,lim=.36,z0=None):
    """outline of the body around the vertical axis, legs joined, as a tight cloth would run"""
    gx=np.arange(-lim,lim,.008); gz=np.arange(-.34,.38,.008); X,Z=np.meshgrid(gx,gz,indexing='ij'); O=np.zeros((len(ys),len(th))); D=np.stack([np.sin(th),np.cos(th)],1)
    for i,y in enumerate(ys):
        k=sd(np.stack([X,np.full_like(X,y),Z],-1))<mg
        if z0 is not None: k&=(Z<z0(y))
        q=np.stack([X[k],Z[k]],1); H=q[ConvexHull(q).vertices]-[0,cz[i]]; e=np.roll(H,-1,0)-H; n=np.stack([e[:,1],-e[:,0]],1); c=(n*H).sum(1); d=D@n.T; r=np.where(d>1e-9,c/np.maximum(d,1e-9),1e9); O[i]=r.min(1)
    return O
def circ(a,s): 
    from scipy.ndimage import gaussian_filter1d as g; return g(a,s,axis=1,mode='wrap')
def legw(P,top=.99,half=.11,knee=.47,hip=.74,cal=.75):
    """weights of a skirt: hips, then each side follows its leg"""
    x,y=P[:,0],P[:,1]; W=np.zeros((len(P),24)); a=sst(top,hip,y); l=sst(-half,half,x); b=sst(knee+.10,knee-.12,y)*cal; sp=sst(top-.03,top+.06,y)*.6
    W[:,ix['Pelvis']]=(1-a)*(1-sp); W[:,ix['Spine']]=(1-a)*sp; W[:,ix['L Thigh']]=a*l*(1-b); W[:,ix['L Calf']]=a*l*b; W[:,ix['R Thigh']]=a*(1-l)*(1-b); W[:,ix['R Calf']]=a*(1-l)*b; return W
def skirt(sd,top,hem,nv=26,pleats=6,at=.10,w0=.15,w1=.44,amp=(.004,.021),ease=.012,rest=46,fold=.006,shrink=.93,hang=.90,flare=0.,seed=0,toe=True,half=.11,knee=.47,cen=(-.02,-.03)):
    """wrapped cloth from the waist to the hem, with knife pleats fanning out in front"""
    t=np.linspace(0,1,nv)**.92; ys=top+(hem-top)*t; cz=np.interp(ys,[0,.5,1.],[cen[1],cen[1],cen[0]]); np_=pleats*7+1 if pleats else 0; TH=np.linspace(-pi,pi,181)[:-1]
    R=section(sd,ys,TH,ease,cz,z0=(lambda y:.045 if y<.13 else .4) if toe else None); hy=ys>=hang-.07; hp=R[hy].max(0) if hy.any() else R[0]; k=sst(hang,.25,ys)[:,None]; R=np.where(ys[:,None]<hang,np.maximum(R,hp*(1-(1-shrink)*k+flare*k)),R); R=circ(R,3.); 
    for i in range(1,nv): R[i]=np.where(ys[i]<hang,np.maximum(R[i],R[i-1]*.985),R[i])
    hw=w0+(w1-w0)*t**.8; rng=np.random.default_rng(seed); ph=rng.random(8)*7; P=np.zeros((nv,np_+rest,3)); U=np.zeros((nv,np_+rest+1,2))
    for i,y in enumerate(ys):
        if pleats: s=np.linspace(-1,1,np_); th1=at+hw[i]*s; th=np.concatenate([th1,np.linspace(at+hw[i],at+2*pi-hw[i],rest+2)[1:-1]])
        else: s=np.zeros(0); th=np.linspace(-pi,pi,rest+1)[:-1]+at
        r=np.interp((th+pi)%(2*pi)-pi,np.append(TH,pi),np.append(R[i],R[i][0])); q=t[i]
        f=fold*(.25+q)*(np.sin(9*th+ph[0]+q*2.2)*.6+np.sin(14*th+ph[1]-q*1.5)*.45+np.sin(5*th+ph[2])*.5)
        if pleats:
            z=np.arange(np_)/7.; fr=z%1; w=np.where(fr<.62,fr/.62,(1-fr)/.38); env=np.clip((1-np.abs(s))*6,0,1); A=amp[0]+(amp[1]-amp[0])*q**.75; f[:np_]=(w*A*1.5-A*.35)*env+f[:np_]*(1-env)+.010*(1-q)*env
        r=r+f*(.15 if i==0 else 1); P[i]=np.stack([np.sin(th)*r,np.full(len(th),y),cz[i]+np.cos(th)*r],1)
    m0=int(nv*.6); c=np.concatenate([P[m0],P[m0][:1]]); u=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))])/1.15; u*=round(u[-1])/u[-1] if u[-1]>.7 else 1; U[...,0]=u; U[...,1]=((ys-hem)/1.15)[:,None]
    m=grid(P,cu=True,U=U); m.W=legw(m.P,top-.02,half,knee); return m
def ribbon(sd,K,ns,nt,d=.008,pull=1.,waves=0,amp=0.,ph=0.,length=None,width=1.,u0=0.,fold=False):
    """a long cloth guided by pairs of edge points, pressed on to the body and folded lengthwise"""
    K=np.asarray(K,float); C=catmull(K,ns); t=np.linspace(0,1,nt)[None,:,None]; P=C[:,:1]*(1-t)+C[:,1:]*t; s=np.linspace(0,1,ns); at=lambda q:np.interp(s,np.linspace(0,1,len(q)),q)[:,None] if np.ndim(q) else np.full((ns,1),q); pl=np.broadcast_to(at(pull),P.shape[:2]); D=np.broadcast_to(at(d),P.shape[:2]); P=sd.proj(P,D,10,pl)
    for _ in range(2): Q=P.copy(); Q[1:-1]=(P[:-2]+2*P[1:-1]+P[2:])/4; P=sd.proj(Q,D,3,pl)
    n=sd.grad(P,.02); 
    if waves: a=np.broadcast_to(at(amp),P.shape[:2]); w=.5+.5*np.sin(2*pi*waves*t[...,0]+ph+np.sin(s*5)[:,None]*.8); P=P+n*(w*a)[...,None]
    L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P.mean(1),axis=0),axis=1))]); L=L/1.15 if length is None else L/L[-1]*length; T=np.broadcast_to(t[...,0],P.shape[:2]).copy()
    if waves and fold:
        W=np.linalg.norm(P[:,-1]-P[:,0],axis=1)[:,None]; R=int(round(waves)); q=np.clip(T*R,0,R-1e-6); r=np.floor(q); f=q-r; g=np.minimum(W/R/1.15*1.15,.96/R); T=np.where(r==R-1,1-(1-f)*g,r/R+np.where(f<.80,f*g/.80*.92,g*.92+(f-.80)/.20*(1/R-g*.92)))
    U=np.stack(np.broadcast_arrays(u0+L[:,None],T*width),-1); m=grid(P.transpose(1,0,2),U=U.transpose(1,0,2)); m.s=np.tile(s,nt); m.t=np.repeat(t[0,:,0],ns); return m
def cylUV(m,c=0.,s=1/1.15): m.U=np.stack([np.arctan2(m.P[:,0],m.P[:,2]-c)*.16*s,m.P[:,1]*s],1); return m
def armlen(P,rig,side):
    """distance from the shoulder along the arm (0 .. ~.5)"""
    bp=rig[1]; a,b,c=bp[ix[side+' UpperArm']],bp[ix[side+' Forearm']],bp[ix[side+' Hand']]; u=(b-a)/np.linalg.norm(b-a); v=(c-b)/np.linalg.norm(c-b); s=(P-a)@u; l=np.linalg.norm(b-a); return np.where(s>l,l+(P-b)@v,s)
def side(P): return np.where(P[:,0]>0,1,-1)
def alen(P,rg): return np.where(P[:,0]>0,armlen(P,rg,'L'),armlen(P,rg,'R'))
def onarm(m): return m.W[:,[ix[a+b] for a in('L ','R ') for b in('UpperArm','Forearm','Hand','Finger2')]].sum(1)
def swap(skinm,head,nbody,rg):
    """put another face on the body: trims the old neck, welds the rim on to the skin"""
    r=ring(head)&(head.P[:,1]<rg[1][4][1]+.045); rim=head.P[r]; t=cKDTree(rim); nh=Near(head.pick(np.ones(len(head.F),bool))); d,i=nh(skinm.P); dr,j=t.query(skinm.P); q=nh.P[i]; dq,_=t.query(q); up=skinm.P[:,1]>rim[j][:,1]-.004; ins=(dq>.006)&(d<.035)|(skinm.P[:,1]>rim[:,1].max()+.02); f=np.where(ins,-dr,dr); s=clip(skinm,np.where(onarm(skinm)>.6,.1,f+.006))
    dh,_=t.query(head.P); k=np.exp(-(dh/.03)**2)*(head.P[:,1]<rg[1][5][1]+.01); dd,ii=nbody(head.P); head.P+=(nbody.P[ii]+nbody.N[ii]*.0006-head.P)*k[:,None]; return s,head
# ---------- women
def straps(m,cups=False):
    u,v=m.U.T; return (m.P[:,1]>1.02)&(u>.27)&(u<.73)&(v>.755)&(cups|(v<.862))
def blouse(sk,rg,sleeve=.165,low=1.135,off=.0055,deep=.075,back=.055):
    m=sk.pick(~straps(sk)[sk.F].any(1)); s=alen(m.P,rg); a=onarm(m); x,y,z=m.P.T; f=np.minimum(np.where(a>.35,sleeve-s,1),np.where(a>.6,1,y-low)); c=np.where(z>-.06,np.hypot(x/.088,(y-1.415)/deep),np.hypot(x/.078,(y-1.43)/back)); f=np.minimum(f,np.where(a>.6,1,(c-1)*.07)); f=np.minimum(f,np.maximum(np.abs(x)-.085,1.40-y))
    n=smooth(m,m.N,6); m.N=nrm(n); m.P=smooth(m,m.P,2,.4)+m.N*(off+.0015); m=clip(m,f); return cylUV(m)
def saree(sd,near,pin=0,cover=False):
    c=sd.closed(.055); sk=skirt(sd,1.005,.028); 
    K=[((-.09,1.235,-.125),(-.11,.985,-.12)),((-.155,1.245,-.02),(-.165,.985,-.01)),((-.115,1.285,.085),(-.12,.985,.085)),((-.005,1.335,.075),(.03,1.01,.095)),((.060,1.385,.035),(.135,1.16,.075)),((.082,1.425,-.03),(.158,1.345,.0)),((.080,1.432,-.075),(.165,1.405,-.065)),((.066,1.39,-.135),(.172,1.35,-.13)),((.048,1.24,-.150),(.182,1.21,-.135)),((.028,1.03,-.130),(.196,1.0,-.115)),((.010,.83,-.150),(.214,.80,-.135)),((.0,.62,-.160),(.226,.59,-.145)),((-.005,.45,-.165),(.232,.42,-.150))]
    d=[.009]*9+[.012,.016,.02,.02]; pull=[1,1,1,1,1,1,1,1,.8,.35,.0,0,0]; am=[.004,.005,.007,.009,.011,.013,.013,.012,.011,.011,.012,.013,.013]
    a=ribbon(c,K,66,31,d,pull,5,am,-1.2,fold=True); drop=['L UpperArm','L Forearm','L Hand','R UpperArm','R Forearm','R Hand','R Clavicle','L Thigh','R Thigh','L Calf','R Calf']; skin(a,near,14,drop,.01); y=a.P[:,1]; bk=(a.s>.60)
    w=np.zeros((len(y),24)); w[:,ix['Pelvis']]=.75; w[:,ix['Spine']]=.25; k=(sst(1.08,.86,y)*bk)[:,None]; a.W=a.W*(1-k)+w*k; a.S=sst(1.22,.48,y)*bk
    # the last .85 m is the pallu: its own pattern sheet
    L=a.U[:,0]; end=L.max(); cut=end-.80; body=clip(a,cut-L); pal=clip(a,L-cut); pal.U[:,0]=(pal.U[:,0]-cut)/.80*.985+.005; body.U[:,1]=1-body.U[:,1]; body.U[:,0]+=.3; return sk,body,pal
def veil(sd,near,rg,face=.030,low=1.12):
    """saree end drawn over the head, open at the face"""
    from skimage.measure import marching_cubes
    c=sd.closed(.11); lo=np.array([-.32,low-.06,-.34]); n=np.array([54,(1.86-low)/.012+1,48]).astype(int); g=np.stack(np.meshgrid(*[np.arange(k)*.012 for k in n],indexing='ij'),-1)+lo; f=c(g); P,F,_,_=marching_cubes(f,.016,spacing=(.012,)*3); P+=lo; m=M(P,F[:,::-1]); x,y,z=m.P.T; hy=rg[1][5][1]
    zf=np.interp(y,[low,hy-.16,hy-.08,hy+.02,hy+.12,hy+.17,hy+.24],[-.09,-.045,-.012,-.018,.012,.030,.035])+0*x; fr=(zf-z); fr=np.minimum(fr,.62-np.hypot(x,(y-hy)*.8)); 
    e=np.minimum(fr,(y-low-.02*np.sin(x*22))*1.); e=np.minimum(e,.235-np.abs(x)+(y-1.3)*.1*0); m.U=np.stack([y/1.15,np.clip(fr,0,1)/1.15],1); m=clip(m,e); m.normals(); m.P=m.P+m.N*(.006*np.sin(m.P[:,0]*70+m.P[:,1]*9)*sst(1.62,1.35,m.P[:,1]))[:,None]; m.normals(); skin(m,near,16,['L UpperArm','L Forearm','R UpperArm','R Forearm','L Hand','R Hand'],.02); m.S=sst(1.45,1.1,m.P[:,1])*.6; return m
def ringat(c,ax,r,rt,k=16,q=4,**kw):
    ax=nrm(np.asarray(ax,float)); a=nrm(np.cross(ax,[0,0,1.])); b=np.cross(ax,a); t=np.arange(k)*2*pi/k; r=np.broadcast_to(r,(2,)); return tube(np.asarray(c)+a*np.cos(t)[:,None]*r[0]+b*np.sin(t)[:,None]*r[1],rt,q,True,**kw)
GOLD=(.95,.62,.22); 
def solid(m,col,layer,gloss=.9,K=0): m.C[:]=col; m.L[:]=layer; m.G[:]=gloss; m.K[:]=K; m.U[:]=m.U*.1; return m
def jewels(sd,near,rg,lay,bang=((.55,.02,.03),GOLD,(.55,.02,.03)),ears=None):
    o=[]; bp=rg[1]
    for s in('L','R'):
        a,b=bp[ix[s+' Forearm']],bp[ix[s+' Hand']]; u=nrm(b-a)
        for i,c in enumerate(bang): o.append(solid(ringat(a+(b-a)*(.86+i*.028),u,(.0315,.027),.0026,14,4),c,lay,.85 if c==GOLD else .6)); o[-1].W[:]=0; o[-1].W[:,ix[s+' Forearm']]=.55; o[-1].W[:,ix[s+' Hand']]=.45
    for lo,r,n in((1.375,.0016,38),(1.312,.0013,44)):
        m=solid(drape(sd,[(0,lo,.10),(.045,lo+.02,.10),(.072,1.415,.02),(.070,1.452,-.045),(0,1.462,-.13)],n,.0035,r),GOLD,lay); skin(m,near,4,['L UpperArm','R UpperArm']); o.append(m)
    if ears is not None:
        for sx in(-1,1):
            c=ears*np.array([sx,1,1]); pr=np.array([[.0008,0],[.0042,-.002],[.0042,-.005],[.0012,-.007],[.0066,-.013],[.0072,-.017],[.0,-.0175]]); th=np.arange(7)*2*pi/7; P=np.stack([np.stack([c[0]+np.sin(th)*r,np.full(7,c[1]+h),c[2]+np.cos(th)*r],1) for r,h in pr]); m=solid(grid(P,cu=True),GOLD,lay); m.W[:]=0; m.W[:,ix['Head']]=1; o.append(m)
    return cat(o)
def gajra(head,lay,rg):
    """string of jasmine round the bun"""
    P=head.P[(head.P[:,2]<rg[1][5][2]-.105)&(head.P[:,1]>rg[1][5][1]+.01)]; 
    if len(P)<20: return None
    c=P.mean(0); r=np.percentile(np.linalg.norm((P-c)[:,:2],axis=1),92)+.004; t=np.linspace(0,2*pi,43)[:-1]; z=c[2]+.020; R=.0115*(1+.22*np.where(np.arange(42)%2,1,-1)); m=tube(np.stack([c[0]+np.cos(t)*r*.97,c[1]+np.sin(t)*r*.97,z+.004*np.cos(t*21)],1),R,6,True); solid(m,(.93,.90,.80),lay,.2); m.W[:]=0; m.W[:,ix['Head']]=1; return m
# ---------- men
def dhoti(sd,near,rg,hem=.17,top=1.0,loose=1.42,seed=3,under=None,unear=None):
    """five metres of cotton round the hips, drawn between the legs, pleats falling in front"""
    from skimage.measure import marching_cubes
    lo=np.array([-.30,hem-.06,-.24]); h=.0125; n=np.array([.60/h,(top+.05-lo[1])/h,.50/h]).astype(int)+1; g=np.stack(np.meshgrid(*[np.arange(k)*h for k in n],indexing='ij'),-1)+lo; y=g[...,1]; d=np.interp(y,[hem,.35,.6,.80,.92,1.0],[.050,.050,.044,.040,.026,.010]); d=d*(1 if under is None else np.interp(y,[.2,.45,.62,1.],[.95,.80,.45,.45])); f=sd(g)-d; f=np.where(np.abs(g[...,0])>.27,1,f); P,F,_,_=marching_cubes(f,0,spacing=(h,)*3); m=M(P+lo,F[:,::-1]); m=clip(m,m.P[:,1]-hem); m=clip(m,top-m.P[:,1]); y=m.P[:,1]
    m=cloth(m,sd,(loose,1.02,loose),pin=y>top-.012,hold=.02*sst(.86,.95,y),margin=.008,mu=.45,steps=70,sub=10,bend=4e-7); x,y,z=m.P.T
    bp=rg[1]; l=x>0; lx=np.where(l,1,-1)*np.interp(y,[.1,.5,.9],[bp[ix['L Calf']][0]+.008,bp[ix['L Calf']][0],.088]); lz=np.interp(y,[.1,.5,.9],[-.0,.016,0]); a=np.arctan2(x-lx,z-lz); m.U=np.stack([a*.135/1.15*1.6,(y-y.min())/1.15],1); m.W=legw(m.P,.98,.055,.50,.80,.9); m.W=smooth(m,m.W,4)
    # pleat fan in front
    k=5; nu=k*6+1; nv=22; t=np.linspace(0,1,nv); P=np.zeros((nv,nu,3)); s=np.linspace(-1,1,nu); ys=top+.012+(hem+.07-top)*t; fz=section(sd,np.maximum(ys,.42),np.array([0.]),.034,np.zeros(nv))[:,0]
    for i in range(nv): fr=(np.arange(nu)/6)%1; w=np.where(fr<.6,fr/.6,(1-fr)/.4); hw=.030+.085*t[i]**.8; P[i]=np.stack([.012+hw*s-.012*t[i],np.full(nu,ys[i]),np.interp(ys[i],[.42,.8,1.02],[fz[-1]+.020,fz[np.argmin(np.abs(ys-.8))]+.018,fz[0]-.012])+.016*w*(.35+t[i])-.028*t[i]*s*s],1)
    b=grid(P); b.U=np.stack([np.tile(np.linspace(0,.75,nu),nv),np.repeat((ys-ys.min())/1.15,nu)],1); b.W=legw(b.P,.98,.16,.50,.80,.55); b.S=np.repeat(sst(.3,1,t)*.45,nu)
    if under is not None:
        o=[]
        for q in(m,b): y=q.P[:,1]; k=(y>.575)&(under(q.P)>-.018); q.P[k]=under.proj(q.P[k],-.020,10); q=clip(q,.675-q.P[:,1]); q.normals(); w=q.W.copy(); skin(q,unear,8,['L Hand','R Hand','L Forearm','R Forearm'],0); k=sst(.42,.60,q.P[:,1])[:,None]; q.W=w*(1-k)+q.W*k; o.append(q)
        m,b=o
    return cat([m,b])
def lungi(sd,hem=.13,top=1.0,seed=2):
    m=skirt(sd,top,hem,24,0,at=.25,rest=70,fold=.011,shrink=.92,hang=.88,seed=seed,cen=(.02,.0),half=.10,knee=.49); P=m.P; a=np.arctan2(P[:,0],P[:,2]); k=np.exp(-((a-.22)/.16)**2); q=sst(top,hem,P[:,1]); P[:,2]+=k*(.010+.022*q)*np.where(a>.22,.45,1); r=ringat((0,top-.012,.012),(0,1,0),(.172,.150),.013,28,5); r.W=legw(r.P,.98); r.U[:]=r.U*[1.,.03]+[0,.5]; m.normals(); return cat([m,r])
def kurta(rg,sleeve=None,hem=None):
    """the long shirt of the kurta figure, optionally with rolled sleeves"""
    b=av('Male_Adult_15')['body']; return b
def ganji(sk,rg):
    m=sk.copy(); x,y,z=m.P.T; m.N=nrm(smooth(m,m.N,3)); m.P=m.P+m.N*.005; ax=np.abs(x); f=np.minimum(y-.955,(.150-ax)+(1.20-y)*.0+np.where(y<1.27,.2,0)); neck=np.where(z>0,np.hypot(x/.082,(y-1.50)/.135),np.hypot(x/.082,(y-1.52)/.085)); f=np.minimum(f,(neck-1)*.08); f=np.minimum(f,np.where((ax>.125)&(y>1.27),np.hypot((ax-.205)/.075,(y-1.36)/.125)-1,1)*.08); f=np.minimum(f,(.35-onarm(m))*.1); m=clip(m,f); return cylUV(m)
def gamucha(sd,near,off=.016,long=(.93,1.0),spread=1.):
    """towel round the neck, both ends down the chest"""
    c=sd.closed(.05); L,R=long; w=.062
    def col(x,y,z,dx,dy=0,dz=0): return ((x-dx*w,y-dy*w,z-dz*w),(x+dx*w,y+dy*w,z+dz*w))
    K=[col(.115,L,.20,1),col(.112,1.12,.19,1),col(.108,1.28,.17,1),col(.100,1.40,.115,.9,-.35),col(.094,1.475,.02,.6,-.55,.35),col(.060,1.505,-.062,.3,-.8,-.35),col(0,1.505,-.090,0,-.95,-.2),col(-.060,1.505,-.062,-.3,-.8,-.35),col(-.094,1.475,.02,-.6,-.55,.35),col(-.100,1.40,.115,-.9,-.35),col(-.108,1.28,.17,-1),col(-.112,1.12,.19,-1),col(-.115,R,.20,-1)]
    m=ribbon(c,K,58,11,off,[.6,.8,1,1,1,1,1,1,1,1,1,.8,.6],2.5,.011,.3,length=1.0); m.U=m.U[:,[0,1]]; skin(m,near,10,['L UpperArm','L Forearm','R UpperArm','R Forearm','L Hand','R Hand'],.01); m.S=sst(1.28,.95,m.P[:,1])*.55; return m
def uttariya(sd,near,off=.014):
    """folded cloth over the left shoulder, front and back"""
    c=sd.closed(.05); w=.075
    def col(x,y,z,dx,dz=0,dy=0): return ((x-dx*w,y-dy*w,z-dz*w),(x+dx*w,y+dy*w,z+dz*w))
    K=[col(.115,.86,.20,1),col(.115,1.05,.19,1),col(.120,1.25,.17,1),col(.125,1.38,.12,1,0,-.2),col(.130,1.475,.01,1,0,-.3),col(.128,1.44,-.085,1,0,-.25),col(.12,1.28,-.125,1),col(.115,1.08,-.115,1),col(.112,.90,-.14,1),col(.11,.76,-.15,1)]
    m=ribbon(c,K,50,13,off,[.4,.7,1,1,1,1,1,.7,.2,0],3,.012,.2,length=1.0); skin(m,near,10,['L UpperArm','L Forearm','L Hand','L Thigh','R Thigh'],.01); m.S=sst(1.25,.85,m.P[:,1])*.6; return m
def turban(rg,c=(0,1.735,-.005),r=(.092,.112),layer=0,seed=1):
    """a gamucha wound round the head, end hanging behind the ear"""
    n=64; t=np.linspace(0,1,n); a=t*2*pi*2.35; C=np.stack([c[0]+np.sin(a)*(r[0]+.004*np.sin(a*1.7)),c[1]+.016*np.sin(a*.85+.6)+t*.030-.006,c[2]+np.cos(a)*(r[1]+.004*np.cos(a*2.1))],1); k=8; T=nrm(np.gradient(C,axis=0)); up=np.array([0,1.,0]); n_=nrm(np.cross(up,T)); b=np.cross(T,n_); q=np.arange(k)*2*pi/k; R=np.interp(t,[0,.04,.95,1],[.004,.019,.021,.006]); tw=a*3.; P=C[:,None]+(n_[:,None]*(np.cos(q)[None]*(.72+.14*np.sin(q*2+tw[:,None])))[...,None]+b[:,None]*(np.sin(q)[None]*(1.25+.12*np.cos(q*3+tw[:,None])))[...,None])*R[:,None,None]
    m=grid(P,cu=True); m.U=m.U[:,::-1]*[1.35,.42]+[.25,.3]; th=np.linspace(0,2*pi,19)[:-1]; ph=np.linspace(0,pi/2,6); D=np.stack([np.stack([c[0]+np.sin(th)*r[0]*np.cos(p),np.full(18,c[1]+.018+.062*np.sin(p)),c[2]+np.cos(th)*r[1]*np.cos(p)],1) for p in ph[::-1]]); d=grid(D,cu=True); d.U=np.stack([d.P[:,0]*2+.5,d.P[:,2]*2+.5],1)
    e=catmull([(-.085,1.735,-.035),(-.100,1.70,-.055),(-.106,1.64,-.066),(-.104,1.57,-.075)],8); w=np.array([.022,.028,.032,.034,.036,.037,.038,.038]); s=np.linspace(-1,1,5); E=np.stack([np.stack([e[i][0]-np.abs(s)*.006,np.full(5,e[i][1]),e[i][2]+s*w[i]],1) for i in range(8)]); f=grid(E.transpose(1,0,2)); f.U=np.stack([f.U[:,0]*.22,f.U[:,1]*.12+.4],1); f.S=np.tile(np.linspace(0,.35,8),5)
    o=cat([m,d,f]); o.W[:]=0; o.W[:,ix['Head']]=1; o.normals(); return o
def loop(sd,c,u1,u2,n,off=.003,far=.32,mx=None):
    """closed curve where the plane through c meets the skin"""
    c=np.asarray(c,float); u1=nrm(np.asarray(u1,float)); u2=nrm(np.asarray(u2,float)); a=np.arange(n)*2*pi/n; d=u1*np.cos(a)[:,None]+u2*np.sin(a)[:,None]; r=np.arange(.012,far,.002); f=sd(c+d[:,None]*r[None,:,None]); k=np.where((f>off).any(1),(f>off).argmax(1),len(r)-1); R=r[k]
    if mx is not None: R=np.minimum(R,mx)
    from scipy.ndimage import gaussian_filter1d as g,maximum_filter1d as mxf; R=g(mxf(R,3,mode='wrap'),1.2,mode='wrap'); return c+d*R[:,None]
def paita(sd,near,lay):
    C=loop(sd,(-.028,1.22,.02),(.225,.46,-.02),(0,0,1),64,.004); m=solid(tube(C,.0022,3,True),(.92,.88,.74),lay,.2); return skin(m,near,8,['L UpperArm','R UpperArm','L Forearm','R Forearm','L Clavicle'])
def drape(sd,H,n,off,r,**k):
    """necklace: half of the guide points from front to back, mirrored, laid on the skin"""
    H=np.array(H,float); G=np.concatenate([H,(H[1:-1]*[-1,1,1])[::-1]]); C=catmull(np.concatenate([G,G[:1]]),n+1)[:-1]
    for _ in range(3): C=sd.proj(C,off,8); C=(np.roll(C,1,0)+2*C+np.roll(C,-1,0))/4
    return tube(sd.proj(C,off,5),r,k.get('k',3),True)
def mala(sd,near,lay,col=(.20,.07,.03),low=1.30,r=.0045):
    n=64; m=drape(sd,[(0,low,.17),(.050,low+.035,.16),(.083,1.415,.115),(.088,1.495,.035),(.070,1.522,-.045),(0,1.525,-.095)],n,.006,r*(1+.35*np.where(np.arange(n)%2,1,-1)),k=4); solid(m,col,lay,.5); return skin(m,near,8,['L UpperArm','R UpperArm'])
