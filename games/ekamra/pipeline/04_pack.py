"""Stage 4: props (poles, wires, lamps, stalls, parking, animals), markings, flyover profiles -> world.bin / world.json / ground maps."""
import sys,math,json,pickle,time,numpy as np,shapely,mapbox_earcut as earcut,io,gzip
from shapely.geometry import Point,LineString,Polygon,box
from shapely.ops import unary_union
from shapely.strtree import STRtree
from scipy import ndimage as ndi
from PIL import Image
GEO,OUT=sys.argv[1],sys.argv[2]; T0=time.time(); log=lambda *a:print(f'[{time.time()-T0:5.1f}s]',*a,flush=True)
S1=pickle.load(open(f'{GEO}/stage1.pkl','rb')); S=pickle.load(open(f'{GEO}/stage2.pkl','rb')); D=pickle.load(open(f'{GEO}/stage3.pkl','rb'))
E,NP,names,rails,BR,H,hx,hz=[S1[k] for k in('E','NP','names','rails','BR','H','hx','hz')]
WP,STR,bindu,roadU,MED,TP,comp,peak,ang,shr,ped,big,waterU,streamU,medU,railU,brU=[S[k] for k in('WP','STR','bindu','roadU','MED','TP','comp','peak','ang','shr','ped','big','waterU','streamU','medU','railU','brU')]
KEEP,FP,plaza,ring,TR,WL,veh=[D[k] for k in('KEEP','FP','plaza','ring','TR','WL','veh')]
X0,X1,Z0,Z1=-1000,1000,-1920,1840; W=box(X0,Z0,X1,Z1); RX0,RZ0,NX,NZ=-1100,-2020,2200,3960; CX0,CZ0,NCX,NCZ,CS=-1500,-2420,30,48,100
polys=lambda g:[p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon' and not p.is_empty]
rng=np.random.default_rng(23); u=np.array([math.cos(ang),math.sin(ang)]); v=np.array([-u[1],u[0]])
dR=(D['dR'].astype('f4')-128)/15.9; bd=ndi.distance_transform_edt(D['hb']<=0).astype('f4'); 
wm=np.zeros((NZ,NX),bool)
from rasterio.features import rasterize; from affine import Affine
AF=Affine(1,0,RX0,0,1,RZ0); wm=rasterize([Polygon(w['g'].exterior).buffer(1.2) for w in WP]+[streamU,railU.buffer(5),comp.buffer(1.5)]+[Point(t['x'],t['z']).buffer(t['r']+1.5) for t in TP],(NZ,NX),transform=AF)>0
def rv(a,x,z):
    i,j=int(x-RX0),int(z-RZ0); return a[j,i] if 0<=i<NX and 0<=j<NZ else 0
big_id=set(id(e) for e in S['big']); bigk=set((round(e['g'].coords[0][0],1),round(e['g'].coords[0][1],1),round(e['g'].length,1)) for e in S['big']); isbig=lambda e:(round(e['g'].coords[0][0],1),round(e['g'].coords[0][1],1),round(e['g'].length,1)) in bigk
TR=[(t[0],t[1],0,min(19.,max(7.5,t[3]*1.35)),t[4]) if t[2]==1 and t[3]>4.5 and rng.random()<.25 else t for t in TR]; log('palms',sum(t[2]==0 for t in TR),'of',len(TR))
for t in TP:   # points that fell inside the lake go to the nearest free bank
    if waterU.distance(Point(t['x'],t['z']))>2: continue
    best=None
    for r in np.arange(4,95,2.):
        for a in np.arange(0,6.28,2/r):
            x,z=t['x']+r*math.cos(a),t['z']+r*math.sin(a); R_=max(2.2,min(t['r'],3.2))
            if waterU.distance(Point(x,z))>R_+1.5 and rv(bd,x,z)>R_+.6 and rv(dR,x,z)>R_+.6 and all(o is t or math.hypot(o['x']-x,o['z']-z)>o['r']+R_+3 for o in TP): best=(x,z,R_); break
        if best: break
    if best: log('moved',t['n'],'to',round(best[0]),round(best[1])); t['x'],t['z'],t['r']=round(best[0],1),round(best[1],1),best[2]
isl=Polygon(bindu['g'].interiors[0]).centroid; TP.append(dict(n='Jala Mandira',x=round(isl.x,1),z=round(isl.y,1),t='island',h=7.5,r=9))
TY={n:i for i,n in enumerate('pole light1 light2 xfmr bin tea dahi fruit paan cowsit cow dog goat chairs bench pump tulsi barricade flower coco p_auto p_scoot p_bike p_car p_truck p_bus rick cycle hoarding sign signal busstop sand bricks p_erick lamp trash sacks pots shrine gate cart gupchup lunchcart umb tent hall'.split())}
PR=[];occ={}
def free(x,z,r):
    for i in range(int((x-r)//4),int((x+r)//4)+1):
        for j in range(int((z-r)//4),int((z+r)//4)+1):
            for a,b,c in occ.get((i,j),()):
                if (a-x)**2+(b-z)**2<(r+c)**2: return False
    return True
def put(t,x,z,rot,r,var=0,ex=0,chk=True):
    if chk and (not free(x,z,r) or rv(wm,x,z) or not(X0-60<x<X1+60 and Z0-60<z<Z1+60)): return False
    if chk and (t[:2]=='p_' or t in('cycle','rick','chairs','bench','sand','bricks','sacks','hoarding')) and rv(dR,x,z)<-1.35: return False   # nothing parked out in the carriageway
    occ.setdefault((int(x//4),int(z//4)),[]).append((x,z,r)); PR.append((TY[t],x,z,rot%(2*math.pi),int(var)&255,int(ex)&255)); return True
at=lambda g,s:(lambda p,a,b:(p.x,p.y,(b.x-a.x)/(a.distance(b) or 1),(b.y-a.y)/(a.distance(b) or 1)))(g.interpolate(s),g.interpolate(max(0,s-.5)),g.interpolate(min(g.length,s+.5)))
# tree trunks occupy space
for t in TR: occ.setdefault((int(t[0]//4),int(t[1]//4)),[]).append((t[0],t[1],.6))
# ---- special places
gate=None; ln=LineString([tuple(np.array(peak)+u*20),tuple(np.array(peak)+u*140)]); gi=ln.intersection(comp.exterior); gate=np.array((gi if gi.geom_type=='Point' else max(gi.geoms,key=lambda p:p.distance(Point(peak)))).coords[0]); log('singhadwara gate',gate.round(1))
ga=math.atan2(u[1],u[0])
for k in range(-4,5):
    if k in(-1,0,1): continue
    q=gate+u*3.2+v*k*4.6; put(['flower','coco','flower','tea'][abs(k)%4],q[0],q[1],-ga+math.pi/2,1.5,rng.integers(256))
[put('p_auto',-130.5+i*.25,1082+i*2.0,-.25,1.0,rng.integers(256)) for i in range(5)]
for i in range(6): q=gate+u*rng.uniform(7,20)+v*rng.uniform(-26,26); put('cowsit' if i%2 else 'cow',q[0],q[1],rng.uniform(0,6.28),1.4,rng.integers(256))
import fix
for x,z in fix.UMB: put('umb',x,z,rng.uniform(0,6.28),1.1,rng.integers(256),chk=False)
for q in fix.TENT: c=np.mean(q,0); a=np.array(q[1])-q[0]; b=np.array(q[3])-q[0]; put('tent',c[0],c[1],math.atan2(-a[1],a[0]),6,0,chk=False)
for x,z,l_,w_,h_ in fix.HALL: put('hall',x,z,-ga,1,round(l_*4),round(w_*4),chk=False)
def row(a,b,st,kind,pool):
    a,b=np.array(a,float),np.array(b,float); L=math.dist(a,b); d=(b-a)/L; an=math.atan2(-d[1],d[0])
    for i in range(int(L/st)+1):
        if rng.random()<.1: continue
        p=a+d*(i*st+rng.normal(0,.08)); put(pool[int(rng.integers(len(pool)))],p[0],p[1],an+(math.pi/2 if kind==1 else 0)+(math.pi if rng.random()<.35 else 0)+rng.normal(0,.03),st*.42,rng.integers(256))
for a,b,st,k in fix.CARS: row(a,b,st,min(k,1),['p_bike','p_scoot'] if k==2 else ['p_car','p_car','p_car','p_auto'] if k else ['p_car','p_car','p_auto'])
for a,b,st in fix.BUS: row(a,b,st,1,['p_bus'])
# ---- median + roadside lights, poles
for m in MED:
    mr=m.minimum_rotated_rectangle.exterior.coords; a=max([(math.dist(mr[i],mr[i+1]),i) for i in range(4)]); 
    if m.area<14: continue
dualE=[e for e in veh if isbig(e) and e['ow']]
for e in dualE:
    g=e['g']; s=9.
    while s<g.length-6:
        x,z,dx,dz=at(g,s); ok=False
        for sd in(1,-1):
            px,pz=x-dz*sd*(e['w']/2+.55),z+dx*sd*(e['w']/2+.55)
            if medU.distance(Point(px,pz))<.35: ok=put('light2',px,pz,math.atan2(-dz,dx),6,1,chk=True) or ok; break
        s+=27
poles=[]
for e in sorted(veh,key=lambda e:-e['g'].length):
    g=e['g']; L=g.length
    if L<12 or not g.intersects(W): continue
    b=isbig(e); s=rng.uniform(3,9); sd0=1 if rng.random()<.5 else -1; step=30 if b else 27
    while s<L-2:
        for sd in(sd0,-sd0):
            x,z,dx,dz=at(g,s); o=e['w']/2+(1.95 if b else .5); px,pz=x-dz*sd*o,z+dx*sd*o
            if rv(bd,px,pz)>.7 and rv(dR,px,pz)>.12 and not brU.buffer(1).contains(Point(px,pz)) and all((a-px)**2+(c-pz)**2>15**2 for a,c,*_ in poles[-400:]) and put('pole',px,pz,math.atan2(-dz,dx)+(math.pi if sd>0 else 0),.35,rng.integers(256),1 if (b or rng.random()<.62) else 0): poles.append((px,pz,b)); break
        s+=step
log('poles',len(poles))
PT=STRtree([Point(p[0],p[1]) for p in poles]); BT=STRtree([k['g'] for k in KEEP]); WR=[];seen=set();adj={}
for i,p in enumerate(poles):
    c=[(math.dist(p[:2],poles[j][:2]),j) for j in PT.query(Point(p[0],p[1]).buffer(44)) if j!=i]; c.sort()
    for d,j in c:
        if len(adj.get(i,[]))>=3 or len(adj.get(j,[]))>=3: continue
        if (min(i,j),max(i,j)) in seen: continue
        an=math.atan2(poles[j][1]-p[1],poles[j][0]-p[0])
        if any(abs((an-a+math.pi)%(2*math.pi)-math.pi)<.9 for a in adj.get(i,[])): continue
        l=LineString([p[:2],poles[j][:2]])
        if sum(KEEP[k]['g'].intersection(l).length for k in BT.query(l,predicate='intersects'))>2.5: continue
        seen.add((min(i,j),max(i,j))); adj.setdefault(i,[]).append(an); adj.setdefault(j,[]).append(an+math.pi); WR.append((p[0],p[1],7.6,poles[j][0],poles[j][1],7.6,4))
    nb=0
    for k in BT.query(Point(p[0],p[1]).buffer(17)):
        if nb>=3: break
        g=KEEP[k]['g']; q=g.exterior.interpolate(g.exterior.project(Point(p[0],p[1])))
        if 2<q.distance(Point(p[0],p[1]))<17: WR.append((p[0],p[1],7.0,q.x,q.y,min(KEEP[k]['h']-.3,rng.uniform(3,5.6)),1)); nb+=1
    if rng.random()<.12:   # a transformer needs all three legs off the road and clear of walls
        fit=lambda r:min(min(rv(dR,p[0]+c*1.4*math.cos(r),p[1]-c*1.4*math.sin(r))-.25,rv(bd,p[0]+c*1.4*math.cos(r),p[1]-c*1.4*math.sin(r))-.6) for c in(-1,1)); r_=max((k*math.pi/8 for k in range(8)),key=fit)
        if fit(r_)>0: put('xfmr',p[0],p[1],r_,.1,0,chk=False)
log('wires',len(WR))
# ---- stalls, parking, clutter by road frontage
SH=[k for k in KEEP if k['ty'] in(2,4) and k['in']]; SP=STRtree([k['g'] for k in SH]) ; stall=['tea','paan','fruit','dahi','gupchup','coco','flower','fruit','tea','lunchcart']
nearT=lambda x,z:(x-gate[0])**2+(z-gate[1])**2<230**2 or bindu['g'].distance(Point(x,z))<45
for e in veh:
    g=e['g']; L=g.length; b=isbig(e)
    if L<9 or not g.intersects(W) or e['br']: continue
    olda=g.centroid.y>-420; s=rng.uniform(1,6)
    while s<L-1.5:
        x,z,dx,dz=at(g,s); sd=1 if rng.random()<.5 else -1; an=math.atan2(-dz,dx); r=rng.random(); shop=len(SP.query(Point(x-dz*sd*(e['w']/2+4),z+dx*sd*(e['w']/2+4)).buffer(4)))>0
        def pos(o): return x-dz*sd*o,z+dx*sd*o
        def okp(p,m=.6,rd=.1): return rv(bd,*p)>m and rv(dR,*p)>rd
        face=an+(0 if sd>0 else math.pi)   # +x along road; stall front faces road
        if b:
            if shop and r<.30:
                p=pos(e['w']/2+1.35); 
                if okp(p,.9,.6): put(stall[int(rng.integers(len(stall)))] if not nearT(*p) else ['flower','coco','tea','dahi','gupchup'][int(rng.integers(5))],*p,face,1.25,rng.integers(256))
            elif shop and r<.72:
                n=int(rng.integers(2,7)); k=['p_scoot','p_bike']
                for i in range(n):
                    if s+i*.85>L-2: break
                    x,z,dx,dz=at(g,s+i*.85); p=(x-dz*sd*(e['w']/2-.1),z+dx*sd*(e['w']/2-.1))
                    if rv(bd,*p)>.8: put(k[int(rng.random()<.55)],*p,an+math.pi/2*sd+rng.normal(0,.09),.36,rng.integers(256))
                s+=n*.85
            elif r<.80:
                p=pos(e['w']/2-1.0); put(['p_car','p_auto','p_car','p_truck','p_erick'][int(rng.choice(5,p=[.42,.3,.1,.08,.1]))],*p,an+(0 if sd>0 else math.pi),2.1,rng.integers(256))
            elif r<.88: p=pos(e['w']/2+1.5); okp(p) and put(['bin','bench','trash','sacks'][int(rng.integers(4))],*p,face,.7,rng.integers(256))
            s+=rng.uniform(7,15)
        else:
            o=e['w']/2+.35
            if r<.27: p=pos(e['w']/2-.35); rv(bd,*p)>.75 and e['w']>3 and put(['p_scoot','p_bike','cycle'][int(rng.choice(3,p=[.4,.42,.18]))],*p,an+(0 if sd>0 else math.pi)+rng.normal(0,.12),.75,rng.integers(256))
            elif r<.33 and e['w']>4: p=pos(e['w']/2-.8); rv(bd,*p)>1 and put(['p_car','p_auto','p_erick','rick'][int(rng.choice(4,p=[.35,.4,.13,.12]))],*p,an+(0 if sd>0 else math.pi),1.8,rng.integers(256))
            elif r<.40: p=pos(o+.4); okp(p,.5) and put('trash',*p,rng.uniform(0,6),.6,rng.integers(256))
            elif r<.46: p=pos(o+.6); okp(p,.6) and put(['sand','bricks','pots','sacks'][int(rng.integers(4))],*p,face,.9,rng.integers(256))
            elif r<.475 and olda: p=pos(o+.8); okp(p,.8) and put('pump',*p,face,.6,rng.integers(256))
            elif r<.50 and olda: p=pos(o+.8); okp(p,.8) and put('shrine',*p,face,.8,rng.integers(256))
            elif r<.545: p=pos(rng.uniform(0,e['w']/2-.6)); put('dog',*p,rng.uniform(0,6.28),.5,rng.integers(256))
            elif r<.565 and olda: p=pos(rng.uniform(e['w']/2-1.2,e['w']/2)); put(['cowsit','cow','goat'][int(rng.integers(3))],*p,rng.uniform(0,6.28),1.2,rng.integers(256))
            elif r<.60 and shop: p=pos(o+.7); okp(p,.8) and put(stall[int(rng.integers(len(stall)))],*p,face,1.2,rng.integers(256))
            s+=rng.uniform(6,14)
for k in KEEP:   # tulsi chaura in Old Town front yards
    if k['ty'] in(0,1) and k['old'] and k['in'] and rng.random()<.16:
        cs=list(k['g'].exterior.coords); a_,b_=cs[k['front']],cs[k['front']+1]; l=math.dist(a_,b_); nx,nz=(b_[1]-a_[1])/l,-(b_[0]-a_[0])/l; x,z=(a_[0]+b_[0])/2+nx*1.9,(a_[1]+b_[1])/2+nz*1.9
        if rv(dR,x,z)>.7 and rv(bd,x,z)>.8: put('tulsi',x,z,0,.5,rng.integers(256))
# squares: signals/hoardings/barricades, world edge gates
def ll(la,lo):
    from pyproj import Transformer
    e_,n_=Transformer.from_crs(4326,32645,always_xy=True).transform(lo,la); return e_-378425,2239460-n_
SQ={'Rajmahal Square':(20.26179,85.83766),'Kalpana Square':(20.25815,85.8413),'Mausima Square':(20.25265,85.83634),'Ravi Talkies Square':(20.24475,85.84105),'Sishu Bhawan Square':(20.2553,85.83175),'Museum':(20.25628,85.84096),'Badu Chhak':(20.2401,85.8325)}
SQ={k:ll(*q) for k,q in SQ.items()}
for n,(x,z) in SQ.items():
    for i in range(10):
        a_=rng.uniform(0,6.28); r=rng.uniform(13,24); px,pz=x+r*math.cos(a_),z+r*math.sin(a_)
        if rv(bd,px,pz)>1.4 and rv(dR,px,pz)>.7: put('hoarding' if i%2 else 'signal',px,pz,math.atan2(pz-z,px-x)+math.pi/2,1,rng.integers(256))
EG=[]
for e in veh:
    g=e['g']
    for sg in ([g] if g.crosses(W.exterior) else []):
        p=sg.intersection(W.exterior); p=p if p.geom_type=='Point' else p.geoms[0]; s=g.project(p); x,z,dx,dz=at(g,max(0,min(g.length,s))); EG.append((round(x,1),round(z,1),round(math.atan2(-dz,dx),2),e['w']))
        for i in np.arange(-e['w']/2+1,e['w']/2,2.1): put('barricade',x-dz*i,z+dx*i,math.atan2(-dz,dx)+math.pi/2,.4,0,chk=False)
log('props',len(PR),{k:sum(1 for p in PR if p[0]==i) for k,i in TY.items() if any(p[0]==i for p in PR)})
# ---- road paint:  x0,z0,x1,z1,width(cm),type 0 solid 1 dashed 2 zebra 3 yellow 4 speed breaker
MK=[]; deg=S['deg']
def line(g,o,s0,s1,w,t,step=6.):
    n=max(1,int((s1-s0)/step)); P=[at(g,s0+(s1-s0)*i/n) for i in range(n+1)]; P=[(x-dz*o,z+dx*o) for x,z,dx,dz in P]
    for a,b in zip(P,P[1:]): MK.append((*a,*b,w,t))
for e in veh:
    g=e['g']; L=g.length
    if not g.intersects(W) or L<6 or (e['br'] and L>100): continue
    m0=6.5 if deg[e['a']]>2 else 0; m1=6.5 if deg[e['b']]>2 else 0
    if isbig(e) and L>m0+m1+4:
        w=e['w']
        if e['ow']:
            line(g,0,m0,L-m1,11,1); line(g,w/2-.35,m0,L-m1,11,0); line(g,-w/2+.35,m0,L-m1,11,3)
        else: line(g,0,m0,L-m1,12,1 if e['c']!='tertiary' or L<60 else 1); line(g,w/2-.3,m0,L-m1,10,0); line(g,-w/2+.3,m0,L-m1,10,0)
        if e['c'] in('primary','secondary'):
            for s,m in((m0,m0),(L-m1,m1)):
                if m: x,z,dx,dz=at(g,max(.5,min(L-.5,s-(1.6 if s==m0 else -1.6)))); MK.append((x-dz*(w/2-.3),z+dx*(w/2-.3),x+dz*(w/2-.3),z-dx*(w/2-.3),280,2))
    elif L>45 and rng.random()<.33 and e['w']>3.2: x,z,dx,dz=at(g,L*rng.uniform(.3,.7)); MK.append((x-dz*(e['w']/2-.05),z+dx*(e['w']/2-.05),x+dz*(e['w']/2-.05),z-dx*(e['w']/2-.05),70,4))
log('markings',len(MK))
# ---- flyover deck profiles (metres above local ground)
def hat(x,y):
    r=ndi.map_coordinates(H,[(np.atleast_1d(np.asarray(y,float))-hz[0])/4,(np.atleast_1d(np.asarray(x,float))-hx[0])/4],order=1,mode='nearest'); return float(r[0]) if np.ndim(x)==0 else r
JP=[e['g'] for e in veh if e['n']>=0 and names[e['n']].startswith('Jan Path')]; JPU=unary_union(JP); FL=[]
def back(g,mx):   # lengthen a one-way deck backwards along the same road so that the ramp is gentle
    for e in E:
        if e['ow']==1 and not e['br'] and Point(e['g'].coords[-1]).distance(Point(g.coords[0]))<.3 and e['c']=='primary':
            eg=e['g']; s0=max(0,eg.length-mx); from_=[eg.interpolate(s0).coords[0]]+[c for c in eg.coords if eg.project(Point(c))>s0+.5]; return LineString([q[:2] for q in from_]+[q[:2] for q in list(g.coords)[1:]])
    return g
for b in BR:
    g=b['g']; nme=b['n']
    if nme=='Raj Path': g=back(g,78)
    L=g.length
    if not g.intersects(box(X0+5,Z0+5,X1-5,Z1-5)) or L<100 or nme=='': continue
    if 'Lewis' in nme: continue
    cr=g.intersection(railU) if 'Rajmahal' not in nme else g.intersection(JPU); pts=[p for p in getattr(cr,'geoms',[cr]) if not p.is_empty]
    sc=[g.project(p.centroid) for p in pts]; s0,s1=(min(sc),max(sc)) if sc else (L*.45,L*.55); top=6.7 if 'Rajmahal' in nme else 7.4 if 'Mausima' in nme else 4.6
    pad=22 if 'Raj Path' not in nme else 9; up=max(12,s0-pad); dn=min(L-12,s1+pad); up=max(up,min(s0-5,60)) if 'Raj' in nme else up; n=int(L/4); prof=[]; sm=lambda t:(lambda t:t*t*(3-2*t))(max(0,min(1,t)))
    for i in range(n+1):
        s=L*i/n; p=g.interpolate(s); k=min(sm(s/up),sm((L-s)/(L-dn))); prof.append((round(p.x,2),round(p.y,2),round(float(hat(p.x,p.y)+top*k),2),round(float(hat(p.x,p.y)),2)))
    FL.append(dict(n=nme,w=round(b['w'],2),p=prof)); log('deck',nme,round(L),'rail/road crossing at',round(s0),round(s1),'max grade %',round(100*max(abs(prof[i+1][2]-prof[i][2])/4 for i in range(n)),1))
# ---- pack
buf=bytearray(); idx={}
def add(name,arr):
    while len(buf)%4: buf.append(0)
    idx[name]=[len(buf),int(arr.size),str(arr.dtype)]; buf.extend(arr.tobytes())
ci=lambda x,z:min(NCZ-1,max(0,int((z-CZ0)//CS)))*NCX+min(NCX-1,max(0,int((x-CX0)//CS))); NC=NCX*NCZ
def csr(items,key):
    o=np.argsort([key(i) for i in items],kind='stable') if items else []; it=[items[i] for i in o]; c=np.zeros(NC+1,'u4')
    for i in it: c[key(i)+1]+=1
    return it,np.cumsum(c).astype('u4')
q16=lambda a:np.round(np.clip(np.asarray(a,float),-2047,2047)*16).astype('i2')   # past 2048 m a corner would wrap round to the other side of the city
KEEP=[k for k in KEEP if max(map(abs,k['g'].bounds))<2040]; TR=[t for t in TR if max(abs(t[0]),abs(t[1]))<2040]; PR=[p for p in PR if max(abs(p[1]),abs(p[2]))<2040]
def eflags(c):   # per wall: open to the air? how far is the road?
    P=np.array(c+[c[0]]); a,b=P[:-1],P[1:]; d=b-a; l=np.maximum(np.hypot(*d.T),1e-6)[:,None]; n=np.c_[d[:,1],-d[:,0]]/l; m=(a+b)/2; out=[]
    for i in range(len(a)):
        q=[m[i]+n[i]*1.2]+([a[i]+d[i]*.2+n[i]*1.2,a[i]+d[i]*.8+n[i]*1.2] if l[i]>3 else []); op=np.mean([rv(D['hb'],*z)<=0 for z in q])>.6; rd=0
        for k,t in enumerate((1.,2.5,5.,9.)):
            if rv(dR,*(m[i]+n[i]*t))<.25: rd=4-k; break
        out.append((1 if op else 0)|(rd<<1 if op else 0))
    return out
bl,off=csr(KEEP,lambda k:ci(k['g'].centroid.x,k['g'].centroid.y)); bh=[];bv=[];bo=[0];be=[]
for k in bl:
    c=list(k['g'].exterior.coords)[:-1]; bh.append((len(c),k['ty'],min(255,round(k['h']*4)),min(k['front'],len(c)-1),k['seed']&255,k['seed']>>8,(1 if k['main'] else 0)|(2 if k['old'] else 0)|(4 if k['in'] else 0),k['shop'])); bv+=c; be+=eflags(c); bo.append(len(bv))
add('bEdge',np.array(be,'u1')); add('bOff',off); add('bHead',np.array(bh,'u1')); add('bVert',q16(bv)); add('bVo',np.array(bo,'u4'))
wl,off=csr(WL,lambda w:ci(*w[0].centroid.coords[0])); wo=[0];wv=[];wh=[]
for w in wl: c=list(w[0].coords); wv+=c; wo.append(len(wv)); wh.append((w[1],round(w[2]*100)|(1024 if w[3]&1 else 0)|(2048 if w[3]&2 else 0)))
add('wOff',off); add('wHead',np.array(wh,'u2')); add('wVert',q16(wv)); add('wVo',np.array(wo,'u4'))
tl,off=csr(TR,lambda t:ci(t[0],t[1])); add('tOff',off); add('tPos',q16([t[:2] for t in tl])); add('tAtt',np.array([(t[2],round(t[3]*10),t[4],0) for t in tl],'u1'))
pl,off=csr(PR,lambda p:ci(p[1],p[2])); add('pOff',off); add('pPos',q16([p[1:3] for p in pl])); add('pAtt',np.array([(p[0],round(p[3]/(2*math.pi)*256)&255,p[4],p[5]) for p in pl],'u1'))
wr,off=csr(WR,lambda w:ci((w[0]+w[3])/2,(w[1]+w[4])/2)); add('eOff',off); add('eSeg',q16([w[:6] for w in wr])); add('eN',np.array([w[6] for w in wr],'u1'))
mk,off=csr(MK,lambda m:ci((m[0]+m[2])/2,(m[1]+m[3])/2)); add('mOff',off); add('mSeg',q16([m[:4] for m in mk])); add('mAtt',np.array([m[4:] for m in mk],'u2'))
# raised paving / medians: triangles per chunk + kerb edges
G={}
def slab(poly,kind):
    x0,y0,x1,y1=poly.bounds; ex=shapely.boundary(poly)
    for i in range(int((x0-CX0)//25),int((x1-CX0)//25)+1):
        for j in range(int((y0-CZ0)//25),int((y1-CZ0)//25)+1):
            cell=box(CX0+i*25,CZ0+j*25,CX0+i*25+25,CZ0+j*25+25)
            for p in polys(poly.intersection(cell)):
                if p.area<.05: continue
                rings=[np.array(p.exterior.coords)[:-1]]+[np.array(r.coords)[:-1] for r in p.interiors]; V=np.concatenate(rings); t=earcut.triangulate_float64(V,np.cumsum([len(r) for r in rings]).astype('u4')).reshape(-1,3)
                g=G.setdefault(ci(CX0+i*25+12,CZ0+j*25+12),dict(v=[],t=[],k=[])); b0=len(g['v']); g['v']+=[(a,b,kind) for a,b in V]
                a_,b_,c_=V[t[:,0]],V[t[:,1]],V[t[:,2]]; cr=(b_[:,0]-a_[:,0])*(c_[:,1]-a_[:,1])-(b_[:,1]-a_[:,1])*(c_[:,0]-a_[:,0]); t=np.where((cr>0)[:,None],t[:,[0,2,1]],t); g['t']+=[tuple(b0+q) for q in t]
                cg=shapely.geometry.polygon.orient(p,1.0)
                for r in [cg.exterior]+list(cg.interiors):
                    cc=list(r.coords)
                    for a,b in zip(cc,cc[1:]):
                        if ex.distance(Point((a[0]+b[0])/2,(a[1]+b[1])/2))<.02 and math.dist(a,b)>.05: g['k'].append((*a,*b,kind))
for p in FP: slab(p,0)
for p in MED: slab(p,1)
for p in polys(plaza): slab(p,2)
for q,k in((D['lot'],4),(D['lawn'],5),(D['walk'],6)):
    for p in polys(q): slab(p,k)
for p in polys(ring): slab(p,3)
gv=[];gt=[];gk=[];o1=[0];o2=[0];o3=[0]
for c in range(NC):
    g=G.get(c)
    if g: gv+=g['v'];gt+=g['t'];gk+=g['k']
    o1.append(len(gv));o2.append(len(gt));o3.append(len(gk))
add('gVo',np.array(o1,'u4'));add('gTo',np.array(o2,'u4'));add('gKo',np.array(o3,'u4')); gv=np.array(gv); gk=np.array(gk); add('gV',q16(gv[:,:2]));add('gVk',gv[:,2].astype('u1'));add('gT',np.array(gt,'u2'));add('gK',q16(gk[:,:4]));add('gKk',gk[:,4].astype('u1'))
# terrain: rail cutting near Raj Path bridge, lowered beds under water
hg=H.copy(); XX,ZZ=np.meshgrid(hx,hz); from shapely import points,distance
def lower(geom,dep,ed,sel=None):
    x0,y0,x1,y1=geom.bounds; m=(XX>x0-12)&(XX<x1+12)&(ZZ>y0-12)&(ZZ<y1+12); d=distance(points(XX[m],ZZ[m]),geom); return m,np.clip(1-d/ed,0,1)*dep
lev=[]
for w in WP:
    g=Polygon(w['g'].exterior); b=shapely.boundary(g); q=[b.interpolate(t,normalized=True) for t in np.linspace(0,1,40)]; hb=hat([p.x for p in q],[p.y for p in q]); lv=float(np.percentile(hb,12))-(2.0 if w is bindu or 'Bindu' in (w['n'] or '') else 1.5); lev.append(round(lv,2))
    m,k=lower(g,1,3.2); isl=[Polygon(r) for r in w['g'].interiors]; hv=hg[m]; t=hv*(1-k)+(lv-1.6)*k; hg[m]=np.minimum(hv,t)
    for i_ in isl: mm,kk=lower(i_,1,2.0); hg[mm]=np.where(kk>0,np.maximum(hg[mm],(lv+.9)*kk+hg[mm]*(1-kk)),hg[mm])
for s in STR:
    if s['c']=='canal' or True:
        for l in getattr(s['g'],'geoms',[s['g']]): m,k=lower(l.buffer(1.5),1.7 if s['c']=='canal' else 1.2,5); hg[m]-=k
rob=[f for f in FL if f['n']=='Raj Path']
if rob:
    c=np.array([f['p'][len(f['p'])//2][:2] for f in rob]).mean(0); m,k=lower(unary_union(rails).buffer(4.5),2.0,9); f=np.clip(1.6-np.hypot(XX[m]-c[0],ZZ[m]-c[1])/130,0,1); hg[m]-=k*f
rd=S['roadU']; 
add('hgt',np.round(hg*50).astype('i2').ravel())
json_=dict(b=[X0,Z0,X1,Z1],ras=[RX0,RZ0,NX,NZ],chunk=[CX0,CZ0,NCX,NCZ,CS],hgt=[float(hx[0]),float(hz[0]),4,H.shape[1],H.shape[0]],types=list(TY),idx=idx,names=names,
 nodes=[[round(a,1),round(b,1)] for a,b in NP],water=[dict(n=w['n'],l=l,p=[[round(a,1),round(b,1)] for a,b in w['g'].exterior.coords[:-1]],h=[[[round(a,1),round(b,1)] for a,b in r.coords[:-1]] for r in w['g'].interiors]) for w,l in zip(WP,lev)],
 streams=[dict(c=s['c'],p=[[round(a,1),round(b,1)] for a,b in l.coords]) for s in STR for l in getattr(s['g'],'geoms',[s['g']])],rails=[[[round(a,1),round(b,1)] for a,b in r.simplify(.15).coords] for r in rails],decks=FL,
 temples=TP,ling=dict(peak=[round(float(q),1) for q in peak],ang=round(ang,4),comp=[[round(a,1),round(b,1)] for a,b in comp.exterior.coords[:-1]],gate=[round(float(q),1) for q in gate],shr=[[round(a,1),round(b,1),round(c)] for a,b,c in shr]),
 plaza=[[round(a,1),round(b,1)] for a,b in max(polys(plaza),key=lambda p:p.area).exterior.coords[:-1]],hall=fix.HALL,gard=fix.GARD,sq={k:[round(q) for q in p] for k,p in SQ.items()},exits=EG)
cl=['primary','trunk','secondary','tertiary','unclassified','residential','living_street','service','unknown','pedestrian','footway','path','steps','cycleway','track']; cc={id(e):e.get('conc',0) for e in veh}; vk={(e['a'],e['b'],round(e['g'].length,1)):e.get('conc',0) for e in veh}; ED=[]
for e in E:
    dk=-1
    for i,f in enumerate(FL):
        fl=LineString([p[:2] for p in f['p']])
        if fl.distance(e['g'].interpolate(.5,normalized=True))<.6 and (fl.distance(e['g'].interpolate(.1,normalized=True))<.6 or fl.distance(e['g'].interpolate(.9,normalized=True))<.6): dk=i
    ED.append([e['a'],e['b'],round(e['w'],1),cl.index(e['c']),e['ow'],e['n'],vk.get((e['a'],e['b'],round(e['g'].length,1)),0),dk]+[round(q,1) for c in e['g'].coords[1:-1] for q in c[:2]])
NN=json_['nodes']
def deckh(x,z):
    r=0
    for f in FL:
        a=np.array(f['p']); d=np.hypot(a[:,0]-x,a[:,1]-z); k=int(d.argmin())
        if d[k]<4: r=max(r,a[k,2]-a[k,3])
    return r
cut=0
for q in ED:
    if q[7]>=0: continue
    for k in(0,1):
        if deckh(*NN[q[k]])>1.0: NN.append(list(NN[q[k]])); q[k]=len(NN)-1; cut+=1
log('side streets detached from ramps',cut)
json_['edges']=ED; json.dump(json_,open(f'{OUT}/world.json','w'),separators=(',',':'),ensure_ascii=False); open(f'{OUT}/world.bin','wb').write(buf)
def sv(a,n,q=92): Image.fromarray(np.uint8(a)).save(f'{OUT}/{n}.webp',quality=q,method=6)
D['cov'] is not None and sv(np.clip(np.concatenate([a.reshape(NZ//2,2,NX//2,2).mean((1,3)) for a in D['cov']])*255,0,255),'g_cov',82);sv(D['dR'],'g_road',95);sv(D['dP'],'g_pave',93);sv(D['ao0'],'g_ao',88);sv(D['typ'],'g_type',80);sv(np.clip(D['hs']*4,0,255),'g_hs',95);sv(ndi.zoom(D['veg'],.5,order=1),'g_veg',80);sv(ndi.zoom(D['ao6'],.5,order=1),'g_ao6',85)
import os; log('files',{f:os.path.getsize(f'{OUT}/{f}')//1024 for f in sorted(os.listdir(OUT))},'bin gz',len(gzip.compress(bytes(buf)))//1024)
