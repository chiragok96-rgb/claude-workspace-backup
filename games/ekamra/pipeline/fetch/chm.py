import rasterio,numpy as np
from rasterio.warp import transform_bounds
from rasterio.windows import from_bounds
bb=(85.8255,20.2315,85.8465,20.2675)
u='/vsicurl/https://dataforgood-fb-data.s3.amazonaws.com/forests/v1/alsgedi_global_v6_float/chm/123311030.tif'
with rasterio.Env(GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR',GDAL_HTTP_MULTIPLEX='NO',VSI_CACHE=True):
    with rasterio.open(u) as d:
        print(d.crs,d.res,d.shape,d.dtypes); b=transform_bounds(4326,d.crs,*bb); w=from_bounds(*b,d.transform).round_offsets().round_lengths()
        a=d.read(1,window=w); T=d.window_transform(w); print(a.shape,a.min(),a.max(),'tree cover >3m',(a>3).mean())
        np.savez_compressed('chm.npz',a=a,T=np.array(T)[:6])
