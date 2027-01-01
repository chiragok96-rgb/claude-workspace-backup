# z.py out x z half [x z half ...] : close crops of the dated satellite picture with a metre grid in game coordinates
import sys,urllib.request,cv2,numpy as np,math
from pyproj import Transformer
t=Transformer.from_crs(32645,4326,always_xy=True); Z=19; k=2**Z; C={}
def px(x,z):
    lo,la=t.transform(378425+x,2239460-z); return (lo+180)/360*k*256,(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*k*256
def tile(i,j):
    if (i,j) not in C: C[i,j]=cv2.imdecode(np.frombuffer(urllib.request.urlopen(f'https://services.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{Z}/{j}/{i}',timeout=20).read(),'u1'),1)
    return C[i,j]
o=[]
a=list(map(float,sys.argv[2:]))
for q in range(0,len(a),3):
    x,z,h=a[q:q+3]; X0,Y0=px(x-h,z-h); X1,Y1=px(x+h,z+h); i0,i1,j0,j1=int(min(X0,X1)//256),int(max(X0,X1)//256),int(min(Y0,Y1)//256),int(max(Y0,Y1)//256)
    M=np.vstack([np.hstack([tile(i,j) for i in range(i0,i1+1)]) for j in range(j0,j1+1)]); S=800; g=np.linspace(0,1,S); mx=np.zeros((S,S),'f4'); my=mx.copy()
    P=[px(x+sx*h,z+sz*h) for sx,sz in((-1,-1),(1,-1),(-1,1),(1,1))]; u,v=np.meshgrid(g,g); B=lambda c:(P[0][c]*(1-u)*(1-v)+P[1][c]*u*(1-v)+P[2][c]*(1-u)*v+P[3][c]*u*v)
    I=cv2.remap(M,(B(0)-i0*256).astype('f4'),(B(1)-j0*256).astype('f4'),cv2.INTER_CUBIC); st=5 if h<=30 else 10 if h<=70 else 20
    for n in range(math.ceil((x-h)/st),int((x+h)//st)+1): p=int((n*st-x+h)/(2*h)*S); cv2.line(I,(p,0),(p,8),(0,255,255),1); cv2.putText(I,str(n*st),(p-12,20),0,.38,(0,255,255),1,cv2.LINE_AA)
    for n in range(math.ceil((z-h)/st),int((z+h)//st)+1): p=int((n*st-z+h)/(2*h)*S); cv2.line(I,(0,p),(8,p),(0,255,255),1); cv2.putText(I,str(n*st),(10,p+4),0,.38,(0,255,255),1,cv2.LINE_AA)
    o.append(I)
while len(o)%2 and len(o)>1: o.append(np.zeros_like(o[0]))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(o[i:i+2]) for i in range(0,len(o),2)]) if len(o)>1 else o[0],[1,90])
