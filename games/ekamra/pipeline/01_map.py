"""Real map of Old Town -> Rajmahal (Bhubaneswar) -> compact game data.
Sources: Overture Maps 2026-12 (OSM roads, Google/Microsoft/OSM footprints), Google Open Buildings 2.5D heights,
Meta/WRI 1 m canopy height, AWS terrain tiles.  Game frame: x=east, z=south, metres, origin UTM45N (378425,2239460)."""
import sys,json,math,numpy as np,geopandas as gpd,pyarrow.parquet as pq,shapely
from shapely import wkb
from shapely.geometry import Point,LineString,Polygon,box,MultiPolygon
from shapely.ops import unary_union,substring
from shapely.strtree import STRtree
from shapely.affinity import affine_transform
from pyproj import Transformer
from scipy import ndimage as ndi
from collections import defaultdict
import pickle
GEO=sys.argv[1]; OUT=sys.argv[2]
OX,OY=378425.,2239460.; X0,X1,Z0,Z1=-1000,1000,-1920,1840
tr=Transformer.from_crs(4326,32645,always_xy=True)
W=box(X0,Z0,X1,Z1); WB=W.buffer(420)
def load(t,cols=None):
    d=pq.read_table(f'{GEO}/{t}.parquet',columns=cols).to_pandas(); g=gpd.GeoSeries([wkb.loads(bytes(x)) for x in d.geometry],crs=4326)
    ok=g.bounds; m=(ok.maxx>85.815)&(ok.minx<85.857)&(ok.maxy>20.226)&(ok.miny<20.274)&((ok.maxx-ok.minx)<1)
    d=d[m.values].reset_index(drop=True); g=g[m.values].reset_index(drop=True).to_crs(32645)
    d['geometry']=[affine_transform(x,[1,0,0,-1,-OX,OY]) for x in g]; return d
nm=lambda n:(n or {}).get('primary') if isinstance(n,dict) else None
rng=np.random.default_rng(7)
# ---------------------------------------------------------------- terrain
z=np.load(f'{GEO}/dem.npz'); dem=ndi.gaussian_filter(z['a'],10); n=2**int(z['z'])
def demat(x,y):
    lon,lat=tr.transform(np.asarray(x)+OX,OY-np.asarray(y),direction='INVERSE')
    px=((lon+180)/360*n-int(z['x']))*256-.5; py=((1-np.arcsinh(np.tan(np.radians(lat)))/math.pi)/2*n-int(z['y']))*256-.5
    return ndi.map_coordinates(dem,[py,px],order=1,mode='nearest')
CS=4; hx=np.arange(X0-400,X1+401,CS); hz=np.arange(Z0-400,Z1+401,CS); HX,HZ=np.meshgrid(hx,hz)
H=demat(HX,HZ); H=ndi.gaussian_filter(H,14); base=np.percentile(H,3); H=(H-base)*.62; print('terrain range',H.min().round(1),H.max().round(1),'grid',H.shape)
def hat(x,y): return ndi.map_coordinates(H,[(np.asarray(y,float)-hz[0])/CS,(np.asarray(x,float)-hx[0])/CS],order=1,mode='nearest')
# ---------------------------------------------------------------- roads
S=load('segment'); S['name']=S.names.map(nm)
def oneway(a):
    if a is None: return 0
    for r in a:
        if r.get('access_type')=='denied' and (r.get('when') or {}).get('heading')=='backward': return 1
        if r.get('access_type')=='denied' and (r.get('when') or {}).get('heading')=='forward': return -1
    return 0
S['ow']=S.access_restrictions.map(oneway); S['br']=S.road_flags.map(lambda x:x is not None and any('is_bridge' in r['values'] for r in x))&(S.level_rules.map(lambda x:x is not None and len(x)>0 and max(r['value'] for r in x)>0))
S['cov']=S.road_flags.map(lambda x:x is not None and any(('is_covered' in r['values']) or ('is_tunnel' in r['values']) for r in x))
R=S[S.subtype=='road'].reset_index(drop=True); R=R[[g.intersects(WB) for g in R.geometry]].reset_index(drop=True)
Bd=load('building'); print('buildings raw',len(Bd))
CLS=['primary','secondary','tertiary','unclassified','residential','living_street','service','unknown','pedestrian','footway','path','steps','cycleway','trunk','track']
DEF={'primary':(8.2,11),'trunk':(8.2,11),'secondary':(7.4,9.5),'tertiary':(6,7.4),'unclassified':(4.6,5.4),'residential':(4,4.6),'living_street':(3.6,4),'service':(3.6,3.8),'unknown':(3.2,3.6),'pedestrian':(4,4),'footway':(1.8,1.8),'path':(1.8,1.8),'steps':(1.8,1.8),'cycleway':(2.4,2.4),'track':(3,3)}
bt=STRtree(list(Bd.geometry)); rg=list(R.geometry); rt=STRtree(rg)
wid=[]
for i,r in R.iterrows():
    g=r.geometry; d0=DEF.get(r['class'],(3.4,3.6))[0 if r.ow else 1]
    if g.length>8:
        ds=[]
        for t in np.linspace(.12,.88,max(3,int(g.length/9))):
            p=g.interpolate(t,normalized=True); q=bt.nearest(p); ds.append(Bd.geometry[q].distance(p))
        c=np.percentile(ds,18); lo=2.4 if r['class'] in('residential','unknown','service','living_street') else 5 if r['class'] in('tertiary','unclassified') else 6
        if r['class'] in('footway','path','steps'): lo=1.4
        w=min(d0,max(lo,2*c-.9))
    else: w=d0
    if r['ow'] and r['class'] in('primary','secondary','tertiary') and g.length>20:
        p=g.interpolate(.5,normalized=True); s=99
        for j in rt.query(p.buffer(26)):
            if j!=i and R['ow'][j] and rg[j].length>20 and R['br'][j]==r['br']:
                dd=rg[j].distance(p)
                if 3<dd<s: s=dd
        if s<26: w=min(max(w,min(9.4,s-1.4)),s-1.0)
    wid.append(round(w,2))
R['w']=wid; print(R.groupby('class').w.median().to_dict())
# split at connectors -> graph
nodes={};NP=[]
def nid(p,key):
    if key not in nodes: nodes[key]=len(NP); NP.append((p.x,p.y))
    return nodes[key]
E=[]
names=[];nidx={}
def nameid(s):
    if not isinstance(s,str): return -1
    if s not in nidx: nidx[s]=len(names); names.append(s)
    return nidx[s]
for i,r in R.iterrows():
    g=r.geometry; cs=sorted([(c['at'],c['connector_id']) for c in r.connectors],key=lambda c:c[0])
    if cs[0][0]>1e-6: cs=[(0,f's{i}')]+cs
    if cs[-1][0]<1-1e-6: cs=cs+[(1,f'e{i}')]
    for (a,ka),(b,kb) in zip(cs,cs[1:]):
        if b-a<1e-7: continue
        q=substring(g,a,b,normalized=True)
        if q.geom_type!='LineString' or q.length<.3: continue
        if not q.intersects(W.buffer(260)): continue
        q=q.simplify(.25); A=nid(Point(q.coords[0]),ka); B=nid(Point(q.coords[-1]),kb)
        E.append(dict(a=A,b=B,g=q,w=r.w,c=r['class'],ow=int(r.ow),br=bool(r.br),n=nameid(r['name']),cov=bool(r['cov'])))
import fix; E,NP=fix.roads(E,NP); E=[e for e in E if e]
print('edges',len(E),'nodes',len(NP))
# rail
RL=S[S.subtype=='rail'].reset_index(drop=True); rails=[g.intersection(WB) for g in RL.geometry if g.intersects(WB)]
rails=[p for g in rails for p in getattr(g,'geoms',[g]) if p.geom_type=='LineString' and p.length>30]; railU=unary_union(rails); print('rails',len(rails),round(sum(r.length for r in rails)))
# ---------------------------------------------------------------- bridges: deck profile above ground
def chain(sel):
    "merge edges into maximal lines"
    m=shapely.line_merge(unary_union([e['g'] for e in sel])); return list(getattr(m,'geoms',[m]))
bre=[e for e in E if e['br'] and e['g'].intersects(W)]
BR=[]
for ln in chain(bre):
    if ln.length<60 or not ln.intersects(W): continue
    nmz=[names[e['n']] for e in bre if e['n']>=0 and e['g'].distance(ln.interpolate(.5,normalized=True))<1]
    w=float(np.median([e['w'] for e in bre if e['g'].distance(ln.interpolate(.5,normalized=True))<1] or [8]))
    BR.append(dict(g=ln,w=w,n=(nmz or [''])[0]))
for b in BR: print('bridge',b['n'],round(b['g'].length),b['w'],[round(v) for v in b['g'].coords[0][:2]],[round(v) for v in b['g'].coords[-1][:2]],'rail' if b['g'].crosses(railU) else '')
pickle.dump(dict(E=E,NP=NP,names=names,rails=rails,BR=BR,H=H,hx=hx,hz=hz,R=R[['class','w','ow','br','name','geometry']],base=base),open(f'{GEO}/stage1.pkl','wb'))
