"""Stage 2: ground rasters, buildings, trees, walls, poles, water, landmarks -> pickles for packing."""
import sys,json,math,pickle,time,numpy as np,shapely,geopandas as gpd,pandas as pd
from shapely.geometry import Point,LineString,Polygon,box,MultiPolygon
from shapely.ops import unary_union,substring
from shapely.strtree import STRtree
from shapely.affinity import rotate,translate
from scipy import ndimage as ndi
from rasterio.features import rasterize
from affine import Affine
from pyproj import Transformer
sys.argv=sys.argv if len(sys.argv)>2 else ['',sys.argv[1],'']
import importlib.util
GEO=sys.argv[1]; T0=time.time()
def log(*a): print(f'[{time.time()-T0:5.1f}s]',*a,flush=True)
P=pickle.load(open(f'{GEO}/stage1.pkl','rb')); E,NP,names,rails,BR,H,hx,hz=[P[k] for k in('E','NP','names','rails','BR','H','hx','hz')]
OX,OY=378425.,2239460.; X0,X1,Z0,Z1=-1000,1000,-1920,1840; W=box(X0,Z0,X1,Z1); M=100
RX0,RX1,RZ0,RZ1=X0-M,X1+M,Z0-M,Z1+M
import pyarrow.parquet as pq; from shapely import wkb; from shapely.affinity import affine_transform
def load(t,cols=None):
    d=pq.read_table(f'{GEO}/{t}.parquet',columns=cols).to_pandas(); g=gpd.GeoSeries([wkb.loads(bytes(x)) for x in d.geometry],crs=4326); ok=g.bounds
    m=(ok.maxx>85.815)&(ok.minx<85.857)&(ok.maxy>20.226)&(ok.miny<20.274)&((ok.maxx-ok.minx)<1); d=d[m.values].reset_index(drop=True); g=g[m.values].reset_index(drop=True).to_crs(32645)
    d['geometry']=[affine_transform(x,[1,0,0,-1,-OX,OY]).buffer(0) if x.geom_type.endswith('Polygon') else affine_transform(x,[1,0,0,-1,-OX,OY]) for x in g]; return d
nm=lambda n:(n or {}).get('primary') if isinstance(n,dict) else None
rng=np.random.default_rng(11)
polys=lambda g:[p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon' and not p.is_empty]
# ---------------- water
wt=load('water'); wt['name']=[nm(q) or '' for q in wt.names]; WP=[];STR=[]
for _,r in wt.iterrows():
    g=r.geometry
    if g.geom_type.endswith('Polygon'):
        for p in polys(g):
            if p.area>120 and p.intersects(W.buffer(200)): WP.append(dict(g=p.simplify(.4),n=r['name'] or '',c=r['class']))
    elif g.geom_type.endswith('LineString') and g.intersects(W.buffer(100)): STR.append(dict(g=g.intersection(W.buffer(100)),c=r['class']))
import fix
WP+=[dict(g=Polygon(p),n='',c='pond') for p in fix.POND]
for p,(dx,dz) in fix.TANK:
    w=min(WP,key=lambda w:w['g'].centroid.distance(Point(p))); assert w['g'].centroid.distance(Point(p))<4,'TANK not found'; w['g']=shapely.affinity.translate(w['g'],dx,dz)
bindu=max([w for w in WP if 'Bindu' in w['n']],key=lambda w:w['g'].area); log('water',[(w['n'] or w['c'],round(w['g'].area)) for w in WP],'streams',len(STR),'bindu holes',len(bindu['g'].interiors))
waterU=unary_union([Polygon(w['g'].exterior) for w in WP])
streamU=unary_union([s['g'].buffer(5.5 if s['c']=='canal' else 2.6) for s in STR])
# ---------------- road polygons
flat=[e for e in E if not (e['br'] and any(k in names[e['n']] for k in('Flyover','Raj Path')) if e['n']>=0 else False)]
veh=[e for e in flat if e['c'] not in('footway','path','steps')]; ped=[e for e in flat if e['c'] in('footway','path','steps','pedestrian')]
big=[e for e in veh if e['c'] in('primary','secondary','tertiary')]
roadU=unary_union([e['g'].buffer(e['w']/2,quad_segs=6) for e in veh])
deg=np.zeros(len(NP),int)
for e in veh: deg[e['a']]+=1; deg[e['b']]+=1
J=unary_union([Point(NP[i]).buffer(9) for i in np.nonzero(deg>=3)[0]])
roadU=roadU.union(roadU.buffer(2.6).buffer(-2.6).intersection(J)).simplify(.08); log('road area m2',round(roadU.area))
bigU=unary_union([e['g'].buffer(e['w']/2,quad_segs=6) for e in big]); dual=unary_union([e['g'].buffer(e['w']/2+.02) for e in big if e['ow'] and e['g'].length>12])
MED=[p.buffer(-.18).simplify(.1) for p in polys(dual.buffer(2.9,cap_style=2).buffer(-2.95,cap_style=2).difference(roadU.buffer(.05)))]
MED=[q for p in MED for q in polys(p) if q.area>9 and q.intersects(W)]; medU=unary_union(MED); log('medians',len(MED),round(medU.area))
railU=unary_union(rails) if rails else Polygon(); railB=railU.buffer(6.5)
# ---------------- buildings
B=load('building'); B=B[[g.geom_type.endswith('Polygon') and g.intersects(W.buffer(420)) for g in B.geometry]].reset_index(drop=True); B['name']=[nm(q) or '' for q in B.names]
z=np.load(f'{GEO}/obh.npz'); hh,pp=z['a']; T=z['T']
def bh(poly):
    x0,y0,x1,y1=poly.bounds; c0=int((x0+OX-T[2])/T[0]);c1=int((x1+OX-T[2])/T[0])+1;r0=int((OY-y0-T[5])/T[4]);r1=int((OY-y1-T[5])/T[4])
    r0,r1=min(r0,r1),max(r0,r1)+1
    if r0<0 or c0<0 or r1>hh.shape[0] or c1>hh.shape[1]: return None
    m=rasterize([poly],(r1-r0,c1-c0),transform=Affine(.5,0,T[2]+c0*T[0]-OX,0,.5,OY-(T[5]+r0*T[4]))); a=hh[r0:r1,c0:c1][(m>0)&(pp[r0:r1,c0:c1]>.2)]
    return float(np.percentile(a,72)) if len(a)>6 else None
pl=pd.read_pickle(f'{GEO}/places.pkl')
bx0,by0=-245-130,1165-130; r0=int((OY-by0-T[5])/T[4]);c0=int((bx0+OX-T[2])/T[0]); s_=hh[r0:r0+520,c0:c0+520]*(pp[r0:r0+520,c0:c0+520]>.2); k=np.unravel_index(ndi.gaussian_filter(s_,4).argmax(),s_.shape); peak=(bx0+k[1]*.5,by0+k[0]*.5)
ling=max([g for g in B.geometry if g.distance(Point(peak))<6 and 300<g.area<2600],key=lambda g:g.area); mr=ling.minimum_rotated_rectangle; c=list(mr.exterior.coords); a,b=sorted([(math.dist(c[0],c[1]),c[0],c[1]),(math.dist(c[1],c[2]),c[1],c[2])],key=lambda t:-t[0]); ang=math.atan2(a[2][1]-a[1][1],a[2][0]-a[1][0]); ang=ang if math.cos(ang)>0 else ang+math.pi
log('vimana at',[round(float(v),1) for v in peak],'h',s_.max(),'hall',round(ling.area),'len',round(a[0],1),'wid',round(b[0],1),'axis deg',round(math.degrees(ang),1),'centre',[round(v,1) for v in ling.centroid.coords[0]])
u=np.array([math.cos(ang),math.sin(ang)]); v=np.array([-u[1],u[0]]); C=np.array(peak)+u*6; comp=Polygon([tuple(C+u*sx*78+v*sy*70) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))])
comp=max(polys(comp.difference(roadU.buffer(1.6))),key=lambda p:p.area).simplify(.5); mc=comp.minimum_rotated_rectangle
comp=max(polys(comp.buffer(-6,join_style=2).buffer(6,join_style=2).simplify(2.5)),key=lambda p:p.area); log('compound',round(comp.area),[tuple(round(q) for q in p) for p in comp.exterior.coords])
# temples
bad='Rest House|Stay|Bank|GBS|Temple City|Smart city|Stunning|Ekamrakshetra|Samity|Market|Prayer|Apollo|Matha|Math$|Hotel|Lodge|Heritage|Committee|Mandapa|Netra|Colony|Nagar|Shrutee|Rama Krishna|Ramakrishna|Seva|Precinct'
tm=pl[(pl.confidence>.45)&(pl.cat.isin(['hindu_place_of_worship','historic_site','religious_organization'])|pl.name.fillna('').str.contains('temple|mandir|deula',case=False))&~pl.name.fillna('').str.contains(bad,case=False)&pl.name.fillna('').str.contains('temple|mandir|deula|swar|ଜୟ|jagannath',case=False)]
TP=[]
known={'Mukteswar':('mukteswar',10.5),'Parasurameswara':('parasu',12.8),'Rajarani':('rajarani',17.7),'Vaital':('vaital',10.8),'Ananta':('ananta',18),'Brahma Temple, B':('rekha',14),'Uttareswara':('rekha',11),'Rameshwar':('rekha',14),'Chitrakarini':('rekha',13),'Yameshwar':('rekha',15),'Kedar Gouri':('kedar',15.2),'Siddheswara':('rekha',14.3),'Lakhmaneswara':('rekha',8),'Kotitirth':('rekha',9),'Tirthesvara':('rekha',7)}
for _,r in tm.sort_values('confidence',ascending=False).iterrows():
    p=Point(r.x,r.z)
    if comp.buffer(4).contains(p) or 'Lingaraj' in r['name']: continue
    if 'Rajarani' in r['name'] and r.x<500: continue
    if 'Vaital' in r['name'] and any('Vaital' in t['n'] for t in TP): continue
    fx_=next((v for k,v in fix.TEMPLES.items() if k in r['name']),0)
    if fx_ is None: continue
    if fx_: p=Point(fx_[0],fx_[1])
    if any(p.distance(Point(t['x'],t['z']))<16 for t in TP): continue
    ty,hgt='rekha',float(rng.uniform(6.5,10.5))
    for k,(a_,b_) in known.items():
        if k in r['name']: ty,hgt=a_,b_
    TP.append(dict(n=r['name'],x=float(p.x),z=float(p.y),t=ty,h=hgt)|({'a':fx_[2]} if fx_ and fx_[2] is not None else {})|({'fix':fx_[3] or 1} if fx_ else {}))
TP+=[dict(n=n,x=float(x),z=float(z),t=t,h=h,fix=r)|({} if a is None else {'a':a}) for n,x,z,t,h,r,a in fix.SHRINE]; log('temples',len(TP))
BL=list(B.geometry); bt=STRtree(BL); drop=set(); 
for t in TP:   # snap to footprint/clear road+water, remove the footprint it replaces
    p=Point(t['x'],t['z']); foot=t['h']*(.36 if t['t']!='vaital' else .5)+1.2; ob=roadU.buffer(foot+.4).union(waterU.buffer(foot))
    if 'fix' in t: foot=t['fix'] if t['fix']>1 else foot
    elif ob.contains(p) or ob.distance(p)==0:
        best=None
        for rr in np.arange(1.5,34,1.5):
            for aa in np.arange(0,2*math.pi,.4):
                q=Point(t['x']+rr*math.cos(aa),t['z']+rr*math.sin(aa))
                if not ob.contains(q): best=q; break
            if best: break
        if best: t['x'],t['z']=best.x,best.y; p=best
    for j in bt.query(p.buffer(foot+1)):
        if BL[j].distance(p)<foot+.6: drop.add(j)
    t['r']=foot
KEEP=[];shr=[];tU=[Point(t['x'],t['z']).buffer(t['r']+.8) for t in TP]
OB=[e['g'].buffer(e['w']/2+.35,quad_segs=4) for e in veh]+[p for p in polys(roadU.buffer(.35).intersection(J))]+[Polygon(w['g'].exterior).buffer(1.5) for w in WP]+[r.buffer(5.2) for r in rails]+[comp.buffer(3)]+MED+[b['g'].buffer(b['w']/2+1.2,cap_style=2) for b in BR if any(k in b['n'] for k in('Flyover','Raj Path'))]+tU+[s['g'].buffer(3.2 if s['c']=='canal' else 1.6) for s in STR]
OT=STRtree(OB); brU=unary_union([b['g'].buffer(b['w']/2+1.2,cap_style=2) for b in BR if any(k in b['n'] for k in('Flyover','Raj Path'))])
for j,g in enumerate(BL):
    if j in drop: continue
    inside=g.centroid.within(comp.buffer(1))
    if inside:
        if g.area<150: shr.append((g.centroid.x,g.centroid.y,g.area))
        continue
    gg=max(polys(g),key=lambda p:p.area) if polys(g) else None
    if gg is None or gg.area<7: continue
    gg=Polygon(gg.exterior)
    hit=OT.query(gg,predicate='intersects')
    if len(hit):
        q=polys(gg.difference(unary_union([OB[i] for i in hit])))
        if not q: continue
        gg=max(q,key=lambda p:p.area)
        if gg.area<9 or gg.area/gg.minimum_rotated_rectangle.area<.45: continue
    if gg is None: continue
    gg=Polygon(gg.exterior).simplify(.45); gg=shapely.geometry.polygon.orient(gg,1.0)
    if len(gg.exterior.coords)>25: gg=Polygon(gg.exterior).simplify(1.2)
    if not gg.is_valid or gg.area<8: continue
    KEEP.append(dict(g=gg,src=j,name=B.name[j],sub=B.subtype[j]))
# ---- buildings checked against the satellite picture: wrong ones go, missing ones come
CV=fix.cover(); clr=fix.U(fix.CLEAR); KEEP=[k for k in KEEP if not k['g'].centroid.within(clr)]; n0=len(KEEP)
hand=[Polygon(p) for p,*_ in fix.BLD]; KEEP=[k for k in KEEP if all(k['g'].intersection(h).area<.3*k['g'].area for h in hand)]
if CV:
    def frac(g,a):
        x0,y0,x1,y1=g.bounds; i0,j0,i1,j1=int(x0-RX0),int(y0-RZ0),int(x1-RX0)+2,int(y1-RZ0)+2
        if i0<0 or j0<0 or j1>a.shape[0] or i1>a.shape[1]: return None
        m=rasterize([g],(j1-j0,i1-i0),transform=Affine(1,0,RX0+i0,0,1,RZ0+j0),all_touched=True)>0; return float(a[j0:j1,i0:i1][m].astype('f4').mean())
    K2=[]; kz=fix.U(fix.KEEPZ)
    for k in KEEP:
        b=frac(k['g'],CV['bld'])
        if b is not None:
            t=frac(k['g'],CV['tree']); 
            if kz.contains(k['g'].centroid): K2.append(k); continue
            if b<.2 and Point(-130,1080).distance(k['g'].centroid)>330:   # dark roofs: ask the height data as well
                x0,y0,x1,y1=k['g'].bounds; c0=int((x0+OX-T[2])/T[0]);c1=int((x1+OX-T[2])/T[0])+1;r0,r1=sorted((int((OY-y0-T[5])/T[4]),int((OY-y1-T[5])/T[4])))
                if r0>=0 and c0>=0 and r1<pp.shape[0] and c1<pp.shape[1] and pp[r0:r1+1,c0:c1].mean()>.42 and hh[r0:r1+1,c0:c1].mean()>2.2 and frac(k['g'],CV['red'])<.45 and (t<.5 or k['g'].area<260): K2.append(k); continue
            if b<.2 and not (t>.55 and k['g'].area<130): continue
            if b<.1 and k['g'].area>110: continue
        K2.append(k)
    log('wrong buildings removed',len(KEEP)-len(K2)); KEEP=K2; ex=unary_union([k['g'].buffer(1.2,join_style=2) for k in KEEP]); have=rasterize([ex],(3960,2200),transform=Affine(1,0,RX0,0,1,RZ0))>0
    no=rasterize([roadU.buffer(1.2),clr]+OB,(3960,2200),transform=Affine(1,0,RX0,0,1,RZ0))>0
    mk=(CV['bld'].astype('f4')>.55)&~have&~no; mk=ndi.binary_opening(mk,iterations=1,structure=np.ones((3,3))); lb,nl=ndi.label(mk); from rasterio.features import shapes; add=0
    for shp,val in shapes(lb.astype('i4'),mask=mk,transform=Affine(1,0,RX0,0,1,RZ0)):
        g=shapely.geometry.shape(shp).buffer(.4).simplify(1.1)
        if g.area<26 or not W.buffer(60).contains(g): continue
        mr=g.minimum_rotated_rectangle; c=list(mr.exterior.coords); a,b=[np.array(c[1])-c[0],np.array(c[3])-c[0]]; la,lb_=np.hypot(*a),np.hypot(*b); o=np.array(c[0])
        na,nb=(max(1,round(la/9.5)),max(1,round(lb_/11))) if g.area>240 else (1,1)
        for i in range(na):
            for j in range(nb):
                q=Polygon([tuple(o+a*(i+p)/na+b*(j+r)/nb) for p,r in((0,0),(1,0),(1,1),(0,1))]).buffer(-.15,join_style=2); w_=q.intersection(g)
                if w_.area<.5*q.area: 
                    ps=polys(w_); 
                    if not ps: continue
                    q=max(ps,key=lambda p:p.area).minimum_rotated_rectangle
                if q.area<18: continue
                hit=OT.query(q,predicate='intersects')
                if len(hit):
                    ps=polys(q.difference(unary_union([OB[i_] for i_ in hit])))
                    if not ps: continue
                    q=max(ps,key=lambda p:p.area)
                    if q.area<18 or q.area/q.minimum_rotated_rectangle.area<.6: continue
                KEEP.append(dict(g=shapely.geometry.polygon.orient(Polygon(q.exterior).simplify(.3),1.0),src=-1,name='',sub=None)); add+=1
    log('missing buildings added',add)
for p,h,ty,n in fix.BLD: KEEP.append(dict(g=shapely.geometry.polygon.orient(Polygon(p),1.0),src=-1,name=n,sub=None,hh=h,hty=ty))
shr=[s for s in shr if min(math.hypot(s[0]-q[0],s[1]-q[1]) for q in fix.SHR)>7]+list(fix.SHR); shr=[s for s in shr if comp.buffer(-3).contains(Point(s[:2]))]
# remove overlaps
KEEP.sort(key=lambda k:-k['g'].area); gs=[k['g'] for k in KEEP]; t=STRtree(gs); dead=set()
for i,g in enumerate(gs):
    if i in dead: continue
    for j in t.query(g):
        if j>i and j not in dead and g.intersects(gs[j]):
            q=polys(gs[j].difference(g.buffer(.05,join_style=2)))
            if not q or max(p.area for p in q)<.5*gs[j].area: dead.add(j)
            else:
                q=max(q,key=lambda p:p.area); gs[j]=shapely.geometry.polygon.orient(Polygon(q.exterior).simplify(.2),1.0); KEEP[j]['g']=gs[j]
KEEP=[k for i,k in enumerate(KEEP) if i not in dead and k['g'].area>8 and k['g'].is_valid]; log('buildings kept',len(KEEP),'shrines in compound',len(shr))
mainT=STRtree([e['g'] for e in big]); mainW=[e['w'] for e in big]; allT=STRtree([e['g'] for e in veh]); allW=[e['w'] for e in veh]; allC=[e['c'] for e in veh]
LC=Point(peak); old=lambda p: p.y>-420 and p.x<560
shopcat=pl[pl.cat.str.contains('store|shop|restaurant|pharmacy|salon|bank|bakery|cafe|market|dealer|repair|food|atm|jewel|boutique|caterer|sweet',case=False)]; sT=STRtree([Point(x,y) for x,y in zip(shopcat.x,shopcat.z)]); scat=list(shopcat.cat)
def scode(c):
    for i,k in enumerate([('sweet','bakery','caterer'),('restaurant','food','cafe','bar'),('pharmacy','medical','clinic'),('cloth','boutique','fashion','shoe'),('mobile','electronic','appliance','computer'),('jewel',),('bank','atm','credit'),('salon','beauty'),('hardware','paint','building','auto','repair','motor'),('book','school','print')]):
        if any(q in c for q in k): return i+1
    return 0
for k in KEEP:
    g=k['g']; h=bh(g); ar=g.area; cen=g.centroid; k['in']=W.contains(cen)
    if h is None: h=float(rng.choice([3.4,3.6,6.6,6.8,9.8],p=[.3,.2,.25,.15,.1]))
    h=max(2.6,h); 
    if ar<22: h=min(h,3.4)
    h=min(h,2.2*math.sqrt(ar)+3); fl=max(1,round((h-.2)/3.15)); 
    i=allT.nearest(cen); cs=list(g.exterior.coords); best=(1e9,0,0)
    for e in range(len(cs)-1):
        a_,b_=cs[e],cs[e+1]; L=math.dist(a_,b_)
        if L<1.6: continue
        mx,my=(a_[0]+b_[0])/2,(a_[1]+b_[1])/2; nx,ny=(b_[1]-a_[1])/L,-(b_[0]-a_[0])/L
        for ii in set([i,mainT.nearest(cen)+100000]):
            ln=(mainT.geometries[ii-100000] if ii>=100000 else allT.geometries[ii]); q=ln.interpolate(ln.project(Point(mx,my))); dx,dy=q.x-mx,q.y-my; d=math.hypot(dx,dy) or 1e-6
            face=(dx*nx+dy*ny)/d; sc=d-(6 if ii>=100000 and d<16 else 0)-min(L,9)*.35+(1-face)*14
            if sc<best[0]: best=(sc,e,d,ii>=100000)
    k['front']=best[1]; k['fd']=best[2]; k['main']=bool(len(best)>3 and best[3]) and best[2]<17; k['h']=h; k['fl']=fl
    q=sT.query(cen.buffer(13)); k['shop']=scode(scat[q[0]]) if len(q) else 0; oldz=old(cen)
    dl=cen.distance(LC)
    if ar<24: ty=7 if best[2]<9 else 0
    elif ar>650 and fl<=3: ty=8
    elif k['main'] or (len(q) and best[2]<9): ty=4 if fl>=5 or ar>520 else 2
    elif fl>=4: ty=3
    elif oldz and fl==1 and dl<800 and rng.random()<.42: ty=0
    elif (not oldz) and fl<=2 and cen.x<120 and cen.y<-700 and ar<190: ty=5
    elif best[2]<6.5 and rng.random()<.13: ty=2
    else: ty=1
    if 'hh' in k: k['h'],ty=k['hh'],k['hty']; k['fl']=1
    k['ty']=ty; k['seed']=int(rng.integers(0,65536)); k['old']=int(oldz)
log('types',pd.Series([k['ty'] for k in KEEP]).value_counts().sort_index().to_dict(),'floors',pd.Series([k['fl'] for k in KEEP]).value_counts().sort_index().to_dict())
pickle.dump(dict(WP=WP,STR=STR,bindu=bindu,roadU=roadU,MED=MED,KEEP=KEEP,TP=TP,comp=comp,peak=peak,ang=ang,ling=ling,shr=shr,veh=veh,ped=ped,big=big,waterU=waterU,streamU=streamU,medU=medU,railU=railU,brU=brU,deg=deg),open(f'{GEO}/stage2.pkl','wb')); log('saved')
