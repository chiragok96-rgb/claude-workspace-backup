import geopandas as gpd, pandas as pd, pyarrow.parquet as pq, numpy as np
from shapely import wkb
from shapely.strtree import STRtree
d=pq.read_table('segment.parquet').to_pandas(); d['geometry']=[wkb.loads(bytes(g)) for g in d.geometry]; s=gpd.GeoDataFrame(d,crs=4326).cx[85.8265:85.8455,20.2325:20.2665].to_crs(32645)
s['name']=s.names.map(lambda n:(n or {}).get('primary') if isinstance(n,dict) else None)
def ow(a):
    if a is None: return ''
    for r in a:
        if r.get('access_type')=='denied' and (r.get('when') or {}).get('heading')=='backward': return 'oneway'
    return ''
s['ow']=s.access_restrictions.map(ow)
print(s[s.subtype=='road'].groupby(['class','ow']).size())
print('levels',s.level_rules.map(lambda x: tuple((r['value']) for r in x) if x is not None and len(x) else 0).value_counts().to_dict())
print('flags',pd.Series([f for x in s.road_flags if x is not None for r in x for f in r['values']]).value_counts().to_dict())
print('surf',pd.Series([r['value'] for x in s.road_surface if x is not None for r in x]).value_counts().to_dict())
m=s[(s.subtype=='road')&s['class'].isin(['primary','secondary','tertiary'])].copy()
g=list(m.geometry); t=STRtree(g)
sep={}
for i,(gm,n,o) in enumerate(zip(g,m.name,m.ow)):
    if o!='oneway' or gm.length<25: continue
    p=gm.interpolate(.5,normalized=True); best=99
    for j in t.query(p.buffer(40)):
        if j==i: continue
        dd=g[j].distance(p)
        if 3<dd<best and g[j].length>25: best=dd
    if best<40: sep.setdefault(n or m['class'].iloc[i],[]).append(best)
print({k:(len(v),round(float(np.median(v)),1)) for k,v in sep.items()})
b=pq.read_table('building.parquet',columns=['geometry']).to_pandas(); bg=gpd.GeoSeries([wkb.loads(bytes(x)) for x in b.geometry],crs=4326).cx[85.825:85.847,20.231:20.268].to_crs(32645); bl=list(bg); bt=STRtree(bl)
r=s[s.subtype=='road']; out={}
for gm,c,n in zip(r.geometry,r['class'],r.name):
    if gm.length<20: continue
    p=gm.interpolate(.5,normalized=True); q=bt.nearest(p); out.setdefault(c,[]).append(bl[q].distance(p))
for c,v in out.items(): print(c,len(v),'clear half-width pct10/25/50/75',np.round(np.percentile(v,[10,25,50,75]),1))
print('segments whose middle lies inside a building',sum(x<=0 for v in out.values() for x in v))
