import geopandas as gpd, pyarrow.parquet as pq, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
from shapely import wkb
d=pq.read_table('segment.parquet').to_pandas(); d['geometry']=[wkb.loads(bytes(g)) for g in d.geometry]; s=gpd.GeoDataFrame(d,crs=4326).to_crs(32645)
nm=lambda n:(n or {}).get('primary') if isinstance(n,dict) else None
lv=lambda x: max([r['value'] for r in x]) if x is not None and len(x) else 0
s['lv']=s.level_rules.map(lv); s['nm']=s.names.map(nm); s['br']=s.road_flags.map(lambda x: x is not None and any('is_bridge' in r['values'] for r in x))
b=pq.read_table('building.parquet',columns=['geometry']).to_pandas(); b=gpd.GeoSeries([wkb.loads(bytes(x)) for x in b.geometry],crs=4326).cx[85.825:85.847,20.231:20.268].to_crs(32645)
from pyproj import Transformer; tr=Transformer.from_crs(4326,32645,always_xy=True)
f,ax=plt.subplots(1,3,figsize=(21,8))
for a,(la,lo,r) in zip(ax,[(20.2614,85.8370,260),(20.2539,85.8337,230),(20.2596,85.8397,230)]):
    x,y=tr.transform(lo,la); q=s.cx[x-r:x+r,y-r:y+r]; b.cx[x-r:x+r,y-r:y+r].plot(ax=a,color='#ddd')
    for _,e in q.iterrows():
        c=np.array(e.geometry.coords)[:,:2]; col='k' if e.subtype=='rail' else '#e00' if e.lv or e.br else {'primary':'#06c','secondary':'#090','tertiary':'#c60'}.get(e['class'],'#888'); a.plot(c[:,0],c[:,1],color=col,lw=2.5 if e.lv or e.br else 1.5); a.plot(c[[0,-1],0],c[[0,-1],1],'.',color=col,ms=7)
        m=e.geometry.interpolate(.5,normalized=True)
        if abs(m.x-x)<r and abs(m.y-y)<r and e['class'] in('primary','secondary','tertiary'): a.text(m.x,m.y,f"{str(e.nm or '')[:9]} {e.geometry.length:.0f}{'B' if e.br else ''}{e.lv or ''}",fontsize=6)
    a.set_xlim(x-r,x+r); a.set_ylim(y-r,y+r); a.set_aspect(1)
plt.tight_layout(); plt.savefig('../shots/fly.png',dpi=70)
