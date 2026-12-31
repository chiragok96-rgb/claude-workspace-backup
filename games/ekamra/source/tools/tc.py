import pickle,cv2,numpy as np,math
from grid import g
S=pickle.load(open('geo/stage2.pkl','rb')); T=S['TP'] if 'TP' in S else S.get('temples')
import pyproj
tr=pyproj.Transformer.from_crs(4326,32645,always_xy=True)
e,n=tr.transform(85.83583,20.24056); print('wiki ananta',e-378425,2239460-n)
sel=[t for t in T if t['t']!='rekha' or t['h']>10.6]; print(len(T),[(t['n'][:22],round(t['x']),round(t['z']),t['t'],round(t['h'])) for t in sel])
R=[]
for t in sel[:12]:
    x,z=t['x'],t['z']; g('shots/tc.jpg',x-45,z-45,x+45,z+45,4.6,20); a=cv2.imread('shots/tc.jpg'); c=a.shape[0]//2; cv2.drawMarker(a,(c,c),(255,0,255),0,16,2); cv2.putText(a,t['n'][:24],(6,40),0,.6,(0,255,255),2); R.append(cv2.resize(a,(414,414)))
while len(R)%4: R.append(np.zeros((414,414,3),np.uint8))
cv2.imwrite('shots/tc.jpg',np.vstack([np.hstack(R[i:i+4]) for i in range(0,len(R),4)]))
