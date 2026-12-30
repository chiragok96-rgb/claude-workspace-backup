"""Kalinga temple stone: carved wall niches, tower bands, friezes, ashlar, doors -> temple.bin (1024², albedo+AO, alpha = relief height)
usage: 11_temple_tex.py <reliefDir> <texSrcDir> <assetsDir> [preview.jpg]"""
import numpy as np,cv2,sys,json,os; sys.path.insert(0,os.path.dirname(__file__)); from texlib import *
from concurrent.futures import ThreadPoolExecutor
RD,TS,OUT=sys.argv[1:4]; rng=np.random.default_rng(11); N=1024
def cv(w,h,v=0.): return np.full((h,w),v,'f4')
def smax(a,b,k=.02): d=np.clip(.5+.5*(a-b)/k,0,1); return b*(1-d)+a*d+k*d*(1-d)
def infl(m,r,z,z0=0.):                       # mask -> rounded relief
    d=cv2.distanceTransform((m>127).astype('u1'),cv2.DIST_L2,5); t=np.clip(d/r,0,1); return np.where(d>0,z0+z*np.sqrt(np.clip(1-(1-t)**2,0,1)),-1.)
def put(H,K,x,y):                            # max-composite a stamp
    h,w=K.shape; x0,y0=max(0,x),max(0,y); x1,y1=min(H.shape[1],x+w),min(H.shape[0],y+h)
    if x1>x0 and y1>y0: H[y0:y1,x0:x1]=np.maximum(H[y0:y1,x0:x1],K[y0-y:y1-y,x0-x:x1-x])
def slab(H,x0,y0,x1,y1,z,b=3.):              # raised block, bevelled
    x0,y0,x1,y1=[int(round(v)) for v in (x0,y0,x1,y1)]; w,h=x1-x0,y1-y0
    if w<1 or h<1: return
    X=np.minimum(np.arange(w)+.5,w-np.arange(w)-.5); Y=np.minimum(np.arange(h)+.5,h-np.arange(h)-.5); t=np.clip(np.minimum(X[None],Y[:,None])/b,0,1); put(H,(z-(1-t)**2*.10).astype('f4'),x0,y0)
def rollh(H,x0,y0,x1,y1,z,d=.12,end=4):      # horizontal half-round
    x0,y0,x1,y1=[int(round(v)) for v in (x0,y0,x1,y1)]; w,h=x1-x0,y1-y0
    if w<1 or h<1: return
    t=(np.arange(h)+.5)/h*2-1; X=np.minimum(np.arange(w)+.5,w-np.arange(w)-.5); e=np.clip(X/end,0,1); put(H,(z-d*(1-np.sqrt(1-t*t)))[:,None]-(1-e)[None]**2*.1,x0,y0)
def dome(H,cx,cy,rx,ry,z,d): 
    x0,x1,y0,y1=int(cx-rx),int(cx+rx)+1,int(cy-ry),int(cy+ry)+1; Y,X=np.mgrid[y0:y1,x0:x1].astype('f4'); q=((X-cx)/rx)**2+((Y-cy)/ry)**2; put(H,np.where(q<1,z-d*(1-np.sqrt(np.clip(1-q,0,1))),-1.).astype('f4'),x0,y0)
def amla(H,cx,cy,rx,ry,z,n=11):              # ribbed cushion disc seen from the side
    x0,x1,y0,y1=int(cx-rx),int(cx+rx)+1,int(cy-ry),int(cy+ry)+1; Y,X=np.mgrid[y0:y1,x0:x1].astype('f4'); u=(X-cx)/rx; v=(Y-cy)/ry; q=np.abs(u)**2.6+np.abs(v)**2.2; a=np.arcsin(np.clip(u,-1,1)); put(H,np.where(q<1,z-.10*(1-np.sqrt(np.clip(1-q,0,1)))-.055*(1-np.abs(np.cos(a*n))),-1.).astype('f4'),x0,y0)
def poly(shape,P): m=np.zeros(shape,'u1'); cv2.fillPoly(m,[np.round(np.array(P)*16).astype('i4')],255,cv2.LINE_AA,4); return m
def line(shape,P,t): m=np.zeros(shape,'u1'); cv2.polylines(m,[np.round(np.array(P)*16).astype('i4')],False,255,max(1,int(round(t))),cv2.LINE_AA,4); return m
# ---- figures
def caps(L,w,h,s,cx,by):                     # L: [ax,ay,az,bx,by,bz,ra,rb] in figure units (feet y=0, head y=1)
    Y,X=np.mgrid[0:h,0:w].astype('f4'); x=(X-cx)/s; y=(by-Y)/s; O=np.full((h,w),-1.,'f4')
    for ax,ay,az,bx,by_,bz,ra,rb in L:
        dx,dy=bx-ax,by_-ay; t=np.clip(((x-ax)*dx+(y-ay)*dy)/max(dx*dx+dy*dy,1e-9),0,1); r=ra+(rb-ra)*t; q=(x-ax-dx*t)**2+(y-ay-dy*t)**2; k=np.where(q<r*r,az+(bz-az)*t+np.sqrt(np.clip(r*r-q,0,None)),-1.); O=np.where(k>-1,np.where(O>-1,smax(O,k,.012),k),O)
    return O
def beads(P,n,r,z): return [[*p,z,*p,z,r,r] for p in [np.array(P[0])*(1-t)+np.array(P[1])*t+np.array([0,-4*t*(1-t)*(P[2] if len(P)>2 else 0)]) for t in np.linspace(0,1,n)]]
def lady(arm=0,m=1):
    L=[[-.045,.50,0,-.06,.27,.02,.060,.044],[-.06,.27,.02,-.03,.035,0,.044,.023],[-.03,.03,0,-.07,.012,.03,.024,.016],[.05,.50,0,.09,.285,.04,.060,.043],[.09,.285,.04,.02,.045,.03,.042,.022],[.02,.04,.03,.06,.012,.05,.024,.016],[-.055,.525,0,.055,.525,0,.068,.068],[.0,.56,.01,.025,.655,.01,.064,.053],[.025,.66,.01,.0,.765,0,.055,.076],[-.047,.735,.045,-.047,.735,.045,.043,.043],[.047,.742,.045,.047,.742,.045,.043,.043],[-.09,.80,0,.09,.805,0,.032,.032],[0,.81,0,-.012,.86,.01,.027,.025],[-.02,.885,.02,-.022,.925,.02,.040,.046],[.055,.925,-.01,.062,.945,-.01,.040,.036],[-.02,.965,.0,-.02,.985,.0,.036,.022]]
    L+={0:[[.105,.80,0,.19,.90,.02,.028,.023],[.19,.90,.02,.10,1.03,.03,.022,.016]],1:[[.105,.80,0,.18,.70,.02,.028,.022],[.18,.70,.02,.16,.84,.05,.021,.016],[.165,.89,.05,.165,.89,.05,.042,.042]],2:[[.105,.80,0,.21,.79,.02,.028,.023],[.21,.79,.02,.25,.92,.03,.021,.016]]}[arm]
    L+=[[-.105,.80,0,-.18,.68,.0,.028,.022],[-.18,.68,.0,-.105,.555,.05,.021,.016]] if arm<2 else [[-.105,.80,0,-.21,.79,.02,.028,.023],[-.21,.79,.02,-.25,.67,.03,.021,.016]]
    L+=beads([(-.12,.555),(.12,.55),.03],15,.0095,.068)+beads([(-.115,.535),(.115,.53),.045],15,.009,.07)+beads([(-.05,.80),(.05,.80),.05],9,.008,.05)+beads([(-.07,.445),(.07,.44),.03],9,.007,.06)
    return [[a*m,b,c,d*m,e,f,g,h] for a,b,c,d,e,f,g,h in L]
def chauka(m=1):                              # Odissi half-sitting square stance
    return [[a*m,b,c,d*m,e,f,g,h] for a,b,c,d,e,f,g,h in [[-.05,.42,0,-.20,.29,.05,.062,.046],[-.20,.29,.05,-.13,.04,0,.044,.024],[-.13,.03,0,-.20,.012,.02,.024,.016],[.05,.42,0,.20,.29,.05,.062,.046],[.20,.29,.05,.13,.04,0,.044,.024],[.13,.03,0,.20,.012,.02,.024,.016],[-.06,.45,0,.06,.45,0,.07,.07],[0,.49,.01,0,.59,.01,.060,.054],[0,.59,.01,0,.69,0,.056,.074],[-.045,.665,.04,-.045,.665,.04,.042,.042],[.045,.665,.04,.045,.665,.04,.042,.042],[-.09,.735,0,.09,.735,0,.032,.032],[0,.74,0,0,.79,.01,.027,.025],[.01,.82,.02,.012,.855,.02,.040,.046],[-.06,.86,-.01,-.065,.88,-.01,.036,.032],[.01,.90,0,.01,.925,0,.036,.02],[-.105,.735,0,-.23,.72,.02,.028,.023],[-.23,.72,.02,-.225,.88,.04,.021,.015],[.105,.735,0,.23,.72,.02,.028,.023],[.23,.72,.02,.09,.60,.06,.021,.015]]+beads([(-.12,.475),(.12,.475),.03],15,.0095,.07)+beads([(-.05,.735),(.05,.735),.05],9,.008,.05)]
def dikpala():
    return [[-.055,.47,0,-.065,.25,.02,.056,.042],[-.065,.25,.02,-.06,.035,0,.042,.024],[-.06,.03,0,-.10,.012,.02,.024,.016],[.055,.47,0,.075,.25,.02,.056,.042],[.075,.25,.02,.07,.035,0,.042,.024],[.07,.03,0,.11,.012,.02,.024,.016],[-.05,.49,0,.05,.49,0,.064,.064],[0,.52,.01,0,.62,.01,.062,.064],[0,.62,.01,0,.72,0,.066,.082],[-.10,.76,0,.10,.76,0,.036,.036],[0,.77,0,0,.81,.01,.029,.027],[0,.835,.02,0,.875,.02,.042,.046],[0,.90,0,0,.955,0,.046,.034],[0,.96,0,0,1.0,0,.030,.014],[-.12,.76,0,-.19,.65,.01,.030,.024],[-.19,.65,.01,-.14,.55,.05,.022,.017],[.12,.76,0,.19,.65,.01,.030,.024],[.19,.65,.01,.17,.50,.05,.022,.017],[-.12,.77,-.02,-.23,.74,-.01,.028,.022],[-.23,.74,-.01,-.22,.90,.01,.021,.016],[.12,.77,-.02,.23,.74,-.01,.028,.022],[.23,.74,-.01,.22,.90,.01,.021,.016],[-.22,.93,.01,-.22,.99,.01,.022,.022],[.22,.90,.01,.22,1.03,.01,.012,.026],[.17,.50,.05,.175,.12,.03,.016,.02],[-.20,.05,.0,-.27,.07,.0,.05,.05],[-.29,.12,.02,-.29,.12,.02,.035,.035]]+beads([(-.11,.52),(.11,.52),.02],15,.0095,.066)+beads([(-.07,.765),(.07,.765),.07],11,.009,.05)+beads([(-.07,.78),(.05,.56),-.03],12,.006,.066)
def vyala():                                  # rampant lion over a crouching elephant
    L=[[-.10,.36,0,.03,.60,.02,.085,.105],[.03,.60,.02,.06,.68,.02,.105,.10],[.10,.78,.03,.12,.79,.04,.095,.085],[.19,.775,.06,.21,.77,.06,.045,.036],[.08,.86,.05,.08,.86,.05,.03,.03],[-.11,.34,.03,-.19,.27,.06,.062,.045],[-.19,.27,.06,-.11,.17,.04,.042,.030],[-.05,.33,-.02,.04,.24,.0,.055,.042],[.04,.24,.0,.02,.17,.0,.040,.030],[.08,.60,.05,.21,.62,.07,.048,.036],[.21,.62,.07,.22,.51,.05,.034,.026],[.08,.66,-.02,.23,.71,.0,.044,.034],[.23,.71,.0,.27,.62,.0,.032,.024],[-.16,.33,0,-.25,.45,0,.020,.018],[-.25,.45,0,-.21,.62,0,.018,.018],[-.21,.62,0,-.28,.74,0,.018,.026],[-.10,.10,0,.12,.10,0,.095,.090],[.20,.13,.03,.21,.13,.03,.072,.068],[.27,.10,.05,.30,.02,.05,.030,.020],[-.13,.03,.02,-.13,.0,.02,.04,.04],[.10,.03,.02,.10,.0,.02,.04,.04]]
    for k in range(15):
        a=1.0+k*.33; L.append([.10+np.cos(a)*.10,.775+np.sin(a)*.105,.03,.10+np.cos(a)*.10,.775+np.sin(a)*.105,.03,.027,.027])
    return L
def stamp(L,h,z0,z,w=None,s=.90):             # figure -> height stamp
    w=w or int(h*.72); K=caps(L,w,h,h*s*.94,w/2,h*.985); m=K>-1; lo=-.03; return np.where(m,z0+z*np.clip((K-lo)/.17,0,1),-1.).astype('f4')
def relief(n,h,z0,z,lo=.0,hi=1.,crop=None,flip=False,bg=None):
    j=json.load(open(f'{RD}/{n}.json')); K=np.fromfile(f'{RD}/{n}.f32','f4').reshape(j['h'],j['w']); m=K>-1e8
    if crop: a,b,c,d=crop; K=K[int(b*j['h']):int(d*j['h']),int(a*j['w']):int(c*j['w'])]; m=m[int(b*j['h']):int(d*j['h']),int(a*j['w']):int(c*j['w'])]
    v=K[m]; l,u=np.percentile(v,(2,99.5)); T=np.clip((np.where(m,K,l)-l)/(u-l),0,1); T=np.clip((T-lo)/(hi-lo),0,1); w=max(2,int(K.shape[1]*h/K.shape[0])); T=cv2.resize(T.astype('f4'),(w,h),interpolation=cv2.INTER_AREA); M=cv2.resize(m.astype('f4'),(w,h),interpolation=cv2.INTER_AREA)
    if bg is not None: M=M*(T>bg)
    o=np.where(M>.5,z0+z*T,-1.).astype('f4'); return o[:,::-1].copy() if flip else o
# ---- ornament
def lotus(r,z,n=8,z0=0.):
    s=int(r*2+4); K=np.full((s,s),-1.,'f4'); Y,X=np.mgrid[0:s,0:s].astype('f4'); x=X-s/2; y=Y-s/2; R=np.hypot(x,y)/r; A=np.arctan2(y,x)
    for q,(a,b,ph) in enumerate([(.98,.50,0),(.62,.24,.5)]): pet=np.abs(np.cos((A+ph*np.pi/n)*n/2)); e=a*(.70+.30*pet**.6); K=np.maximum(K,np.where((R<e)&(R>b*.6),z0+z*(.42+.32*q)*np.clip((1-((R-(a+b)/2)/((a-b)/2+.12))**2),.15,1)*(.35+.65*pet**.7),-1.))
    return np.maximum(K,np.where(R<.24,z0+z*(.65+.35*np.sqrt(np.clip(1-(R/.24)**2,0,1))),-1.)).astype('f4')
def gavaksha(r,z,z0=0.,inner=None):           # chaitya-window medallion with flared feet and finial
    s=int(r*3.0); sh=(s,s); c=s/2; K=np.full(sh,-1.,'f4'); t=np.linspace(-.72*np.pi,.72*np.pi,40); P=np.c_[c+np.sin(t)*r*.80,c-np.cos(t)*r*.80]; K=np.maximum(K,infl(line(sh,P,r*.34),r*.17,z,z0)); P2=np.c_[c+np.sin(t)*r*1.02,c-np.cos(t)*r*1.02]; K=np.maximum(K,infl(line(sh,P2,r*.10),r*.05,z*.7,z0))
    for q in (-1,1): f=[(c+q*r*.62,c+r*.52),(c+q*r*1.42,c+r*.98),(c+q*r*1.30,c+r*.62),(c+q*r*.92,c+r*.36)]; K=np.maximum(K,infl(poly(sh,f),r*.14,z*.85,z0)); K=np.maximum(K,infl(line(sh,[(c+q*r*(1.30+.13*np.cos(a)),c+r*(.62+.13*np.sin(a))) for a in np.linspace(0,5.5,14)],r*.09),r*.045,z*.9,z0))
    K=np.maximum(K,infl(poly(sh,[(c-r*.24,c-r*.86),(c,c-r*1.42),(c+r*.24,c-r*.86)]),r*.12,z*.95,z0)); L=lotus(r*.52,z*.8,8,z0) if inner is None else inner; put(K,L,int(c-L.shape[1]/2),int(c-L.shape[0]/2)); return K
def vine(w,h,per,z,z0=0.,seed=0):              # running scroll, tiles in x
    m=np.zeros((h,w*3),'u1'); lf=np.zeros_like(m); r=np.random.default_rng(seed); n=round(w/per)
    for k in range(3*n):
        cx=(k+.5)*per; s=1 if k%2 else -1; cy=h/2; t=np.linspace(0,4.6*np.pi/2,40); R=h*.40*(1-t/(t[-1])*.86); P=np.c_[cx-per*.0+np.cos(np.pi+t*1.)*R*per/h*1.05,cy+s*np.sin(np.pi+t)*R]; m|=line(m.shape,P,h*.085)
        for a,b in ((.6,.9),(1.7,.75),(2.8,.85),(4.0,.6)): R0=h*.40*(1-a/t[-1]*.86); px,py=cx+np.cos(np.pi+a)*R0*per/h*1.05,cy+s*np.sin(np.pi+a)*R0; an=np.pi+a+.9; Q=[(px+np.cos(an*1+d)*l*h*b,py+s*np.sin(an+d)*l*h*b) for d,l in ((0,.0),(-.55,.13),(0,.23),(.55,.13))]; lf|=poly(m.shape,Q)
        L=lotus(h*.12,1.,6); 
    K=np.maximum(infl(m,h*.05,z,z0),infl(lf,h*.05,z*.8,z0))[:,w:2*w]; Lk=lotus(h*.13,z*1.05,6,z0)
    for k in range(n): put(K,Lk,int((k+.5)*per-Lk.shape[1]/2),int(h/2-Lk.shape[0]/2))
    return K.astype('f4')
def petals(w,h,n,z,z0=0.,up=True):
    X=(np.arange(w)+.5)/w*n; f=np.abs(X%1-.5)*2; Y=(np.arange(h)+.5)/h; Y=Y if up else 1-Y; e=np.clip(1-f**2.2,0,1)[None]; t=Y[:,None]; o=np.where(t<e*.96,z0+z*(.35+.65*np.sqrt(np.clip(1-f[None]**2,0,1)))*np.clip((e*.96-t)*7,0,1)**.5*(.55+.45*t),-1.); return o.astype('f4')
def beadrow(H,x0,x1,cy,r,z,d=.06):
    n=max(1,int((x1-x0)/(r*2.15))); 
    for k in range(n): dome(H,x0+(k+.5)*(x1-x0)/n,cy,r,r,z,d)
def mundi(H,cx,y0,w,h,z):                      # pidha mundi (small tiered shrine top), grows upwards from y0
    n=5; th=h*.60/n; y=y0
    for k in range(n): q=w*(1-k*.135); rollh(H,cx-q/2,y-th*.92,cx+q/2,y-th*.18,z-.012*k,.07); slab(H,cx-q*.44,y-th*.25,cx+q*.44,y,z-.13,2); y-=th
    slab(H,cx-w*.14,y-h*.05,cx+w*.14,y,z-.08,2); y-=h*.05; amla(H,cx,y-h*.075,w*.24,h*.085,z,9); y-=h*.15; dome(H,cx,y-h*.02,w*.12,h*.05,z-.02,.06); dome(H,cx,y-h*.075,w*.055,h*.05,z-.02,.05)
def niche(fig,kind=0):                         # 256x512 framed wall niche
    H=cv(256,512,.52); rollh(H,0,488,256,511,.80); slab(H,0,470,256,486,.70); rollh(H,0,452,256,469,.78); slab(H,4,438,252,450,.62)
    beadrow(H,6,250,478,5,.80); x0,x1,y0,y1=(48,208,128,438)
    for a in (8,216):
        slab(H,a,y0+14,a+32,y1,.72,4); put(H,infl(line((290,32),[(16+7*np.sin(t*1.0),8+t*8.7) for t in np.linspace(0,31,90)],5),2.6,.10,.70),a,y0+20)
        for yy in (y0+14,y0+100,y0+200,y1-18): rollh(H,a-4,yy,a+36,yy+13,.84); beadrow(H,a,a+32,yy+18,3.4,.80)
    H[y0:y1,x0:x1]=np.minimum(H[y0:y1,x0:x1],.20); X=np.arange(x1-x0); 
    for b in (0,1): slab(H,x0+b*7,y0+b*7,x0+6+b*7,y1,.50-b*.12,2); slab(H,x1-6-b*7,y0+b*7,x1-b*7,y1,.50-b*.12,2); slab(H,x0+b*7,y0+b*7,x1-b*7,y0+6+b*7,.50-b*.12,2)
    slab(H,x0+12,y1-26,x1-12,y1,.60,3); put(H,petals(x1-x0-24,18,9,.14,.52),x0+12,y1-24); h,w=fig.shape; put(H,fig,int(128-w/2),y1-24-h)
    slab(H,30,y0-8,226,y0+3,.80,3); mundi(H,128,y0-8,176 if kind==0 else 190,y0-10,.86); return np.clip(H,0,1)
def gandi():
    H=cv(N,N,.34); z=.62
    # 0: central spine with large medallions
    for k in range(4):
        y=k*256; inner=[None,relief('ganesha',60,.55,.35,.30,1.,(.12,.08,.95,.92),bg=.30),stamp(chauka(),64,.55,.35),None][k]
        for q in range(8): rollh(H,2,y+q*32+3,34,y+q*32+29,.70+.05*(q%2)); rollh(H,222,y+q*32+3,254,y+q*32+29,.70+.05*(q%2))
        for q in range(8): put(H,gavaksha(9,.12,.70),4,y+q*32+3); put(H,gavaksha(9,.12,.70),225,y+q*32+3)
        slab(H,40,y,216,y+256,.50,3); G=gavaksha(66,.42,.52,inner); put(H,G,128-G.shape[1]//2,y+138-G.shape[0]//2); rollh(H,38,y+2,218,y+18,.80); beadrow(H,42,214,y+25,5,.72); V=vine(172,30,43,.20,.52,k); put(H,V,42,y+222)
    # 1: ribbed courses with a small medallion on each, larger one at every storey
    vol=lambda H,x,yc,r,z:put(H,infl(line((int(r*2.6),int(r*2.6)),[(r*1.3+(r-t*r*.14)*np.cos(t*1.5),r*1.3+(r-t*r*.13)*np.sin(t*1.5)) for t in np.linspace(0,6,30)],3.4),1.7,.14,z),int(x-r*1.3),int(yc-r*1.3))
    for k in range(4):
        y=k*256; rollh(H,258,y+2,510,y+55,.84,.18); G=gavaksha(23,.22,.78); put(H,G,384-G.shape[1]//2,y+31-G.shape[0]//2); [vol(H,a,y+29,15,.78) for a in (292,476)]; slab(H,262,y+57,506,y+64,.55,2)
        for q in range(5):
            yy=y+66+q*38; rollh(H,258,yy+2,510,yy+24,.76,.14); slab(H,264,yy+25,504,yy+30,.55,2); beadrow(H,264,504,yy+33,2.6,.50); G=gavaksha(12.5,.20,.72); put(H,G,384-G.shape[1]//2,yy+13-G.shape[0]//2); [vol(H,a,yy+13,8,.70) for a in (286,482)]
            for a in (326,442): H[yy+2:yy+24,a-1:a+2]=.46
    # 2: corner band, ribbed corner disc every storey
    for k in range(4):
        y=k*256; amla(H,640,y+28,126,27,.98,17); slab(H,520,y+56,760,y+64,.55,2)
        for q in range(5): yy=y+66+q*38; rollh(H,514,yy+2,766,yy+24,.76,.14); slab(H,520,yy+25,760,yy+33,.54,2); G=gavaksha(11,.18,.72); [put(H,G,a-G.shape[1]//2,yy+13-G.shape[0]//2) for a in (577,640,703)]
    # 3: plain courses for small shrines
    for k in range(32):
        y=k*32; rollh(H,770,y+2,1022,y+22,.74,.13)
        for a in (833,959): H[y+2:y+22,a-1:a+2]-=.16
        if k%4==0: G=gavaksha(13,.20,.70); put(H,G,896-G.shape[1]//2,y+14-G.shape[0]//2)
    return np.clip(H,0,1)
def tilex(H,K,y,step,n,x0=0):
    for k in range(-1,n+1): put(H,K,int(round(x0+k*step)),y)
def frieze():
    H=cv(N,N,.40); r=lambda y,a,b,z,d=.12: rollh(H,-9,y+a,N+9,y+b,z,d)
    E=relief('eleph',78,.44,.44); y=0; H[y+18:y+110]=.36; tilex(H,E[:,::-1],y+27,128,8); D=stamp(chauka(),40,.55,.35); [put(H,D,int(k*128+52),y+4) for k in range(8)]; r(y,0,16,.84); r(y,108,127,.88); beadrow(H,0,N,y+21,4,.70)
    y=128; H[y+14:y+114]=.34; put(H,vine(N,96,128,.50,.36,3),0,y+16); r(y,0,13,.80); r(y,114,127,.84)
    y=256; H[y:y+128]=.44; put(H,petals(N,60,16,.40,.46),0,y+4); put(H,petals(N,50,16,.34,.42,False),0,y+76); beadrow(H,0,N,y+69,5,.84); r(y,64,75,.70)
    y=384; H[y+10:y+118]=.38
    for k in range(16): c=k*64+32; put(H,infl(poly((90,62),[(31,2),(59,45),(31,88),(3,45)]),7,.24,.44),c-31,y+19); put(H,lotus(17,.34,8,.50),c-18,y+46); dome(H,k*64,y+24,8,8,.68,.2); dome(H,k*64,y+104,8,8,.68,.2)
    r(y,0,11,.80); r(y,117,127,.84)
    y=512; r(y,0,20,.90); r(y,20,128,.80,.34)
    for k in range(8): G=gavaksha(36,.30,.70); put(H,G,int(k*128+64-G.shape[1]/2),y+76-G.shape[0]//2); L=lotus(12,.2,6,.74); put(H,L,k*128-13,y+62)
    put(H,put_wrap(L,H,y),0,0) if False else None
    y=640; H[y+14:y+114]=.34
    for k in range(16): S=stamp([lady(k//2%3,1 if k%2 else -1),chauka(1 if k%2 else -1),dikpala()][k%3],98,.42,.46,64,.84); put(H,S,k*64,y+16)
    r(y,0,13,.84); r(y,114,127,.86)
    y=768; M=cv2.resize(np.concatenate([relief('narasimha',100,.40,.50,crop=(.22,.18,.80,.86)),relief('makara',100,.40,.50,crop=(.42,.30,.86,.92))],1),(512,100)); H[y+14:y+114]=.40; put(H,M,0,y+14); put(H,M[:,::-1].copy(),512,y+14); r(y,0,13,.80); r(y,114,127,.84)
    y=896
    for a,b,z in ((0,30,.92),(32,42,.55),(44,66,.80),(68,80,.60),(82,104,.88),(106,127,.70)): r(y,a,b,z,.16)
    return np.clip(H,0,1)
def ashlar():
    H=cv(N,N,.70); y=0; r=np.random.default_rng(5); hs=[96,116,84,104,120,92,108,88,112,104]; Z=np.zeros((N,N),'f4')
    for h in hs:
        x=int(r.integers(-150,0)); x_=x
        while x<N+x_-1: w=int(r.integers(130,300)); w=N+x_-x if N+x_-x-w<110 else w; dz=r.normal()*.05; [slab(H,x+o+1,y+1,x+o+w-1,y+h-1,.78+dz,5) for o in (0,N)]; b=r.random(); [Z.__setitem__((slice(y,y+h),slice(max(0,x+o),max(0,x+o+w))),b) for o in (0,N)]; x+=w
        y+=h
    m=np.zeros((N,N),'u1')
    for k in range(0): p=np.array([r.random()*N,r.random()*N]); P=[p]; a=r.random()*6.28; [P.append(P[-1]+np.array([np.cos(a+r.normal()*.8),np.sin(a+r.normal()*.8)])*22) for _ in range(14)]; m|=line((N,N),P,2)
    H=np.where(m>127,H-.12,H); return np.clip(H,0,1),Z
def door():
    H=cv(N,N,.50); dark=np.zeros((N,N),'f4'); W=512
    for k,(a,z) in enumerate(((8,.72),(44,.86),(82,.66),(116,.78))):
        b=30 if k!=1 else 32
        for x in (a,W-a-b): slab(H,x,150+k*18,x+b,960,z,4); V=np.rot90(vine(768 if k%2 else 512,b-4,64 if k%2 else 42,.16,z-.02,k)); V=np.concatenate([V,V])[:960-154-k*18]; put(H,V.copy(),x+2,152+k*18)
        slab(H,a,150+k*18,W-a,150+k*18+16,z,4)
    for x in (30,430): put(H,stamp(dikpala(),150,.86,.14,84),x-14,806)
    dark[224:960,148:364]=1; H[224:960,148:364]=.0; slab(H,0,960,W,1023,.80,6); put(H,petals(300,26,14,.16,.74),106,978); G=lotus(26,.2,10,.80); put(H,G,256-27,982)
    slab(H,0,10,W,140,.62,4); 
    for k in range(9): x=18+k*53; slab(H,x,40,x+50,128,.72,3); H[48:122,x+7:x+43]=.44; put(H,stamp(dikpala(),72,.50,.34,46),x+2,50)
    rollh(H,-4,0,W+4,30,.92); rollh(H,0,130,W,150,.90); L=stamp(lady(2),58,.76,.24,60); put(H,L,226,150)
    # baluster window, lattice window
    slab(H,W+4,4,N-4,508,.60,5)
    for q in range(3): a=14+q*18; [slab(H,*r_,.84-q*.12,3) for r_ in ((W+a,a,W+a+14,512-a),(N-a-14,a,N-a,512-a),(W+a,a,N-a,a+14),(W+a,512-a-14,N-a,512-a))]
    x0,x1,y0,y1=W+70,N-70,70,442; H[y0:y1,x0:x1]=.0; dark[y0:y1,x0:x1]=1
    for k in range(5):
        c=x0+(k+.5)*(x1-x0)/5; S=stamp([lady(0),lady(1,-1),lady(2),lady(1),lady(0,-1)][k],int((y1-y0)*.80),.42,.44,74,.88); put(H,S,int(c-37),y1-14-S.shape[0]); slab(H,c-30,y1-14,c+30,y1,.74,3); mundi(H,c,y0+66,58,62,.80); q=S>-1; dark[y1-14-S.shape[0]:y1-14,int(c-37):int(c-37)+S.shape[1]][q]=0
    slab(H,W+4,516,N-4,1020,.62,5); [slab(H,*r_,.82,4) for r_ in ((W+18,530,W+46,1006),(N-46,530,N-18,1006),(W+18,530,N-18,558),(W+18,978,N-18,1006))]; x0,x1,y0,y1=W+50,N-50,562,974; g=np.zeros((N,N),'u1'); st=(x1-x0)/7
    for i in range(-8,16): 
        for s in (1,-1): cv2.line(g,(int(x0+i*st),y0),(int(x0+i*st+s*(y1-y0)),y1),255,15,cv2.LINE_AA)
    K=infl(g,7.5,.42,.36); H[y0:y1,x0:x1]=np.where(K[y0:y1,x0:x1]>0,K[y0:y1,x0:x1],0); dark[y0:y1,x0:x1]=K[y0:y1,x0:x1]<=0
    for i in range(8):
        for j in range(9): put(H,lotus(11,.14,6,.74),int(x0+i*st-12),int(y0+j*st-12)) if x0+i*st<x1-8 and y0+j*st<y1-8 else None
    return np.clip(H,0,1),dark
def wall():
    F=[relief('ganesha',268,.24,.60,.32,1.,(.10,.05,.97,.93),bg=.30),stamp(lady(0),282,.24,.62,150),relief('nataraja',250,.24,.58,crop=(0,0,1,.985)),stamp(vyala(),276,.24,.62,170),stamp(lady(1,-1),282,.24,.62,150),stamp(dikpala(),282,.24,.62,170),stamp(chauka(),262,.24,.62,160),stamp(lady(2,-1),282,.24,.62,160)]
    F[2]=F[2][:,max(0,(F[2].shape[1]-150)//2):][:,:150]; return np.concatenate([np.concatenate([niche(F[k+4*j],k%2) for k in range(4)],1) for j in range(2)],0)
def fb(seed,b=4,o=5):
    r=np.random.default_rng(seed); s=np.zeros((N,N),'f4'); a=1.
    for k in range(o): n=b*2**k; g=r.random((n,n)).astype('f4'); g=np.pad(g,2,mode='wrap'); u=cv2.resize(g,None,fx=N/n,fy=N/n,interpolation=cv2.INTER_CUBIC); p=int(2*N/n); s+=a*u[p:p+N,p:p+N]; a*=.55
    return (s-s.mean())/s.std()
T=lambda n:load(f'{TS}/{n}_diff.jpg',N)
base=grade(T('old_sandstone_02'),(.33,.285,.225),.7,1.,flat=.8)*.55+grade(T('sandstone_cracks'),(.33,.28,.22),.6,1.,flat=.8)*.45; hp=load(f'{TS}/sandstone_cracks_disp.png',N,'H')*.5+load(f'{TS}/old_sandstone_02_disp.png',N,'H')*.5
def finish(H,seed,dark=None,var=None,wear=1.):
    b=lambda a,s:cv2.GaussianBlur(a,(0,0),s,borderType=cv2.BORDER_REFLECT); n1,n2=fb(seed),fb(seed+9,16,4); H=H.astype('f4'); H=b(H,.8+.0*wear)*.75+b(H,2.2)*.25; H=H-np.clip(n2-1.1,0,1)*.05*wear+(hp-.5)*.055+n1*.006
    ao=np.ones_like(H); 
    for s,k in ((2.5,3.2),(7,2.6),(18,2.0),(44,1.2)): ao*=1/(1+k*np.clip(b(H,s)-H,0,None)*3.2)
    ed=np.clip(H-b(H,3),0,.2)*2.6; d=H-b(H,30); ao=np.clip(ao,.05,1); c=base*(.86+.10*n1)[...,None]; dirt=np.clip(.55-d*2.2+n2*.18,0,1)*np.clip(1.05-ao,0,1); c=c*(1-dirt[...,None]*.55)*np.array([1,1-.03,1-.07])**dirt[...,None]; li=np.clip(n2*.55+n1*.35-1.05,0,1)*np.clip(H*1.6-.6,0,1); c=c*(1-li[...,None]*.6)+np.array([.44,.44,.38])*li[...,None]*.6; c=c*(1+ed[...,None]*1.3)
    if var is not None: c=c*(.80+.40*var)[...,None]*np.stack([1+.06*(var-.5),np.ones_like(var),1-.08*(var-.5)],-1)
    c=c*(.18+.82*ao[...,None])
    if dark is not None: q=b(dark,1.2)[...,None]; c=c*(1-q)+np.array([.010,.008,.006])*q
    return np.clip(c,0,1).astype('f4'),np.clip(H*.92+.04,0,1).astype('f4')
with ThreadPoolExecutor(4) as ex: w_,g_,f_,a_,d_=[q.result() for q in [ex.submit(k) for k in (wall,gandi,frieze,ashlar,door)]]
L=[finish(w_,1),finish(g_,2),finish(f_,3),finish(a_[0],4,var=a_[1]),finish(d_[0],5,d_[1])]
if OUT!='x': print(pack(L,f'{OUT}/temple.bin',True))
if len(sys.argv)>4:
    o=[]
    for c,h in L: gx=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=3)*2.4; gy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3)*2.4; n=1/np.sqrt(1+gx*gx+gy*gy); l=np.clip((-gx*-.55+gy*.55*-1*-1+.62)*n*1.0,0,1) if False else np.clip((gx*.5+gy*.5*1.+.70)*n,0,1); o.append(srgb(np.clip(c*(.28+l[...,None]*2.6),0,1)))
    while len(o)<6: o.append(o[0]*0)
    cv2.imwrite(sys.argv[4],(np.concatenate([np.concatenate(o[:3],1),np.concatenate(o[3:],1)],0)[...,::-1]*255).astype('u1'),[1,90])
