import numpy as np, pyarrow.parquet as pq; from PIL import Image, ImageDraw; from shapely import wkb; from pyproj import Transformer
z=np.load('obh.npz'); a=z['a']; T=z['T']; h=np.where(a[1]>.25,a[0],0); tr=Transformer.from_crs(4326,32645,always_xy=True)
c=np.load('chm.npz'); C=c['a']; CT=c['T']; t3=Transformer.from_crs(32645,3857,always_xy=True)
def px(lon,lat): x,y=tr.transform(lon,lat); return (x-T[2])/T[0],(y-T[5])/T[4]
cx,cy=px(85.8339,20.2388); r=360; S=3
x0,y0=int(cx-r),int(cy-r); crop=h[y0:y0+2*r,x0:x0+2*r]
yy,xx=np.mgrid[y0:y0+2*r,x0:x0+2*r]; X,Y=t3.transform(T[2]+(xx+.5)*.5,T[5]-(yy+.5)*.5); ch=C[np.clip(((Y-CT[5])/CT[4]).astype(int),0,C.shape[0]-1),np.clip(((X-CT[2])/CT[0]).astype(int),0,C.shape[1]-1)]
rgb=np.zeros((2*r,2*r,3)); rgb[...,0]=np.clip(crop*9,0,255); rgb[...,1]=np.clip(crop*5+ch*14,0,255); rgb[...,2]=np.clip(crop*4,0,255)
im=Image.fromarray(np.uint8(rgb)).resize((2*r*S//2,2*r*S//2)); d=ImageDraw.Draw(im); k=S/2
nm=lambda n:(n or {}).get('primary') if isinstance(n,dict) else None
def draw(f,col,w=1,fill=None):
    t=pq.read_table(f+'.parquet').to_pandas()
    for _,q in t.iterrows():
        g=wkb.loads(bytes(q.geometry))
        for p in getattr(g,'geoms',[g]):
            cs=p.exterior.coords if p.geom_type=='Polygon' else p.coords if p.geom_type in('LineString','Point') else []
            pts=[((px(*c[:2])[0]-x0)*k,(px(*c[:2])[1]-y0)*k) for c in cs]
            if not pts or not any(0<=x<2*r*k and 0<=y<2*r*k for x,y in pts): continue
            if len(pts)>1: d.line(pts,fill=col,width=w)
            n=nm(q.names)
            if n and f in('water','land_use','place') : d.text(pts[0],n[:26],fill=(255,255,255))
            elif f=='place': pass
draw('building',(90,140,255)); draw('segment',(255,60,60),2); draw('water',(0,255,255),2); draw('land_use',(0,255,0)); draw('infrastructure',(255,255,0)); im.save('../shots/ling.png'); print(im.size)
