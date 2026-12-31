import numpy as np; from PIL import Image, ImageDraw
z=np.load('obh.npz'); a=z['a']; T=z['T']; h=a[0]; p=a[1]; print(T)
ok=h>-50; print('valid frac',ok.mean()); 
from pyproj import Transformer
tr=Transformer.from_crs(4326,32645,always_xy=True)
def px(lat,lon): x,y=tr.transform(lon,lat); return int((x-T[2])/T[0]),int((y-T[5])/T[4])
hh=np.where(p>.3,h,0)
cx,cy=px(20.2383,85.8335); r=420
crop=hh[cy-r:cy+r,cx-r:cx+r]; print('max near Lingaraj',crop.max(), np.argwhere(crop==crop.max())[:2]-r)
im=Image.fromarray(np.uint8(np.clip(crop*8,0,255))).convert('RGB'); im.save('../shots/ling_h.png')
full=Image.fromarray(np.uint8(np.clip(hh*10,0,255))); full=full.resize((full.width//5,full.height//5)); full.save('../shots/full_h.png')
v=hh[(p>.5)&ok]; print('height pct',np.percentile(v,[5,25,50,75,90,98,99.8]))
