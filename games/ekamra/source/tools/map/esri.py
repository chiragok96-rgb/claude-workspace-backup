import urllib.request,cv2,numpy as np,math,sys
from concurrent.futures import ThreadPoolExecutor
la,lo,z,n,out=float(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
k=2**z; X=(lo+180)/360*k; Y=(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*k; x0,y0=int(X-n/2+.5),int(Y-n/2+.5)
def g(a):
    r=urllib.request.urlopen(f'https://services.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y0+a[1]}/{x0+a[0]}',timeout=20); return a,r.status,cv2.imdecode(np.frombuffer(r.read(),"u1"),1)
I=np.zeros((n*256,n*256,3),'u1'); st=set()
with ThreadPoolExecutor(6) as e:
    for (i,j),s,m in e.map(g,[(i,j) for i in range(n) for j in range(n)]):
        st.add(s)
        if m is not None: I[j*256:j*256+256,i*256:i*256+256]=m
cv2.imwrite(out,I,[1,92]); print(out,st,I.shape,'tile0',x0,y0)
