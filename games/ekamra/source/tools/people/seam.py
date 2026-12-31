import numpy as np,glob,os
for f in sorted(glob.glob('pp/av/*.npz')):
    z=np.load(f); M=z['M']; V=z['V'].reshape(-1,3); P=z['P']; m=[str(x) for x in z['mats']]; h=[i for i,n in enumerate(m) if 'head' in n.lower()]; b=[i for i,n in enumerate(m) if 'body' in n.lower()]
    hv=set(V[np.isin(M,h)].ravel()); bv=set(V[np.isin(M,b)].ravel()); s=sorted(hv&bv); pos=np.zeros((V.max()+1,3)); pos[z['V']]=P; q=pos[s]
    print(os.path.basename(f)[:-4].ljust(20),m,len(s),'y %.3f..%.3f x %.3f z %.3f..%.3f'%(q[:,1].min(),q[:,1].max(),q[:,0].max(),q[:,2].min(),q[:,2].max()) if s else '', 'neck',z['bp'][4].round(3),'head',z['bp'][5].round(3))
