# python3 tools/make_cast.py <folder with MakeHuman CC0 base.obj, targets, default rig> -> cast.bin + cast.json  (bodies, clothing shells, 17 joints, weights)
import json,sys,numpy as np
d=sys.argv[1];out=sys.argv[2]
V=[];UV=[];F={};g=None
for l in open(d+'/base.obj'):
    if l.startswith('v '):V.append([float(x) for x in l.split()[1:4]])
    elif l.startswith('vt '):UV.append([float(x) for x in l.split()[1:3]])
    elif l.startswith('g '):g=l.split()[1]
    elif l.startswith('f '):F.setdefault(g,[]).append([[int(y) for y in x.split('/')[:2]] for x in l.split()[1:]])
V=np.array(V);n=len(V)
def tgt(f):
    o=np.zeros((n,3))
    for l in open(f'{d}/{f}.target'):
        if l[0]!='#' and l.strip():a=l.split();o[int(a[0])]=[float(x) for x in a[1:4]]
    return o
mix=lambda k,af=.3,as_=.2,ca=.5:V+af*tgt('african-'+k)+(as_*tgt('asian-'+k) if k!='male-old' else as_*tgt('african-male-old'))+ca*tgt('caucasian-'+k)
KIN=dict(man=mix('male-young')*.55+mix('male-old')*.45,buyer=mix('male-young')*.8+mix('male-old')*.2,elder=mix('male-old'),woman=mix('female-young'),girl=mix('female-child')*.75+mix('female-young')*.25)
sk=json.load(open(d+'/default.mhskel'));J=sk['joints'];W=json.load(open(d+'/default_weights.mhw'))['weights']
B=['hips','spine','chest','neck','head','uarmL','farmL','handL','uarmR','farmR','handR','thighL','shinL','footL','thighR','shinR','footR'];bi={b:i for i,b in enumerate(B)}
HD=dict(hips='root',spine='spine04',chest='spine02',neck='neck01',head='head',uarm='upperarm01',farm='lowerarm01',hand='wrist',thigh='upperleg01',shin='lowerleg01',foot='foot')
par={}
def own(b):
    s=b[-1] if b[-2:] in('.L','.R') else ''
    r=b[:-2] if s else b
    if r.startswith('upperarm'):return 'uarm'+s
    if r.startswith('lowerarm'):return 'farm'+s
    if r.startswith(('wrist','finger','metacarpal')):return 'hand'+s
    if r.startswith('upperleg'):return 'thigh'+s
    if r.startswith('lowerleg'):return 'shin'+s
    if r.startswith(('foot','toe')):return 'foot'+s
    if r in('root','pelvis'):return 'hips'
    if r in('spine05','spine04'):return 'spine'
    if r.startswith(('spine','breast','clavicle','shoulder')):return 'chest'
    if r.startswith('neck'):return 'neck'
    return 'head'
WT=np.zeros((n,len(B)))
for b,l in W.items():
    for i,w in l:WT[int(i),bi[own(b)]]+=w
WT/=np.maximum(1e-9,WT.sum(1,keepdims=True))
def curl(P):          # relax the fingers so hands do not look like stars
    P=P.copy()
    for s in 'LR':
        for f in range(1,6):
            for seg in range(1,4):
                b=f'finger{f}-{seg}.{s}'
                if b not in W:continue
                h=P[J[b+'____head']].mean(0);t=P[J[b+'____tail']].mean(0);a=(t-h)/np.linalg.norm(t-h);wr=P[J[f'wrist.{s}____head']].mean(0)
                k2=P[J[f'finger2-1.{s}____head']].mean(0);k5=P[J[f'finger5-1.{s}____head']].mean(0);ax=k2-k5;ax/=np.linalg.norm(ax)
                an=(np.radians([14,24,18][seg-1]) if f>1 else np.radians([6,10,10][seg-1]))*(1 if s=='L' else -1)*CS
                idx=[];wt=[]
                for q in range(seg,4):
                    for i,w in W.get(f'finger{f}-{q}.{s}',[]):idx.append(int(i));wt.append(w)
                idx=np.array(idx);wt=np.array(wt)[:,None];x=P[idx]-h;c,s_=np.cos(an),np.sin(an);r=x*c+np.cross(ax,x)*s_+ax*(x@ax)[:,None]*(1-c)
                P[idx]+=(r-x)*np.minimum(1,wt)
    return P
CS=1.75
def cc(Q,ids,A):       # one Catmull-Clark step on quads; A = stacked attributes
    fc=A[Q].mean(1);E={};nf=len(Q);nA=A.shape[0]
    for f,q in enumerate(Q):
        for k in range(4):E.setdefault(tuple(sorted((q[k],q[(k+1)%4]))),[]).append(f)
    ek={e:i for i,e in enumerate(E)};mid=np.array([(A[a]+A[b])/2 for a,b in E]);ep=np.array([(A[a]+A[b]+fc[f[0]]+fc[f[1]])/4 if len(f)==2 else (A[a]+A[b])/2 for (a,b),f in E.items()])
    cnt=np.zeros(nA);Fs=np.zeros_like(A);np.add.at(Fs,Q.ravel(),np.repeat(fc,4,0));np.add.at(cnt,Q.ravel(),1);Es=np.zeros_like(A);en=np.zeros(nA);bs=np.zeros_like(A);bn=np.zeros(nA)
    for (a,b),f in E.items():
        m=mid[ek[(a,b)]]
        for v in(a,b):
            Es[v]+=m;en[v]+=1
            if len(f)==1:bs[v]+=m;bn[v]+=1
    vp=A.copy()
    for v in np.unique(Q):
        if bn[v]:vp[v]=(bs[v]/bn[v]+A[v])/2
        else:k=cnt[v];vp[v]=(Fs[v]/k+2*Es[v]/en[v]+(k-3)*A[v])/k
    N=[]
    for f,q in enumerate(Q):
        e=[nA+ek[tuple(sorted((q[k],q[(k+1)%4])))] for k in range(4)];c=nA+len(E)+f
        for k in range(4):N.append([q[k],e[k],c,e[k-1]])
    return np.array(N),np.vstack([vp,ep,fc])
buf=[];hdr={'bones':B,'kinds':{},'parts':{}};off=0
def put(a,t):
    global off
    a=np.ascontiguousarray(a,dtype=t);b=a.tobytes();b+=b'\0'*(-len(b)%4);buf.append(b);o=off;off+=len(b);return [o,int(a.size)]
KP={k:curl(p) for k,p in KIN.items()};ORD=list(KP)
for part,gr,sub in(('body','body',0),('tights','helper-tights',1),('skirt','helper-skirt',1)):
    Q=np.array([[x[0]-1 for x in f] if len(f)==4 else [f[0][0]-1,f[1][0]-1,f[2][0]-1,f[2][0]-1] for f in F[gr]]);uv=np.zeros((n,2))
    for f in F[gr]:
        for a,b in f:uv[a-1]=UV[b-1]
    use=np.unique(Q);mp=-np.ones(n,int);mp[use]=np.arange(len(use));Q=mp[Q];A=np.hstack([KP[k][use] for k in ORD]+[uv[use],WT[use]])
    for _ in range(sub):Q,A=cc(Q,None,A)
    K=len(ORD)*3;w=A[:,K+2:];ix=np.argsort(-w,1)[:,:4];ww=np.take_along_axis(w,ix,1);ww/=ww.sum(1,keepdims=True)
    T=np.vstack([Q[:,[0,1,2]],Q[:,[0,2,3]]]);T=T[(T[:,0]!=T[:,1])&(T[:,1]!=T[:,2])&(T[:,0]!=T[:,2])]
    hdr['parts'][part]={'n':len(A),'idx':put(T,'<u2' if len(A)<65536 else '<u4'),'uv':put(A[:,K:K+2],'<f4'),'si':put(ix,'u1'),'sw':put(np.round(ww*255),'u1'),'pos':{}}
    for i,k in enumerate(ORD):
        P=KP[k];y0=P[:13380,1].min();H=P[:13380,1].max()-y0;q=A[:,i*3:i*3+3].copy();q[:,1]-=y0;hdr['parts'][part]['pos'][k]=put(q/H,'<f4')
    print(part,len(A),len(T))
for k in ORD:
    P=KP[k];y0=P[:13380,1].min();H=P[:13380,1].max()-y0;f=lambda a:[round(float(x),5) for x in (a-[0,y0,0])/H];jn={}
    for b in B:
        s='.'+b[-1] if b[-1] in 'LR' else '';r=b[:-1] if s else b;jn[b]=f(P[J[HD[r]+s+'____head']].mean(0))
    e=lambda s:P[sorted({x[0]-1 for q in F[f'helper-{s}-eye'] for x in q})]
    hdr['kinds'][k]={'j':jn,'eye':[f(e(s).mean(0)) for s in 'rl'],'er':round(float(np.ptp(e('l')[:,1])/2/H),5),'tipL':f(P[J['finger3-3.L____tail']].mean(0)),'tipR':f(P[J['finger3-3.R____tail']].mean(0))}
open(out+'/cast.bin','wb').write(b''.join(buf));json.dump(hdr,open(out+'/cast.json','w'),separators=(',',':'));print('bytes',off);print(hdr['kinds']['man'])
