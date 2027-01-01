import json,cv2,numpy as np,math
from pyproj import Transformer
t=Transformer.from_crs(32645,4326,always_xy=True); I=cv2.imread('ref/es18.jpg'); I=cv2.resize(I,None,fx=1.5,fy=1.5,interpolation=cv2.INTER_CUBIC); x0,y0=193572,116012; k=2**18
def px(P):
    P=np.asarray(P,float).reshape(-1,2); lo,la=t.transform(378425+P[:,0],2239460-P[:,1]); X=(lo+180)/360*k; Y=(1-np.arcsinh(np.tan(np.radians(la)))/math.pi)/2*k; return np.round(np.c_[(X-x0)*384,(Y-y0)*384]*16).astype('i4')
w=json.load(open('/home/user/claude-workspace-backup/games/ekamra/web/data/world.json')); N=w['nodes']; O=I.copy()
for e in w['edges']:
    P=e[8:]; L=[N[e[0]],*[[P[i],P[i+1]] for i in range(0,len(P)-1,2)],N[e[1]]]; q=px(L); cv2.polylines(O,[q],False,{1:(255,255,0)}.get(0,(0,255,255) if e[3]<9 else (255,120,255)),2,cv2.LINE_AA,4)
for q in w['water']: cv2.polylines(O,[px(q['p'])],True,(255,160,0),2,cv2.LINE_AA,4)
cv2.polylines(O,[px(w['ling']['comp'])],True,(0,0,255),2,cv2.LINE_AA,4)
ts=w.get('temples') or w.get('T') or []
for a in ts:
    c=px([a.get('x',0),a.get('z',0)])[0]; cv2.circle(O,(int(c[0]>>4),int(c[1]>>4)),7,(0,0,255),2)
print(list(w)[:40],O.shape); cv2.imwrite('ref/over.jpg',O,[1,90]); cv2.imwrite('ref/base.jpg',I,[1,90])
def crop(n,x,z,h):
    a=px([x-h,z-h])[0]>>4; b=px([x+h,z+h])[0]>>4; s=[np.clip(v,0,3071) for v in(a[1],b[1],a[0],b[0])]; f=900/(s[1]-s[0]); cv2.imwrite(f'ref/c_{n}.jpg',np.hstack([cv2.resize(q[s[0]:s[1],s[2]:s[3]],(900,900),interpolation=cv2.INTER_CUBIC) for q in(I,O)]),[1,90])
crop('lake',-90,800,270); crop('south',-130,1090,190); crop('ling',-240,1160,120); crop('east',60,800,170); crop('kedar',400,690,180); crop('nw',-250,560,220)
