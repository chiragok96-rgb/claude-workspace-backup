# Real Odisha relief: AWS Terrain Tiles (terrarium) + DataMeet Census 2011 districts -> maps/od_h.png, od_c.png, od_e.png
import sys,io,math,json,urllib.request,numpy as np,shapefile
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFilter
from scipy.ndimage import map_coordinates,gaussian_filter
from shapely.geometry import shape
from shapely.ops import unary_union
SHP=sys.argv[1];Z=8;n=2**Z
r=shapefile.Reader(SHP,encoding='latin1');F=[f[0] for f in r.fields[1:]];O=[]
for s in r.iterShapeRecords():
    a=dict(zip(F,s.record))
    if any('ORISSA' in str(v).upper() or 'ODISHA' in str(v).upper() for v in a.values()):O.append((str(a['DISTRICT']),shape(s.shape.__geo_interface__)))
FULL={'Mayurbhanj','Sundargarh','Koraput','Rayagada','Nabarangapur','Malkangiri','Kandhamal'};PART={'Kendujhar','Sambalpur','Kalahandi','Gajapati','Ganjam','Baleshwar'}
x0,y0,x1,y1=unary_union([g.buffer(.0005) for _,g in O]).bounds;m=.05;X0,X1,Y0,Y1=x0-m,x1+m,y0-m,y1+m;kx=math.cos(math.radians(20.3));H=1500;W=round(H*(X1-X0)*kx/(Y1-Y0))
tx=lambda lo:(lo+180)/360*n;ty=lambda la:(1-math.log(math.tan(math.radians(la))+1/math.cos(math.radians(la)))/math.pi)/2*n
a0,a1,b0,b1=int(tx(X0)),int(tx(X1)),int(ty(Y1)),int(ty(Y0));M=np.zeros(((b1-b0+1)*256,(a1-a0+1)*256),np.float32)
def get(q):
    x,y=q;d=urllib.request.urlopen(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{Z}/{x}/{y}.png',timeout=40).read();t=np.asarray(Image.open(io.BytesIO(d)).convert('RGB'),np.float32);return x,y,t[...,0]*256+t[...,1]+t[...,2]/256-32768
with ThreadPoolExecutor(8) as p:
    for x,y,t in p.map(get,[(x,y) for x in range(a0,a1+1) for y in range(b0,b1+1)]):M[(y-b0)*256:(y-b0+1)*256,(x-a0)*256:(x-a0+1)*256]=t
lo=np.linspace(X0,X1,W);la=np.linspace(Y1,Y0,H);h=map_coordinates(M,np.meshgrid([(ty(v)-b0)*256 for v in la],[(tx(v)-a0)*256 for v in lo],indexing='ij'),order=1).clip(0,1700)
def draw(fn,mode='L',w=0):
    im=Image.new('L',(W*2,H*2),0);d=ImageDraw.Draw(im)
    for nm,g in O:
        v=fn(nm)
        if v is None:continue
        for p in ([g] if g.geom_type=='Polygon' else g.geoms):
            q=[((x-X0)/(X1-X0)*W*2,(Y1-y)/(Y1-Y0)*H*2) for x,y in p.exterior.coords]
            d.line(q+q[:1],fill=v,width=w) if w else d.polygon(q,fill=v)
    return np.asarray(im.resize((W,H),Image.LANCZOS),np.float32)/255
A=draw(lambda s:255);f=draw(lambda s:255 if s in FULL else 0);q=draw(lambda s:255 if s in PART else 0);L=draw(lambda s:255,w=5)
hs=gaussian_filter(h,1.6);gy,gx=np.gradient(hs);sh=np.clip(1+(gx*.7+gy*.7)*-.018,.45,1.5)
C=np.array([208,194,164.])*(1-f-q)[...,None].clip(0,1)+np.array([232,160,40.])*f[...,None]+np.array([186,104,58.])*q[...,None];C=C*sh[...,None]*(1-.55*L[...,None]);al=(A>.5)*255
Image.fromarray(np.dstack([C.clip(0,255),al]).astype(np.uint8),'RGBA').save('maps/od_c.png')
E=np.array([255,150,30.])*f[...,None]+np.array([110,44,14.])*q[...,None];Image.fromarray((E*(.35+.65*sh.clip(.4,1.2))[...,None]*(1-.6*L[...,None])).clip(0,255).astype(np.uint8)).save('maps/od_e.png')
Image.fromarray((gaussian_filter(h,2.2)*(A>.4)/1700*255).clip(0,255).astype(np.uint8)).resize((W//2,H//2),Image.LANCZOS).save('maps/od_h.png')
S=1/(y1-y0);json.dump({'w':(X1-X0)*kx*S,'h':(Y1-Y0)*S},open('maps/od.json','w'));print(W,H,h.max(),json.load(open('maps/od.json')))
