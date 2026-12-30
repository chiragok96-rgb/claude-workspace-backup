"""Temple outlines at walking height -> collision polygons. usage: 12_solid.py slice.json out.json preview.png"""
import sys,json; import numpy as np, cv2
D=json.load(open(sys.argv[1])); R=.1; out=[]; pv=[]
for T in D:
    S=np.array(T['S'],float).reshape(-1,4)/100
    if not len(S): print('empty',T['t'],T.get('n')); continue
    lo=S.reshape(-1,2).min(0)-1.5; hi=S.reshape(-1,2).max(0)+1.5; w,h=np.ceil((hi-lo)/R).astype(int); im=np.zeros((h,w),np.uint8); P=np.round((S.reshape(-1,2,2)-lo)/R).astype(np.int32)
    for p in P: cv2.line(im,tuple(map(int,p[0])),tuple(map(int,p[1])),255,2)
    im=cv2.morphologyEx(im,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); ff=im.copy(); m=np.zeros((h+2,w+2),np.uint8); cv2.floodFill(ff,m,(0,0),128); sol=np.where(ff==128,0,255).astype(np.uint8)
    if T['t']!='gate': sol=cv2.morphologyEx(sol,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    C,_=cv2.findContours(sol,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); n=0
    for c in C:
        if cv2.contourArea(c)*R*R<.12: continue
        c=cv2.approxPolyDP(c,1.6,True)[:,0]
        if len(c)<3: continue
        q=c*R+lo; out.append([int(v) for v in np.round(q*10).ravel()]); n+=len(c)
    if T['t'] in('ling','gate','mukteswar','ananta','rajarani','vaital','parasu') or len(pv)<8: v=cv2.cvtColor(sol,cv2.COLOR_GRAY2BGR)//3; [cv2.polylines(v,[np.round((np.array(o).reshape(-1,2)/10-lo)/R).astype(np.int32)],True,(80,220,255),2) for o in out[-20:]]; k=300/max(v.shape); pv.append((T['t']+' '+str(n),cv2.resize(v,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)))
json.dump(out,open(sys.argv[2],'w'),separators=(',',':')); print(len(out),'polys',sum(len(o)//2 for o in out),'points')
M=np.zeros((620,1540,3),np.uint8)
for i,(t,v) in enumerate(pv[:10]): x,y=i%5*308,i//5*310; M[y:y+v.shape[0],x:x+v.shape[1]]=v; cv2.putText(M,t,(x+4,y+296),0,.5,(255,255,255),1)
cv2.imwrite(sys.argv[3],M)
