import pickle,cv2,numpy as np,math
from grid import g
T=pickle.load(open('geo/stage2.pkl','rb'))['TP']
sel=sorted([t for t in T if t['t']=='rekha' and t['h']<=10.6 and math.hypot(t['x']+180,t['z']-1000)<620],key=lambda t:math.hypot(t['x']+180,t['z']-1000)); print(len(sel),[(t['n'][:26],round(t['x']),round(t['z'])) for t in sel])
R=[]
for t in sel[:24]:
    x,z=t['x'],t['z']; g('shots/tc.jpg',x-32,z-32,x+32,z+32,5,20); a=cv2.imread('shots/tc.jpg'); c=a.shape[0]//2; cv2.drawMarker(a,(c,c),(255,0,255),0,12,2); cv2.putText(a,t['n'][:24],(6,40),0,.6,(0,255,255),2); R.append(a[:320,:320])
while len(R)%6: R.append(np.zeros((320,320,3),np.uint8))
cv2.imwrite('shots/tc.jpg',np.vstack([np.hstack(R[i:i+6]) for i in range(0,len(R),6)]))
