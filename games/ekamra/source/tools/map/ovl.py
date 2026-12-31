import pickle,cv2,numpy as np,sys
from grid import g
import os
S2=pickle.load(open('geo/stage2.pkl','rb')); O=pickle.load(open('bak/st/stage2.pkl' if os.path.exists('bak/st/stage2.pkl') else 'geo/stage2.pkl','rb'))
def draw(out,x0,z0,x1,z1,k):
    g(out,x0,z0,x1,z1,k,40); a=cv2.imread(out); base=a.copy()
    old={(round(q['g'].centroid.x),round(q['g'].centroid.y)) for q in O['KEEP']}; new={(round(q['g'].centroid.x),round(q['g'].centroid.y)) for q in S2['KEEP']}
    P=lambda q:np.array([[(p[0]-x0)*k,(p[1]-z0)*k] for p in q.exterior.coords],np.int32)
    ing=lambda q:x0<q.centroid.x<x1 and z0<q.centroid.y<z1
    for q in O['KEEP']:
        if ing(q['g']) and min((abs(q['g'].centroid.x-a_)+abs(q['g'].centroid.y-b_) for a_,b_ in new if abs(a_-q['g'].centroid.x)<4 and abs(b_-q['g'].centroid.y)<4),default=99)>3: cv2.polylines(a,[P(q['g'])],True,(0,0,255),2)
    for q in S2['KEEP']:
        if ing(q['g']): cv2.polylines(a,[P(q['g'])],True,(0,255,0) if q['src']<0 else (0,255,255),1)
    for p in getattr(S2['roadU'],'geoms',[S2['roadU']]):
        if p.intersects(__import__('shapely').geometry.box(x0,z0,x1,z1)):
            for r in [p.exterior,*p.interiors]: cv2.polylines(a,[np.array([[(c[0]-x0)*k,(c[1]-z0)*k] for c in r.coords],np.int32)],True,(255,160,0),2)
    cv2.imwrite(out,a,[1,85])
A=sys.argv; draw(A[1],*map(float,A[2:7]))
