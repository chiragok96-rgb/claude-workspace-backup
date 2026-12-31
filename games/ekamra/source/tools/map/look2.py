import geopandas as gpd, pandas as pd, pyarrow.parquet as pq
from shapely import wkb
def load(t):
    d=pq.read_table(t+'.parquet').to_pandas(); d['geometry']=[wkb.loads(bytes(g)) for g in d.geometry]; return gpd.GeoDataFrame(d,crs=4326)
nm=lambda n: (n or {}).get('primary') if isinstance(n,dict) else None
s=load('segment'); print(s.columns.tolist()); s['name']=s.names.map(nm)
print(s.subtype.value_counts().to_dict()); print(s['class'].value_counts().to_dict())
print(s.name.value_counts().head(70).to_dict())
for t in ['water','land_use','land','infrastructure']:
    d=load(t); d['name']=d.names.map(nm); print('\n##',t,d.subtype.value_counts().to_dict()); 
    for _,r in d[d.name.notna()].iterrows(): c=r.geometry.centroid; print(' ',round(c.y,4),round(c.x,4),r['class'],'|',r['name'],'|',r.geometry.geom_type)
