# 10_leaves.py <leafDir> <wallsrc bark png> <assets> [preview]: foliage cards composed from real leaf photos -> leaves.bin (512, RGBA, cut-out)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,cv2,texlib; from PIL import Image
LD,BK,AD=sys.argv[1:4]; N=1024; rg=np.random.default_rng(7)
rd=lambda f:np.asarray(Image.open(f'{LD}/{f}.png').convert('RGBA')).astype('f4')/255
def canvas(h=N,w=N): return np.zeros((h,w,4),'f4')
def over(D,S,x,y,ang,sx,sy,bright=1.,tint=(1,1,1),ax=.5,ay=1.,sat=1.):
    """paste sprite S with its anchor (ax,ay) at x,y; works only inside the sprite's own box"""
    h,w=S.shape[:2]; c,s=np.cos(ang),np.sin(ang); A=np.array([[c*sx,-s*sy],[s*sx,c*sy]]); C=np.array([[-ax*w,-ay*h],[(1-ax)*w,-ay*h],[(1-ax)*w,(1-ay)*h],[-ax*w,(1-ay)*h]])@A.T+[x,y]
    x0,y0=np.floor(C.min(0)-22).astype(int); x1,y1=np.ceil(C.max(0)+22).astype(int); x0,y0=max(0,x0),max(0,y0); x1,y1=min(D.shape[1],x1),min(D.shape[0],y1)
    if x1-x0<2 or y1-y0<2: return
    D=D[y0:y1,x0:x1]; P=S.copy(); P[...,:3]*=P[...,3:]; k=max(1,int(1/max(1e-3,min(abs(sx),abs(sy)))/1.6)); M=np.zeros((2,3),'f4'); M[:,:2]=A
    if k>1: P=cv2.resize(P,(max(1,w//k),max(1,h//k)),interpolation=cv2.INTER_AREA); M[:,:2]*=k
    h2,w2=P.shape[:2]; M[:,2]=[x-x0-(M[0,0]*ax*w2+M[0,1]*ay*h2),y-y0-(M[1,0]*ax*w2+M[1,1]*ay*h2)]
    T=cv2.warpAffine(P,M,(D.shape[1],D.shape[0]),flags=cv2.INTER_LINEAR); a=T[...,3:]; rgb=T[...,:3]
    if sat!=1: g=rgb@np.array([.3,.59,.11],'f4'); rgb=g[...,None]+(rgb-g[...,None])*sat
    rgb=np.clip(rgb*bright*np.array(tint,'f4'),0,1); sh=cv2.GaussianBlur(a[...,0],(0,0),6); sh=np.roll(sh,(5,3),(0,1))[...,None]*.42
    D[...,:3]*=(1-sh*(1-a)); D[...,:3]=D[...,:3]*(1-a)+rgb; D[...,3:]=D[...,3:]*(1-a)+a
def line(D,p,q,w,col):
    m0=max(2,int(w)+3); x0=max(0,int(min(p[0],q[0]))-m0); y0=max(0,int(min(p[1],q[1]))-m0); x1=min(D.shape[1],int(max(p[0],q[0]))+m0+1); y1=min(D.shape[0],int(max(p[1],q[1]))+m0+1)
    if x1<=x0 or y1<=y0: return
    m=np.zeros((y1-y0,x1-x0),'f4'); cv2.line(m,(int((p[0]-x0)*8),int((p[1]-y0)*8)),(int((q[0]-x0)*8),int((q[1]-y0)*8)),1.,max(1,int(w)),cv2.LINE_AA,3); m=m[...,None]; D=D[y0:y1,x0:x1]; D[...,:3]=D[...,:3]*(1-m)+np.array(col,'f4')*m; D[...,3:]=np.maximum(D[...,3:],m)
# --- sprites
mg=rd('mango_2'); mg=mg[...,:3]; a=np.clip((mg.max(-1)-.07)*9,0,1); a=cv2.GaussianBlur(a,(0,0),.7); mango=np.dstack([mg,a]); ys,xs=np.where(a>.4); mango=mango[ys.min():ys.max()+1,xs.min():xs.max()+1]   # stem lower left
tl=rd('tulsi_3'); ys,xs=np.where(tl[...,3]>.4); tl=tl[ys.min():ys.max()+1,xs.min():xs.max()+1]; tl=tl[::-1]                                                                # single serrated leaf
H,W=tl.shape[:2]
def leaf(shape,L=300,W=150,base=(.16,.27,.06),vein=(.30,.40,.14)):
    """photo-textured leaf in an own outline; base at the bottom"""
    v,u=np.mgrid[0:L,0:W].astype('f4'); t=np.clip(1-v/L,1e-4,.9999); x=(u/W-.5)*2; w=np.nan_to_num(shape(t)); al=np.clip((w-abs(x))*W*.5,0,1); src=cv2.resize(tl[...,:3],(W,L)); d=src.mean(-1); d=d/np.maximum(cv2.GaussianBlur(d,(0,0),14),1e-3); d=np.clip(d,.6,1.5)
    ve=np.exp(-(x*W*.5/2.4)**2)+.55*np.exp(-((np.mod(t*9-abs(x)*2.1,1)-.5)*9)**2)*(abs(x)<w); c=np.array(base)*(d[...,None]*.55+.45)*(1+.28*x[...,None]*0+.18*(1-abs(x))[...,None]); c=c*(1-np.clip(ve,0,1)[...,None]*.5)+np.array(vein)*np.clip(ve,0,1)[...,None]*.5
    return np.dstack([texlib.srgb(np.clip(c,0,1)),al]).astype('f4')
pee=leaf(lambda t:np.where(t<.26,np.sqrt(np.clip(1-((.26-t)/.27)**2,0,1))*.96,np.clip(.96*(1-((t-.26)/.50))**1.15,0,1))+.045*(1-t),330,270,(.13,.26,.055),(.42,.50,.22))
ban=leaf(lambda t:np.sin(np.clip(t*1.02,0,1)**.86*np.pi)**.62*.92,300,180,(.085,.17,.045),(.33,.42,.16))
neem=leaf(lambda t:np.sin(np.clip(t,0,1)**.7*np.pi)**.8*(.80+.13*np.sign(np.sin(t*70))),220,64,(.15,.27,.06),(.36,.46,.18))
# --- cards; stem enters at the bottom centre
L=[]
D=canvas()
for i in range(46): line(D,(N/2,N),(N/2+rg.normal(0,250),N*.45+rg.normal(0,190)),3,(.16,.12,.08)) if i<9 else None
for i in range(34):
    r=np.sqrt(rg.random())*N*.36; t=rg.random()*6.283; x,y=N/2+np.cos(t)*r*1.05,N*.47+np.sin(t)*r; f=i/34; over(D,mango,x,y,rg.normal(-.5,1.0),.40+.10*rg.random(),.40+.10*rg.random(),.40+.52*f+.12*rg.random(),(1.,.97+.06*rg.random(),.92),.12,.72,sat=.80)
L.append(D)
D=canvas()   # neem: drooping pinnate twigs
def pinn(D,x,y,ang,Ln,br,sp,n,w,l,tint=(1,1,1),dr=0.):
    px,py=x,y; a0=ang
    for j in range(n):
        ang=a0+dr*j/n; nx,ny=px+np.sin(ang)*Ln/n,py-np.cos(ang)*Ln/n; line(D,(px,py),(nx,ny),2,(.22*br,.25*br,.10*br)); px,py=nx,ny; k=np.sin((j+1.2)/(n+1.2)*np.pi)**.5
        for sd in (-1,1): over(D,sp,px,py,ang+sd*(1.12-.35*j/n)+rg.normal(0,.09),w*k,l*k,br*(.86+.28*rg.random()),tint)
    over(D,sp,px,py,ang,w*.8,l*.8,br,tint)
for i in range(40):
    t=rg.uniform(-2.2,2.2); r=rg.uniform(0,.24)*N; f=i/40; pinn(D,N/2+np.sin(t)*r,N*.62-np.cos(t)*r*.8,t+rg.normal(0,.35),rg.uniform(.30,.42)*N,.40+.62*f,neem,10,.50,.50,(1.,1.,.9),rg.normal(0,.7))
L.append(D)
D=canvas()   # peepal
for i in range(12): line(D,(N/2,N*.95),(N/2+rg.normal(0,230),N*.45+rg.normal(0,180)),4,(.20,.17,.12))
for i in range(150):
    r=np.sqrt(rg.random())*N*.39; t=rg.random()*6.283; f=i/150; s=rg.uniform(.26,.42); over(D,pee,N/2+np.cos(t)*r,N*.42+np.sin(t)*r*.95,np.pi+rg.normal(0,.75),s,s,.42+.62*f+.12*rg.random(),(1.02,1.,.9))
L.append(D)
D=canvas()   # banyan / broad dark leaves
for i in range(10): line(D,(N/2,N*.97),(N/2+rg.normal(0,230),N*.45+rg.normal(0,180)),5,(.20,.17,.13))
for i in range(150):
    r=np.sqrt(rg.random())*N*.39; t=rg.random()*6.283; f=i/150; s=rg.uniform(.32,.50); over(D,ban,N/2+np.cos(t)*r,N*.47+np.sin(t)*r*.95,t+1.57+rg.normal(0,.6),s,s,.42+.66*f+.12*rg.random(),(1,1,.95))
L.append(D)
D=canvas()   # krushnachura: feathery leaves, few flame flowers
lf=leaf(lambda t:np.sin(np.clip(t,0,1)*np.pi)**.6,40,18,(.17,.30,.06),(.25,.36,.10))
NO=.72+.5*cv2.resize(rg.random((N//5,N//5)).astype('f4'),(N,N))
def fern(D,x,y,ang,Ln,br):
    n=13
    for j in range(n):
        q=(j+1)/n; px,py=x+np.sin(ang)*Ln*q,y-np.cos(ang)*Ln*q
        for sd in (-1,1):
            a=ang+sd*1.05; l=Ln*.30*np.sin((q*.88+.10)*np.pi)**.6; ex,ey=px+np.sin(a)*l,py-np.cos(a)*l; w=max(3,int(Ln*.030)); X0,Y0=max(0,int(min(px,ex))-w-2),max(0,int(min(py,ey))-w-2); X1,Y1=min(N,int(max(px,ex))+w+3),min(N,int(max(py,ey))+w+3)
            if X1<=X0 or Y1<=Y0: continue
            m=np.zeros((Y1-Y0,X1-X0),'f4'); cv2.line(m,(int((px-X0)*8),int((py-Y0)*8)),(int((ex-X0)*8),int((ey-Y0)*8)),1.,w,cv2.LINE_AA,3); no=NO[Y0:Y1,X0:X1]; m=(m*(no>.80))[...,None]; c=np.array(texlib.srgb(np.array([.15,.28,.055])*br*(.9+.3*rg.random()))); E=D[Y0:Y1,X0:X1]; E[...,:3]=E[...,:3]*(1-m)+c*m*no[...,None]; E[...,3:]=np.maximum(E[...,3:],m)
for i in range(46): t=rg.uniform(-2.1,2.1); pinn(D,N/2+np.sin(t)*N*.12+rg.normal(0,50),N*.60-np.cos(t)*N*.10+rg.normal(0,60),t+rg.normal(0,.3),rg.uniform(.26,.40)*N,.42+.70*i/46,neem,15,.30,.36,(.95,1.08,.75),rg.normal(0,.6))
for i in range(16):
    x,y=N/2+rg.normal(0,190),N*.36+rg.normal(0,150)
    for k in range(5): over(D,pee,x,y,k*1.257+rg.random(),.12,.12,1.,(9,.75,.35))
L.append(D)
# coconut: two fronds 1024x512 each (rachis left->right), leaflets from the photo
lp=rd('palmA_2'); ys,xs=np.where(lp[...,3]>.4); D=canvas(); cx=int(xs.mean())
band=lp[300:560,cx+8:cx+440]; b2=band.copy()
def leaflet(L=300,W=26):
    v,u=np.mgrid[0:L,0:W].astype('f4'); t=1-v/L; x=(u/W-.5)*2; w=np.clip(t/.05,0,1)*(1-t**2.2)**.8; al=np.clip((w-abs(x))*W*.5,0,1); st=.82+.25*np.sin(u*2.1)+.1*rg.random((L,W)); c=np.array([.16,.26,.055])*st[...,None]*(1-.35*np.exp(-(x*W*.5/1.3)**2)[...,None]*-1); c=c*(1-.55*t[...,None]**7)+np.array([.36,.28,.10])*(.55*t[...,None]**7); return np.dstack([texlib.srgb(np.clip(c,0,1)),al]).astype('f4')
LF=[leaflet() for _ in range(4)]
for r in range(2):
    y0=N*(.25+.5*r); n=58
    for lay in range(2):
        for j in range(n):
            q=j/(n-1); x=N*(.05+.86*q); l=N*.235*(np.sin((q*.80+.17)*np.pi)**.62)*(1+rg.normal(0,.05)); br=(.62 if lay==0 else 1.)*(.85+.3*rg.random())*(.88 if r else 1.)
            for sd in (-1,1):
                a=np.pi/2+sd*(1.12-.62*q)+rg.normal(0,.05); over(D[int(N*.5*r):int(N*.5*(r+1))],LF[rg.integers(4)],x+lay*5,y0-N*.5*r,a,.62+.2*(1-q),l/300,br,(1.,1.,.9) if r==0 else (1.25,1.,.7))
    line(D,(0,y0),(N*.90,y0),9-0,(.42,.38,.16)); line(D,(0,y0+2),(N*.45,y0+1),14,(.40,.34,.15)); line(D,(N*.45,y0),(N*.93,y0),4,(.42,.40,.16))
L.append(D)
# banana leaf from photo: 2 leaves 512 wide, base at the bottom, torn edges
bl=rd('banana_1')[...,:3]; bl=cv2.resize(bl,(512,1024)); D=canvas()
for r in range(2):
    v,u=np.mgrid[0:1024,0:512].astype('f4'); t=np.clip(1-v/1024,1e-4,.9999); x=(u/512-.5)*2; w=np.clip(np.sin(np.clip(t*.97+.03,0,1)**.8*np.pi)**.42*.90,0,1); al=np.clip((w-abs(x))*256,0,1)
    for k in range(9 if r==0 else 20):
        sd=rg.choice([-1,1]); tt=rg.uniform(.12,.92); wd=rg.uniform(.003,.012); d=abs((t-tt)-(abs(x)*.20)); al*=1-((np.sign(x)==sd)&(abs(x)>rg.uniform(.10,.35))&(d<wd*(abs(x)+.15)))
    c=bl*(1.05 if r==0 else .92)*np.array([1,1,.92]); mid=np.exp(-(x*256/7)**2)[...,None]; c=c*(1-mid*.7)+np.array([.62,.68,.36])*mid*.7; D[:,512*r:512*(r+1)]=np.dstack([np.clip(c,0,1),al])
L.append(D)
# weeds and grass: 4 tufts 512x512
D=canvas()
def blades(D,x0,x1,y,n,h,cols):
    for i in range(n):
        x=rg.uniform(x0+60,x1-60); X=(x0+x1)/2+(x-(x0+x1)/2)*.45; ln=h*rg.uniform(.5,1.); lean=(x-(x0+x1)/2)*.9+rg.normal(0,30); c=np.array(cols[rg.integers(len(cols))])*(.6+.6*rg.random()); p=None
        for q in np.linspace(0,1,9):
            g=(X+lean*q**1.7,y-ln*(q-.18*q*q)); 
            if p is not None: line(D,p,g,max(1,6*(1-q)+1),texlib.srgb(np.clip(c*(.45+.75*q),0,1)))
            p=g
gr=[(.17,.28,.05),(.24,.31,.08),(.36,.32,.13),(.13,.24,.05)]
blades(D,0,512,512,120,360,gr); blades(D,512,1024,512,70,430,[(.42,.36,.17),(.34,.31,.12),(.22,.28,.08)])
for i in range(34): over(D,ban,256+rg.normal(0,70),1000-rg.uniform(0,240),rg.normal(0,1.),.32,.32,.5+.6*i/34,(1.05,1.05,.8))
for i in range(30): pinn(D,768+rg.normal(0,40),1010,rg.normal(0,.55),rg.uniform(170,380),.45+.6*i/30,neem,7,.5,.42,(.95,1.05,.8),rg.normal(0,.5))
L.append(D)
# flowering shrubs: hibiscus (mandara), marigold (gendu), bougainvillea, croton
D=canvas(); petal=leaf(lambda t:np.sin(np.clip(t,0,1)**1.4*np.pi)**.5,120,96,(.5,.5,.5),(.6,.6,.6))
def shrub(cx,cy,sp,n,s,tint,R=190):
    for i in range(n): r=np.sqrt(rg.random())*R; t=rg.random()*6.283; over(D,sp,cx+np.cos(t)*r*1.12,cy+60+np.sin(t)*r,t+1.57+rg.normal(0,.5),s*rg.uniform(.8,1.2),s*rg.uniform(.8,1.2),.40+.66*i/n,tint)
def flower(x,y,n,s,tint,ctr):
    for k in range(n): over(D,petal,x,y,k*6.283/n+rg.random()*.2,s,s,.9+.2*rg.random(),tint)
    cv2.circle(D,(int(x),int(y)),max(2,int(s*22)),(*ctr,1.),-1,cv2.LINE_AA)
shrub(256,256,ban,64,.42,(1,1.05,.9)); [flower(256+rg.normal(0,120),250+rg.normal(0,110),5,.42,(1.35,.10,.10),(.95,.75,.2)) for _ in range(9)]
shrub(768,256,neem,120,.55,(1,1.05,.9),170); [ [flower(x,y,12,.24-.05*k,(1.55,.62+.10*k,.03),(.95,.55,.05)) for k in range(3)] for x,y in [(768+rg.normal(0,110),235+rg.normal(0,95)) for _ in range(19)]]
shrub(256,768,ban,54,.36,(1,1.05,.9)); [flower(256+rg.normal(0,135),760+rg.normal(0,120),3,.26,(1.35,.22,.72),(.95,.9,.6)) for _ in range(80)]
shrub(768,768,ban,70,.46,(1.25,1.0,.65)); shrub(768,768,ban,22,.44,(2.1,.62,.45),150)
L.append(D)
# barks, opaque
bk=cv2.resize(np.asarray(Image.open(BK).convert('RGB')).astype('f4')/255,(N,N),interpolation=cv2.INTER_AREA); L.append(np.dstack([bk,np.ones((N,N),'f4')]))
pt=rd('palmC_1')[...,:3]; pt=cv2.resize(pt,(512,N)); pt=np.concatenate([pt,pt[:,::-1]],1); g=pt.mean(-1,keepdims=True); pt=np.clip((g+(pt-g)*.8)*np.array([.86,.80,.72]),0,1); L.append(np.dstack([pt,np.ones((N,N),'f4')]))
out=[]
for k,D in enumerate(L):
    D=np.clip(D,0,1); rgb=texlib.lin(D[...,:3]); a=D[...,3]
    if k<9:   # bleed colour outside the cut
        m=(a>.5).astype('f4'); f=lambda s:cv2.GaussianBlur(rgb*m[...,None],(0,0),s)/np.maximum(cv2.GaussianBlur(m,(0,0),s),1e-4)[...,None]; fill=f(40); fill=np.where(cv2.GaussianBlur(m,(0,0),6)[...,None]>.004,f(6),fill); rgb=np.where(m[...,None]>0,rgb,fill)
    q=lambda z:z.reshape(512,2,512,2,*z.shape[2:]).mean((1,3)); out.append((q(rgb),q(a)))
print(texlib.pack(out,f'{AD}/leaves.bin',alpha=True,cuts=tuple(range(9)))/1e6,os.path.getsize(f'{AD}/leaves.bin')/1e6)
if len(sys.argv)>4:
    T=[(texlib.srgb(np.clip(r,0,1))*a[...,None]+np.array([.55,.68,.85])*(1-a[...,None])) for r,a in out]; T+= [np.zeros_like(T[0])]*(-len(T)%4); im=np.concatenate([np.concatenate(T[i:i+4],1) for i in range(0,len(T),4)],0); Image.fromarray((np.clip(im,0,1)*255).astype('u1')).resize((im.shape[1]*3//4,im.shape[0]*3//4),Image.LANCZOS).save(sys.argv[4],quality=88)
