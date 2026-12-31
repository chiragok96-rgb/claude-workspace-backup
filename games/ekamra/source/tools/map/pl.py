import pyarrow.parquet as pq,pandas as pd,numpy as np
from shapely import wkb; from pyproj import Transformer
tr=Transformer.from_crs(4326,32645,always_xy=True)
p=pq.read_table('place.parquet').to_pandas(); nm=lambda n:(n or {}).get('primary') if isinstance(n,dict) else None
p['name']=p.names.map(nm); g=[wkb.loads(bytes(x)) for x in p.geometry]; e=[tr.transform(q.x,q.y) for q in g]; p['x']=[a[0]-378425 for a in e]; p['z']=[2239460-a[1] for a in e]
def cat(r):
    for k in('categories','taxonomy','basic_category'):
        v=r.get(k)
        if isinstance(v,dict) and v.get('primary'): return v['primary']
        if isinstance(v,str): return v
    return ''
p['cat']=[cat(r) for r in p.to_dict('records')]; print([c for c in p.columns][:20])
q=p[(p.x.abs()<1000)&(p.z>-1920)&(p.z<1840)]; print(len(q)); print(q.cat.value_counts().head(90).to_dict())
t=q[q.cat.str.contains('temple|worship|religious|shrine|church|mosque|mandir',case=False)|q.name.fillna('').str.contains('temple|mandir|matha|\\bdeula',case=False)]
for _,r in t.sort_values('z').iterrows(): print(int(r.x),int(r.z),r['name'][:38],round(r.confidence,2))
q[['name','cat','x','z','confidence']].to_pickle('places.pkl')
