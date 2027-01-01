"""Stage 3: ground rasters (road/paved distance fields, sky visibility, heights), trees, lane walls, poles+wires, stalls, parking."""
import sys,math,pickle,time,numpy as np,shapely
from shapely.geometry import Point,LineString,Polygon,box
from shapely.ops import unary_union
from shapely.strtree import STRtree
from scipy import ndimage as ndi
from rasterio.features import rasterize
from affine import Affine
from numba import njit,prange
from pyproj import Transformer
GEO=sys.argv[1]; T0=time.time(); log=lambda *a:print(f'[{time.time()-T0:5.1f}s]',*a,flush=True)
S1=pickle.load(open(f'{GEO}/stage1.pkl','rb')); S=pickle.load(open(f'{GEO}/stage2.pkl','rb'))
E,NP,names,rails,BR,H,hx,hz=[S1[k] for k in('E','NP','names','rails','BR','H','hx','hz')]
WP,STR,bindu,roadU,MED,KEEP,TP,comp,peak,ang,shr,veh,ped,big,waterU,streamU,medU,railU,brU,deg=[S[k] for k in('WP','STR','bindu','roadU','MED','KEEP','TP','comp','peak','ang','shr','veh','ped','big','waterU','streamU','medU','railU','brU','deg')]
X0,X1,Z0,Z1=-1000,1000,-1920,1840; W=box(X0,Z0,X1,Z1); RX0,RZ0,NX,NZ=-1100,-2020,2200,3960
polys=lambda g:[p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon' and not p.is_empty]
rng=np.random.default_rng(5); u=np.array([math.cos(ang),math.sin(ang)]); v=np.array([-u[1],u[0]]); CC=np.array(comp.centroid.coords[0])
def ras(items,res=1.,fill=0,dt='uint8',touch=False):
    items=[i for i in items if not (i[0] if isinstance(i,tuple) else i).is_empty]
    return rasterize(items,(int(NZ/res),int(NX/res)),transform=Affine(res,0,RX0,0,res,RZ0),fill=fill,dtype=dt,all_touched=touch) if items else np.full((int(NZ/res),int(NX/res)),fill,dt)
# ---- plazas: Lingaraj front (cleared by the Ekamra project), Bindu Sagara ring
sx=(np.array([0,0])); half=Polygon([tuple(CC+u*30+v*-120),tuple(CC+u*160+v*-120),tuple(CC+u*160+v*120),tuple(CC+u*30+v*120)])
plaza=polys(comp.buffer(46).intersection(half).difference(comp.buffer(.6)).difference(roadU.buffer(1.2)).difference(waterU.buffer(3))); plaza=max(plaza,key=lambda p:p.area)
KEEP=[k for k in KEEP if not (k['g'].centroid.within(plaza) and k['g'].area<140)]; gs=[k['g'] for k in KEEP]; BT=STRtree(gs)
plaza=max(polys(plaza.difference(unary_union([gs[i] for i in BT.query(plaza,predicate='intersects')] or [Polygon()]).buffer(.3))),key=lambda p:p.area)
import fix
walk=unary_union([LineString(l).buffer(w/2,cap_style=2) for l,w in fix.STRIP]).difference(roadU); lawn=fix.U(fix.LAWN).difference(walk.buffer(.2)).difference(roadU.buffer(.3)); lot=fix.U(fix.LOT).difference(roadU.buffer(-.1)).difference(walk); plaza=fix.U(fix.PAVE).difference(unary_union([walk,lawn,lot])).difference(roadU.buffer(.05)).difference(waterU.buffer(.5)); hard=unary_union([walk,lot,plaza]).buffer(.05)
KEEP=[k for k in KEEP if k['g'].intersection(hard).area<.25*k['g'].area or 'hh' in k]; gs=[k['g'] for k in KEEP]; BT=STRtree(gs)
ring=Polygon(bindu['g'].exterior).buffer(4.6).difference(Polygon(bindu['g'].exterior).buffer(.2)).difference(roadU); log('plaza',round(plaza.area),'ring',round(ring.area))
# ---- raised footpaths beside main roads
fp=unary_union([e['g'].buffer(e['w']/2+2.35,cap_style=2) for e in big if e['g'].intersects(W.buffer(60))]).difference(roadU.buffer(.02)).difference(medU.buffer(.2)).difference(brU).difference(waterU.buffer(.5)).difference(railU.buffer(5))
FP=[]
for p in polys(fp):
    bb=[gs[i] for i in BT.query(p,predicate='intersects')]
    q=p.difference(unary_union(bb).buffer(.08)) if bb else p
    FP+= [r.simplify(.12) for r in polys(q.buffer(-.55).buffer(.55,join_style=2)) if r.area>5]
log('footpaths',len(FP),round(sum(p.area for p in FP)))
# ---- rasters
r5=ras([roadU]+[b['g'].buffer(b['w']/2,cap_style=2) for b in BR if 'Lewis' in b['n']],.5); log('road raster')
def sdf(m):  # metres, +outside; 0.5 m grid -> 1 m
    d=np.where(m>0,-(ndi.distance_transform_edt(m>0).astype('f4')-.5),ndi.distance_transform_edt(m==0).astype('f4')-.5)*.5
    return d.reshape(NZ,2,NX,2).mean((1,3))
from concurrent.futures import ThreadPoolExecutor
p5=ras(FP+[plaza,walk,lawn,lot]+polys(ring)+[e['g'].buffer(e['w']/2+.3) for e in ped],.5)
with ThreadPoolExecutor(2) as ex: dR,dP=ex.map(sdf,(r5,p5))
enc=lambda d:np.uint8(np.clip(np.round(128+d*15.9),0,255)); log('sdf')
hb=np.zeros((NZ,NX),'f4')
hb=np.maximum(hb,ras([(k['g'],float(k['h']+ (0.9 if k['h']>4 else 0))) for k in KEEP],1,0,'float32'))
# compound + temples as approximate masses for shading/shadows
def disc(x,z,r,h): 
    j,i=np.ogrid[:NZ,:NX]; x0,x1=int(x-r-RX0-1),int(x+r-RX0+2); z0,z1=int(z-r-RZ0-1),int(z+r-RZ0+2); jj,ii=np.mgrid[z0:z1,x0:x1]; d=np.hypot(ii+RX0+.5-x,jj+RZ0+.5-z); hb[z0:z1,x0:x1]=np.maximum(hb[z0:z1,x0:x1],np.where(d<r,h*np.clip(1.25-d/r*.9,0,1),0))
disc(*peak,11.5,52)
for t in TP: disc(t['x'],t['z'],t['r']*.8,t['h'])
hall=lambda o,w,d,h:(Polygon([tuple(np.array(peak)+u*(o+sx*d/2)+v*sy*w/2) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]),h)
hb=np.maximum(hb,ras([hall(20,21,19,28.),hall(38,17,15,17.),hall(54,15,14,17.),(comp.exterior.buffer(1.1),6.)],1,0,'float32'))
# ---- trees from the 1 m canopy model
c=np.load(f'{GEO}/chm.npz'); C=c['a']; CT=c['T']; t3=Transformer.from_crs(32645,3857,always_xy=True)
jj,ii=np.mgrid[0:NZ:20,0:NX:20]; gx,gy=t3.transform(ii+RX0+.5+378425.,2239460.-(jj+RZ0+.5)); 
fx=ndi.zoom(gx,(1,1)); from scipy.interpolate import RegularGridInterpolator as RGI
q=np.stack(np.meshgrid(np.arange(NZ),np.arange(NX),indexing='ij'),-1).reshape(-1,2); ax=(np.arange(0,NZ,20),np.arange(0,NX,20))
px=RGI(ax,(gx-CT[2])/CT[0],bounds_error=False,fill_value=None)(q).reshape(NZ,NX); py=RGI(ax,(gy-CT[5])/CT[4],bounds_error=False,fill_value=None)(q).reshape(NZ,NX)
ch=ndi.map_coordinates(C.astype('f4'),[py,px],order=1,mode='constant'); log('canopy',ch.max())
bm=ndi.binary_dilation(hb>0,iterations=1); sm=ndi.gaussian_filter(ch,1.1); mx=ndi.maximum_filter(sm,size=7); pk=np.argwhere((sm==mx)&(sm>2.6))
wat=ras([Polygon(w['g'].exterior).buffer(.8) for w in WP]+[streamU])>0; block=bm|(dR<.9)|wat|(ras([railU.buffer(7),brU,hard.buffer(.4),comp])>0); 
fr=~block; edt,(iz,ix)=ndi.distance_transform_edt(block==0,return_indices=True) if False else ndi.distance_transform_edt(block,return_indices=True)
CV=fix.cover()
TR=[];occ=np.zeros((NZ,NX),bool)
for z,x in pk[np.argsort(-sm[pk[:,0],pk[:,1]])]:
    h=float(ch[max(0,z-1):z+2,max(0,x-1):x+2].max())
    if edt[z,x]>3.6: continue
    zz,xx=int(iz[z,x]),int(ix[z,x]); r=1 if h<6 else 2
    if occ[max(0,zz-r):zz+r+1,max(0,xx-r):xx+r+1].any(): continue
    occ[zz,xx]=1; X,Z=xx+RX0+.5+rng.uniform(-.3,.3),zz+RZ0+.5+rng.uniform(-.3,.3)
    ring_=ch[max(0,z-5):z+6,max(0,x-5):x+6]; dens=float((ring_>h*.5).mean()); near=waterU.distance(Point(X,Z))<28 if h>5 else False
    h=max(3.2,h*1.12+.6); r_=rng.random()
    if h>5.5 and dens<.5 and r_<(.55 if near else .34): sp=0        # coconut palm
    elif h<4.6: sp=5 if r_<.3 else 4                                  # banana / small tree
    elif h>12 and r_<.45: sp=2                                        # banyan / peepal
    elif r_<.12: sp=3                                                 # krushnachura (gulmohar)
    else: sp=1                                                        # neem / mango
    TR.append((X,Z,sp,min(h*(1.25 if sp==0 else 1),21),rng.integers(0,256)))
TR+=[(x,z,sp,h,int(rng.integers(0,256))) for x,z,h,sp in fix.CTREE]
if CV:   # tree crowns on the picture that the canopy model missed
    tp=ndi.gaussian_filter(CV['tree'].astype('f4'),1.6); gap=ndi.distance_transform_edt(~occ); mx2=(tp==ndi.maximum_filter(tp,size=7))&(tp>.5); add=0; cv_=CV['tree'].astype('f4')
    for z,x in np.argwhere((tp>.55)&(gap>4.2)&~block)[rng.permutation(int(((tp>.55)&(gap>4.2)&~block).sum()))]:
        if occ[max(0,z-4):z+5,max(0,x-4):x+5].any(): continue
        occ[z,x]=1; big_=float(cv_[max(0,z-3):z+4,max(0,x-3):x+4].mean()); h=float(rng.uniform(5.5,8.5)+3.5*(big_>.85)); q=rng.random(); TR.append((x+RX0+.5,z+RZ0+.5,0 if q<.13 else 2 if h>10.5 and q<.35 else 3 if q>.93 else 1,h,int(rng.integers(0,256)))); add+=1
    log('trees added from the picture',add)
    n0=len(TR); TR=[t for t in TR if comp.contains(Point(t[0],t[1])) or t[3]<4 or CV['tree'][int(t[1]-RZ0),int(t[0]-RX0)]>.12 or CV['bld'][int(t[1]-RZ0),int(t[0]-RX0)]>.5]; log('trees not on the picture',n0-len(TR))
GV=[Polygon(p) for p,*_ in fix.GROVE]; GU=unary_union(GV); TR=[t for t in TR if not GU.contains(Point(t[0],t[1])) or comp.contains(Point(t[0],t[1]))]; tpU=unary_union([Point(t['x'],t['z']).buffer(t['r']+1.6) for t in TP]); g_=fix.grove(lambda x,z:not block[int(z-RZ0),int(x-RX0)] and dR[int(z-RZ0),int(x-RX0)]>1.2 and not tpU.contains(Point(x,z))); TR+=[(x,z,sp,h,int(rng.integers(0,256))) for x,z,h,sp in g_]; log('trees placed by hand in groves',len(g_))
er=ras([Polygon(p) for p in fix.EARTH])>0; TR=[t for t in TR if not er[int(t[1]-RZ0),int(t[0]-RX0)] or GU.contains(Point(t[0],t[1]))]
if CV: CV['red']=np.where(er,1,CV['red']).astype('f4'); CV['grass']=np.where(er,0,CV['grass']).astype('f4'); CV['pave']=np.where(er,0,CV['pave']).astype('f4')
log('trees',len(TR),np.bincount([t[2] for t in TR]))
veg=np.clip(ndi.gaussian_filter((ch>1.2).astype('f4'),5)*1.35,0,1); hs=np.maximum(hb,np.where(ch>2.5,ch*.82,0)*(ras([Point(t[0],t[1]).buffer(1.3+t[3]*.2) for t in TR])>0))
@njit(parallel=True,fastmath=True)
def sky(h,eye,step):
    n,m=h.shape; o=np.ones((n,m),np.float32); D=np.array([1,2,3,4,6,8,11,15,20,28,38]); A=16
    for j in prange(n):
        for i in range(m):
            b=max(0.,0.)+eye
            if h[j,i]>eye+.5: b=h[j,i]
            s=0.
            for a in range(A):
                t=2*math.pi*(a+.5)/A; c_,s_=math.cos(t),math.sin(t); mt=0.
                for d in D:
                    y=int(j+s_*d+.5); x=int(i+c_*d+.5)
                    if y<0 or x<0 or y>=n or x>=m: break
                    q=(h[y,x]-b)/d
                    if q>mt: mt=q
                s+=1./(1.+mt*mt)
            o[j,i]=s/A
    return o
ao0=sky(hs,0.,1); ao6=sky(hs,6.,1); log('sky visibility',ao0.mean().round(3),ao6.mean().round(3))
ins=hb>0; ao0=np.where(ins,ndi.grey_erosion(ao0,3),ao0); ao0=ndi.gaussian_filter(ao0,.7); ao6=ndi.gaussian_filter(ao6,1)
# ---- road surface type: concrete lanes vs asphalt, stone paving near the temples
conc=[];LC=Point(peak)
for k,e in enumerate(veh):
    d=e['g'].distance(LC); e['conc']=1 if (e['c'] in('residential','living_street','unknown','service','pedestrian') and (d<330 or rng.random()<.5)) else 0
    if e['conc']: conc.append(e['g'].buffer(e['w']/2+.6))
typ=ndi.gaussian_filter(ras(conc).astype('f4'),1.2); old=np.fromfunction(lambda j,i:1/(1+np.exp(-((j+RZ0)+430)/60)),(NZ,NX)).astype('f4')
yy=np.random.default_rng(3).normal(size=(NZ//8+1,NX//8+1)); mac=ndi.gaussian_filter(yy,3); mac=(mac-mac.min())/(mac.max()-mac.min())
# ---- lane-side compound walls, only where there is a real yard behind: a wall closer than that to a house makes a pocket that traps riders
edT=STRtree([e['g'] for e in veh]); ew=np.array([e['w'] for e in veh]); fpU=STRtree(FP); WL=[]; medT=STRtree(MED); tpP=STRtree([Point(t['x'],t['z']).buffer(t['r']+3) for t in TP]); bigset=set(id(e) for e in big)
park=ras([plaza,comp.buffer(5)]+[Point(t['x'],t['z']).buffer(t['r']+4) for t in TP]); wp1=wat; hbB=hb>0
bdt=ndi.distance_transform_edt(~hbB).astype('f4')
def rv(a,x,z): 
    i,j=int(x-RX0),int(z-RZ0); return a[j,i] if 0<=i<NX and 0<=j<NZ else 0
for e in veh:
    g=e['g']; L=g.length
    if L<7 or not g.intersects(W): continue
    off=e['w']/2+(3.05 if id(e) in bigset else .75); n=int(L/1.5)
    for sd in(-1,1):
        run=[]
        for q in range(n+1):
            s_=min(L-.01,q*1.5); p=g.interpolate(s_); p2=g.interpolate(min(L,s_+.6)); p1=g.interpolate(max(0,s_-.6)); dx,dz=p2.x-p1.x,p2.y-p1.y; l=math.hypot(dx,dz) or 1; nx,nz=-dz/l*sd,dx/l*sd; x,z=p.x+nx*off,p.y+nz*off
            ok=W.contains(Point(x,z)) if q%8==0 else True
            d1=rv(dR,x,z); b=rv(bdt,x,z)
            ok=ok and d1>.35 and b>3.2 and not rv(wp1,x,z) and not rv(park,x,z)
            if ok:   # building behind within 16 m, on this side
                f=False
                for t_ in(2,4,6.5,9.5,13):
                    if rv(hbB,x+nx*t_,z+nz*t_): f=True;break
                    if rv(dR,x+nx*t_,z+nz*t_)<.2: break
                ok=f
            if ok: run.append((x,z))
            if (not ok or q==n) and run:
                if len(run)>=4: WL.append((LineString(run).simplify(.18),int(rng.integers(0,65536)),float(rng.uniform(1.25,2.0)),int(id(e) in bigset)))
                run=[]
WL=[w for w in WL if w[0].length>=11]   # a short piece standing alone on the grass looks like a mistake
WL=[w for w in WL if all(w[0].distance(LineString(p))>3 for p,_ in fix.WALLS)]+[(LineString(p),7,float(h),2) for p,h in fix.WALLS]
log('walls',len(WL),round(sum(w[0].length for w in WL)))
pickle.dump(dict(plaza=plaza,ring=ring,FP=FP,KEEP=KEEP,dR=enc(dR),dP=enc(dP),ao0=np.uint8(ao0*255),ao6=np.uint8(ao6*255),hb=hb,hs=hs,cov=(np.stack([CV['pave'],CV['grass'],CV['red']]).astype('f4') if CV else None),walk=walk,lawn=lawn,lot=lot,typ=np.uint8(typ*255),old=np.uint8(old*255),mac=np.uint8(ndi.zoom(mac,(NZ/mac.shape[0]/2,NX/mac.shape[1]/2),order=1)*255),veg=np.uint8(veg*255),TR=TR,WL=WL,veh=veh),open(f'{GEO}/stage3.pkl','wb')); log('saved')
