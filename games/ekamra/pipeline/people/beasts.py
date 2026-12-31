"""Cows, goats and dogs of Old Town (Rocketbox animals, MIT): zebu hump, dewlap and horns are added, coats are repainted, all motion is computed here.
usage: python beasts.py dump <rocketbox Animals dir> <work dir>   |   python beasts.py build <work dir>   |   python beasts.py tex <Animals dir> <out.bin> [preview]"""
import sys,os,json,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
SRC=dict(cow='Cow_Brown_01',goat='Goat_White_01',dog='Dog_GermanShepard_01')
J=['Pelvis','Spine1','Spine2','Neck','Neck2','Head','Ear L','Ear R','L UpperArm','L Forearm','L Hand','L Finger0','R UpperArm','R Forearm','R Hand','R Finger0','L Thigh','L Calf','L Foot','L Toe0','R Thigh','R Calf','R Foot','R Toe0']; PAR=[-1,0,1,2,3,4,5,5,2,8,9,10,2,12,13,14,0,16,17,18,0,20,21,22]
if sys.argv[1]=='dump':
    import bpy
    A,W=sys.argv[2:4]; os.makedirs(W,exist_ok=True)
    for n,a in SRC.items():
        bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=f'{A}/{a}/Export/{a}.fbx'); ar=[o for o in bpy.data.objects if o.type=='ARMATURE'][0]; me=[o for o in bpy.data.objects if o.type=='MESH'][0]
        bones={b.name.split(' ',1)[-1]:np.array(ar.matrix_world@b.head_local)[[0,2,1]]*[1,1,-1] for b in ar.data.bones}; par={b.name.split(' ',1)[-1]:(b.parent.name.split(' ',1)[-1] if b.parent else None) for b in ar.data.bones}
        m=me.data; m.calc_loop_triangles(); mw=np.array(me.matrix_world); P=np.array([v.co[:] for v in m.vertices])@mw[:3,:3].T+mw[:3,3]; P=P[:,[0,2,1]]*[1,1,-1]; gn=[g.name.split(' ',1)[-1] for g in me.vertex_groups]; Wt=np.zeros((len(P),len(gn))); 
        for i,v in enumerate(m.vertices):
            for g in v.groups: Wt[i,g.group]=g.weight
        uv=m.uv_layers[0].data; V={}; F=[]; pv=[]; pu=[]
        for t in m.loop_triangles:
            f=[]
            for l in t.loops:
                vi=m.loops[l].vertex_index; k=(vi,round(uv[l].uv[0],5),round(uv[l].uv[1],5))
                if k not in V: V[k]=len(pv); pv.append(vi); pu.append(k[1:])
                f.append(V[k])
            F.append(f)
        np.savez(f'{W}/{n}.npz',P=P[pv],U=np.array(pu),W=Wt[pv],F=np.array(F),gn=gn,bn=list(bones),bp=np.array(list(bones.values())),par=json.dumps(par)); print(n,len(pv),'v',len(F),'t',sorted(set(gn)-set(J)))
    sys.exit()
rx=lambda a:np.array([np.sin(a/2),0,0,np.cos(a/2)]); ry=lambda a:np.array([0,np.sin(a/2),0,np.cos(a/2)]); rz=lambda a:np.array([0,0,np.sin(a/2),np.cos(a/2)])
def qm(a,b): x,y,z,w=a; X,Y,Z,W=b; return np.array([w*X+x*W+y*Z-z*Y,w*Y-x*Z+y*W+z*X,w*Z+x*Y-y*X+z*W,w*W-x*X-y*Y-z*Z])
def qv(q,v): u=q[:3]; return v+2*np.cross(u,np.cross(u,v)+q[3]*v)
D=np.pi/180
class Rig:
    def __init__(s,bp): s.p=bp; s.o=np.array([bp[i]-(bp[PAR[i]] if PAR[i]>=0 else 0) for i in range(24)])
    def fk(s,q,r):
        P=np.zeros((24,3)); P[0]=r
        for i in range(1,24): P[i]=P[PAR[i]]+qv(q[PAR[i]],s.o[i])
        return P
def leg(ph,hind,A,fl,duty):
    """angles of the four leg bones over one step cycle, positive = swings back"""
    ph%=1; st=ph<duty; u=ph/duty if st else (ph-duty)/(1-duty); a=(-A+2*A*u) if st else (A-2*A*(u*u*(3-2*u))); f=0 if st else np.sin(np.pi*u)**1.2*fl; k=(np.clip((u-.72)/.28,0,1)*.35 if st else 0)
    if hind: return [a*.75-f*.35,a*1.0+f*.55,a*1.05-f*.15+k*.25,a*.9+f*.9+k]
    return [a*.8-f*.35,a*1.05-f*.35,a*1.05+f*1.05,a*.9+f*1.35+k]
def pose(L,body=(0,0,0),neck=0,neck2=0,head=0,yaw=0,ear=0,tail=None,roll=0):
    q=np.zeros((24,4)); b=qm(ry(body[1]),qm(rx(body[0]),rz(roll+body[2]))); q[0]=b; q[1]=qm(b,rz(-body[2]*.6)); q[2]=qm(b,rz(-body[2])); q[3]=qm(ry(yaw*.35),qm(rx(neck),rz(roll))); q[4]=qm(ry(yaw*.7),rx(neck2)); q[5]=qm(ry(yaw),rx(head)); q[6]=qm(q[5],rz(ear)); q[7]=qm(q[5],rz(-ear))
    for k,s in enumerate((8,12,16,20)):
        for j in range(4): q[s+j]=qm(rz(roll),rx(L[k][j]))
    return q
def settle(R,q,drop=None):
    r=R.p[0].copy(); P=R.fk(q,r); toe=[P[i]+qv(q[i],np.array([0,-R.p[i][1],0])) for i in(11,15,19,23)]; r[1]-=min(t[1] for t in toe) if drop is None else drop; return r
def clips(n,R):
    O={}; k=dict(cow=1,goat=1.25,dog=1.35)[n]; H=R.p[0][1]
    def cyc(name,N,fps,A,fl,duty,order,bob,neck,head,sway,nod=.0):
        Q=[];T=[];X=[]
        for i in range(N):
            t=i/N; L=[leg(t+o,h,A,fl,duty) for o,h in zip(order,(0,0,1,1))]; w=2*np.pi*t; q=pose(L,(bob*np.sin(2*w),sway*np.sin(w),sway*.7*np.cos(w)),neck+nod*np.sin(2*w+.6),neck*.7+nod*np.sin(2*w),head+nod*.6*np.sin(2*w-.5),sway*.5*np.sin(w+1),.12*np.sin(2*w)); r=settle(R,q); Q.append(q); T.append(r); P=R.fk(q,r); X.append([P[j][2] for j in(11,15,19,23)])
        X=np.array(X); d=np.diff(np.vstack([X,X[:1]]),axis=0); v=-np.median(d[d<0])*fps; O[name]=(np.array(Q),np.array(T),fps,1,v)
    lat=(.25,.75,0,.5) # left fore, right fore, left hind, right hind
    if n=='cow': cyc('walk',30,18,17*D,34*D,.66,lat,.012,-.02,.02,.035,.05)
    elif n=='goat': cyc('walk',24,22,20*D,36*D,.62,lat,.015,0,0,.04,.05)
    else: cyc('walk',24,26,21*D,36*D,.6,lat,.015,.05,.05,.05,.04); cyc('run',16,30,34*D,60*D,.38,(.06,.16,.56,.66),.09,.18,-.05,.03,.06)
    def still(name,N,fps,f): 
        Q=[];T=[]
        for i in range(N): q,dr=f(i/N); Q.append(q); T.append(settle(R,q,dr))
        O[name]=(np.array(Q),np.array(T),fps,1,0)
    s=np.sin; tw=2*np.pi
    std=[[ -.02,.03,0,0],[.05,.02,.02,0],[.03,.0,.03,0],[-.06,.02,-.03,0]]
    flick=lambda t,c,w=.035: max(0,1-abs(((t-c+.5)%1)-.5)/w)
    still('idle',90,12,lambda t:(pose(std,(.004*s(tw*3*t),0,.012*s(tw*t)),-.05+.05*s(tw*t),-.05+.06*s(tw*t+.5),.05+.05*s(tw*2*t),.45*s(tw*t)+.15*s(tw*2*t+1),.25*flick(t,.2)+.5*flick(t,.24)-.4*flick(t,.62)+.5*flick(t,.8)),None))
    gz=dict(cow=(1.12,1.24,.68),goat=(1.15,1.22,.62),dog=(.95,1.05,.35))[n]
    still('graze',72,12,lambda t:(pose([[ -.10,-.05,.0,0],[.16,.10,.06,.05],std[2],std[3]],(.035,0,0),gz[0]+.03*s(tw*t),gz[1]+.04*s(tw*t+.4),gz[2]+.07*s(tw*6*t),.22*s(tw*t),.2*s(tw*3*t)),None))
    if n=='dog': still('lie',72,12,lambda t:(pose([[62*D,-88*D,-86*D,-80*D],[62*D,-86*D,-85*D,-80*D],[-52*D,30*D,-84*D,-84*D],[-48*D,34*D,-80*D,-84*D]],(-.02+.012*s(tw*3*t),0,0),.25+.12*s(tw*t),.35+.12*s(tw*t),.22,.35*s(tw*t),.2*flick(t,.5)),H*.625))
    else: still('lie',96,12,lambda t:(pose([[52*D,-84*D,96*D,108*D],[50*D,-80*D,94*D,104*D],[-50*D,26*D,-86*D,-80*D],[-44*D,30*D,-82*D,-78*D]],(-.01+.010*s(tw*4*t),0,0),-.08+.05*s(tw*t),-.08+.05*s(tw*t),.06+.045*s(tw*8*t),.5*s(tw*t),.4*flick(t,.3)-.3*flick(t,.7),roll=.10),H*dict(cow=.548,goat=.555)[n]))
    return O
if sys.argv[1]=='build':
    from plib import M,SDF,ao,cat,nrm
    W=sys.argv[2]; os.makedirs(W+'/raw',exist_ok=True); buf=[]; off=0; js={}; rigs={}
    for n in SRC:
        z=np.load(f'{W}/{n}.npz',allow_pickle=True); P,U,F,gn=z['P'].copy(),z['U'],z['F'],list(z['gn']); bn=list(z['bn']); bp={b:p for b,p in zip(bn,z['bp'])}; par=json.loads(str(z['par']))
        Wt=np.zeros((len(P),24)); 
        for g,name in enumerate(gn):
            q=name; 
            if q.startswith('Tail'): q='Pelvis'
            while q is not None and q not in J: q={'Spine':'Pelvis','Neck1':'Neck'}.get(q) or par.get(q)
            Wt[:,J.index(q or 'Pelvis')]+=z['W'][:,g]
        Rg=Rig(np.array([bp[j] if j in bp else bp['Head'] for j in J])); C=np.ones((len(P),3)); K=np.full(len(P),4.); S=np.zeros(len(P)); G=np.full(len(P),.30)
        tail=[g for g,x in enumerate(gn) if x.startswith('Tail')]; ty=bp['Tail'][1]; tw=z['W'][:,tail].sum(1); S=np.clip(tw*np.clip((ty-P[:,1])/(ty*.55),0,1),0,1)**1.2*(1.0 if n=='cow' else .5)
        e=[]
        if n=='cow':
            hz,hy=bp['Spine2'][2]+.10,P[(np.abs(P[:,2]-bp['Spine2'][2]-.10)<.06)&(np.abs(P[:,0])<.05),1].max(); d=((P[:,2]-hz)/.15)**2+(P[:,0]/.095)**2; up=np.clip((P[:,1]-hy+.22)/.20,0,1); P[:,1]+=.150*np.exp(-d)*up; P[:,2]-=.035*np.exp(-d)*up
            nz0,nz1=bp['Neck'][2]-.18,bp['Neck2'][2]+.02; u=np.clip((P[:,2]-nz0)/(nz1-nz0),0,1); low=np.exp(-((P[:,0])/.055)**2)*np.where((P[:,2]>nz0)&(P[:,2]<nz1),np.sin(np.pi*u),0); cy=np.interp(P[:,2],[nz0,bp['Neck'][2],bp['Neck2'][2]],[.80,bp['Neck'][1]-.02,bp['Neck2'][1]-.05]); P[:,1]-=.115*low*np.clip((cy-P[:,1])/.12,0,1)
            hd=bp['Head']; er=bp['Ear L']; 
            for sx in(1,-1): # short curved horns
                a=np.linspace(0,1,7); c=np.stack([sx*(er[0]*.62+.075*np.sin(a*1.9)),er[1]+.035+.17*a,er[2]-.015-.02*a+.05*a**2],1); r=.021*(1-a*.86); T=nrm(np.gradient(c,axis=0)); X=nrm(np.cross(T,[0,0,1.])); Y=np.cross(T,X); th=np.arange(6)/6*2*np.pi; V=(c[:,None]+r[:,None,None]*(np.cos(th)[None,:,None]*X[:,None]+np.sin(th)[None,:,None]*Y[:,None])).reshape(-1,3); f=[]
                for i in range(6):
                    for j in range(6): p,q=i*6+j,i*6+(j+1)%6; f+=[[p,q,p+6],[q,q+6,p+6]]
                w=np.zeros((len(V),24)); w[:,5]=1; h=M(V,f,W=w,C=np.repeat([[.16,.13,.10]],len(V),0)*(1-.55*np.repeat(a,6))[:,None],K=0,G=.5,U=np.tile([[.5,.002]],(len(V),1))); 
                if ((h.N*(h.P-np.repeat(c,6,0))).sum(1)).mean()<0: h.flip()
                e.append(h)
        b=M(P,F,U=np.column_stack([U[:,0],1-U[:,1]]),W=Wt,C=C,K=K,S=S,G=G); 
        if ((b.N*(b.P-b.P.mean(0))).sum(1)).mean()<0: b.flip()
        b.normals(); ms=[b]; 
        lay=dict(cow=0,goat=1,dog=5)[n]; b.L[:]=lay
        for h in e: h.L[:]=8; ms.append(h)
        m=cat(ms); sd=SDF(m,h=.02,pad=.2); ao(ms,sd,(.03,.08,.2)); m=cat(ms); m.A=np.clip(m.A*(.62+.38*np.clip((m.P[:,1]+.15*m.N[:,1])/(m.P[:,1].max()*.7),0,1)),0,1)
        Wn=m.W/np.maximum(m.W.sum(1,keepdims=True),1e-9); i=np.argsort(-Wn,1)[:,:4]; w=np.take_along_axis(Wn,i,1); w/=w.sum(1,keepdims=True)
        json.dump(dict(name=n,nv=len(m.P),ni=int(m.F.size),rig=n),open(f'{W}/raw/{n}.json','w')); open(f'{W}/raw/{n}.raw','wb').write(b''.join(np.ascontiguousarray(x).tobytes() for x in [m.P.astype('f4'),m.N.astype('f4'),m.U.astype('f4'),w.astype('f4'),i.astype('u1'),m.C.astype('f4'),m.A.astype('f4'),m.S.astype('f4'),m.G.astype('f4'),m.L.astype('f4'),m.K.astype('f4'),m.F.astype('u4')]))
        rigs[n]=dict(q=[0,0,0,1]*24,p=[round(float(x),5) for x in Rg.p.ravel()],par=PAR)
        for c,(Q,T,fps,loop,v) in clips(n,Rg).items():
            q=np.round(Q*32767).astype('<i2').tobytes(); t=np.ascontiguousarray(T.astype('<f4')).tobytes(); js[f'{n}_{c}']=dict(n=len(Q),fps=fps,loop=loop,v=round(float(v),3),q=off,t=off+len(q)); buf+=[q,t]; off+=len(q)+len(t)
        print(n,len(m.P),'v',len(m.F),'t','size',np.ptp(m.P,0).round(2),{k:v['v'] for k,v in js.items() if k.startswith(n)})
    json.dump({'cow':0},open(W+'/raw/layers.json','w')); open(W+'/clips.bin','wb').write(b''.join(buf)); json.dump(dict(clips=js,rigs=rigs),open(W+'/clips.bin.json','w'))
if sys.argv[1]=='tex':
    import cv2; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import texlib
    A,OUT=sys.argv[2:4]; rd=lambda a,f:texlib.lin(cv2.resize(np.asarray(__import__('PIL.Image').Image.open([f'{A}/{a}/Textures/{q}' for q in os.listdir(f'{A}/{a}/Textures') if q.endswith('_color.tga')][0]).convert('RGB')),(512,512),interpolation=cv2.INTER_AREA).astype('f4')/255); lum=lambda a:(a@np.array([.2126,.7152,.0722]))
    bl=lambda a,s:cv2.GaussianBlur(a,(0,0),s); rg=np.random.default_rng(4); ns=lambda s:(lambda q:(q-q.min())/np.ptp(q))(bl(rg.random((512,512)).astype('f4'),s)); co=rd('Cow_Brown_01','cow_brown'); gt=rd('Goat_White_01','goat_white'); gb=rd('Goat_Brown_01','goat_brown'); dg=rd('Dog_GermanShepard_01','')
    L=lum(co); Lb=bl(L,40); sat=(co.max(-1)-co.min(-1))/(co.max(-1)+1e-4); hair=np.clip(L/np.maximum(bl(L,14),1e-3),.55,1.5)[...,None]; dark=np.clip((.05-L)/.035,0,1)[...,None]
    white=np.array([.60,.57,.50])*hair**.8*(1-.30*ns(26)[...,None])*(1-dark)+co*dark; grey=np.array([.27,.255,.235])*hair*(1-.45*ns(30)[...,None])*(1-dark)+co*.7*dark; tan=np.array([.36,.19,.085])*hair*(1-.35*ns(24)[...,None])*(1-dark)+co*dark; black=np.clip(np.array([.030,.026,.023])*hair,0,1)
    Ld=lum(dg); dh=np.clip(Ld/np.maximum(bl(Ld,10),1e-3),.5,1.6)[...,None]; dk=np.clip((.02-Ld)/.012,0,1)[...,None]*0; pale=np.clip((bl(Ld,6)-.10)/.2,0,1)[...,None]; t1=(np.array([.40,.235,.115])*(1-pale)+np.array([.62,.50,.36])*pale)*dh; t2=(np.array([.045,.036,.030])*(1-pale)+np.array([.55,.47,.38])*pale)*dh
    lay=[white,gb,tan,gt*np.array([.9,.86,.8]),black,t1,grey,t2,np.ones_like(co)]; T=[(np.clip(a,0,1).astype('f4'),np.ones(a.shape[:2],'f4')) for a in lay]; print(len(T),texlib.pack(T,OUT,alpha=False)/1e6,'raw MB',os.path.getsize(OUT)/1e6,'gz')
    if len(sys.argv)>4: cv2.imwrite(sys.argv[4],np.hstack([(texlib.srgb(a)*255).astype('u1')[...,::-1] if hasattr(texlib,'srgb') else (np.clip(a,0,1)**(1/2.2)*255).astype('u1')[...,::-1] for a,_ in T]))
