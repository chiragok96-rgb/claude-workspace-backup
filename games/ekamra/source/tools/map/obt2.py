import json,urllib.request,numpy as np,rasterio
from pyproj import Transformer
from rasterio.windows import from_bounds
B='https://storage.googleapis.com/open-buildings-temporal-data/'
tr=Transformer.from_crs(4326,32645,always_xy=True); x0,y0=tr.transform(85.8255,20.2315); x1,y1=tr.transform(85.8465,20.2675); X,Y=(x0+x1)/2,(y0+y1)/2
hits=[]
for c in('39','3a','3b','38','3'):
    for yr in('2023','2022'):
        try: j=json.load(urllib.request.urlopen(B+f'v1/manifests/{c}_EPSG_32645_{yr}_06_30.json',timeout=60))
        except Exception as e: continue
        for ts in j['tilesets']:
            for s in ts['sources']:
                a=s['affineTransform'];d=s['dimensions']
                if a['translateX']<=X<=a['translateX']+d['width']*a['scaleX'] and a['translateY']+d['height']*a['scaleY']<=Y<=a['translateY']: hits.append((yr,j['uriPrefix'].split('open-buildings-temporal-data/')[1]+s['uris'][0]))
print(hits)
u=[h for h in hits if h[0]=='2023'] or hits
with rasterio.Env(GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR',GDAL_HTTP_MULTIPLEX='NO'):
    for _,k in u:
        with rasterio.open('/vsicurl/'+B+k) as d:
            print(d.crs,d.res,d.count,d.descriptions,d.dtypes,d.nodata); w=from_bounds(x0,y0,x1,y1,d.transform).round_offsets().round_lengths(); a=d.read(window=w,boundless=True); print(a.shape,[ (float(np.nanmin(b)),float(np.nanmax(b)),float(np.nanmean(b))) for b in a]); np.savez_compressed('obh.npz',a=a,T=np.array(d.window_transform(w))[:6])
