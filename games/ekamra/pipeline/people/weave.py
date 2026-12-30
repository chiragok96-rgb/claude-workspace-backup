"""Odia handloom patterns drawn from scratch: Pasapalli, Sankha-Chakra-Phula, Bomkai, Khandua, indigo ikat, tussar with red border, gamucha, lungi, dhoti.
Every square is 1.15 m of cloth. u runs along the saree, v across it (v=0 hem border, v=1 upper border). Ikat threads are shifted a little so edges feather as in real tie-dyed yarn."""
import numpy as np,cv2; from scipy.ndimage import gaussian_filter1d as g1,gaussian_filter as gf
N=2048; CM=N/115.; rng=np.random.default_rng(11)
RED=(172,18,26);DRED=(128,12,22);MAR=(84,10,20);BLK=(20,15,17);CRM=(238,226,200);WHT=(240,236,226);MUS=(226,162,28);ORG=(206,74,18);GRN=(14,78,54);NAV=(20,30,82);TEA=(0,84,92);PUR=(84,18,84);GLD=(212,166,70);PNK=(190,30,92)
def cv(c): return np.full((N,N,3),c,np.uint8)
def P(im,pts,c): cv2.fillPoly(im,[np.round(np.asarray(pts,float)*16).astype(np.int32)],tuple(int(x) for x in c),cv2.LINE_AA,4)
def E(im,x,y,a,b,c,rot=0,t=-1): cv2.ellipse(im,(int(x*16),int(y*16)),(max(1,int(a*16)),max(1,int(b*16))),rot,0,360,tuple(int(q) for q in c),t if t<0 else max(1,int(t)),cv2.LINE_AA,4)
def Ln(im,a,b,c,t): cv2.line(im,(int(a[0]*16),int(a[1]*16)),(int(b[0]*16),int(b[1]*16)),tuple(int(q) for q in c),max(1,int(t)),cv2.LINE_AA,4)
def band(im,v0,v1,c): im[int(v0*CM):int(v1*CM)]=c
def vband(im,u0,u1,c): im[:,int(u0*CM):int(u1*CM)]=c
def chakra(im,x,y,r,c,b):
    E(im,x,y,r,r,c); E(im,x,y,r*.78,r*.78,b); [Ln(im,(x-np.cos(a)*r*.8,y-np.sin(a)*r*.8),(x+np.cos(a)*r*.8,y+np.sin(a)*r*.8),c,r*.13) for a in np.arange(4)*np.pi/4]; E(im,x,y,r*.27,r*.27,c); E(im,x,y,r*.11,r*.11,b)
def phula(im,x,y,r,c,b,k=8,rot=0):
    for i in range(k): a=i*2*np.pi/k+rot; E(im,x+np.cos(a)*r*.60,y+np.sin(a)*r*.60,r*.40,r*.19,c,np.degrees(a))
    E(im,x,y,r*.27,r*.27,c); E(im,x,y,r*.14,r*.14,b)
def sankha(im,x,y,r,c,b,s=1):
    q=np.array([(0,-1),(.2,-.78),(.16,-.6),(.42,-.48),(.62,-.15),(.58,.2),(.36,.55),(.14,1.02),(-.02,.98),(-.06,.62),(-.34,.4),(-.54,.05),(-.46,-.32),(-.2,-.52),(-.2,-.76)]); P(im,q*[s*r,r]+[x,y],c)
    P(im,np.array([(.08,-.2),(.34,-.06),(.24,.34),(.06,.74),(.03,.3)])*[s*r,r]+[x,y],b); [Ln(im,(x-s*r*(.40-.06*i),y+r*(-.30+i*.17)),(x-s*r*.03,y+r*(-.36+i*.19)),b,r*.05) for i in range(4)]
def fish(im,x,y,r,c,b,s=1):
    E(im,x,y,r*.72,r*.34,c); P(im,np.array([(-.55,0),(-1.05,-.36),(-.88,0),(-1.05,.36)])*[s*r,r]+[x,y],c); P(im,np.array([(-.1,-.3),(.12,-.55),(.3,-.24)])*[s*r,r]+[x,y],c); E(im,x+s*r*.46,y-r*.07,r*.075,r*.075,b); [Ln(im,(x+s*r*(.24-.2*i),y-r*.24),(x+s*r*(.16-.2*i),y+r*.24),b,r*.055) for i in range(4)]
def hati(im,x,y,r,c,b,s=1):
    q=lambda p:np.array(p)*[s*r,r]+[x,y]; E(im,x-s*r*.12,y-r*.1,r*.62,r*.42,c); E(im,x+s*r*.56,y-r*.26,r*.30,r*.30,c)
    for a in(-.6,-.34,.06,.30): P(im,q([(a,.05),(a+.2,.05),(a+.18,.82),(a+.02,.82)]),c)
    P(im,q([(.70,-.36),(.92,-.2),(1.0,.2),(.92,.52),(1.08,.62),(.9,.72),(.80,.5),(.80,.18),(.70,.02)]),c); Ln(im,(x-s*r*.7,y-r*.2),(x-s*r*.86,y+r*.32),c,r*.08); E(im,x+s*r*.40,y-r*.18,r*.17,r*.24,b); E(im,x+s*r*.64,y-r*.36,r*.05,r*.05,b); P(im,q([(-.42,-.55),(.14,-.55),(.10,-.12),(-.38,-.12)]),b); P(im,q([(-.34,-.48),(.06,-.48),(.03,-.22),(-.30,-.22)]),c)
def spikes(im,v,h,w,c,up=1,steps=5,off=0,ax=0):
    """kumbha: a row of stepped temple spires growing from a line"""
    n=round(115/w); w=N/n
    for i in range(-1,n+1):
        x=(i+.5+off)*w; q=[]
        for k in range(steps): hw=w*.47*(1-k/steps); y0=v*CM+up*h*CM*k/steps; y1=v*CM+up*h*CM*(k+1)/steps; q+=[(hw,y0),(hw,y1)]
        q=[(x+a,b) for a,b in q]+[(x-a,b) for a,b in q[::-1]]; P(im,q if ax==0 else [(b,a) for a,b in q],c)
def row(im,v,step,f,ax=0,off=0.):
    n=round(115/step)
    for i in range(-1,n+1): x=(i+.5+off)*N/n; f(*((x,v*CM) if ax==0 else (v*CM,x)),i%2*2-1)
def beads(im,v,r,step,c,b,ax=0): row(im,v,step,lambda x,y,s:(E(im,x,y,r*CM,r*CM,c),E(im,x,y,r*.45*CM,r*.45*CM,b)),ax)
def zig(im,v,a,step,c,t,ax=0):
    n=round(115/step)*2; q=[(i*N/n,(v+a*(i%2*2-1))*CM) for i in range(-1,n+2)]; [Ln(im,*( (p,r) if ax==0 else (p[::-1],r[::-1])),c,t*CM) for p,r in zip(q,q[1:])]
def dia(im,v,h,step,c,b,ax=0,off=0):
    n=round(115/step); w=N/n
    for i in range(-1,n+1):
        x=(i+.5+off)*w; y=v*CM
        for k,cc in((1,c),(.66,b),(.36,c)): q=[(x-w*.48*k,y),(x,y-h*CM*k),(x+w*.48*k,y),(x,y+h*CM*k)]; P(im,q if ax==0 else [(b_,a_) for a_,b_ in q],cc)
def ikat(im,a=2.6,b=2.2):
    """feathered threads: neighbouring yarns slip against each other"""
    s=lambda n,q:(g1(rng.normal(size=n),1.1)*1.5+g1(rng.normal(size=n),6)*2.2)*q; y,x=np.mgrid[0:N,0:N].astype('f4'); return cv2.remap(im,(x+s(N,a)[:,None]).astype('f4'),(y+s(N,b)[None]).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
def fin(im,weave=.10,sheen=0.,fade=.06):
    a=cv2.resize(im,(1024,1024),interpolation=cv2.INTER_AREA).astype('f4')/255; a=np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4); n=1024; y,x=np.mgrid[0:n,0:n]; w=1+weave*(np.where((x+y)%2,1,-1)*.35+rng.normal(size=(n,1))*.33+rng.normal(size=(1,n))*.33+gf(rng.normal(size=(n,n)),1.2)*.8); a=a*w[...,None]; a=a*(1-fade)+a.mean((0,1))*fade; return np.clip(a,.004,1).astype('f4')
# ---------- sarees: field with both borders, and the pallu (end piece)
def border(im,g,l1,l2,mot,h=11.,sp=None,sh=4.6):
    """lower border from the hem up, narrower copy at the top"""
    band(im,0,h,g); band(im,.7,1.2,l1); band(im,1.7,2.0,l2); band(im,h-2.0,h-1.7,l2); band(im,h-1.2,h-.7,l1); mot(h/2); 
    if sp: spikes(im,h,sh,4.6,sp)
    t=115-h*.62; band(im,t,115,g); band(im,114,114.4,l1); band(im,t+.6,t+1.1,l1); band(im,t+1.6,t+1.9,l2)
    if sp: spikes(im,t,sh*.8,4.6,sp,-1)
def pasapalli(p=0):
    im=cv(RED); n=20; w=N/n
    if not p:
        for i in range(n):
            for j in range(n):
                x,y=i*w,j*w
                if (i+j)%2:
                    im[int(y):int(y+w),int(x):int(x+w)]=BLK; k=4
                    for a in range(k):
                        for b in range(k):
                            if (a+b)%2: P(im,[(x+a*w/k,y+b*w/k),(x+(a+1)*w/k,y+b*w/k),(x+(a+1)*w/k,y+(b+1)*w/k),(x+a*w/k,y+(b+1)*w/k)],CRM)
                else: cv2.rectangle(im,(int(x+w*.14),int(y+w*.14)),(int(x+w*.86),int(y+w*.86)),CRM,3); phula(im,x+w/2,y+w/2,w*.26,CRM,RED,4)
        border(im,BLK,RED,CRM,lambda v:(row(im,v,7.7,lambda x,y,s:fish(im,x,y,2.9*CM,CRM,RED,1))),11,BLK); beads(im,2.9,.42,1.44,RED,BLK); beads(im,8.1,.42,1.44,RED,BLK)
    else: pallu(im,BLK,RED,CRM,MUS)
    return fin(ikat(im))
def pallu(im,a,b,c,d,m=('fish','phula','hati','sankha')):
    """bands across the cloth, u from the body towards the fringe"""
    f=dict(fish=lambda x,y,s:fish(im,x,y,2.9*CM,c,a),phula=lambda x,y,s:phula(im,x,y,3.4*CM,c,b),hati=lambda x,y,s:hati(im,x,y,3.3*CM,c,b),sankha=lambda x,y,s:sankha(im,x,y,3.2*CM,c,b),chakra=lambda x,y,s:chakra(im,x,y,3.0*CM,c,a)); u=8.
    spikes(im,u,-6,5.75,a,1,5,0,1)
    for i in range(7):
        g=[a,b][i%2]; vband(im,u,u+9.4,g); vband(im,u+.5,u+.9,c); vband(im,u+8.5,u+8.9,c); k=m[i%len(m)]; row(im,u+4.7,8.2,f[k],1); u+=9.4
        vband(im,u,u+4.4,[c,d][i%2]); (dia if i%2 else zig)(im,u+2.2,1.7,3.8,*( (a,b) if i%2 else (a,.55)),1); vband(im,u,u+.35,a); vband(im,u+4.05,u+4.4,a); u+=4.4
    vband(im,u,115,b); vband(im,u+1,u+1.6,c); vband(im,111.5,112.3,c); return im
def sankhachakra(p=0,g=MAR,bd=BLK,c=CRM,k=RED,d=MUS):
    im=cv(g)
    if p: return fin(ikat(pallu(im,bd,k,c,d,('sankha','chakra','phula','hati'))))
    for r in range(9):
        v=17+r*10.6; f=[lambda x,y,s:sankha(im,x,y,2.7*CM,c,g),lambda x,y,s:chakra(im,x,y,2.35*CM,c,g),lambda x,y,s:phula(im,x,y,2.8*CM,c,k)][r%3]; row(im,v,11.5,f,0,.25*(r%2*2-1)); row(im,v,11.5,lambda x,y,s:(E(im,x,y,.55*CM,.55*CM,d),E(im,x,y,.22*CM,.22*CM,g)),0,.25*(r%2*2-1)+.5); beads(im,v+5.3,.16,1.92,c,c)
    border(im,bd,k,c,lambda v:row(im,v,5.75,lambda x,y,s:phula(im,x,y,2.5*CM,c if s>0 else d,k)),12,bd); return fin(ikat(im))
def bomkai(p=0,g=TEA,bd=DRED,z=GLD):
    im=cv(g)
    if p: return fin(ikat(pallu(im,bd,g,z,CRM,('phula','hati','fish','phula')),.8,.8),.16)
    for r in range(17):
        v=15+r*5.75; row(im,v,5.75,lambda x,y,s:(P(im,[(x,y-.95*CM),(x+.62*CM,y),(x,y+.95*CM),(x-.62*CM,y)],z),E(im,x,y,.24*CM,.24*CM,bd)),0,.5*(r%2))
    border(im,bd,z,z,lambda v:(row(im,v,7.7,lambda x,y,s:phula(im,x,y,2.6*CM,z,bd)),row(im,v,7.7,lambda x,y,s:P(im,[(x,y-1.6*CM),(x+.8*CM,y),(x,y+1.6*CM),(x-.8*CM,y)],z),0,.5)),12.5,bd,6.2); dia(im,2.9,.55,1.5,z,bd); dia(im,9.6,.55,1.5,z,bd); return fin(ikat(im,.7,.7),.16)
def khandua(p=0):
    im=cv(ORG)
    if p: return fin(ikat(pallu(im,DRED,ORG,MUS,CRM,('hati','phula','sankha','chakra'))))
    for r in range(8):
        v=18+r*11.5; row(im,v,11.5,lambda x,y,s:hati(im,x,y,2.5*CM,MUS,DRED,1) if r%2 else phula(im,x,y,2.6*CM,MUS,DRED),0,.5*(r%2)); row(im,v+5.7,5.75,lambda x,y,s:phula(im,x,y,.9*CM,CRM,DRED,5)); beads(im,v+3.6,.14,1.92,MUS,MUS); beads(im,v+7.8,.14,1.92,MUS,MUS)
    border(im,DRED,MUS,CRM,lambda v:row(im,v,9.58,lambda x,y,s:hati(im,x,y,3.0*CM,MUS,ORG)),12,DRED,5.6); zig(im,2.9,.45,1.92,MUS,.22); zig(im,9.1,.45,1.92,MUS,.22); return fin(ikat(im))
def indigo(p=0):
    im=cv(NAV); L=(196,212,232)
    if p: return fin(ikat(pallu(im,NAV,DRED,WHT,L,('phula','fish','chakra','phula'))))
    for r in range(12):
        v=15+r*8.2; (dia(im,v,2.6,7.67,WHT,NAV,0,.5*(r%4==0)) if r%2 else row(im,v,7.67,lambda x,y,s:phula(im,x,y,2.1*CM,L,NAV,6))); zig(im,v+4.1,.5,1.92,L,.16)
    border(im,DRED,WHT,WHT,lambda v:dia(im,v,2.4,5.75,WHT,DRED),10.5,DRED); return fin(ikat(im))
def tussar(p=0,f=(222,204,164),bd=RED):
    im=cv(f)
    if p: pallu(im,bd,DRED,f,MUS,('phula','sankha','phula','fish')); return fin(ikat(im),.2)
    for r in range(12): row(im,17+r*7.7,7.67,lambda x,y,s:phula(im,x,y,.85*CM,bd,f,5),0,.5*(r%2))
    border(im,bd,f,MUS,lambda v:row(im,v,5.75,lambda x,y,s:phula(im,x,y,2.0*CM,f,bd)),9.5,bd); return fin(ikat(im,1.5,1.5),.22)
def plainborder(f=(236,232,222),bd=(120,24,30)): im=cv(f); band(im,0,3.6,bd); band(im,4.2,4.6,bd); band(im,111.6,115,bd); band(im,110.6,111,bd); return fin(im,.14)
def gamucha():
    """u: the whole 1.7 m towel, v: its 0.7 m width"""
    im=cv(RED); y,x=np.mgrid[0:N,0:N]; a=(x//26)%4==0; b=(y//62)%4==0; f=im.astype(float); f[a]=f[a]*.45+np.array(CRM)*.55; f[b]=f[b]*.45+np.array(CRM)*.55; im=f.astype('u1')
    for s in(0,1):
        def vb(u0,u1,c): (vband(im,u0,u1,c) if not s else vband(im,115-u1,115-u0,c))
        vb(0,23,DRED); vb(2,2.8,CRM); vb(4,10,BLK); vb(4.5,4.9,CRM); vb(9.1,9.5,CRM); vb(12,18.5,CRM); vb(20,20.8,CRM); vb(22.2,23,BLK); u=lambda q:q if not s else 115-q; row(im,u(7),9.6,lambda x,y,q:phula(im,x,y,1.9*CM,CRM,RED),1); dia(im,u(15.2),2.6,6.4,RED,CRM,1)
    band(im,0,3.4,DRED); band(im,111.6,115,DRED); band(im,3.8,4.4,CRM); band(im,110.6,111.2,CRM); return fin(ikat(im,1.6,1.6),.22)
def lungi(a=(34,58,110),b=(226,222,210),c=(120,22,40)):
    y,x=np.mgrid[0:N,0:N]; f=np.zeros((N,N,3)); w=N/8
    def st(t): q=np.zeros((N,3)); q[:]=a; 
    u=np.tile(np.array(a,float),(N,1)); k=(np.arange(N)%w)/w; 
    for lo,hi,cc in((.10,.16,b),(.20,.23,b),(.42,.62,c),(.50,.54,b),(.80,.86,b),(.92,.94,(222,170,40))): u[(k>=lo)&(k<hi)]=cc
    f=(u[None]+u[:,None])*.5; return fin(f.astype('u1'),.2)
def dhoti(bd=RED,f=(238,234,222)):
    im=cv(f); band(im,0,4.6,bd); band(im,.5,.8,MUS); band(im,3.8,4.1,MUS); zig(im,2.3,.7,1.92,CRM,.28); spikes(im,4.6,2.2,2.3,bd); band(im,111.5,115,bd); return fin(im,.16)
def plain(c=(225,225,225),w=.22): return fin(cv(c),w,0,0)
def shirt_ikat(g=(150,30,36),c=CRM,k=BLK):
    """kurta and shirt cloth: small ikat diamonds between lines"""
    im=cv(g)
    for r in range(10): v=5.75+r*11.5; dia(im,v,3.2,7.67,c,k); zig(im,v+5.75,.7,2.87,c,.24); beads(im,v+4.4,.18,1.92,c,c); beads(im,v-4.4,.18,1.92,c,c)
    return fin(ikat(im))
if __name__=='__main__':
    import sys,inspect; from concurrent.futures import ProcessPoolExecutor as X
    J=[(pasapalli,0),(sankhachakra,0),(bomkai,0),(khandua,0),(indigo,0),(tussar,0),(pasapalli,1),(sankhachakra,1),(bomkai,1),(khandua,1),(indigo,1),(tussar,1),(gamucha,),(lungi,),(dhoti,),(shirt_ikat,),(plainborder,),(plain,)]
    with X(4) as e: r=[f.result() for f in [e.submit(*j) for j in J]]
    g=lambda a:np.where(a<=.0031308,a*12.92,1.055*np.clip(a,1e-9,None)**(1/2.4)-.055); im=[cv2.resize((np.clip(g(o),0,1)*255).astype('u1')[...,::-1],(430,430),interpolation=cv2.INTER_AREA) for o in r]; cv2.imwrite(sys.argv[1],np.concatenate([np.concatenate(im[i:i+6],1) for i in range(0,18,6)],0),[1,90])
