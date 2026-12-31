import sys,math,os,concurrent.futures as cf,urllib.request,numpy as np,cv2
from pyproj import Transformer
OX,OY=378425,2239460; D='/tmp/ekamra/sat/'
def get(z,x,y):
    f=f'{D}t/{z}_{x}_{y}.jpg'
    if not os.path.exists(f):
        for k in range(3):
            try:
                r=urllib.request.urlopen(f'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}',timeout=20).read(); open(f,'wb').write(r); break
            except Exception as e: err=e
        else: return None
    return cv2.imread(f)
def sat(x0,z0,x1,z1,mpp=.25,Z=19):
    """satellite picture resampled to the game frame, north up"""
    T=Transformer.from_crs(32645,4326,always_xy=True); W,H=int((x1-x0)/mpp),int((z1-z0)/mpp)
    gx,gy=np.meshgrid(np.linspace(x0,x1,W),np.linspace(z0,z1,H)); lon,lat=T.transform(gx+OX,OY-gy); n=2**Z
    px=((lon+180)/360*n*256); py=(1-np.arcsinh(np.tan(np.radians(lat)))/math.pi)/2*n*256
    X0,Y0,X1,Y1=int(px.min()//256),int(py.min()//256),int(px.max()//256),int(py.max()//256); M=np.zeros(((Y1-Y0+1)*256,(X1-X0+1)*256,3),np.uint8)
    with cf.ThreadPoolExecutor(6) as ex:
        F={ex.submit(get,Z,x,y):(x,y) for x in range(X0,X1+1) for y in range(Y0,Y1+1)}
        for f in cf.as_completed(F):
            x,y=F[f]; im=f.result()
            if im is not None: M[(y-Y0)*256:(y-Y0+1)*256,(x-X0)*256:(x-X0+1)*256]=im
    return cv2.remap(M,(px-X0*256).astype('f4'),(py-Y0*256).astype('f4'),cv2.INTER_LINEAR)
if __name__=='__main__':
    a=list(map(float,sys.argv[2:6])); cv2.imwrite(D+sys.argv[1],sat(*a,float(sys.argv[6]) if len(sys.argv)>6 else .25,int(sys.argv[7]) if len(sys.argv)>7 else 19))
