import sys,glob,numpy as np
from PIL import Image
from multiprocessing import Pool
d=sys.argv[1]
def ld(f):return np.asarray(Image.open(f).convert('L').resize((90,160),2),np.float32)
if __name__=='__main__':
    fs=sorted(glob.glob(d+'/f_*.jpg'));n=[int(f[-9:-4]) for f in fs]
    with Pool(2) as p:A=p.map(ld,fs,64)
    D={n[i]:np.abs(A[i]-A[i-1]).mean() for i in range(1,len(fs)) if n[i]==n[i-1]+1}
    ks=sorted(D);v=np.array([D[k] for k in ks]);print('pairs',len(v),'median',np.median(v).round(2),'max',v.max().round(1))
    print('stillest:',[(round(k/30,2),round(float(D[k]),2)) for k in sorted(ks,key=lambda k:D[k])[:12]])
    for i,k in enumerate(ks):
        near=[D[j] for j in range(k-3,k+4) if j in D and j!=k]
        if near and D[k]>max(3.2,2.0*max(near[len(near)//2-1:len(near)//2+1]+[np.median(near)])):print('jump?',round(k/30,2),D[k].round(1),'near',np.round(near,1))
