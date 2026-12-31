import math,numpy as np,urllib.request,io
from PIL import Image
z=14; n=2**z
def t(lat,lon): return (lon+180)/360*n,(1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*n
x0,y0=t(20.2700,85.8230); x1,y1=t(20.2290,85.8490); X=range(int(x0),int(x1)+1);Y=range(int(y0),int(y1)+1)
im=np.zeros((256*len(Y),256*len(X)))
for j,y in enumerate(Y):
    for i,x in enumerate(X):
        a=np.array(Image.open(io.BytesIO(urllib.request.urlopen(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png',timeout=30).read())).convert('RGB')).astype(float); im[j*256:j*256+256,i*256:i*256+256]=a[...,0]*256+a[...,1]+a[...,2]/256-32768
np.savez_compressed('dem.npz',a=im,z=z,x=X[0],y=Y[0]); print(im.shape,im.min(),im.max(),np.percentile(im,[5,50,95]))
