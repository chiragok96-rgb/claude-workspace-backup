import geopandas as gpd, pandas as pd, pyarrow.parquet as pq, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from shapely import wkb
from shapely.geometry import box
def load(t):
    d=pq.read_table(t+'.parquet').to_pandas(); d['geometry']=[wkb.loads(bytes(g)) for g in d.geometry]; return gpd.GeoDataFrame(d,crs=4326)
nm=lambda n: (n or {}).get('primary') if isinstance(n,dict) else None
bb=(85.8265,20.2325,85.8455,20.2665)
B=load('building'); b=B.cx[bb[0]:bb[2],bb[1]:bb[3]]
print('bld in box',len(b)); print(b.sources.map(lambda s:s[0]['dataset']).value_counts().to_dict()); print('height known',b.height.notna().sum(),'floors',b.num_floors.notna().sum(),'names',b.names.map(nm).notna().sum()); print(b['class'].value_counts().to_dict(), b.subtype.value_counts().to_dict())
s=load('segment'); s['name']=s.names.map(nm); w=load('water'); l=load('land_use')
r=s.cx[bb[0]:bb[2],bb[1]:bb[3]]; print('segs',len(r)); 
m=r.to_crs(32645); m['len']=m.length; print(m.groupby('class').len.agg(['count','sum']).round())
print(r.width_rules.map(lambda x: x is not None and len(x)>0).sum(),'with width', r.road_surface.map(lambda x: x is not None and len(x)>0).sum(),'with surface')
f,a=plt.subplots(figsize=(11,20)); l.cx[bb[0]:bb[2],bb[1]:bb[3]].plot(ax=a,color='#cfe8c5'); w.cx[bb[0]:bb[2],bb[1]:bb[3]].plot(ax=a,color='#5aa0e0'); b.plot(ax=a,color='#b08a6a',lw=0)
W={'trunk':4,'primary':4,'secondary':3,'tertiary':2.4,'residential':1,'service':.7,'living_street':1,'unclassified':1.2}
for c,g in r.groupby('class'): g.plot(ax=a,color='#c00' if c in('trunk','primary','secondary') else '#e80' if c=='tertiary' else '#222',lw=W.get(c,.7))
for n,g in r[r.name.notna()].groupby('name'):
    q=g.geometry.union_all().representative_point(); a.text(q.x,q.y,n,fontsize=9,color='#00a',weight='bold')
a.set_xlim(bb[0],bb[2]); a.set_ylim(bb[1],bb[3]); a.set_aspect(1/0.938); plt.tight_layout(); plt.savefig('../shots/map.png',dpi=75)
