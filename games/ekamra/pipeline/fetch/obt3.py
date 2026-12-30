import json,urllib.request,numpy as np,rasterio
from pyproj import Transformer
from rasterio.windows import from_bounds
from rasterio.transform import from_origin
B='https://storage.googleapis.com/open-buildings-temporal-data/'
tr=Transformer.from_crs(4326,32645,always_xy=True); x0,y0=tr.transform(85.8255,20.2315); x1,y1=tr.transform(85.8465,20.2675)
x0,y0,x1,y1=[round(v) for v in(x0-10,y0-10,x1+10,y1+10)]
W,H=int((x1-x0)*2),int((y1-y0)*2); out=np.full((2,H,W),-99,'f4'); hits=[]
for c in('39','3a','3b'):
    try: j=json.load(urllib.request.urlopen(B+f'v1/manifests/{c}_EPSG_32645_2023_06_30.json',timeout=60))
    except Exception as e: print(c,e); continue
    for ts in j['tilesets']:
        for s in ts['sources']:
            a=s['affineTransform'];d=s['dimensions'];l=a['translateX'];t=a['translateY'];r=l+d['width']*.5;b=t-d['height']*.5
            if l<x1 and r>x0 and b<y1 and t>y0: hits.append(j['uriPrefix'].split('open-buildings-temporal-data/')[1]+s['uris'][0])
hits=sorted(set(hits)); print(hits)
with rasterio.Env(GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR',GDAL_HTTP_MULTIPLEX='NO'):
    for k in hits:
        with rasterio.open('/vsicurl/'+B+k) as d:
            w=from_bounds(x0,y0,x1,y1,d.transform).round_offsets().round_lengths(); a=d.read([2,3],window=w,boundless=True,fill_value=-99)[:,:H,:W]; m=(a[0]>-50); 
            for q in(0,1): out[q][:a.shape[1],:a.shape[2]][m]=a[q][m]
            print(k,m.mean())
np.savez_compressed('obh.npz',a=out,T=np.array([.5,0,x0,0,-.5,y1])); h=out[0]; print('valid',(h>-50).mean(),h.max())
