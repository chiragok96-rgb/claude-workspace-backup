"""Assemble the people of Ekamra. usage: python people.py geo <out> names… | tex <out.bin> [preview.jpg] | list"""
import sys,os,json,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from plib import *; from wear import *
F_HEAD=['Medical_Female_01','Business_Female_01','Business_Female_04','Female_Adult_08','Female_Adult_03']; M_HEAD=['Business_Male_06','Sports_Male_01','Wood_Male_01','Medical_Male_01','Sports_Male_04','Police_Male_01','Male_Adult_14','Medical_Male_03','Male_Adult_03','Male_Adult_15']
LAYERS=['skinF','skinM']+F_HEAD+M_HEAD+['shirt','shirtIkat','kurta','kurtaHero','khaki','shirtB','denim','gamucha','lungi','dhoti','plain','ikat']+[a+str(i) for i in range(6) for a in('s','p')]; LX={n:i for i,n in enumerate(LAYERS)}; SAREE=LX['s0']
K_NONE,K_SKIN,K_A,K_B,K_PAT=0,1,2,3,4
def face_(n):
    h=av(n)['head']; e=eyes(n)>.5; h.set(L=LX[n] if n in LX else LX['skinF'],K=K_SKIN,G=.45); h.K[e]=0; h.G[e]=.97; return h
def skinof(n):
    a=av(n); b=a['body'].set(L=LX['skinF' if 'Female' in n else 'skinM'],K=K_SKIN,G=.45); h=face_(n); return b,h
def fem(face,bun=True):
    sd,near=field(FB); rg=rig(FB); b,h=skinof(FB)
    # her own neck wears the body sheet: take colour from the chest
    h.L[:]=LX['skinF']; _,i=Near(b)(h.P); q=Near(b); d,i=q(h.P); lower=h.P[:,1]<1.50; h.U=q.at(i,'U'); sk=cat([b,h.pick((lower[h.F]).all(1))]); hd=face_(face); sk,hd=swap(sk,hd,near,rg); return sd,near,rg,sk,hd
def cover(sk,fs):
    f=np.ones(len(sk.P)); 
    for g in fs: f=np.minimum(f,g)
    return clip(sk,f)
def ears(h,rg): q=h.P[(np.abs(h.P[:,1]-rg[1][5][1]-.030)<.02)]; e=q[np.argsort(q[:,0])[-3:]].mean(0); return np.array([e[0]-.004,e[1]-.022,e[2]+.004])
def bare(sk,rg,blow=1.135,top=1.005,ank=.105,sleeve=.165):
    sk=sk.pick(~straps(sk,True)[sk.F].any(1)); s=alen(sk.P,rg); a=onarm(sk); y=sk.P[:,1]; x=sk.P[:,0]; z=sk.P[:,2]; c=np.where(z>-.06,np.hypot(x/.088,(y-1.415)/.075),np.hypot(x/.078,(y-1.43)/.055)); cov=np.minimum(np.where(a>.35,sleeve-s,1),np.where(a>.6,1,y-blow)); cov=np.minimum(cov,np.where(a>.6,1,(c-1)*.07)); hide=np.minimum(y-ank,top-.03-y); return cover(sk,[.007-np.where(a>.6,np.where(s<sleeve,cov,-1),cov),np.where(a>.5,1,-hide)])
def saree_woman(face,bl=(.42,.03,.05),old=False,gaj=True):
    sd,near,rg,sk,hd=fem(face); lay=LX['plain']; b=blouse(sk,rg).set(L=lay,K=K_B,G=.3); s,d,p=saree(sd,near); o=[bare(sk,rg),hd,b]
    for m,l in((s,SAREE),(d,SAREE),(p,SAREE+1)): m.set(L=l,K=K_PAT,G=.38); o.append(m)
    o.append(jewels(sd,near,rg,lay,ears=ears(hd,rg))); g=gajra(hd,lay,rg) if gaj else None; o.append(g); return o,FB
def elder_woman(face):
    sd,near,rg,sk,hd=fem(face); lay=LX['plain']; b=blouse(sk,rg,.20).set(L=lay,K=K_B,G=.3); s,d,p=saree(sd,near); s.set(L=SAREE,K=K_PAT); fr=clip(d,.60-np.interp(np.arange(len(d.P)),np.arange(len(d.P)),d.U[:,0]*0+ (d.P[:,2]<-.05)*1.)).set(L=SAREE,K=K_PAT); full=cat([av(face)['head'],av(FB)['body']]); n2=Near(full); s2=SDF(full,near=n2); v=veil(s2,n2,rg).set(L=SAREE,K=K_PAT,G=.35); return [bare(sk,rg,sleeve=.20),hd,b,s,fr,v,jewels(sd,near,rg,lay,((.9,.86,.8),GOLD,(.9,.86,.8)))],FB
def young_woman(face):
    sd,near,rg,sk,hd=fem(face); lay=LX['plain']; up=blouse(sk,rg,.20,.98,.009,.060,.045).set(L=lay,K=K_A,G=.3); lo=skirt(sd,1.06,.50,18,0,at=.3,rest=48,fold=.007,shrink=.99,hang=.92,seed=5,ease=.017,toe=False,knee=.47).set(L=lay,K=K_A,G=.3); leg=sk.copy(); y=leg.P[:,1]; leg.P=leg.P+nrm(smooth(leg,leg.N,3))*.007; leg=clip(leg,np.minimum(np.where(onarm(leg)>.3,-1,.62-y),y-.095)).set(L=lay,K=K_B); cylUV(leg)
    c=sd.closed(.05); w=.085
    def col(x,y,z,dx,dy=0,dz=0): return ((x-dx*w,y-dy*w,z-dz*w),(x+dx*w,y+dy*w,z+dz*w))
    K=[col(.115,.80,-.17,1),col(.115,1.05,-.15,1),col(.112,1.28,-.15,1),col(.106,1.415,-.06,.9,-.3),col(.088,1.345,.05,.75,.6),col(.045,1.255,.11,.3,.95),col(0,1.235,.12,0,1),col(-.045,1.255,.11,-.3,.95),col(-.088,1.345,.05,-.75,.6),col(-.106,1.415,-.06,-.9,-.3),col(-.112,1.28,-.15,-1),col(-.115,1.05,-.15,-1),col(-.115,.80,-.17,-1)]
    d=ribbon(c,K,64,12,.017,[.0,.5,1,1,1,1,1,1,1,1,1,.5,.0],3,.012,.2,length=2.0); skin(d,near,10,['L UpperArm','L Forearm','R UpperArm','R Forearm','L Hand','R Hand','L Thigh','R Thigh'],.01); d.S=sst(1.2,.8,d.P[:,1])*.6; d.set(L=SAREE+1,K=K_PAT,G=.35); sk=sk.pick(~straps(sk,True)[sk.F].any(1)); s=alen(sk.P,rg); a=onarm(sk); y=sk.P[:,1]; body=cover(sk,[np.where(a>.6,s-.185,np.where(y>1.30,.4-np.minimum(1.39-y,1)*8*(sk.P[:,2]<9),np.where(y<.115,.1,-1)))]); return [body,hd,up,lo,leg,d,jewels(sd,near,rg,lay,(GOLD,),ears=ears(hd,rg))],FB
def parts(m):
    """hands, feet or shoes, trousers: by their islands on the clothing sheet"""
    u,v=m.U.T; sd_=(u<.315)|(u>.685); leg=sd_&(v<.47)&(onarm(m)<.3)&(m.P[:,1]<1.12); hand=(m.W[:,[ix[k] for k in('L Hand','R Hand','L Finger2','R Finger2')]].sum(1)>.3)&(v>.832)&(v<1.01); foot=~leg&~hand&(m.W[:,[ix[k] for k in('L Foot','R Foot','L Toe0','R Toe0')]].sum(1)>.4)&(m.P[:,1]<.20); return hand,foot,leg
def dressed(body,head,lay,ka=K_A,kb=K_B):
    b=av(body)['body'].set(L=LX[lay],G=.35); hand,foot,leg=parts(b); b.K[:]=ka; b.K[leg]=kb; b.K[hand]=K_SKIN; b.K[foot]=0; b.G[foot]=.55; h=face_(head); return b,h
def male_field(): return field(MB)
def hero():
    sd,near=male_field(); rg=rig(MB); b,h=dressed('Male_Adult_15','Business_Male_06','kurtaHero',0,0); hand,foot,leg=parts(b); s=alen(b.P,rg); a=onarm(b)
    k=clip(b,np.where(leg|foot|hand,-1,np.where(a>.5,.315-s,1))); k=clip(k,k.P[:,1]-.60); feet=clip(b,np.where(foot,1,-1)); roll=[]
    for sd_ in('L','R'):
        A,B_=rg[1][ix[sd_+' Forearm']],rg[1][ix[sd_+' Hand']]; u=nrm(B_-A); q=k.P[(np.abs(alen(k.P,rg)-.313)<.012)&(onarm(k)>.5)&((k.P[:,0]>0)==(sd_=='L'))]; cc=q.mean(0); rr=np.median(np.linalg.norm(q-cc-((q-cc)@u)[:,None]*u,axis=1)); r=ringat(cc,u,(rr+.001,rr+.001),.0075,18,5).set(L=LX['kurtaHero']); r.U[:]=[.5,.35]; r.W[:]=0; r.W[:,ix[sd_+' Forearm']]=.8; r.W[:,ix[sd_+' UpperArm']]=.2; roll.append(r)
    ba=av(MB)['body'].set(L=LX['skinM'],K=K_SKIN,G=.45); arm=clip(ba,np.where(onarm(ba)>.6,alen(ba.P,rg)-.29,-1)); ne=av(MB); 
    fk=field('Male_Adult_15'); d=dhoti(sd,near,rg,.20,under=fk[0],unear=fk[1]).set(L=LX['dhoti'],G=.25); sh=clip(ba,np.minimum(.27-ba.P[:,1],ba.P[:,1]-.05)); g=gamucha(fk[0],fk[1],.012).set(L=LX['gamucha'],G=.25); return [k,feet,arm,h,d,sh,g]+roll,MB
def sevayat():
    sd,near=male_field(); rg=rig(MB); b,h=skinof(MB); h.L[:]=LX[MB]; y=b.P[:,1]; a=onarm(b); sk=cover(b,[np.where(a>.5,1,np.maximum(y-.975,.21-y))]); d=dhoti(sd,near,rg,.15,1.0,1.42,8).set(L=LX['dhoti'],K=K_A,G=.25); u=uttariya(sd,near).set(L=LX['dhoti'],K=K_A,G=.25); u.U=u.U[:,::-1]*[1,.2]; u.U=u.U[:,::-1]; return [sk,h,d,u,paita(sd,near,LX['plain']),mala(sd,near,LX['plain'])],MB
def labour(face,turb=True,vest=True):
    sd,near=male_field(); rg=rig(MB); b,h0=skinof(MB); sk0=cat([b,h0.pick((h0.P[h0.F][:,:,1]<1.55).all(1))]); q=Near(b); lo=sk0.L==LX['skinF']; hd=face_(face)
    if face=='Wood_Male_01': u,v=hd.U.T; cap=((v<.265)&((u<.335)|(u>.645)))|((v>.70)&(u>.185)); hd=hd.pick(~cap[hd.F].any(1))
    nk=h0.P[:,1]<1.55; h1=h0.pick(nk[h0.F].all(1)); d,i=q(h1.P); h1.U=q.at(i,'U'); h1.L[:]=LX['skinM']; sk=cat([b,h1]); sk,hd=swap(sk,hd,near,rg); l=lungi(sd,.13 if vest else .11).set(L=LX['lungi'],K=K_A,G=.25); o=[]
    if vest: gj=ganji(sk,rg).set(L=LX['plain'],K=0,G=.2); gj.C[:]=(.95,.94,.90); o.append(gj)
    y=sk.P[:,1]; a=onarm(sk); o+=[cover(sk,[np.where(a>.5,1,np.maximum(y-.965,.17-y))]),hd,l]
    if turb: o.append(turban(rg).set(L=LX['gamucha'],G=.22))
    else: o.append(uttariya(sd,near,.012).set(L=LX['gamucha'],G=.22)); o[-1].U=o[-1].U*[1,.45]
    return o,MB
def neckcloth(o): fk=field('Male_Adult_14'); o.append(gamucha(fk[0],fk[1],.012,(1.12,1.05)).set(L=LX['gamucha'],G=.25)); return o
def driver():
    b,h=dressed('Male_Adult_14','Male_Adult_14','shirtB'); return neckcloth([b,h]),MB
def shirtman(head,lay='shirt',body='Business_Male_06',ka=K_A,kb=K_B): b,h=dressed(body,head,lay,ka,kb); return [b,h],MB
def kurtaman(head,shawl=False,dh=False):
    b,h=dressed('Male_Adult_15',head,'kurta',K_A,K_B); o=[b,h]; sd,near=male_field(); rg=rig(MB)
    if dh:
        hand,foot,leg=parts(b); o[0]=clip(b,np.where(leg,-1,1)); ba=av(MB)['body'].set(L=LX['skinM'],K=K_SKIN,G=.45); o.append(clip(ba,np.minimum(.24-ba.P[:,1],ba.P[:,1]-.05))); o.append(dhoti(sd,near,rg,.14,1.0,1.42,5,*field('Male_Adult_15')).set(L=LX['dhoti'],G=.25))
    if shawl: fk=field('Male_Adult_15'); u=uttariya(fk[0],fk[1],.012).set(L=LX['dhoti'],K=0,G=.25); u.U=u.U*[1,.2]; o.append(u)
    return o,MB
def police(): b,h=dressed('Police_Male_01','Police_Male_01','khaki',0,0); a=av('Police_Male_01'); return [b,h],MB
CAST=dict(hero=hero,saree1=lambda:saree_woman(F_HEAD[0]),saree2=lambda:saree_woman(F_HEAD[2]),saree3=lambda:saree_woman(F_HEAD[1],gaj=False),elderF=lambda:elder_woman(F_HEAD[2]),young=lambda:young_woman(F_HEAD[3]),sevayat=sevayat,labour=lambda:labour('Wood_Male_01'),vendor=lambda:labour('Medical_Male_03',False),driver=driver,shirt1=lambda:shirtman('Medical_Male_01'),shirt2=lambda:shirtman('Sports_Male_04','shirtIkat',ka=0),goon=lambda:shirtman('Sports_Male_04','denim','Wood_Male_01'),elderM=lambda:kurtaman('Male_Adult_03',True,True),kurta=lambda:kurtaman('Male_Adult_15'),police=police)
def write(n,out):
    t=time.time(); ms,rn=CAST[n](); ms=[m for m in ms if m is not None and len(m.F)]; m=cat(ms); f=SDF(m,h=.014,pad=.14); ao(ms,f); m=cat(ms); W=m.W/np.maximum(m.W.sum(1,keepdims=True),1e-9); i=np.argsort(-W,1)[:,:4]; w=np.take_along_axis(W,i,1); w/=w.sum(1,keepdims=True); os.makedirs(out,exist_ok=True); hd=dict(name=n,nv=len(m.P),ni=m.F.size,rig=rn); a=[m.P.astype('f4'),m.N.astype('f4'),m.U.astype('f4'),w.astype('f4'),i.astype('u1'),m.C.astype('f4'),m.A.astype('f4'),m.S.astype('f4'),m.G.astype('f4'),m.L.astype('f4'),m.K.astype('f4'),m.F.astype('u4')]
    json.dump(hd,open(f'{out}/{n}.json','w')); open(f'{out}/{n}.raw','wb').write(b''.join(np.ascontiguousarray(x).tobytes() for x in a)); print(n,hd['nv'],'v',hd['ni']//3,'t',[len(x.F) for x in ms],round(time.time()-t,1),'s',flush=True)
# ---------- textures
def fabric(code,av_n,hero=False,ik=None,khaki=False,tone='mid'):
    """neutral cloth from the avatar's photo folds, ready to be dyed per person"""
    from ptex import tex,lum,TONE,sr; from texlib import lin; a=tex(code+'_body_color'); m=av(av_n)['body']; hand,foot,leg=parts(m); Q,on=uvmap(m,1024,np.column_stack([m.P,m.N,hand,foot,leg])); P,N=Q[...,:3],Q[...,3:6]; h,ft,l=[Q[...,6+i]>.5 for i in range(3)]; t=on&~h&~ft&~l; o=np.zeros_like(a); L=lum(a)
    for q,g in((t,.62),(l&on,.50)):
        if q.any(): k=L/np.median(L[q]); o=np.where(q[...,None],np.clip(g*k**(.9 if code!='m025' or q is t else .55),0,1)[...,None]*np.array([1.,.99,.97]),o)
    x,y,z=np.moveaxis(P,-1,0); sh=np.clip(o[...,1:2]/.62,0,1.5)
    if hero:
        import weave as Wv; pat=Wv.indigo(); smp=lambda u,v:pat[(np.mod(v,1)*1023).astype(int),(np.mod(u,1)*1023).astype(int)]; base=sr(26,40,96); o=np.where((t|l)[...,None],base*sh*(1+.10*(np.random.default_rng(1).random(o.shape[:2])-.5))[...,None],o); fr=N[...,2]>0; mk=np.maximum.reduce([(np.abs(x)<.040)*(y>.90)*fr,(y<.72)*1.,(np.hypot(x,z+.012)<.098)*(y>1.44)])*t; edge=np.maximum.reduce([(np.abs(np.abs(x)-.042)<.0035)*(y>.90)*fr,(np.abs(y-.725)<.004)*1.])*t; pt=np.where((y<.72)[...,None],smp(x/1.15+z*.6,(y-.60)/1.15*.86+.0),smp(y/1.15,.045+x/1.15*.95)); o=np.where((mk>.5)[...,None],pt*sh*1.05,o); o=np.where((edge>.5)[...,None],sr(214,196,160)*sh,o)
    if ik is not None: pt=ik[(np.mod(-y/1.15+np.abs(x)*.0,1)*1023).astype(int),(np.mod(x/1.15*1.0+(z<0)*.31+z*.4*(np.abs(N[...,0])>.6),1)*1023).astype(int)]; gy,gx=np.mgrid[0:1024,0:1024]/1024.; sl=(gx<.315)|(gx>.685); p2=ik[(np.mod(gy*1.05,1)*1023).astype(int),(np.mod(gx*.85,1)*1023).astype(int)]; o=np.where(t[...,None],np.where(sl[...,None],p2,pt)*np.clip(sh*1.12,0,1.3),o)
    if khaki:
        kh=sr(172,142,92); bl=a[...,2]/np.maximum(a[...,0],1e-3); iscl=sst(1.25,1.7,bl)*on; base=np.clip(L/np.median(L[t]),0,2.2)[...,None]*kh; o=np.where(on[...,None],a*(1-iscl[...,None])+base*iscl[...,None],o); q=t&(a.max(-1)>.03)&((a[...,0]>a[...,2]*1.1)|(a[...,1]>a[...,2]*1.05))&(np.abs(x)>.14); o[q]=(kh*.9); 
        for u0,u1,v0,v1 in((.105,.182,.495,.55),(.818,.882,.49,.555)): a0,a1,b0,b1=[int(c*1024) for c in(v0,v1,u0,u1)]; e=o[a0:a1,b0-14:b0-2].mean(1,keepdims=True); f=o[a0:a1,b1+2:b1+14].mean(1,keepdims=True); w=np.linspace(0,1,b1-b0)[None,:,None]; o[a0:a1,b0:b1]=e*(1-w)+f*w
    T=TONE[tone]; 
    if h.any(): r=np.median(a[h&on&(L>.1)],0); o=np.where(h[...,None],T*np.clip(a/r,0,None)**1.06,o)
    if ft.any(): o=np.where(ft[...,None],a*(.8 if code!='m204' else 1.),o)
    return np.clip(o,0,1)
def textures(out,prev=None):
    from ptex import head,body,srgb,lin; import weave as w,texlib; from concurrent.futures import ProcessPoolExecutor as X
    J=dict(skinF=(body,FB,'mid',True),skinM=(body,MB,'mid',False,True),Medical_Female_01=(head,F_HEAD[0],'mid','bindi sindoor kajal lip'),Business_Female_01=(head,F_HEAD[1],'mid','bindi kajal'),Business_Female_04=(head,F_HEAD[2],'mid','bindi sindoor kajal lip'),Female_Adult_08=(head,F_HEAD[3],'mid','bindi kajal'),Female_Adult_03=(head,F_HEAD[4],'mid','bindi kajal'),Business_Male_06=(head,M_HEAD[0],'mid','moustache stubble'),Sports_Male_01=(head,MB,'mid','tripundra'),Wood_Male_01=(head,'Wood_Male_01','mid',''),Medical_Male_01=(head,'Medical_Male_01','mid','moustache'),Sports_Male_04=(head,'Sports_Male_04','mid','stubble moustache'),Police_Male_01=(head,'Police_Male_01','mid',''),Male_Adult_14=(head,'Male_Adult_14','mid','tilak moustache'),Medical_Male_03=(head,'Medical_Male_03','mid','grey'),Male_Adult_03=(head,'Male_Adult_03','mid','grey tilak'),Male_Adult_15=(head,'Male_Adult_15','mid',''),
     gamucha=(w.gamucha,),lungi=(w.lungi,(196,196,196),(250,250,246),(110,110,116)),dhoti=(w.dhoti,),plain=(w.plain,),ikat=(w.shirt_ikat,),s0=(w.pasapalli,0),p0=(w.pasapalli,1),s1=(w.sankhachakra,0),p1=(w.sankhachakra,1),s2=(w.bomkai,0),p2=(w.bomkai,1),s3=(w.khandua,0),p3=(w.khandua,1),s4=(w.indigo,0),p4=(w.indigo,1),s5=(w.tussar,0),p5=(w.tussar,1),
     shirt=(fabric,'m025','Business_Male_06'),kurta=(fabric,'m204','Male_Adult_15'),kurtaHero=(fabric,'m204','Male_Adult_15',True),khaki=(fabric,'m220','Police_Male_01',False,None,True),shirtB=(fabric,'m012','Male_Adult_14'),denim=(fabric,'m110','Wood_Male_01'),shirtIkat=(fabric,'m025','Business_Male_06',False,w.shirt_ikat()))
    with X(4) as e: r={k:e.submit(*v) for k,v in J.items()}; r={k:f.result() for k,f in r.items()}
    L=[]
    for n in LAYERS:
        o=r[n]; o=o[0] if isinstance(o,tuple) else o
        if n=='Police_Male_01': b=o[...,2]>o[...,0]*1.15; g=(o@np.array([.2126,.7152,.0722]))[...,None]; o=np.where(b[...,None],lin(np.array([172,142,92])/255.)*np.clip(g/np.median(g[b]),0,2),o)
        L.append((o.astype('f4'),np.ones(o.shape[:2],'f4')))
    print(len(L),'layers',texlib.pack(L,out,alpha=False)/1e6,'raw MB',os.path.getsize(out)/1e6,'gz MB')
    if prev: import cv2; im=[cv2.resize((srgb(np.clip(a,0,1))*255).astype('u1')[...,::-1],(256,256),interpolation=cv2.INTER_AREA) for a,_ in L]; im+=[np.zeros_like(im[0])]*(-len(im)%9); cv2.imwrite(prev,np.concatenate([np.concatenate(im[i:i+9],1) for i in range(0,len(im),9)],0))
if __name__=='__main__':
    if sys.argv[1]=='list': print(*CAST)
    elif sys.argv[1]=='layers': os.makedirs(sys.argv[2],exist_ok=True); json.dump(LX,open(sys.argv[2]+'/layers.json','w'))
    elif sys.argv[1]=='tex': textures(*sys.argv[2:4])
    else:
        for n in sys.argv[3:]: write(n,sys.argv[2])
