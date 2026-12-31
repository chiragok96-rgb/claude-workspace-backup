"""Land cover from the satellite reader -> 1 m grids, road mask, new building outlines."""
import pickle,numpy as np,cv2,glob,sys,math
from scipy import ndimage as ndi
S='/tmp/ekamra/'; M=np.load(S+'sat/all25.npy',mmap_mode='r'); H,W=M.shape[:2]
P=np.zeros((8,H//2,W//2),'f4'); N=np.zeros((H//2,W//2),'f4'); w=np.hanning(258)[1:-1]**.8+.02; w=np.outer(w,w).astype('f4')
for f in sorted(glob.glob(S+'seg/run_*.pkl')) or [S+'seg/p0.pkl']:
    for y,x,q in pickle.load(open(f,'rb')):
        q=q.astype('f4').reshape(8,256,2,256,2).mean((2,4))/255; y//=2;x//=2; P[:,y:y+256,x:x+256]+=q*w; N[y:y+256,x:x+256]+=w
P/=np.maximum(N,1e-4); print('covered',(N>0).mean())
np.save(S+'sat/P.npy',P.astype('f2')); A=P.argmax(0); print('shares',np.bincount(A.ravel(),minlength=8)/A.size)
rd=(P[3]>.38)&(P[7]<.4)&(P[5]<.4); rd=cv2.morphologyEx(np.uint8(rd),cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(5,5))); pickle.dump(rd>0,open(S+'sat/road_w.pkl','wb'))
h1=lambda a:a.reshape(H//4,2,W//4,2).mean((1,3)); im=cv2.resize(np.array(M),(W//4,H//4),interpolation=cv2.INTER_AREA).astype('f4'); im=cv2.GaussianBlur(im,(0,0),.8); b,g,r=im[...,0],im[...,1],im[...,2]; s=b+g+r+1
bld,tree,road,wat=h1(P[7]),h1(P[4]),h1(P[3]),h1(P[5]); exg=(2*g-r-b)/s; red=np.clip(((r-b)/s-.05)/.16,0,1); lum=s/3
free=(bld<.35)&(tree<.45)&(wat<.4)&(lum>42); grass=np.clip((exg-.015)/.05,0,1); pave=np.clip(np.clip((h1(P[2])+h1(P[3])-.2)*1.5,0,1)+.42*(1-np.clip(red*2,0,1)),0,1)*(1-np.clip(red*1.6-.35,0,1))*(1-grass)
def fill(a,sg):
    k=free.astype('f4'); return np.clip(ndi.gaussian_filter(a*k,sg)/np.maximum(ndi.gaussian_filter(k,sg),1e-3),0,1)
def mix(a): 
    f=fill(a,1.2); q=np.where(ndi.gaussian_filter(free.astype('f4'),1.2)>.15,f,fill(a,6)); return q.astype('f2')
G=mix(grass); G=np.maximum(G,np.clip(ndi.gaussian_filter((tree>.5).astype('f4'),2)*.75,0,1)); np.savez_compressed(S+'sat/cover.npz',bld=bld.astype('f2'),tree=tree.astype('f2'),road=road.astype('f2'),wat=wat.astype('f2'),grass=G.astype('f2'),red=mix(red),pave=mix(pave))
