import cv2,numpy as np,sys,json
S='/tmp/ekamra/'; M=np.load(S+'sat/all25.npy',mmap_mode='r')
def g(out,x0,z0,x1,z1,k=6,st=20,over=False):
    a=np.array(M[int((z0+2020)*4):int((z1+2020)*4),int((x0+1100)*4):int((x1+1100)*4)]); a=cv2.resize(a,None,fx=k/4,fy=k/4,interpolation=cv2.INTER_CUBIC); a=cv2.convertScaleAbs(a,alpha=1.25,beta=8)
    if over:
        j=json.load(open('/home/user/claude-workspace-backup/games/ekamra/web/data/world.json')); N=j['nodes']
        for e in j['edges']:
            P=[N[e[0]]]+[[e[8+i],e[9+i]] for i in range(0,len(e)-8,2)]+[N[e[1]]]; P=np.array([[(p[0]-x0)*k,(p[1]-z0)*k] for p in P],np.int32); cv2.polylines(a,[P],False,(0,255,255) if e[3]<9 else (255,160,0),2)
            c=P[len(P)//2]; 
            if 0<c[0]<a.shape[1] and 0<c[1]<a.shape[0]: cv2.putText(a,f'{e[2]}',(int(c[0]),int(c[1])),0,.45,(0,255,255),1)
    for x in range(int(np.ceil(x0/st))*st,int(x1),st): X=int((x-x0)*k); cv2.line(a,(X,0),(X,a.shape[0]),(255,255,255),1); cv2.putText(a,str(x),(X+2,12),0,.45,(0,0,255),2)
    for z in range(int(np.ceil(z0/st))*st,int(z1),st): Y=int((z-z0)*k); cv2.line(a,(0,Y),(a.shape[1],Y),(255,255,255),1); cv2.putText(a,str(z),(2,Y-2),0,.45,(0,0,255),2)
    cv2.imwrite(out,a,[1,86])
if __name__=='__main__': g(sys.argv[1],*map(float,sys.argv[2:6]),float(sys.argv[6]),20,len(sys.argv)>7)
